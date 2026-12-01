#!/usr/bin/env python3
"""Builds Reel 02 (AcrossMedia, "Buyers ab renders pe trust nahi karte").

Same look and caption system as Reel 01. Voiceover + sound effects only: no music,
because trending audio is added on Instagram. Re-run after editing.
"""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
TOTAL = 49.6
WORDS = json.load(open(os.path.join(ROOT, "assets/words.json")))

SCENES = [
    ("s01", 0.00, 3.55),
    ("s02", 3.55, 9.50),
    ("s03", 9.50, 14.45),
    ("s04", 14.45, 18.15),
    ("s05", 18.15, 22.55),
    ("s06", 22.55, 24.75),
    ("s07", 24.75, 29.10),
    ("s08", 29.10, 34.45),
    ("s09", 34.45, 38.60),
    ("s10", 38.60, 46.10),
    ("s11", 46.10, TOTAL),
]

SHARED_CSS = open(os.path.join(ROOT, "assets/fonts-local.css")).read() + r"""
:root{--ground:#0A0A0F;--ink:#FFFFFF;--mute:#8A8FA3;--card:#14151D;--card2:#1B1D28;--line:rgba(255,255,255,.09);
  --blue:#3D5CFF;--blue2:#8FA4FF;--red:#FF4D5E;--green:#22C55E;--amber:#FFB020}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#0A0A0F}
body{font-family:'Poppins',sans-serif;color:#fff;-webkit-font-smoothing:antialiased}
.hl{position:absolute;left:90px;width:900px;top:338px;text-align:center}
.hs{font-family:'Poppins';font-weight:800;font-size:70px;line-height:1.08;letter-spacing:-.025em;color:#fff}
.hi{font-family:'Playfair Display';font-style:italic;font-weight:600;font-size:70px;line-height:1.12;color:var(--blue2);letter-spacing:-.01em}
.kick{font-family:'JetBrains Mono';font-weight:500;font-size:24px;letter-spacing:.18em;text-transform:uppercase;color:var(--blue2)}
.red{color:var(--red)} .blue{color:var(--blue)} .green{color:var(--green)} .white{color:#fff}
.card{position:absolute;background:var(--card);border:1.5px solid var(--line);border-radius:30px;box-shadow:0 40px 90px rgba(0,0,0,.55)}
.chip{position:absolute;display:flex;align-items:center;gap:12px;padding:14px 24px;border-radius:999px;background:var(--card2);
  border:1.5px solid var(--line);font-weight:600;font-size:28px;color:#fff;white-space:nowrap;box-shadow:0 18px 40px rgba(0,0,0,.45)}
.dot{width:14px;height:14px;border-radius:50%;background:var(--blue);display:inline-block}
.av{border-radius:50%;background:linear-gradient(140deg,#2b2f44,#1a1c27);border:2px solid rgba(255,255,255,.12)}
.stamp{position:absolute;font-family:'Poppins';font-weight:800;letter-spacing:.06em;border:6px solid currentColor;border-radius:18px;padding:6px 26px}
.mono{font-family:'JetBrains Mono';font-weight:500}
.rtag{position:absolute;left:18px;top:16px;font-family:'JetBrains Mono';font-size:20px;letter-spacing:.15em;color:#0a2a4a;background:rgba(255,255,255,.85);padding:4px 12px;border-radius:6px}
/* a tower under construction: floors stack bottom-up */
.tw{position:absolute;bottom:0;display:flex;flex-direction:column-reverse;gap:6px}
.tw .fl{height:30px;border-radius:4px;background:repeating-linear-gradient(90deg,#e9eef7 0 22px,#2f3b52 22px 34px);box-shadow:0 0 0 2px rgba(0,0,0,.25) inset}
.tw .fl.raw{background:repeating-linear-gradient(90deg,#9aa0ad 0 6px,transparent 6px 46px),linear-gradient(#5d6476,#4a5060)}
.crane{position:absolute;width:8px;background:#FFB020}
.crane::after{content:"";position:absolute;left:-150px;top:0;width:330px;height:8px;background:#FFB020}
.ground{position:absolute;left:0;right:0;bottom:0;height:22px;background:#3a3127;border-radius:0 0 24px 24px}
"""

S = {}

def tower(id_, floors, raw_from=None, width=200):
    fl = "".join(f'<div class="fl{" raw" if raw_from is not None and i >= raw_from else ""}" id="{id_}-f{i}"></div>' for i in range(floors))
    return f'<div class="tw" id="{id_}" style="width:{width}px">{fl}</div>'

S["s01"] = dict(
html=r"""
<div class="hl">
  <div id="s01-h1" class="hs">Sach bolein?</div>
  <div id="s01-h2" class="hi">Buyers ab renders pe <span class="red">trust nahi</span> karte.</div>
</div>
<div id="s01-card" class="card" style="left:190px;top:640px;width:700px;height:500px;overflow:hidden">
  <img src="assets/photos/p2.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"/>
  <div class="rtag">3D RENDER</div>
  <div style="position:absolute;left:0;right:0;bottom:0;height:120px;background:linear-gradient(180deg,transparent,rgba(10,10,15,.92))"></div>
  <div style="position:absolute;left:30px;right:30px;bottom:30px">
    <div style="display:flex;justify-content:space-between;font-weight:700;font-size:28px"><span>Buyer trust</span><span id="s01-pct" class="red">LOW</span></div>
    <div style="margin-top:12px;height:16px;border-radius:8px;background:rgba(255,255,255,.18);overflow:hidden"><div id="s01-bar" style="height:100%;border-radius:8px;background:var(--red);transform-origin:0 50%"></div></div>
  </div>
</div>
<div id="s01-x" class="stamp red" style="left:470px;top:600px;font-size:44px;background:rgba(10,10,15,.88)">✕ NOT TRUSTED</div>
""",
js=r"""
tl.fromTo("#s01-h1",{opacity:1,scale:1.05},{scale:1,duration:.5,ease:"power3.out"},0);
tl.fromTo("#s01-h2",{opacity:1,scale:1.04},{scale:1,duration:.5,ease:"power3.out"},0);
tl.fromTo("#s01-card",{opacity:1,y:20},{opacity:1,y:0,duration:.5,ease:"power3.out"},0);
tl.fromTo("#s01-card img",{scale:1.0},{scale:1.08,duration:3.5,ease:"none"},0);
tl.fromTo("#s01-bar",{scaleX:.85,background:"#22C55E"},{scaleX:.12,background:"#FF4D5E",duration:1.0,ease:"power2.inOut"},1.6);
tl.fromTo("#s01-x",{opacity:0,scale:2.2,rotation:-14},{opacity:1,scale:1,rotation:-7,duration:.26,ease:"power4.in"},2.5);
""")

