# SYNAPSE 4: সম্পূর্ণ কোড

চারটি ফাইল একই ফোল্ডারে রাখুন, তারপর:

```
pip install fastapi uvicorn
python main.py --create-admin
python main.py
```
ব্রাউজারে খুলুন: http://127.0.0.1:8000

## 1. synapse4.html

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#070b12">
<title>SYNAPSE 4</title>
<link rel="manifest" href="/manifest.webmanifest">
<link rel="apple-touch-icon" href="/icon-180.png">
<link rel="icon" href="/icon-192.png">
<style nonce="__NONCE__">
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
</style>
</head>
<body data-perf="standard">
<div class="shell">
  <header class="topbar">
    <button class="icon-btn" id="backBtn" aria-label="Back">←</button>
    <button class="icon-btn" id="menuBtn" aria-label="Menu" aria-expanded="false">⋮</button>
    <strong>SYNAPSE 4</strong>
  </header>

  <section class="camera-box">
    <video id="camVideo" autoplay muted playsinline hidden></video>
    <div class="privacy" id="privacy">PRIVACY MODE</div>
    <span class="badge" id="liveBadge">OFF</span>
    <button class="icon-btn cam-btn" id="camToggleBtn">Camera On</button>
  </section>

  <main class="circuit-grid">
    <svg class="circuit" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">
      <path d="M25 18V42H42V50M75 18V42H58V50M25 82V58H42V50M75 82V58H58V50"/>
    </svg>
    <button class="brain-card" data-brain="jarvis"><span class="ring"></span><strong>JARVIS</strong><small>Leader &amp; Coordinator</small></button>
    <button class="brain-card" data-brain="cognitive"><span class="ring"></span><strong>COGNITIVE</strong><small>Reasoning &amp; Fact-Check</small></button>
    <div class="soc-chip">SYNAPSE 4<br>NEURAL SoC</div>
    <button class="brain-card" data-brain="executor"><span class="ring"></span><strong>EXECUTOR</strong><small>Agents &amp; Execution</small></button>
    <button class="brain-card" data-brain="empathy"><span class="ring"></span><strong>EMPATHY</strong><small>Banter &amp; Interaction</small></button>
  </main>
</div>

<aside class="glass-panel" id="glassPanel">
  <strong>Target Agent</strong>
  <div class="pill-row" id="targetPills">
    <button class="pill active" data-target="all">ALL_AGENTS</button>
    <button class="pill" data-target="jarvis">JARVIS</button>
    <button class="pill" data-target="cognitive">COGNITIVE</button>
    <button class="pill" data-target="executor">EXECUTOR</button>
    <button class="pill" data-target="empathy">EMPATHY</button>
  </div>
  <label for="langSelect"><strong>Language</strong></label>
  <select id="langSelect">
    <option value="bn">Bangla (BN)</option><option value="en">English (EN)</option>
    <option value="hi">Hindi (HI)</option><option value="ur">Urdu (UR)</option>
    <option value="ar">Arabic (AR)</option><option value="es">Spanish (ES)</option>
    <option value="pt-BR">Portuguese (PT-BR)</option><option value="fr-CA">French (FR-CA)</option>
  </select>
  <div class="pill-row">
    <button class="pill" id="toggleTextBtn">Text Box</button>
    <button class="pill" id="perfBtn">Perf: AUTO</button>
    <button class="pill" id="stopBtn">Stop Voice</button>
    <button class="pill" id="micBtn" aria-pressed="false">Mic: OFF</button>
  </div>
  <div id="textDrawer" hidden>
    <textarea id="cmdInput" rows="2" maxlength="2000" placeholder="Send command..."></textarea>
    <button class="icon-btn wide" id="sendCmdBtn">Dispatch</button>
  </div>
  <div id="replyFeed" aria-live="polite"></div>
</aside>

<section class="memory-modal" id="memoryModal">
  <div class="modal-head">
    <strong id="memoryTitle">MEMORY CHIPS</strong>
    <button class="icon-btn" id="closeMemoryBtn">Close</button>
  </div>
  <div id="memoryChipsList"></div>
