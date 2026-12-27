"""SYNAPSE 4 backend (FastAPI).
Install: pip install fastapi uvicorn
Admin:   python main.py --create-admin
Run:     python main.py   ->  http://127.0.0.1:8000  (admin: /admin-panel)
Settings (environment): ANTHROPIC_API_KEY, S4_MODEL, S4_SMTP_HOST/PORT/USER/PASS/FROM, S4_HTTPS=1, S4_HOST, S4_PORT
"""
import getpass, json, os, re, secrets, struct, sys, urllib.request, zlib
from contextlib import asynccontextmanager
from typing import Literal

from fastapi import Depends, FastAPI, Header, HTTPException, Request, Response
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

import security

Brain = Literal["jarvis", "cognitive", "executor", "empathy"]
SECURE = os.environ.get("S4_HTTPS") == "1"

# ================= BRAIN ORCHESTRATION =================
def memories(brain=None):
    if brain:
        return security.run("SELECT id,brain,rule FROM memories WHERE brain=? ORDER BY id", brain)
    return security.run("SELECT id,brain,rule FROM memories ORDER BY brain,id")

ROLES = {
    "jarvis": "Leader and coordinator. Answer directly and briefly.",
    "cognitive": "Reasoning and fact-checking. Be precise.",
    "executor": "Planning and execution. You can only PLAN; risky actions need admin approval.",
    "empathy": "Warm, friendly interaction with light, natural humour. No jokes on serious topics.",
}
LANGS = {"bn": "simple Bangla", "en": "English", "hi": "Hindi", "ur": "Urdu", "ar": "Arabic",
         "es": "Spanish", "pt-BR": "Brazilian Portuguese", "fr-CA": "Canadian French"}
RISKY = re.compile(r"\b(upload|delete|publish|send|pay|buy|install|deploy|control)\b"
                   r"|আপলোড|ডিলিট|মুছ|প্রকাশ|পাঠা|পেমেন্ট|ইনস্টল", re.I)