S["s02"] = dict(
html=r"""
<div class="hl">
  <div id="s02-h1" class="hs">Har developer ka render</div>
  <div id="s02-h2" class="hi">ek jaisa dikhta hai.</div>
</div>
<div id="s02-cards" style="position:absolute;left:0;top:620px;width:1080px;height:420px">
  <div class="rc" id="s02-a" style="left:130px"><img src="assets/photos/p1.jpg"/><div class="rtag">RENDER</div></div>
  <div class="rc" id="s02-b" style="left:380px"><img src="assets/photos/p2.jpg"/><div class="rtag">RENDER</div></div>
  <div class="rc" id="s02-c" style="left:630px"><img src="assets/photos/p3.jpg"/><div class="rtag">RENDER</div></div>
</div>
<div id="s02-k1" class="chip" style="left:120px;top:1060px">☀️ Blue sky</div>
<div id="s02-k2" class="chip" style="left:400px;top:1060px">🌳 Green trees</div>
<div id="s02-k3" class="chip" style="left:720px;top:1060px">👨‍👩‍👧 Khush family</div>
<div id="s02-same" class="stamp red" style="left:330px;top:780px;font-size:56px;background:rgba(10,10,15,.88)">COPY · PASTE</div>
""",
css=r""".rc{position:absolute;top:20px;width:320px;height:400px;border-radius:24px;overflow:hidden;border:1.5px solid rgba(255,255,255,.15);box-shadow:0 30px 70px rgba(0,0,0,.6)}
.rc img{width:100%;height:100%;object-fit:cover}""",
js=r"""
tl.fromTo("#s02-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s02-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},1.3);
tl.fromTo("#s02-a",{opacity:0,y:90,rotation:-10},{opacity:1,y:0,rotation:-6,duration:.4,ease:"power3.out"},0.25);
tl.fromTo("#s02-b",{opacity:0,y:90},{opacity:1,y:-16,duration:.4,ease:"power3.out"},0.5);
tl.fromTo("#s02-c",{opacity:0,y:90,rotation:10},{opacity:1,y:0,rotation:6,duration:.4,ease:"power3.out"},0.75);
tl.fromTo("#s02-k1",{opacity:0,scale:.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2.4)"},2.65);
tl.fromTo("#s02-k2",{opacity:0,scale:.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2.4)"},3.7);
tl.fromTo("#s02-k3",{opacity:0,scale:.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2.4)"},4.6);
tl.fromTo("#s02-same",{opacity:0,scale:2.2,rotation:12},{opacity:1,scale:1,rotation:-5,duration:.26,ease:"power4.in"},5.05);
tl.to("#s02-cards .rc",{filter:"saturate(.35) brightness(.92)",duration:.4},5.3);
""")

S["s03"] = dict(
html=r"""
<div class="hl">
  <div id="s03-h1" class="hs">Buyer ka ek hi sawaal...</div>
  <div id="s03-h2" class="hi">time pe deliver hoga?</div>
</div>
<div id="s03-buyer" style="position:absolute;left:150px;top:900px;width:200px;height:200px" class="av"></div>
<div id="s03-bub" class="card" style="left:330px;top:640px;width:600px;height:280px;border-radius:40px 40px 40px 10px">
  <div class="kick" style="position:absolute;left:40px;top:34px">Buyer soch raha hai</div>
  <div style="position:absolute;left:40px;right:40px;top:90px;font-weight:700;font-size:44px;line-height:1.2"><span id="s03-t"></span><span id="s03-car" style="display:inline-block;width:4px;height:46px;background:#fff;vertical-align:-6px;margin-left:4px"></span></div>
</div>
<div id="s03-cal" class="card" style="left:560px;top:935px;width:370px;height:190px">
  <div style="position:absolute;left:0;right:0;top:0;height:56px;border-radius:30px 30px 0 0;background:var(--red);font-weight:700;font-size:26px;display:flex;align-items:center;justify-content:center">Possession date</div>
  <div id="s03-q" style="position:absolute;left:0;right:0;top:56px;text-align:center;font-weight:800;font-size:96px;color:#fff">?</div>
</div>
""",
css=r"""#s03-buyer::before{content:"";position:absolute;left:62px;top:36px;width:76px;height:76px;border-radius:50%;background:#5b6280}
#s03-buyer::after{content:"";position:absolute;left:30px;top:122px;width:140px;height:78px;border-radius:70px 70px 0 0;background:#5b6280}
#s03-buyer{overflow:hidden}""",
js=r"""
tl.fromTo("#s03-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s03-buyer",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.35,ease:"back.out(2)"},0.1);
tl.fromTo("#s03-bub",{opacity:0,scale:.6,transformOrigin:"0% 100%"},{opacity:1,scale:1,duration:.4,ease:"back.out(1.8)"},0.35);
const q="Project time pe deliver hoga ya nahi?"; const t0=2.45;
tl.set("#s03-t",{textContent:""},0);
for(let i=1;i<=q.length;i++){ tl.set("#s03-t",{textContent:q.slice(0,i)}, t0+i*0.05); }
tl.fromTo("#s03-car",{opacity:1},{opacity:0,duration:.01,repeat:15,yoyo:true,repeatDelay:.22},0.5);
tl.fromTo("#s03-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},2.9);
tl.fromTo("#s03-cal",{opacity:0,y:40},{opacity:1,y:0,duration:.4,ease:"back.out(1.8)"},3.2);
tl.fromTo("#s03-q",{scale:.6},{scale:1.15,duration:.35,yoyo:true,repeat:3,ease:"sine.inOut"},3.4);
""")