</section>
<script nonce="__NONCE__">
"use strict";
const $ = (id) => document.getElementById(id);
const state = { target: "all", lang: "bn", stream: null, camBusy: false, queue: [], current: null, turn: 0 };

/* Panel & navigation */
function setPanel(open) {
  $("glassPanel").classList.toggle("open", open);
  $("menuBtn").setAttribute("aria-expanded", String(open));
}
$("menuBtn").onclick = () => setPanel(!$("glassPanel").classList.contains("open"));
$("backBtn").onclick = () => {
  if ($("memoryModal").classList.contains("open")) $("memoryModal").classList.remove("open");
  else setPanel(false);
};
$("closeMemoryBtn").onclick = () => $("memoryModal").classList.remove("open");

/* Camera: starts OFF; turning off really releases the device. Video never leaves the browser. */
function showCamera() {
  const on = !!state.stream;
  $("camVideo").hidden = !on;
  $("privacy").hidden = on;
  $("privacy").textContent = "PRIVACY MODE";
  $("liveBadge").textContent = on ? "● LIVE" : "OFF";
  $("liveBadge").classList.toggle("live", on);
  $("camToggleBtn").textContent = on ? "Camera Off" : "Camera On";
}
$("camToggleBtn").onclick = async () => {
  if (state.camBusy) return;
  if (state.stream) {
    state.stream.getTracks().forEach((t) => t.stop());
    state.stream = null;
    $("camVideo").srcObject = null;
    return showCamera();
  }
  state.camBusy = true;
  try {
    state.stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: "user" }, audio: false });
    $("camVideo").srcObject = state.stream;
    showCamera();
  } catch {
    $("privacy").textContent = "CAMERA UNAVAILABLE";
  } finally {
    state.camBusy = false;
  }
};

/* Selectors */
document.querySelectorAll("#targetPills .pill").forEach((btn) => {
  btn.onclick = () => {
    document.querySelectorAll("#targetPills .pill").forEach((b) => b.classList.toggle("active", b === btn));
    state.target = btn.dataset.target;
  };
});
$("langSelect").onchange = (e) => {
  state.lang = e.target.value;
  if (micOn) { stopListening(); startListening(); }
};
$("toggleTextBtn").onclick = () => { $("textDrawer").hidden = !$("textDrawer").hidden; };

/* Performance tiers */
const perfModes = ["auto", "lite", "standard", "high"];
let perfIndex = 0;
function autoTier() {
  const weak = (navigator.deviceMemory || 8) <= 2 || (navigator.hardwareConcurrency || 8) <= 2;
  return weak ? "lite" : "standard";
}
function applyPerf() {
  const mode = perfModes[perfIndex];
  document.body.dataset.perf = mode === "auto" ? autoTier() : mode;
  $("perfBtn").textContent = "Perf: " + mode.toUpperCase();
}
$("perfBtn").onclick = () => { perfIndex = (perfIndex + 1) % perfModes.length; applyPerf(); };
applyPerf();

/* Read-only memory chips */
function chip(text) {
  const d = document.createElement("div");
  d.className = "chip-node";
  d.dir = "auto";
  d.textContent = text;
  return d;
}
document.querySelectorAll(".brain-card").forEach((card) => {
  card.onclick = async () => {
    const key = card.dataset.brain;
    $("memoryTitle").textContent = key.toUpperCase() + " — MEMORY CHIPS (READ-ONLY)";
    $("memoryChipsList").replaceChildren(chip("Loading..."));
    $("memoryModal").classList.add("open");
    try {
      const res = await fetch("/api/memories/" + key);
      if (!res.ok) throw new Error();
      const rules = await res.json();
      if ($("memoryTitle").textContent.startsWith(key.toUpperCase()))
        $("memoryChipsList").replaceChildren(...rules.map((r) => chip("🔒 " + r)));
    } catch {
      $("memoryChipsList").replaceChildren(chip("Could not load memory."));
    }
  };
});