def ask_model(brain, language, text):
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        return (f"[ডেমো মোড] {brain.upper()} আপনার কথা পেয়েছে: {text[:200]}" if language == "bn"
                else f"[DEMO MODE] {brain.upper()} received: {text[:200]}")
    rules = "\n".join(f"- {r}" for _, _, r in memories(brain))
    body = {
        "model": os.environ.get("S4_MODEL", "claude-sonnet-5-6"),
        "max_tokens": 500,
        "system": f"You are {brain.upper()} in SYNAPSE 4. {ROLES[brain]} "
                  f"Reply in {LANGS[language]}, as plain speakable text.\nRules:\n{rules}",
        "messages": [{"role": "user", "content": text}],
    }
    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages", json.dumps(body).encode(),
        {"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as res:
        data = json.load(res)
    return "".join(b.get("text", "") for b in data["content"] if b["type"] == "text").strip()

def speak(brain, text, mood="normal", interrupts=None):
    e = {"type": "SPEAK", "brain": brain, "text": text, "mood": mood}
    if interrupts:
        e["interrupts"] = interrupts
    return e

def orchestrate(target, language, text, history=()):
  if RISKY.search(text) and target in ("all", "executor"):
    security.run("INSERT INTO approvals(action) VALUES(?)", text[:500])
    msg = (
        "এই কাজটি ঝুঁকিপূর্ণ হতে পারে, তাই Admin-এর অনুমোদনের জন্য রাখা হলো।"
        if language == "bn"
        else "This may be a risky action, so it is waiting for admin approval."
    )
    return [speak("executor", msg, "careful")]

  if target != "all":
    return [speak(target, ask_model(target, language, text, history))]

  events = []
  for b in ("jarvis", "cognitive", "executor", "empathy"):
    reply = ask_model(b, language, text, history)
    if reply:
      events.append(speak(b, reply))

  if os.environ.get("ANTHROPIC_API_KEY") and len(events) >= 1:
    check = ask_model(
        "cognitive",
        language,
        f"Question: {text}\nAnswer given: {events[0]['text']}\n"
        "If the answer has a factual error, give the correction."
        " Otherwise reply exactly OK.",
        history,
    )
    if check.strip(" .।").upper() != "OK":
      events.append(
          speak("cognitive", check, "correcting", interrupts=events[0]["brain"])
      )
  return events




# ================= APP =================
@asynccontextmanager
async def lifespan(_):
    security.init_db()
    yield

app = FastAPI(lifespan=lifespan, docs_url=None, redoc_url=None, openapi_url=None)

@app.middleware("http")
async def headers(request: Request, call_next):
    request.state.nonce = secrets.token_urlsafe(16)
    res = await call_next(request)
    n = request.state.nonce
    res.headers["Content-Security-Policy"] = (f"default-src 'self'; script-src 'nonce-{n}'; style-src 'self' 'unsafe-inline'; "
                                              "worker-src 'self'; frame-ancestors 'none'; base-uri 'none'")
    res.headers["X-Content-Type-Options"] = "nosniff"
    res.headers["Referrer-Policy"] = "no-referrer"
    res.headers["Cache-Control"] = "no-store"
    if SECURE:
        res.headers["Strict-Transport-Security"] = "max-age=31536000"
    return res

def page(request, html):
    # CSP nonce for inline code. style nonce is removed so inline style attributes keep working.
    html = html.replace('<style nonce="__NONCE__">', "<style>").replace("__NONCE__", request.state.nonce)
    return HTMLResponse(html)

@app.get("/")
def home(request: Request):
    with open(os.path.join(security.HERE, "synapse4.html"), encoding="utf-8") as f:
        return page(request, f.read())

# ================= PUBLIC API =================
class Command(BaseModel):
    target: Literal["all", "jarvis", "cognitive", "executor", "empathy"]
    language: Literal["bn", "en", "hi", "ur", "ar", "es", "pt-BR", "fr-CA"]
    text: str = Field(min_length=1, max_length=2000)

def limit(request, name, count, window):
    if not security.allow((name, request.client.host), count, window):
        raise HTTPException(429, "too many requests")

@app.post("/api/orchestrate")
def command(c: Command, request: Request):
    limit(request, "ai", 20, 60)
    try:
        return {"events": orchestrate(c.target, c.language, c.text.strip())}
    except Exception as e:  # never leak internals
        print("AI error:", type(e).__name__, e, file=sys.stderr)
        raise HTTPException(502, "service unavailable")

@app.get("/api/memories/{brain}")
def read_memories(brain: Brain):  # read-only for everyone
    return [r for _, _, r in memories(brain)]

# ================= ADMIN PANEL =================
ADMIN_HTML = r""" <!doctype html>
<html lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>SYNAPSE 4 Admin</title><style nonce="__NONCE__">
:root{--bg:#070b12;--card:#0d1626;--line:#1e3b5c;--text:#eaf4ff;--glass:rgba(12,22,38,.62);
--glass-border:rgba(125,211,252,.28);--jarvis:#22d3ee;--cognitive:#a855f7;--executor:#f59e0b;--empathy:#10b981;color-scheme:dark}
*{box-sizing:border-box}
[hidden]{display:none!important}
body{margin:0;background:var(--bg);color:var(--text);font-family:system-ui,-apple-system,sans-serif}
button,select,textarea,input{font:inherit;color:var(--text)}
.shell{max-width:520px;margin:0 auto}
.topbar{position:sticky;top:0;z-index:40;height:58px;display:flex;align-items:center;gap:10px;padding:0 14px;background:var(--bg);border-bottom:1px solid var(--line)}
.icon-btn{background:#101c30;border:1px solid var(--line);border-radius:10px;padding:7px 12px;cursor:pointer}
.wide{width:100%;margin-top:6px}
.camera-box{position:relative;height:190px;margin:12px;border:1px solid var(--line);border-radius:16px;background:var(--card);overflow:hidden}
.camera-box video{width:100%;height:100%;object-fit:cover;transform:scaleX(-1)}
.privacy{position:absolute;inset:0;display:grid;place-items:center;color:#64748b;letter-spacing:.12em}
.badge{position:absolute;top:10px;left:10px;font-size:11px;padding:3px 9px;border-radius:99px;background:#334155}
.badge.live{background:#b91c1c}
.cam-btn{position:absolute;right:10px;bottom:10px;width:130px}
.circuit-grid{position:relative;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:118px 80px 118px;gap:18px 14px;padding:0 12px 20px}
.circuit{position:absolute;inset:0 12px 20px;width:calc(100% - 24px);height:calc(100% - 20px);fill:none;stroke:#38bdf8;opacity:.55}
.circuit path{vector-effect:non-scaling-stroke;stroke-width:1.5px}
.brain-card{z-index:1;text-align:left;border:1px solid var(--line);border-radius:16px;padding:12px;background:var(--card);cursor:pointer;display:flex;flex-direction:column;justify-content:center;gap:6px}
.brain-card[data-brain=jarvis]{border-color:var(--jarvis)}
.brain-card[data-brain=cognitive]{border-color:var(--cognitive)}
.brain-card[data-brain=executor]{border-color:var(--executor)}
.brain-card[data-brain=empathy]{border-color:var(--empathy)}
.soc-chip{z-index:1;grid-column:1/-1;justify-self:center;align-self:center;width:160px;text-align:center;padding:16px 8px;border-radius:14px;border:2px solid #38bdf8;background:#091322;font-weight:600;letter-spacing:.06em;font-size:13px}
.ring{width:14px;height:14px;border-radius:50%;border:2px solid #38bdf8;display:inline-block}
.speaking .ring,.ring.speaking{background:#38bdf8;box-shadow:0 0 14px #38bdf8}
.glass-panel{position:fixed;top:62px;left:max(12px,calc(50vw - 248px));z-index:50;width:min(360px,calc(100vw - 24px));max-height:calc(100dvh - 74px);overflow:auto;padding:14px;border-radius:20px;background:var(--glass);backdrop-filter:blur(22px) saturate(160%);-webkit-backdrop-filter:blur(22px) saturate(160%);border:1px solid var(--glass-border);box-shadow:0 18px 45px #0008,inset 0 1px 0 #ffffff24;display:none}
.glass-panel.open{display:block}
.pill-row{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 12px}
.pill{padding:6px 10px;border-radius:99px;font-size:12px;border:1px solid var(--glass-border);background:#ffffff0d;cursor:pointer}
.pill.active{background:#38bdf840;border-color:#38bdf8}
textarea,select,input{width:100%;border-radius:12px;padding:8px 10px;background:#070b12;border:1px solid var(--glass-border)}
#replyFeed{margin-top:10px;font-size:13px}
#replyFeed div{margin-top:8px}
.memory-modal{position:fixed;inset:0;z-index:60;display:none;background:#04080ff2;padding:16px;overflow:auto}
.memory-modal.open{display:block}
.modal-head{display:flex;justify-content:space-between;align-items:center;max-width:520px;margin:0 auto 16px}
.chip-node{max-width:480px;margin:0 auto 22px;position:relative;border:1px solid #38bdf8;border-radius:14px;padding:12px;background:var(--card)}
.chip-node:not(:last-child)::after{content:"";position:absolute;left:28px;top:100%;height:22px;border-left:2px solid #38bdf8}
body[data-perf=lite] .glass-panel{backdrop-filter:none;-webkit-backdrop-filter:none;background:#0c1626;box-shadow:none}
body[data-perf=lite] .ring{box-shadow:none}
body[data-perf=high] .speaking{animation:holo 1.2s ease-in-out infinite alternate}
@keyframes holo{to{box-shadow:0 0 24px #38bdf8}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style></head>
<body><div class="shell" style="max-width:640px;padding:16px">
<h2>SYNAPSE 4 Admin</h2>
<p id="msg" role="status"></p>
<form id="step1">
  <p><input id="email" type="email" placeholder="Email" required autocomplete="username"></p>
  <p><input id="password" type="password" placeholder="Password" required autocomplete="current-password"></p>
  <button class="icon-btn wide">Continue</button>
</form>
<form id="step2" hidden>
  <p><input id="emailCode" inputmode="numeric" placeholder="Email code" required></p>
  <p><input id="totp" inputmode="numeric" placeholder="Authenticator code" required></p>
  <button class="icon-btn wide">Verify</button>
</form>
<main id="panel" hidden>
  <button class="icon-btn" id="logout">Log out</button>
  <h3>Pending &amp; Recent Approvals</h3><div id="approvals"></div>
  <h3>Brain Memory</h3>
  <form id="addForm">
    <select id="brain"><option>jarvis</option><option>cognitive</option><option>executor</option><option>empathy</option></select>
    <p><input id="rule" maxlength="300" placeholder="New rule" required></p>
    <button class="icon-btn wide">Add Rule</button>
  </form>
  <div id="memories"></div>
  <h3>Audit Log</h3><div id="audit"></div>
</main>
</div><script nonce="__NONCE__">
"use strict";
const $ = (id) => document.getElementById(id);
let ticket = "", csrf = "";

async function post(url, body) {
  const res = await fetch(url, { method: "POST",
    headers: { "Content-Type": "application/json", "X-CSRF-Token": csrf }, body: JSON.stringify(body) });
  const data = await res.json();
  if (!res.ok) { $("msg").textContent = data.error; throw new Error(data.error); }
  $("msg").textContent = "";
  return data;
}
function row(text, actions) {
  const d = document.createElement("p");
  d.textContent = text + " ";
  for (const [label, fn] of actions) {
    const b = document.createElement("button");
    b.className = "pill"; b.textContent = label; b.onclick = fn;
    d.append(b);
  }
  return d;
}
async function load() {
  const res = await fetch("/api/admin/data");
  const ok = res.ok;
  $("panel").hidden = !ok; $("step1").hidden = ok; $("step2").hidden = true;
  if (!ok) return;
  const d = await res.json();
  csrf = d.csrf;
  const decide = (id, status) => async () => { await post("/api/admin/approval", { id, status }); load(); };
  $("approvals").replaceChildren(...d.approvals.map(([id, action, status]) =>
    row(`#${id} [${status}] ${action}`, status === "pending"
      ? [["Approve", decide(id, "approved")], ["Reject", decide(id, "rejected")]] : [])));
  $("memories").replaceChildren(...d.memories.map(([id, brain, rule]) =>
    row(`${brain.toUpperCase()}: ${rule}`, [["Delete", async () => {
      if (confirm("Delete this rule?")) { await post("/api/admin/memory/delete", { id }); load(); }
    }]])));
  $("audit").replaceChildren(...d.audit.map(([at, ev]) => row(new Date(at * 1000).toLocaleString() + " — " + ev, [])));
}
$("step1").onsubmit = async (e) => {
  e.preventDefault();
  ticket = (await post("/api/admin/login", { email: $("email").value, password: $("password").value })).ticket;
  $("password").value = "";
  $("step1").hidden = true; $("step2").hidden = false;
};
$("step2").onsubmit = async (e) => {
  e.preventDefault();
  await post("/api/admin/login/verify", { ticket, email_code: $("emailCode").value.trim(), totp: $("totp").value.trim() });
  $("step2").reset(); load();
};
$("addForm").onsubmit = async (e) => {
  e.preventDefault();
  await post("/api/admin/memory/add", { brain: $("brain").value, rule: $("rule").value });
  $("rule").value = ""; load();
};
$("logout").onclick = async () => { await post("/api/admin/logout", { ok: 1 }); location.reload(); };
load();
</script></body></html>
 """.strip()

class Login(BaseModel):
    email: str = Field(max_length=200)
    password: str = Field(max_length=200)

class Verify(BaseModel):
    ticket: str = Field(max_length=100)
    email_code: str = Field(max_length=10)
    totp: str = Field(max_length=10)

class NewRule(BaseModel):
    brain: Brain
    rule: str = Field(min_length=1, max_length=300)

class RuleId(BaseModel):
    id: int

class Decision(BaseModel):
    id: int
    status: Literal["approved", "rejected"]

def admin(request: Request):
    s = security.session(request.cookies.get("s4", ""))
    if not s:
        raise HTTPException(401, "login required")
    return s

def admin_write(s=Depends(admin), x_csrf_token: str = Header(default="")):
    if not secrets.compare_digest(x_csrf_token.encode(), s["csrf"].encode()):
        raise HTTPException(403, "bad csrf token")
    return s

@app.get("/admin-panel")
def admin_page(request: Request):
    return page(request, ADMIN_HTML)

@app.post("/api/admin/login")
def login(d: Login, request: Request):
    limit(request, "login", 10, 900)
    ticket = security.start_login(d.email.lower(), d.password)
    if not ticket:
        raise HTTPException(401, "login failed")
    return {"ticket": ticket}

@app.post("/api/admin/login/verify")
def verify(d: Verify, request: Request, response: Response):
    limit(request, "login", 10, 900)
    result = security.finish_login(d.ticket, d.email_code, d.totp)
    if not result:
        raise HTTPException(401, "verification failed")
    response.set_cookie("s4", result[0], max_age=security.SESSION_TTL, httponly=True, samesite="strict", secure=SECURE)
    return {"ok": True}

@app.get("/api/admin/data")
def data(s=Depends(admin)):
    return {"csrf": s["csrf"], "memories": memories(),
            "approvals": security.run("SELECT id,action,status FROM approvals ORDER BY id DESC LIMIT 50"),
            "audit": security.run("SELECT at,event FROM audit ORDER BY id DESC LIMIT 30")}

@app.post("/api/admin/memory/add")
def add_rule(d: NewRule, s=Depends(admin_write)):
    security.run("INSERT INTO memories(brain,rule) VALUES(?,?)", d.brain, d.rule.strip())
    security.audit(f"{s['email']}: added rule to {d.brain}")
    return {"ok": True}

@app.post("/api/admin/memory/delete")
def delete_rule(d: RuleId, s=Depends(admin_write)):
    security.run("DELETE FROM memories WHERE id=?", d.id)
    security.audit(f"{s['email']}: deleted rule {d.id}")
    return {"ok": True}

@app.post("/api/admin/approval")
def decide(d: Decision, s=Depends(admin_write)):
    security.run("UPDATE approvals SET status=? WHERE id=? AND status='pending'", d.status, d.id)
    security.audit(f"{s['email']}: {d.status} approval {d.id}")
    return {"ok": True}

@app.post("/api/admin/logout")
def logout(request: Request, s=Depends(admin_write)):
    security.logout(request.cookies.get("s4", ""))
    return {"ok": True}

# ================= INSTALL (PWA) =================
def icon_png(n):
    """Draws the chip icon in code, so no image files are needed."""
    def pixel(x, y):
        x, y = x * 512 // n, y * 512 // n
        if 176 <= x < 336 and 176 <= y < 336:
            return b"\x38\xbd\xf8" if not (192 <= x < 320 and 192 <= y < 320) else b"\x09\x13\x22"
        pin = any(p <= x < p + 20 for p in (196, 296)) and (96 <= y < 416)
        pin = pin or (any(p <= y < p + 20 for p in (196, 296)) and (96 <= x < 416))
        return b"\x38\xbd\xf8" if pin else b"\x07\x0b\x12"
    raw = b"".join(b"\x00" + b"".join(pixel(x, y) for x in range(n)) for y in range(n))
    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", n, n, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))

ICONS = {n: icon_png(n) for n in (180, 192, 512)}

@app.get("/icon-{n}.png")
def icon(n: int):
    if n not in ICONS:
        raise HTTPException(404)
    return Response(ICONS[n], media_type="image/png")

@app.get("/manifest.webmanifest")
def manifest():
    return Response(json.dumps({
        "name": "SYNAPSE 4", "short_name": "SYNAPSE 4", "start_url": "/", "display": "standalone",
        "background_color": "#070b12", "theme_color": "#070b12",
        "icons": [{"src": f"/icon-{n}.png", "sizes": f"{n}x{n}", "type": "image/png"} for n in (192, 512)],
    }), media_type="application/manifest+json")

@app.get("/sw.js")
def service_worker():  # network only: nothing private is cached
    return Response('self.addEventListener("fetch", () => {});', media_type="text/javascript")

def create_admin():
    email = input("Admin email: ").strip().lower()
    pw = getpass.getpass("Password (12+ characters): ")
    if "@" not in email or len(pw) < 12:
        sys.exit("Invalid email or password too short.")
    secret = security.new_totp_secret()
    security.run("INSERT OR REPLACE INTO admins(email,pw_hash,totp_secret) VALUES(?,?,?)",
                 email, security.hash_password(pw), secret)
    print("Add this key to Google Authenticator (time-based):", secret)

if __name__ == "__main__":
    security.init_db()
    if "--create-admin" in sys.argv:
        create_admin()
    else:
        import uvicorn
        uvicorn.run(app, host=os.environ.get("S4_HOST", "127.0.0.1"), port=int(os.environ.get("S4_PORT", "8000")))