S["s04"] = dict(
html=r"""
<div class="hl">
  <div id="s04-h1" class="hs">Iska jawaab ek ad nahi...</div>
  <div id="s04-h2" class="hi">Which one do you trust?</div>
</div>
<div id="s04-l" class="card" style="left:110px;top:640px;width:420px;height:500px;overflow:hidden">
  <img src="assets/photos/p2.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"/>
  <div class="rtag">AD · RENDER</div>
</div>
<div id="s04-r" class="card" style="left:550px;top:640px;width:420px;height:500px;overflow:hidden;background:linear-gradient(180deg,#9fb5cf 0%,#d9c8ae 100%)">
  <div style="position:absolute;left:110px;bottom:22px;width:200px;height:360px">__TOWER__</div>
  <div class="crane" style="left:330px;bottom:22px;height:420px"></div>
  <div class="ground"></div>
  <div class="rtag" style="background:#FFB020;color:#1b1200">REAL SITE · LIVE</div>
</div>
<div id="s04-xl" class="stamp red" style="left:170px;top:850px;font-size:40px;background:rgba(10,10,15,.88)">✕ AD</div>
<div id="s04-ok" class="stamp green" style="left:620px;top:600px;font-size:40px;background:rgba(10,10,15,.88)">✓ TRUST</div>
""".replace("__TOWER__", tower("s04-tw", 9, raw_from=6)),
js=r"""
tl.fromTo("#s04-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s04-l",{opacity:0,x:-80},{opacity:1,x:0,duration:.4,ease:"power3.out"},0.1);
tl.fromTo("#s04-r",{opacity:0,x:80},{opacity:1,x:0,duration:.4,ease:"power3.out"},0.25);
tl.fromTo("#s04-tw .fl",{scaleY:0,transformOrigin:"50% 100%"},{scaleY:1,duration:.12,stagger:.08,ease:"power2.out"},0.5);
tl.fromTo("#s04-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},1.6);
tl.fromTo("#s04-xl",{opacity:0,scale:2,rotation:-12},{opacity:1,scale:1,rotation:-8,duration:.25,ease:"power4.in"},1.3);
tl.to("#s04-l",{filter:"saturate(.2) brightness(.55)",duration:.4},1.4);
tl.fromTo("#s04-ok",{opacity:0,scale:2,rotation:12},{opacity:1,scale:1,rotation:6,duration:.25,ease:"power4.in"},2.5);
tl.to("#s04-r",{boxShadow:"0 0 0 4px #22C55E, 0 40px 90px rgba(0,0,0,.55)",duration:.3},2.5);
""")

S["s05"] = dict(
html=r"""
<div class="hl">
  <div id="s05-h1" class="hs">Har mahine ka</div>
  <div id="s05-h2" class="hi">construction update.</div>
</div>
<div id="s05-site" class="card" style="left:150px;top:620px;width:780px;height:540px;overflow:hidden;background:linear-gradient(180deg,#7fa6d6 0%,#c9d8ea 70%,#e8dcc6 100%)">
  <div style="position:absolute;left:250px;bottom:22px;width:280px;height:470px">__TOWER__</div>
  <div class="crane" style="left:580px;bottom:22px;height:500px"></div>
  <div class="ground"></div>
  <div id="s05-m" style="position:absolute;left:30px;top:26px;padding:10px 22px;border-radius:16px;background:rgba(10,10,15,.85);font-weight:800;font-size:36px">MONTH <span id="s05-n">1</span></div>
  <div id="s05-live" style="position:absolute;right:26px;top:26px;padding:10px 18px;border-radius:12px;background:#ff3b3b;font-family:'JetBrains Mono';font-size:22px;letter-spacing:.12em">● DRONE LIVE</div>
  <div id="s05-drone" style="position:absolute;left:-160px;top:120px;font-size:88px">🛸</div>
  <div id="s05-scan" style="position:absolute;left:0;top:0;width:780px;height:540px;border:6px solid rgba(255,255,255,.0);border-radius:30px"></div>
</div>
""".replace("__TOWER__", tower("s05-tw", 12, width=280)),
js=r"""
tl.fromTo("#s05-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s05-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.95);
tl.fromTo("#s05-site",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.1);
gsap.utils.toArray("#s05-tw .fl").forEach((el,i)=>{
  tl.fromTo(el,{scaleY:0,opacity:0,transformOrigin:"50% 100%"},{scaleY:1,opacity:1,duration:.14,ease:"back.out(2)"},0.6+i*0.27);
  tl.set("#s05-n",{textContent:String(i+1)},0.6+i*0.27);
});
tl.set("#s05-n",{textContent:"1"},0);
tl.fromTo("#s05-live",{opacity:0},{opacity:1,duration:.2},2.3);
tl.fromTo("#s05-drone",{x:0,y:0,rotation:-8},{x:1000,y:-40,rotation:6,duration:2.0,ease:"sine.inOut"},2.3);
tl.fromTo("#s05-scan",{borderColor:"rgba(255,255,255,0)"},{borderColor:"rgba(255,255,255,.7)",duration:.2,yoyo:true,repeat:1},2.4);
""")