/* Speech queue with interruption */
function setSpeaker(brain) {
  document.querySelectorAll(".brain-card").forEach((c) => c.classList.toggle("speaking", c.dataset.brain === brain));
}
function stopSpeech() {
  state.queue = [];
  const cur = state.current;
  state.current = null;
  if (cur) clearTimeout(cur.timer);
  window.speechSynthesis?.cancel();
  setSpeaker(null);
}
function log(who, text) {
  const d = document.createElement("div");
  const b = document.createElement("strong");
  const s = document.createElement("span");
  b.textContent = who + ": ";
  s.dir = "auto";
  s.textContent = text;
  d.append(b, s);
  $("replyFeed").prepend(d);
}
function drainQueue() {
  if (state.current || !state.queue.length) return;
  const item = state.queue.shift();
  const cur = (state.current = { brain: item.brain, text: item.text });
  setSpeaker(item.brain);
  log(item.brain.toUpperCase() + (item.interrupts ? " (interrupting)" : ""), item.text);
  const done = () => {
    if (state.current !== cur) return;   // ignore late events from cancelled speech
    clearTimeout(cur.timer);
    state.current = null;
    setSpeaker(null);
    drainQueue();
  };
  const next = state.queue[0];
  const cutIn = next && next.interrupts === item.brain;
  if (window.speechSynthesis) {
    const u = new SpeechSynthesisUtterance(item.text);
    u.lang = { bn: "bn-BD", en: "en-US", hi: "hi-IN", ur: "ur-PK", ar: "ar-SA", es: "es-ES" }[item.lang] || item.lang;
    u.pitch = { jarvis: 0.8, cognitive: 1, executor: 0.9, empathy: 1.2 }[item.brain];
    u.onend = done;   // on error (e.g. no voice) the timer below keeps the speaker visible
    cur.utterance = u;   // keep a reference so onend still fires
    window.speechSynthesis.speak(u);
  }
  // Timer: the interrupt cut-off, or a fallback when the device has no voice.
  const ms = cutIn ? 2500 : Math.min(60000, 3000 + item.text.length * 120);
  cur.timer = setTimeout(() => { window.speechSynthesis?.cancel(); done(); }, ms);
}

async function dispatch() {
  const text = $("cmdInput").value.trim();
  if (!text) return;
  stopSpeech();                      // user barge-in
  const turn = ++state.turn;
  const lang = state.lang;
  $("cmdInput").value = "";
  log("YOU", text);
  try {
    const res = await fetch("/api/orchestrate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ target: state.target, language: lang, text }),
    });
    const data = await res.json();
    if (turn !== state.turn) return; // a newer command replaced this one
    if (!res.ok) throw new Error(data.error);
    state.queue.push(...data.events.map((e) => ({ ...e, lang })));
    drainQueue();
  } catch (e) {
    if (turn === state.turn) log("SYSTEM", e.message || "Connection failed");
  }
}
$("sendCmdBtn").onclick = dispatch;
$("stopBtn").onclick = () => { state.turn++; stopSpeech(); };

/* Voice input + barge-in: when the user starts talking, the current speaker stops.
   Echo guard: words that match what the agent is saying right now are ignored. */
