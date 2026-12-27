"""HIGH SECURITY: password, email code, TOTP 2FA, sessions, rate limits (+ small DB helper)."""
import base64, hashlib, hmac, os, secrets, smtplib, sqlite3, struct, threading, time
from contextlib import closing
from email.message import EmailMessage

HERE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.environ.get("S4_DB", os.path.join(HERE, "synapse4.db"))

def run(sql, *args):
    with closing(sqlite3.connect(DB_PATH, timeout=10)) as con, con:
        return con.execute(sql, args).fetchall()

def init_db():
    with open(os.path.join(HERE, "database.sql"), encoding="utf-8") as f, \
            closing(sqlite3.connect(DB_PATH)) as con, con:
        con.executescript(f.read())

def audit(event):
    run("INSERT INTO audit(event) VALUES(?)", event)

SESSION_TTL = 30 * 60
CODE_TTL = 5 * 60
MAX_CODE_TRIES = 5
_lock = threading.Lock()
_pending, _sessions, _hits = {}, {}, {}

def hash_password(pw):
    salt = os.urandom(16)
    key = hashlib.scrypt(pw.encode(), salt=salt, n=2**14, r=8, p=1)
    return salt.hex() + "$" + key.hex()

def check_password(pw, stored):
    salt, key = stored.split("$")
    new = hashlib.scrypt(pw.encode(), salt=bytes.fromhex(salt), n=2**14, r=8, p=1)
    return hmac.compare_digest(new.hex(), key)

_DUMMY = hash_password(secrets.token_hex(8))

def new_totp_secret():
    return base64.b32encode(os.urandom(20)).decode()

def totp(secret, step):
    mac = hmac.new(base64.b32decode(secret), struct.pack(">Q", step), hashlib.sha1).digest()
    off = mac[-1] & 15
    return "%06d" % ((struct.unpack(">I", mac[off:off+4])[0] & 0x7FFFFFFF) % 1000000)

def allow(key, limit, window):
    """Sliding-window rate limit."""
    now = time.time()
    with _lock:
        hits = [t for t in _hits.get(key, []) if now - t < window]
        ok = len(hits) < limit
        if ok:
            hits.append(now)
        _hits[key] = hits
        return ok

def send_code(email, code):
    host = os.environ.get("S4_SMTP_HOST")
    if not host:
        # Development only. In production set S4_SMTP_* so codes go by email.
        print(f"[DEV EMAIL] code for {email}: {code}", flush=True)
        return
    msg = EmailMessage()
    msg["Subject"], msg["To"] = "SYNAPSE 4 admin code", email
    msg["From"] = os.environ.get("S4_SMTP_FROM", os.environ.get("S4_SMTP_USER", ""))
    msg.set_content(f"Your login code is {code}. It expires in 5 minutes.")
    with smtplib.SMTP(host, int(os.environ.get("S4_SMTP_PORT", "587")), timeout=15) as s:
        s.starttls()
        if os.environ.get("S4_SMTP_USER"):
            s.login(os.environ["S4_SMTP_USER"], os.environ.get("S4_SMTP_PASS", ""))
        s.send_message(msg)

def start_login(email, password):
    """Step 1: password. Returns a ticket and sends the email code."""
    row = run("SELECT pw_hash FROM admins WHERE email=?", email)
    ok = check_password(password, row[0][0] if row else _DUMMY)
    if not (row and ok):
        audit("login password failed")
        return None
    ticket, code = secrets.token_urlsafe(24), "%06d" % secrets.randbelow(1000000)
    send_code(email, code)
    with _lock:
        _pending[ticket] = {"email": email, "code": code, "exp": time.time() + CODE_TTL, "tries": 0}
    return ticket

def finish_login(ticket, email_code, totp_code):
    """Step 2: email code AND authenticator code. Returns (session_id, csrf)."""
    now = time.time()
    with _lock:
        p = _pending.get(ticket)
        if not p or now > p["exp"] or p["tries"] >= MAX_CODE_TRIES:
            _pending.pop(ticket, None)
            return None
        p["tries"] += 1
        row = run("SELECT totp_secret,last_totp_step FROM admins WHERE email=?", p["email"])
        if not row:
            return None
        secret, last = row[0]
        step = next((s for s in (int(now // 30) + d for d in (-1, 0, 1))
                     if s > last and hmac.compare_digest(totp(secret, s).encode(), totp_code.encode())), None)
        if not hmac.compare_digest(p["code"].encode(), email_code.encode()) or step is None:
            audit("login 2FA failed")
            return None
        run("UPDATE admins SET last_totp_step=? WHERE email=?", step, p["email"])  # no replay
        del _pending[ticket]
        sid, csrf = secrets.token_urlsafe(32), secrets.token_urlsafe(24)
        _sessions[sid] = {"email": p["email"], "csrf": csrf, "exp": now + SESSION_TTL}
    audit(f"admin login: {p['email']}")
    return sid, csrf

def session(sid):
    s = _sessions.get(sid)
    if s and time.time() < s["exp"]:
        return s
    _sessions.pop(sid, None)
    return None

def logout(sid):
    _sessions.pop(sid, None)