S["s06"] = dict(
html=r"""
<div class="hl">
  <div id="s06-h1" class="hs">Engineer ka</div>
  <div id="s06-h2" class="hi">30-second update.</div>
</div>
<div id="s06-reel" style="position:absolute;left:330px;top:610px;width:420px;height:560px;border-radius:34px;overflow:hidden;border:2px solid rgba(255,255,255,.14);box-shadow:0 40px 90px rgba(0,0,0,.6);background:linear-gradient(180deg,#3a4a64,#1c2333)">
  <div id="s06-eng" style="position:absolute;left:110px;top:120px;width:200px;height:300px">
    <div style="position:absolute;left:40px;top:0;width:120px;height:60px;border-radius:60px 60px 10px 10px;background:#FFB020"></div>
    <div style="position:absolute;left:52px;top:48px;width:96px;height:96px;border-radius:50%;background:#c79a7a"></div>
    <div style="position:absolute;left:10px;top:150px;width:180px;height:150px;border-radius:80px 80px 0 0;background:#ff7a1a"></div>
    <div style="position:absolute;left:10px;top:190px;width:180px;height:16px;background:#e8e8e8;opacity:.8"></div>
  </div>
  <div class="mono" style="position:absolute;left:22px;top:22px;font-size:22px;display:flex;gap:8px;align-items:center"><span class="dot" style="background:#ff3b3b"></span>SITE UPDATE</div>
  <div id="s06-time" class="mono" style="position:absolute;right:22px;top:18px;font-size:30px;padding:4px 12px;border-radius:10px;background:rgba(0,0,0,.5)">0:30</div>
  <div style="position:absolute;left:22px;bottom:60px;font-weight:700;font-size:30px">Site engineer · Week 24</div>
  <div style="position:absolute;left:22px;right:22px;bottom:30px;height:6px;border-radius:3px;background:rgba(255,255,255,.25)"><div id="s06-bar" style="width:100%;height:100%;border-radius:3px;background:#fff;transform-origin:0 50%"></div></div>
</div>
<div id="s06-c1" class="chip" style="left:100px;top:760px">👷 Engineer</div>
<div id="s06-c2" class="chip" style="left:720px;top:980px">⏱ 30 sec</div>
""",
js=r"""
tl.fromTo("#s06-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s06-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.85);
tl.fromTo("#s06-reel",{opacity:0,scale:.85,y:40},{opacity:1,scale:1,y:0,duration:.4,ease:"power3.out"},0.05);
tl.fromTo("#s06-eng",{y:20},{y:0,duration:.4,yoyo:true,repeat:4,ease:"sine.inOut"},0.3);
tl.fromTo("#s06-bar",{scaleX:0},{scaleX:1,duration:2.1,ease:"none"},0.1);
["0:29","0:28","0:27","0:26"].forEach((v,i)=>tl.set("#s06-time",{textContent:v},0.6+i*0.4));
tl.set("#s06-time",{textContent:"0:30"},0);
tl.fromTo("#s06-c1",{opacity:0,x:-40},{opacity:1,x:0,duration:.3,ease:"back.out(2)"},0.35);
tl.fromTo("#s06-c2",{opacity:0,x:40},{opacity:1,x:0,duration:.3,ease:"back.out(2)"},0.95);
""")

S["s07"] = dict(
html=r"""
<div class="hl">
  <div id="s07-h1" class="hs">Slab. Material. Safety.</div>
  <div id="s07-h2" class="hi">Sab camera pe.</div>
</div>
<div id="s07-card" class="card" style="left:170px;top:640px;width:740px;height:480px">
  <div class="kick" style="position:absolute;left:44px;top:38px">This month on site</div>
  <div class="mono" style="position:absolute;right:44px;top:36px;font-size:24px;color:#ff6b6b" id="s07-rec">● REC</div>
  <div id="s07-r1" class="r7" style="top:108px"><span class="ic">🏗️</span><span class="lb">Slab casting</span><span class="tg"><i></i></span></div>
  <div id="s07-r2" class="r7" style="top:222px"><span class="ic">🧱</span><span class="lb">Material quality</span><span class="tg"><i></i></span></div>
  <div id="s07-r3" class="r7" style="top:336px"><span class="ic">🦺</span><span class="lb">Safety</span><span class="tg"><i></i></span></div>
</div>
""",
css=r""".r7{position:absolute;left:36px;right:36px;height:94px;border-radius:22px;background:var(--card2);display:flex;align-items:center;padding:0 26px;gap:22px}
.r7 .ic{font-size:40px} .r7 .lb{font-weight:700;font-size:36px;flex:1}
.r7 .tg{width:112px;height:62px;border-radius:31px;background:#3a3d4f;position:relative}
.r7 .tg i{position:absolute;left:6px;top:6px;width:50px;height:50px;border-radius:50%;background:#fff;box-shadow:0 4px 10px rgba(0,0,0,.4)}""",
js=r"""
tl.fromTo("#s07-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.0);
tl.fromTo("#s07-card",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.05);
tl.fromTo(".r7",{opacity:0,x:-30},{opacity:1,x:0,duration:.3,stagger:.1,ease:"power2.out"},0.2);
[[".r7#s07-r1",0.1],[".r7#s07-r2",1.25],[".r7#s07-r3",2.3]].forEach(([s,t])=>{
  tl.to(s+" .tg",{background:"#22C55E",duration:.18},t+0.05);
  tl.to(s+" .tg i",{x:50,duration:.22,ease:"back.out(2)"},t+0.05);
});
tl.fromTo("#s07-rec",{opacity:1},{opacity:.2,duration:.4,yoyo:true,repeat:8,ease:"sine.inOut"},0.3);
tl.fromTo("#s07-h2",{opacity:0,y:30,scale:.9},{opacity:1,y:0,scale:1,duration:.35,ease:"back.out(2)"},3.15);
""")

thumbs = ""
for i, (m, f) in enumerate([("M1", 2), ("M3", 4), ("M6", 7), ("M9", 9), ("M12", 12)]):
    fl = "".join('<div class="fl"></div>' for _ in range(f))
    thumbs += (f'<div class="th8" id="s08-t{i}"><div class="sk"><div class="tw" style="left:40px;width:60px;gap:3px">{fl}</div></div>'
               f'<b>{m}</b></div>')
S["s08"] = dict(
html=r"""
<div class="hl">
  <div id="s08-h1" class="hs">Building upar uthti hai...</div>
  <div id="s08-h2" class="hi">trust apne aap banta hai.</div>
</div>
<div id="s08-card" class="card" style="left:120px;top:640px;width:840px;height:500px">
  <div class="kick" style="position:absolute;left:40px;top:34px">Monthly updates · Instagram</div>
  <div id="s08-row" style="position:absolute;left:30px;top:90px;width:780px;display:flex;justify-content:space-between">__THUMBS__</div>
  <div style="position:absolute;left:40px;right:40px;bottom:44px">
    <div style="display:flex;justify-content:space-between;font-weight:700;font-size:30px"><span>Buyer trust</span><span id="s08-lv" class="red">LOW</span></div>
    <div style="margin-top:12px;height:18px;border-radius:9px;background:rgba(255,255,255,.15);overflow:hidden"><div id="s08-bar" style="height:100%;border-radius:9px;background:var(--red);transform-origin:0 50%"></div></div>
  </div>
</div>
""".replace("__THUMBS__", thumbs),
css=r""".th8{width:144px;text-align:center}
.th8 .sk{position:relative;height:230px;border-radius:18px;overflow:hidden;background:linear-gradient(180deg,#7fa6d6,#d8cfbe)}
.th8 .tw .fl{height:14px}
.th8 b{display:block;margin-top:12px;font-weight:700;font-size:28px;color:#d6d9e6}""",
js=r"""
tl.fromTo("#s08-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s08-card",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.1);
tl.fromTo("#s08-row .th8",{opacity:0,y:40,scale:.8},{opacity:1,y:0,scale:1,duration:.3,stagger:.42,ease:"back.out(2)"},0.6);
tl.fromTo("#s08-bar",{scaleX:.12,background:"#FF4D5E"},{scaleX:1,background:"#22C55E",duration:2.6,ease:"power1.inOut"},0.8);
tl.set("#s08-lv",{textContent:"LOW",color:"#FF4D5E"},0);
tl.set("#s08-lv",{textContent:"GROWING",color:"#FFB020"},2.0);
tl.set("#s08-lv",{textContent:"HIGH ✓",color:"#22C55E"},3.5);
tl.fromTo("#s08-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},3.5);
""")