const Recognition = window.SpeechRecognition || window.webkitSpeechRecognition;
const locales = { bn: "bn-BD", en: "en-US", hi: "hi-IN", ur: "ur-PK", ar: "ar-SA", es: "es-ES" };
const words = (t) => t.toLowerCase().split(/[^\p{L}\p{M}\p{N}]+/u).filter(Boolean);
let recognizer = null, micOn = false;
function isEcho(heard) {
  if (!state.current) return false;
  const spoken = new Set(words(state.current.text));
  const h = words(heard);
  return h.filter((w) => spoken.has(w)).length >= h.length * 0.6;
}
function showMic() {
  $("micBtn").textContent = micOn ? "Mic: ON" : "Mic: OFF";
  $("micBtn").classList.toggle("active", micOn);
  $("micBtn").setAttribute("aria-pressed", String(micOn));
}
function startListening() {
  const r = (recognizer = new Recognition());
  r.lang = locales[state.lang] || state.lang;
  r.continuous = true;
  r.interimResults = true;
  r.onresult = (event) => {
    if (r !== recognizer) return;
    for (let i = event.resultIndex; i < event.results.length; i++) {
      const result = event.results[i];
      const heard = result[0].transcript.trim();
      if (!heard || isEcho(heard)) continue;
      // Two words (or a finished phrase) so that a cough does not cut the agent off.
      if (state.current && (result.isFinal || words(heard).length >= 2)) { state.turn++; stopSpeech(); }
      if (result.isFinal) { $("cmdInput").value = heard; dispatch(); }
    }
  };
  r.onerror = (e) => {
    if (["not-allowed", "service-not-allowed", "audio-capture", "network", "language-not-supported"].includes(e.error)) {
      micOn = false; showMic(); log("SYSTEM", "Mic error: " + e.error);
    }
  };
  r.onend = () => { if (micOn && r === recognizer) setTimeout(() => micOn && r === recognizer && startListening(), 300); };
  r.start();
}
function stopListening() {
  const r = recognizer;
  recognizer = null;
  r?.abort();
}
$("micBtn").onclick = () => {
  if (!Recognition) return log("SYSTEM", "Voice input is not supported in this browser.");
  micOn = !micOn; showMic();
  if (micOn) startListening(); else stopListening();
};

if ("serviceWorker" in navigator) navigator.serviceWorker.register("/sw.js").catch(() => {});
</script>
</body>
</html>
```

## 2. main.py

```python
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

def orchestrate(target, language, text):
    if RISKY.search(text) and target in ("all", "executor"):
        security.run("INSERT INTO approvals(action) VALUES(?)", text[:500])
        msg = ("এই কাজটি ঝুঁকিপূর্ণ হতে পারে, তাই Admin-এর অনুমোদনের জন্য রাখা হলো।" if language == "bn"
               else "This may be a risky action, so it is waiting for admin approval.")
        return [speak("executor", msg, "careful")]
    if target != "all":
        return [speak(target, ask_model(target, language, text))]
    first = ask_model("jarvis", language, text)
    events = [speak("jarvis", first)]
    if os.environ.get("ANTHROPIC_API_KEY"):
        check = ask_model("cognitive", language,
                          f"Question: {text}\nAnswer given: {first}\n"
                          "If the answer has a factual error, give the correction. Otherwise reply exactly OK.")
        if check.strip(" .।").upper() != "OK":
            events.append(speak("cognitive", check, "correcting", interrupts="jarvis"))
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
```

## 3. security.py

```python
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
```

## 4. database.sql

```sql
CREATE TABLE IF NOT EXISTS admins (
  email          TEXT PRIMARY KEY,
  pw_hash        TEXT NOT NULL,
  totp_secret    TEXT NOT NULL,
  last_totp_step INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS memories (
  id      INTEGER PRIMARY KEY,
  brain   TEXT NOT NULL CHECK (brain IN ('jarvis','cognitive','executor','empathy')),
  rule    TEXT NOT NULL,
  created REAL NOT NULL DEFAULT (strftime('%s','now'))
);
CREATE TABLE IF NOT EXISTS approvals (
  id      INTEGER PRIMARY KEY,
  action  TEXT NOT NULL,
  status  TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending','approved','rejected')),
  created REAL NOT NULL DEFAULT (strftime('%s','now'))
);
CREATE TABLE IF NOT EXISTS audit (
  id    INTEGER PRIMARY KEY,
  at    REAL NOT NULL DEFAULT (strftime('%s','now')),
  event TEXT NOT NULL
);

-- Starting rules, added only when the table is empty.
INSERT INTO memories (brain, rule)
SELECT * FROM (
  VALUES ('jarvis','Daily Video Edit Schedule (দৈনিক ভিডিও এডিট)'), ('jarvis','Upload Approval Gate'),
         ('cognitive','Real-Time Fact-Check & Barge-In'), ('cognitive','Trend & Problem Watcher'),
         ('executor','App Builder & Client Queue'), ('executor','Sandbox Permission Guard'),
         ('empathy','Natural Bangla Banter'), ('empathy','Calm Turn-Taking')
) WHERE NOT EXISTS (SELECT 1 FROM memories);
```