avs = "".join(f'<span class="a9" id="s09-a{i}"></span>' for i in range(8))
S["s09"] = dict(
html=r"""
<div class="hl">
  <div id="s09-h1" class="hs">Trust wale buyers...</div>
  <div id="s09-h2" class="hi">negotiate kam, refer zyaada.</div>
</div>
<div id="s09-n" class="card" style="left:130px;top:650px;width:400px;height:470px">
  <div class="kick" style="position:absolute;left:34px;top:32px">Negotiation</div>
  <div style="position:absolute;left:60px;right:60px;bottom:60px;height:280px;display:flex;align-items:flex-end;justify-content:center">
    <div id="s09-nb" style="width:150px;height:280px;border-radius:18px 18px 6px 6px;background:var(--red);transform-origin:50% 100%"></div></div>
  <div id="s09-nd" style="position:absolute;right:40px;top:90px;font-size:80px;font-weight:800;color:var(--red)">↓</div>
</div>
<div id="s09-r" class="card" style="left:550px;top:650px;width:400px;height:470px">
  <div class="kick" style="position:absolute;left:34px;top:32px">Referrals</div>
  <div id="s09-av" style="position:absolute;left:40px;right:40px;top:150px;display:flex;flex-wrap:wrap;gap:16px;justify-content:center">__AV__</div>
  <div id="s09-ru" style="position:absolute;right:40px;top:80px;font-size:80px;font-weight:800;color:var(--green)">↑</div>
</div>
""".replace("__AV__", avs),
css=r""".a9{width:70px;height:70px;border-radius:50%;background:#3D5CFF;border:3px solid #8FA4FF}""",
js=r"""
tl.fromTo("#s09-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s09-n",{opacity:0,x:-60},{opacity:1,x:0,duration:.4,ease:"power3.out"},0.1);
tl.fromTo("#s09-r",{opacity:0,x:60},{opacity:1,x:0,duration:.4,ease:"power3.out"},0.25);
tl.fromTo("#s09-nb",{scaleY:1},{scaleY:.25,duration:.6,ease:"power3.inOut"},1.3);
tl.fromTo("#s09-nd",{opacity:0,y:-30},{opacity:1,y:0,duration:.3,ease:"back.out(2)"},1.35);
tl.fromTo("#s09-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},1.3);
tl.fromTo("#s09-av .a9",{opacity:0,scale:0},{opacity:1,scale:1,duration:.25,stagger:.1,ease:"back.out(2.5)"},2.5);
tl.fromTo("#s09-ru",{opacity:0,y:30},{opacity:1,y:0,duration:.3,ease:"back.out(2)"},2.55);
""")

LOGO = ('<svg viewBox="0 0 400 400" width="{w}" height="{w}"><path d="M200 70 L120 330 M200 70 L280 330" stroke="#fff" stroke-width="{sw}" '
        'stroke-linecap="round" fill="none"/><ellipse cx="200" cy="215" rx="170" ry="58" transform="rotate(-14 200 215)" fill="none" '
        'stroke="#3D5CFF" stroke-width="{ew}"/></svg>')
# s10 local anchors: Comment 3.04, UPDATE 3.64, Follow 4.6, AcrossMedia 5.04, tips 6.68
S["s10"] = dict(
html=r"""
<div class="hl" id="s10-hA">
  <div class="hs" id="s10-h1">Monthly update</div>
  <div class="hi" id="s10-h2">content plan chahiye?</div>
</div>
<div class="hl" id="s10-hB">
  <div class="hs">Follow AcrossMedia</div>
  <div class="hi" id="s10-h4">for more insightful tips.</div>
</div>
<div id="s10-cmt" class="card" style="left:120px;top:690px;width:840px;height:190px">
  <div class="kick" style="position:absolute;left:40px;top:28px">Comment karo</div>
  <div style="position:absolute;left:40px;top:84px;width:640px;height:76px;border-radius:38px;background:var(--card2);border:1.5px solid var(--line)">
    <span id="s10-ph" style="position:absolute;left:30px;top:16px;font-size:30px;color:var(--mute)">Add a comment...</span>
    <span id="s10-typ" style="position:absolute;left:30px;top:10px;font-weight:800;font-size:40px;letter-spacing:.06em;color:#fff"></span>
    <span id="s10-car" style="position:absolute;left:30px;top:16px;width:4px;height:44px;background:#fff"></span>
  </div>
  <div id="s10-send" style="position:absolute;left:700px;top:84px;width:100px;height:76px;border-radius:38px;background:var(--blue);display:flex;align-items:center;justify-content:center;font-size:36px">➤</div>
</div>
<div id="s10-dm" class="card" style="left:120px;top:910px;width:840px;height:150px;background:#1a1d2b">
  <div style="position:absolute;left:30px;top:36px;width:78px;height:78px;border-radius:50%;background:#0A0A0F;border:3px solid var(--blue);display:flex;align-items:center;justify-content:center">__LOGO_S__</div>
  <div style="position:absolute;left:132px;top:34px;font-weight:700;font-size:30px">acrossmedia <span style="font-weight:400;color:var(--mute);font-size:24px">sent you a message</span></div>
  <div style="position:absolute;left:132px;top:80px;font-size:28px;color:#d6d9e6">Ye raha aapka monthly update plan 👇</div>
</div>
<div id="s10-prof" class="card" style="left:170px;top:700px;width:740px;height:400px">
  <div style="position:absolute;left:300px;top:40px;width:140px;height:140px;border-radius:50%;background:#0A0A0F;border:4px solid var(--blue);display:flex;align-items:center;justify-content:center">__LOGO_M__</div>
  <div style="position:absolute;left:0;right:0;top:200px;text-align:center;font-weight:800;font-size:40px">AcrossMedia</div>
  <div style="position:absolute;left:0;right:0;top:252px;text-align:center;font-size:24px;color:var(--mute)">Reach. Resonate. Revolve.</div>
  <div id="s10-fb" style="position:absolute;left:220px;top:302px;width:300px;height:72px;border-radius:18px;background:var(--blue);display:flex;align-items:center;justify-content:center;font-weight:700;font-size:32px"><span id="s10-fl">Follow</span></div>
</div>
<div id="s10-cur" style="position:absolute;left:600px;top:1160px;width:70px;height:70px">
  <svg viewBox="0 0 24 24" width="70" height="70"><path d="M4 2l16 9-7 2-3 7z" fill="#fff" stroke="#0A0A0F" stroke-width="1.4"/></svg>
</div>
""".replace("__LOGO_S__", LOGO.format(w=54, sw=34, ew=26)).replace("__LOGO_M__", LOGO.format(w=96, sw=30, ew=24)),
js=r"""
tl.fromTo("#s10-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s10-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},1.0);
tl.fromTo("#s10-cmt",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.15);
tl.fromTo("#s10-car",{opacity:1},{opacity:0,duration:.01,repeat:9,yoyo:true,repeatDelay:.25},0.4);
tl.set("#s10-ph",{opacity:0},3.05);
const w="UPDATE"; for(let i=1;i<=w.length;i++){ tl.set("#s10-typ",{textContent:w.slice(0,i)},3.1+i*0.08); }
tl.set("#s10-typ",{textContent:""},0);
tl.set("#s10-car",{opacity:0},3.1);
tl.fromTo("#s10-send",{scale:1},{scale:.85,duration:.08,yoyo:true,repeat:1},3.7);
tl.fromTo("#s10-dm",{opacity:0,y:40,scale:.9},{opacity:1,y:0,scale:1,duration:.35,ease:"back.out(1.8)"},3.8);
tl.to(["#s10-cmt","#s10-dm"],{opacity:0,y:-40,duration:.22,ease:"power2.in"},5.15);
tl.to("#s10-hA",{opacity:0,y:-30,duration:.25,ease:"power2.in"},4.5);
tl.fromTo("#s10-hB",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},4.6);
tl.fromTo("#s10-h4",{opacity:0},{opacity:1,duration:.3},5.3);
tl.fromTo("#s10-prof",{opacity:0,y:60},{opacity:1,y:0,duration:.35,ease:"power3.out"},5.3);
tl.fromTo("#s10-cur",{opacity:0,x:120,y:120},{opacity:1,x:-110,y:-176,duration:.5,ease:"power3.out"},5.35);
tl.fromTo("#s10-fb",{scale:1},{scale:.9,duration:.08,yoyo:true,repeat:1},5.9);
tl.set("#s10-fl",{textContent:"Follow"},0);
tl.set("#s10-fl",{textContent:"Following ✓"},5.98);
tl.to("#s10-fb",{background:"#22263a",duration:.01},5.98);
tl.to("#s10-cur",{opacity:0,duration:.3},6.7);
""")

S["s11"] = dict(
html=r"""
<div id="s11-glow" style="position:absolute;left:140px;top:420px;width:800px;height:800px;border-radius:50%;background:radial-gradient(circle,rgba(61,92,255,.45),rgba(61,92,255,0) 65%)"></div>
<div id="s11-logo" style="position:absolute;left:390px;top:540px;width:300px;height:300px">__LOGO__</div>
<div id="s11-w" style="position:absolute;left:0;width:1080px;top:860px;text-align:center;font-weight:800;font-size:92px;letter-spacing:-.03em">AcrossMedia</div>
<div id="s11-t" style="position:absolute;left:0;width:1080px;top:972px;text-align:center" class="hi">Reach. Resonate. Revolve.</div>
<div id="s11-svc" style="position:absolute;left:60px;width:960px;top:1092px;display:flex;flex-wrap:nowrap;justify-content:center;gap:10px">
  <span class="chip" style="position:relative;font-size:26px;padding:10px 18px">Social Media</span>
  <span class="chip" style="position:relative;font-size:26px;padding:10px 18px">Content</span>
  <span class="chip" style="position:relative;font-size:26px;padding:10px 18px">Performance Ads</span>
  <span class="chip" style="position:relative;font-size:26px;padding:10px 18px">Websites</span>
</div>
""".replace("__LOGO__", LOGO.format(w=300, sw=30, ew=22)),
js=r"""
tl.fromTo("#s11-glow",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.8,ease:"power2.out"},0);
tl.fromTo("#s11-logo",{opacity:0,scale:.5,rotation:-30},{opacity:1,scale:1,rotation:0,duration:.6,ease:"back.out(1.6)"},0.05);
tl.fromTo("#s11-w",{opacity:0,y:30},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.3);
tl.fromTo("#s11-t",{opacity:0,y:20},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.5);
tl.fromTo("#s11-svc .chip",{opacity:0,y:20},{opacity:1,y:0,duration:.3,stagger:.08,ease:"back.out(2)"},0.6);
tl.to("#s11-logo",{rotation:6,duration:1.6,ease:"sine.inOut"},0.7);
""")


# ---------------------------------------------------- white editorial theme
import sys
sys.path.insert(0, os.path.dirname(ROOT))
import theme_white as TW
FIGS = {
  "s01": "FIG. 01 — <b>RENDERS</b> — TRUST", "s02": "FIG. 02 — <b>COPY PASTE</b> — RENDERS",
  "s03": "FIG. 03 — BUYER'S <b>QUESTION</b>", "s04": "FIG. 04 — <b>AD</b> VS <b>SITE</b>",
  "s05": "FIG. 05 — <b>CONSTRUCTION</b> — MONTHLY", "s06": "FIG. 06 — <b>ENGINEER</b> — 30 SEC",
  "s07": "FIG. 07 — <b>ON CAMERA</b>", "s08": "FIG. 08 — <b>PROGRESS</b> — TRUST",
  "s09": "FIG. 09 — <b>RESULT</b>", "s10": "FIG. 10 — <b>MONTHLY PLAN</b>",
}
TEXT = {
  "s04": [('<div id="s04-h1" class="hs">Iska jawaab ek ad nahi...</div>', '<div id="s04-h1" class="hs">Iska jawaab<br/>ek ad nahi.</div>')],
  "s07": [('<div id="s07-h1" class="hs">Slab. Material. Safety.</div>', '<div id="s07-h1" class="hs">Slab. Material.<br/>Safety.</div>')],
  "s08": [('<div id="s08-h1" class="hs">Building upar uthti hai...</div>', '<div id="s08-h1" class="hs">Building upar<br/>uthti hai...</div>')],
  "s09": [('<div id="s09-h1" class="hs">Trust wale buyers...</div>', '<div id="s09-h1" class="hs">Trust wale<br/>buyers...</div>')],
}
SCENE_CSS = r"""
#s01-card > div:last-child{color:#fff}
#s03-cal > div:first-child{color:#fff} #s03-q{color:#0A0A0F !important} #s03-car{background:#0A0A0F !important}
#s04-r{background:linear-gradient(180deg,#9fb5cf 0%,#d9c8ae 100%) !important}
#s05-site{background:linear-gradient(180deg,#7fa6d6 0%,#c9d8ea 70%,#e8dcc6 100%) !important}
#s05-m,#s05-live{color:#fff}
#s06-reel{color:#fff}
.th8 b{color:#4a4f60 !important}
#s10-typ{color:#0A0A0F !important} #s10-car{background:#0A0A0F !important}
#s10-dm{background:#FFFFFF !important} #s10-dm div{color:#0A0A0F}
#s10-dm > div:nth-of-type(3){color:#4a4f60 !important}
#s10-fb{color:#fff}
#s10-cur path{fill:#0A0A0F;stroke:#fff}
#s11-logo path{stroke:#0A0A0F}
"""
TW.apply_scenes_v2(S, FIGS, TEXT, SCENES, json.load(open(os.path.join(ROOT, "assets/beats.json"))))
SHARED_CSS += TW.CSS + TW.GLASS_CSS + SCENE_CSS

# ------------------------------------------------------------- captions
def caption_groups():
    groups, cur = [], []
    for i, w in enumerate(WORDS):
        cur.append(w)
        t = w["text"]
        nxt = WORDS[i + 1] if i + 1 < len(WORDS) else None
        gap = (nxt["start"] - w["end"]) if nxt else 9
        if t[-1] in ".,?!\"" or t.endswith("...") or len(cur) >= 3 or gap > 0.3:
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    out = []
    for gi, g in enumerate(groups):
        start = max(0.1, g[0]["start"] - 0.06)
        nxt = groups[gi + 1][0]["start"] - 0.06 if gi + 1 < len(groups) else g[-1]["end"] + 0.5
        end = min(nxt, g[-1]["end"] + 0.6)
        out.append({"start": round(start, 3), "end": round(end, 3),
                    "words": [{"t": w["text"].strip('"'), "s": w["start"], "e": w["end"]} for w in g]})
    return out

CAPS = caption_groups()
cap_html = ""
for gi, g in enumerate(CAPS):
    spans = "".join(f'<span class="cw" id="cw{gi}_{wi}">{w["t"]}</span> ' for wi, w in enumerate(g["words"]))
    cap_html += f'<div class="cg" id="cg{gi}">{spans}</div>\n'
cap_js = "const CAPS=" + json.dumps(CAPS) + ";\n" + r"""
CAPS.forEach((g,gi)=>{
  const gs="#cg"+gi;
  tl.fromTo(gs,{opacity:0,y:18},{opacity:1,y:0,duration:.14,ease:"power2.out"},g.start);
  g.words.forEach((w,wi)=>{
    const ws="#cw"+gi+"_"+wi;
    tl.fromTo(ws,{color:"rgba(10,10,15,.32)",backgroundColor:"rgba(61,92,255,0)"},{color:"#ffffff",backgroundColor:"rgba(61,92,255,1)",duration:.06},w.s);
    const nextS = wi+1<g.words.length ? g.words[wi+1].s : g.end;
    tl.to(ws,{backgroundColor:"rgba(61,92,255,0)",color:"#0A0A0F",duration:.08},Math.max(w.s+0.1,nextS-0.02));
  });
  tl.to(gs,{opacity:0,duration:.1,ease:"power2.in"},g.end-0.1);
  tl.set(gs,{opacity:0,visibility:"hidden"},g.end);
});
"""

# ------------------------------------------------------------- sound effects (no music)
ONSET = {"whoosh": .04, "whoosh2": .005, "whoosh3": .005, "pop": .025, "pop2": .06, "pop3": .03, "click": .045,
         "ding": .19, "error": .005, "glitch": .0, "impact": .01, "riser": 1.95, "typing": .05, "tick": .005}
DUR = {"typing": 0.9, "whoosh": .426, "whoosh2": .282, "whoosh3": .839, "pop": .116, "pop2": .211, "pop3": .1, "click": .092,
       "ding": .526, "error": .027, "glitch": 1.2, "impact": .273, "riser": 2.0, "tick": .02}
CUES = [
    ("impact", 2.76, .5),
    ("whoosh", 3.55, .4), ("pop3", 3.8, .3), ("pop3", 4.05, .3), ("pop3", 4.3, .3),
    ("pop", 6.2, .4), ("pop", 7.25, .4), ("pop", 8.15, .4), ("impact", 8.6, .45),
    ("whoosh2", 9.5, .4), ("typing", 11.95, .25), ("pop2", 12.7, .35),
    ("whoosh3", 14.45, .35), ("error", 15.75, .5), ("ding", 16.95, .4),
    ("whoosh", 18.15, .4), ("tick", 18.75, .4), ("tick", 19.6, .4), ("tick", 20.4, .4), ("whoosh3", 20.45, .35), ("tick", 21.3, .4),
    ("whoosh2", 22.55, .4), ("pop", 22.9, .35),
    ("whoosh", 24.75, .35), ("click", 24.9, .55), ("click", 26.05, .55), ("click", 27.1, .55), ("pop2", 27.9, .35),
    ("whoosh3", 29.1, .35), ("pop3", 29.7, .3), ("pop3", 30.1, .3), ("pop3", 30.55, .3), ("pop3", 30.95, .3), ("ding", 32.6, .45),
    ("whoosh2", 34.45, .4), ("pop2", 35.8, .35), ("pop", 36.95, .35),
    ("whoosh", 38.6, .4), ("typing", 41.7, .3), ("click", 42.3, .55), ("ding", 42.45, .4),
    ("whoosh2", 43.2, .35), ("click", 44.5, .6), ("pop2", 44.58, .4),
    ("whoosh", 46.1, .4), ("impact", 46.2, .45),
]

# ------------------------------------------------------------------ write
os.makedirs(os.path.join(ROOT, "compositions"), exist_ok=True)

def scene_file(sid, dur, body):
    return f"""<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:hidden; }}
    {body.get('css','')}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
    {body['html']}
  </div>
  <script>
    (function(){{
      const tl = gsap.timeline({{ paused: true }});
      {body['js']}
      tl.set({{}}, {{}}, {dur - 0.001:.3f});
      window.__timelines["{sid}"] = tl;
    }})();
  </script>
</template>
"""

for sid, a, b in SCENES:
    open(os.path.join(ROOT, f"compositions/{sid}.html"), "w").write(scene_file(sid, round(b - a, 3), S[sid]))

open(os.path.join(ROOT, "compositions/captions.html"), "w").write(f"""<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:visible; }}
    .cg {{ position:absolute; left:60px; width:960px; top:1146px; text-align:center; opacity:0; overflow:visible;
           font-family:'Poppins'; font-weight:800; font-size:58px; line-height:1.3; text-transform:uppercase; letter-spacing:-.01em; }}
    .cw {{ display:inline-block; padding:0 14px 2px; border-radius:6px; color:rgba(10,10,15,.32); }}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
{cap_html}
  </div>
  <script>
    (function(){{
      const tl = gsap.timeline({{ paused: true }});
      {cap_js}
      tl.set({{}}, {{}}, {TOTAL - 0.001:.3f});
      window.__timelines["captions"] = tl;
    }})();
  </script>
</template>
""")

hosts = ""
for sid, a, b in SCENES:
    hosts += f"""      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" class="clip"
        data-start="{a}" data-duration="{round(b-a,3)}" data-track-index="1" data-track-kind="graphics"
        data-width="{W}" data-height="{H}" style="z-index:5;transform:translateY(110px)"></div>
"""
audio = ""
placed = []
for i, (name, hit, vol) in enumerate(CUES):
    st = max(0, round(hit - ONSET[name], 3))
    d = DUR[name]
    lane = 12
    while any(st < e and st + d > s0 for (l, s0, e) in placed if l == lane): lane += 1
    placed.append((lane, st, st + d))
    audio += f'      <audio id="sfx{i:02d}" class="clip" src="assets/sfx/{name}.ogg" data-start="{st}" data-duration="{d}" data-track-index="{lane}" data-volume="{vol}"></audio>\n'

index = f"""<!doctype html>
<html lang="en" data-resolution="portrait"
  data-composition-variables='[
    {{"id":"color-ground","type":"color","label":"Background","default":"#0A0A0F"}},
    {{"id":"color-accent","type":"color","label":"Accent","default":"#3D5CFF"}}
  ]'>
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{SHARED_CSS}
      #bg {{ position:absolute; inset:0; background:#0A0A0F; }}
      #bg-glow {{ position:absolute; left:-200px; top:-300px; width:1480px; height:1480px; border-radius:50%;
                 background:radial-gradient(circle, rgba(61,92,255,.20) 0%, rgba(61,92,255,0) 60%); }}
      #bg-grid {{ position:absolute; inset:0; opacity:.5;
                 background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);
                 background-size:60px 60px; }}
      #topbar {{ position:absolute; left:120px; right:120px; top:300px; height:44px; z-index:20; }}
      #tb-l {{ position:absolute; left:0; top:4px; font-family:'JetBrains Mono'; font-size:22px; letter-spacing:.12em; color:#c9cde0; display:flex; align-items:center; gap:12px; }}
      #tb-r {{ position:absolute; right:0; top:0; display:flex; align-items:center; gap:14px; padding:8px 18px; border-radius:999px; border:1.5px solid rgba(255,255,255,.12); background:rgba(20,21,29,.8);
               font-family:'JetBrains Mono'; font-size:18px; letter-spacing:.12em; color:#c9cde0; }}
      #tb-bar {{ width:90px; height:6px; border-radius:3px; background:rgba(255,255,255,.15); overflow:hidden; }}
      #tb-fill {{ width:100%; height:100%; background:#3D5CFF; transform-origin:0 50%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
      <div id="bgwrap" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="0" style="position:absolute;inset:0;z-index:1" data-layout-ignore>
        <div id="bg"></div><div id="bg-glow"></div><div id="bg-grid"></div>
        <svg id="bg-rings" width="1080" height="1920" style="position:absolute;left:0;top:0">
          <g fill="none" stroke="rgba(143,164,255,.10)" stroke-width="2">
            <circle cx="900" cy="420" r="260"/><circle cx="900" cy="420" r="420"/><circle cx="900" cy="420" r="600"/>
          </g>
        </svg>
      </div>
      <div id="topbar" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-layout-ignore>
        <div id="tb-l"><span class="dot"></span>ACROSSMEDIA</div>
        <div id="tb-r">SITE UPDATES <div id="tb-bar"><div id="tb-fill"></div></div></div>
      </div>
{hosts}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" class="clip"
        data-start="0" data-duration="{TOTAL}" data-track-index="2" data-track-kind="captions"
        data-width="{W}" data-height="{H}" style="z-index:10;transform:translateY(184px)"></div>
      <audio id="vo" class="clip" src="assets/vo.mp3" data-start="0" data-track-index="10" data-volume="1"></audio>
      <audio id="music" class="clip" src="assets/music.mp3" data-start="0" data-duration="{TOTAL}" data-track-index="11" data-volume="0.16" data-fade-out="2.0"></audio>
{audio}    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#tb-fill", {{scaleX:0}}, {{scaleX:1, duration:{TOTAL}, ease:"none"}}, 0);
      tl.fromTo("#bg-rings", {{rotation:0, transformOrigin:"900px 420px"}}, {{rotation:25, duration:{TOTAL}, ease:"none"}}, 0);
      tl.fromTo("#bg-glow", {{x:0, y:0}}, {{x:260, y:700, duration:{TOTAL}, ease:"sine.inOut"}}, 0);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
index = TW.patch_index_v2(index, SCENES, TOTAL, "FIELD NOTES", wipe_skip=())
open(os.path.join(ROOT, "index.html"), "w").write(index)
print("ok", len(CAPS), "caption groups,", len(CUES), "sound cues")
