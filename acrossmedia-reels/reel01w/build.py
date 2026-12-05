#!/usr/bin/env python3
"""Builds Reel 01 (AcrossMedia, "What if AcrossMedia handled your project page?").

Writes index.html + compositions/*.html for HyperFrames. Re-run after editing.
Scene times are anchored to the voiceover word timings in assets/words.json.
"""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
TOTAL = 54.4
WORDS = json.load(open(os.path.join(ROOT, "assets/words.json")))

# ---------------------------------------------------------------- scenes
# (id, start, end)
SCENES = [
    ("s01", 0.00, 5.00),
    ("s02", 5.00, 7.45),
    ("s03", 7.45, 13.20),
    ("s04", 13.20, 18.00),
    ("s05", 18.00, 21.80),
    ("s06", 21.80, 24.50),
    ("s07", 24.50, 28.40),
    ("s08", 28.40, 32.90),
    ("s09", 32.90, 36.25),
    ("s10", 36.25, 39.45),
    ("s11", 39.45, 44.20),
    ("s12", 44.20, 51.20),
    ("s13", 51.20, TOTAL),
]

SHARED_CSS = open(os.path.join(ROOT, "assets/fonts-local.css")).read() + r"""
:root{
  --ground:#0A0A0F; --ink:#FFFFFF; --mute:#8A8FA3; --card:#14151D; --card2:#1B1D28;
  --line:rgba(255,255,255,.09); --blue:#3D5CFF; --blue2:#8FA4FF; --red:#FF4D5E; --green:#22C55E;
  --font-display:'Poppins'; --font-serif:'Playfair Display'; --font-mono:'JetBrains Mono';
}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#0A0A0F}
body{font-family:'Poppins',sans-serif;color:#fff;-webkit-font-smoothing:antialiased}
.scene{position:absolute;inset:0;overflow:hidden}
.hl{position:absolute;left:90px;width:900px;top:338px;text-align:center}
.hs{font-family:'Poppins';font-weight:800;font-size:70px;line-height:1.08;letter-spacing:-.025em;color:#fff}
.hi{font-family:'Playfair Display';font-style:italic;font-weight:600;font-size:70px;line-height:1.12;color:var(--blue2);letter-spacing:-.01em}
.kick{font-family:'JetBrains Mono';font-weight:500;font-size:24px;letter-spacing:.18em;text-transform:uppercase;color:var(--blue2)}
.red{color:var(--red)} .blue{color:var(--blue)} .green{color:var(--green)} .white{color:#fff}
.card{position:absolute;background:var(--card);border:1.5px solid var(--line);border-radius:30px;box-shadow:0 40px 90px rgba(0,0,0,.55)}
.chip{position:absolute;display:flex;align-items:center;gap:12px;padding:14px 24px;border-radius:999px;
  background:var(--card2);border:1.5px solid var(--line);font-weight:600;font-size:28px;color:#fff;white-space:nowrap;
  box-shadow:0 18px 40px rgba(0,0,0,.45)}
.dot{width:14px;height:14px;border-radius:50%;background:var(--blue);display:inline-block}
.av{border-radius:50%;background:linear-gradient(140deg,#2b2f44,#1a1c27);border:2px solid rgba(255,255,255,.12)}
.stamp{position:absolute;font-family:'Poppins';font-weight:800;letter-spacing:.06em;border:6px solid currentColor;border-radius:18px;padding:6px 26px}
.mono{font-family:'JetBrains Mono';font-weight:500}
"""

# ------------------------------------------------------------ scene bodies
# Each: dict(html=..., css=..., js=...) ; js uses `tl` (local time from 0).
S = {}

S["s01"] = dict(
html=r"""
<div class="hl">
  <div id="s01-h1" class="hs">Aapka project page =</div>
  <div id="s01-h2" class="hi">sirf <span class="red">'Flat Available'</span> posts?</div>
</div>
<div id="s01-prof" class="card" style="left:150px;top:596px;width:780px;height:560px">
  <div style="position:absolute;left:36px;top:30px;width:92px;height:92px" class="av"></div>
  <div style="position:absolute;left:150px;top:36px;font-weight:700;font-size:32px">skyline.residency</div>
  <div style="position:absolute;left:150px;top:80px;font-size:24px;color:var(--mute)">Real estate · Project page</div>
  <div style="position:absolute;right:34px;top:44px;font-size:22px;color:var(--mute)" class="mono">GRID</div>
  <div id="s01-grid" data-layout-ignore style="position:absolute;left:30px;top:146px;width:720px;height:384px;display:grid;grid-template-columns:repeat(3,1fr);gap:10px">
    __TILES__
  </div>
</div>
<div id="s01-cn" class="stamp red" style="left:600px;top:540px;font-size:44px;background:rgba(10,10,15,.85)">CALL NOW</div>
""",
css=r"""
.t01{position:relative;border-radius:14px;background:linear-gradient(160deg,#2a2d3a,#1d1f29);overflow:hidden}
.t01 .bld{position:absolute;left:28%;bottom:0;width:44%;height:70%;background:repeating-linear-gradient(180deg,#3a3e50 0 14px,#30333f 14px 24px);border-radius:6px 6px 0 0;opacity:.8}
.t01 .tag{position:absolute;left:10px;right:10px;top:12px;text-align:center;font-weight:800;font-size:21px;letter-spacing:.02em;color:#fff;background:#C93A45;border-radius:8px;padding:4px 0}
.t01 .sub{position:absolute;left:0;right:0;bottom:10px;text-align:center;font-weight:600;font-size:17px;color:#d6d8e2}
""",
js=r"""
tl.fromTo("#s01-h1",{opacity:1,y:0,scale:1.04},{scale:1,duration:.6,ease:"power3.out"},0);
tl.fromTo("#s01-h2",{opacity:1,scale:1.04},{scale:1,duration:.6,ease:"power3.out"},0);
tl.fromTo("#s01-prof",{opacity:1,y:20},{opacity:1,y:0,duration:.55,ease:"power3.out"},0);
gsap.utils.toArray("#s01-grid .t01").forEach((el,i)=>{
  tl.fromTo(el,{opacity:0,scale:.6},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},(i<3?0.0:0.5+i*0.2));
});
tl.fromTo("#s01-cn",{opacity:0,scale:2.2,rotation:-14},{opacity:1,scale:1,rotation:-8,duration:.28,ease:"power4.in"},3.30);
tl.to("#s01-prof",{x:-10,duration:.05,yoyo:true,repeat:5,ease:"none"},3.58);
tl.to("#s01-grid .t01",{filter:"saturate(.2) brightness(.7)",duration:.5},3.9);
""")
tiles = ""
labels = [("FLAT AVAILABLE","2 & 3 BHK"),("CALL NOW","Limited units"),("FLAT AVAILABLE","Book today"),
          ("CALL NOW","Best price"),("FLAT AVAILABLE","2 & 3 BHK"),("CALL NOW","Hurry!")]
for a,b in labels:
    tiles += f'<div class="t01"><div class="bld"></div><div class="tag">{a}</div><div class="sub">{b}</div></div>'
S["s01"]["html"] = S["s01"]["html"].replace("__TILES__", tiles)

S["s02"] = dict(
html=r"""
<div class="hl">
  <div id="s02-h1" class="hs">Buyer bina ruke...</div>
  <div id="s02-h2" class="hi">scroll kar deta hai.</div>
</div>
<div id="s02-feed" style="position:absolute;left:300px;top:600px;width:480px;height:560px;overflow:hidden;border-radius:34px;border:1.5px solid var(--line);background:#101118">
  <div id="s02-strip" data-layout-ignore style="position:absolute;left:24px;top:24px;width:432px">__POSTS__</div>
</div>
<div id="s02-hand" style="position:absolute;left:690px;top:980px;width:120px;height:120px">
  <svg viewBox="0 0 120 120" width="120" height="120"><circle cx="60" cy="60" r="34" fill="rgba(255,255,255,.18)" stroke="#fff" stroke-width="4"/><circle cx="60" cy="60" r="12" fill="#fff"/></svg>
</div>
<div id="s02-skip" class="chip" style="left:640px;top:640px;background:var(--red);border-color:transparent;font-weight:800">✕ SKIPPED</div>
""",
css=r"""
.p02{height:250px;margin-bottom:18px;border-radius:20px;background:linear-gradient(160deg,#272a37,#1b1d27);position:relative;overflow:hidden}
.p02 b{position:absolute;left:18px;top:18px;font-weight:800;font-size:26px;color:#fff;background:#C93A45;padding:4px 14px;border-radius:8px}
.p02 i{position:absolute;left:18px;bottom:18px;font-style:normal;font-size:22px;color:#a9acba}
""",
js=r"""
tl.fromTo("#s02-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s02-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},1.2);
tl.fromTo("#s02-feed",{opacity:0,scale:.92},{opacity:1,scale:1,duration:.35,ease:"power3.out"},0);
tl.fromTo("#s02-strip",{y:0},{y:-1580,duration:1.5,ease:"power2.in"},0.75);
tl.fromTo("#s02-strip",{filter:"blur(0px)"},{filter:"blur(7px)",duration:.9,ease:"power2.in"},1.0);
tl.fromTo("#s02-hand",{opacity:0,y:60},{opacity:1,y:0,duration:.2},0.55);
tl.to("#s02-hand",{y:-330,duration:.45,ease:"power2.in"},0.8);
tl.to("#s02-hand",{opacity:0,duration:.15},1.25);
tl.fromTo("#s02-skip",{opacity:0,scale:.4,rotation:8},{opacity:1,scale:1,rotation:4,duration:.3,ease:"back.out(2.2)"},1.32);
""")
posts = "".join(f'<div class="p02"><b>{t}</b><i>{s}</i></div>' for t,s in
                [("FLAT AVAILABLE","Call now"),("CALL NOW","2 & 3 BHK"),("FLAT AVAILABLE","Limited units"),
                 ("BOOK NOW","Best price"),("FLAT AVAILABLE","Call now"),("CALL NOW","2 & 3 BHK"),
                 ("FLAT AVAILABLE","Hurry"),("CALL NOW","Offer")])
S["s02"]["html"] = S["s02"]["html"].replace("__POSTS__", posts)

S["s03"] = dict(
html=r"""
<div class="hl">
  <div id="s03-h1" class="hs">Site ke liye time.<br/>Approvals ke liye time.</div>
  <div id="s03-h2" class="hi" style="margin-top:6px">Content ke liye... <span class="red">nahi.</span></div>
</div>
<div id="s03-card" class="card" style="left:170px;top:700px;width:740px;height:450px">
  <div class="kick" style="position:absolute;left:44px;top:38px">Developer's week</div>
  <div class="mono" style="position:absolute;right:44px;top:40px;font-size:22px;color:var(--mute)">MON — SAT</div>
  <div id="s03-r1" class="r03" style="top:108px"><span class="ico">🏗️</span><span class="lbl">Site visit</span><span class="st ok">✓</span></div>
  <div id="s03-r2" class="r03" style="top:212px"><span class="ico">📑</span><span class="lbl">Approvals</span><span class="st ok">✓</span></div>
  <div id="s03-r3" class="r03 bad" style="top:316px"><span class="ico">📱</span><span class="lbl">Content</span><span class="st no">✕</span></div>
</div>
""",
css=r"""
.r03{position:absolute;left:36px;right:36px;height:88px;border-radius:20px;background:var(--card2);display:flex;align-items:center;padding:0 26px;gap:22px}
.r03 .ico{font-size:38px} .r03 .lbl{font-weight:700;font-size:36px;flex:1}
.r03 .st{width:58px;height:58px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:32px}
.r03 .ok{background:var(--green);color:#06210f} .r03 .no{background:var(--red);color:#fff}
.r03.bad{border:2px solid rgba(255,77,94,.55)}
""",
js=r"""
tl.fromTo("#s03-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},0.1);
tl.fromTo("#s03-card",{opacity:0,y:70},{opacity:1,y:0,duration:.5,ease:"power3.out"},0.15);
tl.fromTo("#s03-r1",{opacity:0,x:-40},{opacity:1,x:0,duration:.35,ease:"power3.out"},1.0);
tl.fromTo("#s03-r1 .st",{scale:0},{scale:1,duration:.3,ease:"back.out(3)"},1.75);
tl.fromTo("#s03-r2",{opacity:0,x:-40},{opacity:1,x:0,duration:.35,ease:"power3.out"},2.4);
tl.fromTo("#s03-r2 .st",{scale:0},{scale:1,duration:.3,ease:"back.out(3)"},3.25);
tl.fromTo("#s03-r3",{opacity:0,x:-40},{opacity:1,x:0,duration:.35,ease:"power3.out"},4.35);
tl.fromTo("#s03-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},4.40);
tl.fromTo("#s03-r3 .st",{scale:0},{scale:1,duration:.25,ease:"back.out(3)"},4.95);
tl.to("#s03-r3",{x:12,duration:.05,yoyo:true,repeat:5,ease:"none"},4.98);
""")

S["s04"] = dict(
html=r"""
<div class="hl">
  <div id="s04-h1" class="hs">Wahi renders. Koi reel nahi.</div>
  <div id="s04-h2" class="hi">DMs mein sirf <span class="red">"price?"</span></div>
</div>
<div id="s04-renders" style="position:absolute;left:0;top:640px;width:1080px;height:480px">
  <div class="rd" id="s04-a" style="left:150px"></div>
  <div class="rd" id="s04-b" style="left:390px"></div>
  <div class="rd" id="s04-c" style="left:630px"></div>
  <div id="s04-reel" class="chip" style="left:380px;top:430px;font-weight:700">🎬 Reels: <span class="red" style="font-weight:800">0</span></div>
</div>
<div id="s04-dm" class="card" style="left:170px;top:660px;width:740px;height:480px">
  <div style="position:absolute;left:40px;top:32px;font-weight:700;font-size:32px">Messages</div>
  <div class="mono" style="position:absolute;right:40px;top:38px;font-size:22px;color:var(--mute)">4 NEW</div>
  <div class="m04" id="s04-m1" style="top:100px"><span class="av"></span><span><b>rahul_k</b><br/>price?</span></div>
  <div class="m04" id="s04-m2" style="top:190px"><span class="av"></span><span><b>neha.s</b><br/>price?</span></div>
  <div class="m04" id="s04-m3" style="top:280px"><span class="av"></span><span><b>amit_9</b><br/>price??</span></div>
  <div class="m04" id="s04-m4" style="top:370px"><span class="av"></span><span><b>user48213</b><br/>price</span></div>
</div>
""",
css=r"""
.rd{position:absolute;top:30px;width:300px;height:380px;border-radius:24px;overflow:hidden;
  background:linear-gradient(180deg,#5fa8e8 0%,#a9d4f5 52%,#3d8c4f 52%,#2f7340 100%);border:1.5px solid rgba(255,255,255,.15);box-shadow:0 30px 70px rgba(0,0,0,.55)}
.rd::before{content:"";position:absolute;left:70px;bottom:120px;width:160px;height:200px;background:repeating-linear-gradient(180deg,#e9edf3 0 18px,#b8c4d3 18px 30px);border-radius:6px 6px 0 0}
.rd::after{content:"RENDER";position:absolute;left:18px;top:16px;font-family:'JetBrains Mono';font-size:18px;letter-spacing:.15em;color:#0a2a4a;background:rgba(255,255,255,.75);padding:4px 10px;border-radius:6px}
.m04{position:absolute;left:30px;right:30px;height:78px;border-radius:18px;background:var(--card2);display:flex;align-items:center;gap:20px;padding:0 20px;font-size:28px;line-height:1.15;color:#fff}
.m04 .av{width:54px;height:54px;flex:none}
.m04 b{font-weight:600;font-size:22px;color:var(--mute)}
""",
js=r"""
tl.fromTo("#s04-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.4,ease:"power3.out"},0.1);
tl.fromTo("#s04-a",{opacity:0,y:80,rotation:-8},{opacity:1,y:0,rotation:-6,duration:.4,ease:"power3.out"},0.35);
tl.fromTo("#s04-b",{opacity:0,y:80},{opacity:1,y:-14,duration:.4,ease:"power3.out"},0.6);
tl.fromTo("#s04-c",{opacity:0,y:80,rotation:8},{opacity:1,y:0,rotation:6,duration:.4,ease:"power3.out"},0.85);
tl.fromTo("#s04-reel",{opacity:0,scale:.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2.4)"},1.80);
tl.to("#s04-renders",{opacity:0,y:-40,duration:.3,ease:"power2.in"},2.55);
tl.fromTo("#s04-dm",{opacity:0,y:60},{opacity:1,y:0,duration:.4,ease:"power3.out"},2.7);
tl.fromTo("#s04-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},2.8);
["#s04-m1","#s04-m2","#s04-m3","#s04-m4"].forEach((s,i)=>{
  tl.fromTo(s,{opacity:0,x:60},{opacity:1,x:0,duration:.25,ease:"back.out(1.8)"},3.0+i*0.3);
});
tl.to("#s04-m4",{borderColor:"#FF4D5E",duration:.01},3.92);
""")

S["s05"] = dict(
html=r"""
<div id="s05-flood" style="position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 40%,#4a66ff 0%,#2c47f0 55%,#1a2fc4 100%)"></div>
<div id="s05-bars" style="position:absolute;inset:0">
  <div class="gb" style="top:300px;height:90px"></div><div class="gb" style="top:620px;height:40px"></div>
  <div class="gb" style="top:980px;height:120px"></div><div class="gb" style="top:1400px;height:60px"></div>
</div>
<div class="hl" style="top:330px">
  <div id="s05-k" class="hi white" style="font-size:60px">Ab socho...</div>
</div>
<div id="s05-logo" style="position:absolute;left:340px;top:520px;width:400px;height:400px">
  <svg viewBox="0 0 400 400" width="400" height="400">
    <path d="M200 70 L120 330 M200 70 L280 330" stroke="#fff" stroke-width="30" stroke-linecap="round" fill="none"/>
    <ellipse id="s05-orb" cx="200" cy="215" rx="170" ry="58" transform="rotate(-14 200 215)" fill="none" stroke="#0A0A0F" stroke-width="22" stroke-dasharray="760" stroke-dashoffset="760"/>
  </svg>
</div>
<div id="s05-word" style="position:absolute;left:0;width:1080px;top:930px;text-align:center;font-weight:800;font-size:96px;letter-spacing:-.03em">AcrossMedia</div>
<div id="s05-q" style="position:absolute;left:90px;width:900px;top:1035px;text-align:center" class="hi white">aapka page handle kare?</div>
""",
css=r""".gb{position:absolute;left:-40px;width:1160px;background:rgba(255,255,255,.9);mix-blend-mode:overlay}""",
js=r"""
tl.fromTo("#s05-flood",{opacity:0,scale:1.15},{opacity:1,scale:1,duration:.35,ease:"power3.out"},0);
tl.fromTo("#s05-bars .gb",{x:-1200,opacity:1},{x:1200,duration:.32,stagger:.04,ease:"power2.inOut"},0);
tl.set("#s05-bars",{opacity:0},0.5);
tl.fromTo("#s05-k",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.1);
tl.fromTo("#s05-logo",{opacity:0,scale:.4,rotation:-20},{opacity:1,scale:1,rotation:0,duration:.6,ease:"back.out(1.7)"},0.55);
tl.fromTo("#s05-orb",{strokeDashoffset:760},{strokeDashoffset:0,duration:.8,ease:"power2.inOut"},0.75);
tl.fromTo("#s05-word",{opacity:0,y:40,scale:1.25,filter:"blur(10px)"},{opacity:1,y:0,scale:1,filter:"blur(0px)",duration:.45,ease:"expo.out"},1.25);
tl.fromTo("#s05-q",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},2.35);
tl.to("#s05-logo",{y:-14,duration:1.6,ease:"sine.inOut"},1.9);
""")

S["s06"] = dict(
html=r"""
<div class="hl">
  <div class="kick" id="s06-k">01 · Content</div>
  <div id="s06-h1" class="hs" style="margin-top:10px">Har project ka</div>
  <div id="s06-h2" class="hi">cinematic walkthrough.</div>
</div>
<div id="s06-reel" style="position:absolute;left:350px;top:620px;width:380px;height:560px;border-radius:34px;overflow:hidden;border:2px solid rgba(255,255,255,.14);box-shadow:0 40px 90px rgba(0,0,0,.6)">
  <div id="s06-room" style="position:absolute;inset:-40px">
    <div style="position:absolute;inset:0;background:linear-gradient(180deg,#e8d9c4 0%,#d8c2a4 58%,#8b6a4a 58%,#6e5238 100%)"></div>
    <div style="position:absolute;left:110px;top:90px;width:250px;height:240px;border-radius:8px;background:linear-gradient(180deg,#ffb978 0%,#ffd9a8 50%,#8fb0d8 100%);border:10px solid #f4ede3"></div>
    <div style="position:absolute;left:130px;top:250px;width:210px;height:80px;background:repeating-linear-gradient(90deg,#334 0 26px,#556 26px 40px);opacity:.55"></div>
    <div style="position:absolute;left:60px;top:400px;width:340px;height:110px;border-radius:26px 26px 8px 8px;background:#3d4a5c"></div>
    <div style="position:absolute;left:90px;top:372px;width:120px;height:70px;border-radius:16px;background:#56657a"></div>
    <div style="position:absolute;left:250px;top:372px;width:120px;height:70px;border-radius:16px;background:#56657a"></div>
    <div style="position:absolute;left:380px;top:300px;width:30px;height:210px;background:#2c3a2a;border-radius:10px"></div>
  </div>
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35),transparent 30%,transparent 70%,rgba(0,0,0,.55))"></div>
  <div class="mono" style="position:absolute;left:22px;top:22px;font-size:20px;color:#fff;display:flex;align-items:center;gap:8px"><span class="dot" style="background:#ff3b3b"></span>REC 4K</div>
  <div id="s06-lab" style="position:absolute;left:22px;bottom:46px;font-weight:700;font-size:28px">Living room</div>
  <div style="position:absolute;left:22px;right:22px;bottom:24px;height:6px;border-radius:3px;background:rgba(255,255,255,.25)"><div id="s06-bar" style="width:100%;height:100%;border-radius:3px;background:#fff;transform-origin:0 50%"></div></div>
</div>
<div id="s06-c1" class="chip" style="left:120px;top:760px">▶ Walkthrough</div>
<div id="s06-c2" class="chip" style="left:700px;top:960px">🌇 Balcony view</div>
""",
js=r"""
tl.fromTo("#s06-k",{opacity:0,y:20},{opacity:1,y:0,duration:.3},0);
tl.fromTo("#s06-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s06-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.95);
tl.fromTo("#s06-reel",{opacity:0,scale:.85,y:40},{opacity:1,scale:1,y:0,duration:.45,ease:"power3.out"},0.1);
tl.fromTo("#s06-room",{scale:1,x:0},{scale:1.16,x:-24,duration:2.6,ease:"none"},0.1);
tl.fromTo("#s06-bar",{scaleX:0},{scaleX:1,duration:2.5,ease:"none"},0.15);
tl.fromTo("#s06-c1",{opacity:0,x:-40},{opacity:1,x:0,duration:.3,ease:"back.out(2)"},1.5);
tl.fromTo("#s06-c2",{opacity:0,x:40},{opacity:1,x:0,duration:.3,ease:"back.out(2)"},1.9);
""")

S["s07"] = dict(
html=r"""
<div class="hl">
  <div class="kick">02 · Carousels</div>
  <div class="hs" id="s07-h1" style="margin-top:10px">Location. Connectivity.</div>
  <div class="hi" id="s07-h2">Payment plan. Simple.</div>
</div>
<div id="s07-track" style="position:absolute;left:0;top:640px;width:1080px;height:500px">
  <div class="c07" id="s07-a"><div class="kick">Location</div><div class="map">
    <div class="road" style="top:120px;left:-20px;width:520px;transform:rotate(-12deg)"></div>
    <div class="road" style="top:40px;left:180px;width:300px;transform:rotate(70deg)"></div>
    <div class="pin">📍</div></div><div class="cap">Exact location, on a map</div></div>
  <div class="c07" id="s07-b"><div class="kick">Connectivity</div>
    <div class="row"><span>🚇</span>Metro</div><div class="row"><span>✈️</span>Airport</div><div class="row"><span>🏫</span>Schools</div><div class="row"><span>🏥</span>Hospital</div></div>
  <div class="c07" id="s07-c"><div class="kick">Payment plan</div>
    <div class="stp"><b>1</b>Booking</div><div class="stp"><b>2</b>Construction</div><div class="stp"><b>3</b>Possession</div>
    <div class="cap">Simple, step by step</div></div>
</div>
<div id="s07-dots" style="position:absolute;left:0;width:1080px;top:1112px;display:flex;justify-content:center;gap:14px">
  <span class="d7" id="s07-d1"></span><span class="d7" id="s07-d2"></span><span class="d7" id="s07-d3"></span>
</div>
""",
css=r"""
.c07{position:absolute;top:-20px;left:240px;width:600px;height:470px;border-radius:30px;background:var(--card);border:1.5px solid var(--line);box-shadow:0 40px 90px rgba(0,0,0,.55);padding:38px}
.c07 .map{position:relative;margin-top:24px;height:270px;border-radius:20px;background:#1e2130;overflow:hidden}
.c07 .road{position:absolute;height:16px;background:#2e3348;border-radius:8px}
.c07 .pin{position:absolute;left:250px;top:90px;font-size:84px}
.c07 .cap{position:absolute;left:38px;bottom:34px;font-size:28px;color:var(--mute);font-weight:500}
.c07 .row{display:flex;align-items:center;gap:20px;margin-top:22px;height:66px;border-radius:16px;background:var(--card2);padding:0 22px;font-weight:700;font-size:32px}
.c07 .row span{font-size:34px}
.c07 .stp{display:flex;align-items:center;gap:22px;margin-top:24px;font-weight:700;font-size:34px}
.c07 .stp b{width:62px;height:62px;border-radius:50%;background:var(--blue);display:flex;align-items:center;justify-content:center;font-size:30px}
.d7{width:16px;height:16px;border-radius:50%;background:rgba(255,255,255,.25)}
""",
js=r"""
tl.fromTo("#s07-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s07-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},1.45);
tl.fromTo("#s07-dots",{opacity:0},{opacity:1,duration:.3},0.2);
// slide in a, then b pushes a left, then c
tl.fromTo("#s07-a",{opacity:0,x:500},{opacity:1,x:0,duration:.45,ease:"power3.out"},0.05);
tl.fromTo("#s07-a .pin",{y:-80,opacity:0},{y:0,opacity:1,duration:.35,ease:"bounce.out"},0.35);
tl.to("#s07-a",{x:-700,opacity:.0,duration:.45,ease:"power3.inOut"},0.62);
tl.fromTo("#s07-b",{opacity:0,x:700},{opacity:1,x:0,duration:.45,ease:"power3.inOut"},0.62);
tl.fromTo("#s07-b .row",{opacity:0,x:40},{opacity:1,x:0,duration:.22,stagger:.1,ease:"power2.out"},0.9);
tl.to("#s07-b",{x:-700,opacity:0,duration:.45,ease:"power3.inOut"},1.42);
tl.fromTo("#s07-c",{opacity:0,x:700},{opacity:1,x:0,duration:.45,ease:"power3.inOut"},1.42);
tl.fromTo("#s07-c .stp",{opacity:0,x:40},{opacity:1,x:0,duration:.22,stagger:.14,ease:"power2.out"},1.75);
tl.fromTo("#s07-d1",{background:"#3D5CFF"},{background:"rgba(255,255,255,.25)",duration:.01},0.7);
tl.fromTo("#s07-d2",{background:"rgba(255,255,255,.25)"},{background:"#3D5CFF",duration:.01},0.7);
tl.to("#s07-d2",{background:"rgba(255,255,255,.25)",duration:.01},1.5);
tl.fromTo("#s07-d3",{background:"rgba(255,255,255,.25)"},{background:"#3D5CFF",duration:.01},1.5);
// all three as a swipe row
tl.to("#s07-c",{scale:.54,x:318,duration:.5,ease:"power3.inOut"},2.4);
tl.to("#s07-b",{opacity:1,scale:.54,x:0,duration:.5,ease:"power3.inOut"},2.4);
tl.to("#s07-a",{opacity:1,scale:.54,x:-318,duration:.5,ease:"power3.inOut"},2.4);
""")

S["s08"] = dict(
html=r"""
<div class="hl">
  <div class="kick">03 · Trust</div>
  <div class="hs" id="s08-h1" style="margin-top:10px">Developer aur team</div>
  <div class="hi" id="s08-h2">ka chehra.</div>
</div>
<div id="s08-card" class="card" style="left:170px;top:650px;width:740px;height:480px">
  <div class="kick" style="position:absolute;left:40px;top:36px">Meet the team</div>
  <div class="p8" id="s08-p1" style="left:60px"><div class="av big"></div><b>Founder</b></div>
  <div class="p8" id="s08-p2" style="left:290px"><div class="av big"></div><b>Site engineer</b></div>
  <div class="p8" id="s08-p3" style="left:520px"><div class="av big"></div><b>Sales head</b></div>
  <div id="s08-q" style="position:absolute;left:40px;right:40px;bottom:40px;text-align:center;font-family:'Playfair Display';font-style:italic;font-weight:600;font-size:38px;color:#fff">"Log ghar <span class="blue" style="color:#8FA4FF">trust</span> pe khareedte hain."</div>
</div>
<div id="s08-badge" class="stamp green" style="left:690px;top:600px;font-size:44px;background:rgba(10,10,15,.9);border-radius:999px">✓ TRUST</div>
<div id="s08-hearts" style="position:absolute;left:0;top:0;width:1080px;height:1920px">
  <span class="h8" style="left:220px;top:1040px">❤️</span><span class="h8" style="left:470px;top:1060px">❤️</span><span class="h8" style="left:760px;top:1030px">❤️</span>
</div>
""",
css=r"""
.p8{position:absolute;top:100px;width:160px;text-align:center}
.p8 .big{width:160px;height:160px;position:relative;overflow:hidden}
.p8 .big::before{content:"";position:absolute;left:52px;top:30px;width:56px;height:56px;border-radius:50%;background:#5b6280}
.p8 .big::after{content:"";position:absolute;left:26px;top:96px;width:108px;height:90px;border-radius:54px 54px 0 0;background:#5b6280}
.p8 b{display:block;margin-top:16px;font-weight:600;font-size:26px;color:#d6d9e6}
.h8{position:absolute;font-size:52px}
""",
js=r"""
tl.fromTo("#s08-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s08-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},1.05);
tl.fromTo("#s08-card",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.1);
["#s08-p1","#s08-p2","#s08-p3"].forEach((s,i)=>tl.fromTo(s,{opacity:0,scale:.5},{opacity:1,scale:1,duration:.35,ease:"back.out(2)"},0.45+i*0.2));
tl.fromTo("#s08-q",{opacity:0,y:20},{opacity:1,y:0,duration:.4,ease:"power3.out"},2.0);
tl.fromTo("#s08-badge",{opacity:0,scale:2,rotation:-12},{opacity:1,scale:1,rotation:-6,duration:.28,ease:"power4.in"},3.1);
gsap.utils.toArray("#s08-hearts .h8").forEach((el,i)=>{
  tl.fromTo(el,{opacity:0,y:0,scale:.6},{opacity:1,y:-240,scale:1.1,duration:.7,ease:"power1.out"},3.3+i*0.12);
  tl.to(el,{opacity:0,duration:.25},4.05+i*0.1);
});
""")

dots9 = ""
import random
random.seed(7)
serious = {3, 10, 17, 22}
for i in range(24):
    r, c = divmod(i, 6)
    dots9 += f'<div class="u9{" s" if i in serious else ""}" id="s09-u{i}" style="left:{80+c*100}px;top:{110+r*80}px"></div>'
S["s09"] = dict(
html=r"""
<div class="hl">
  <div class="kick">04 · Ads</div>
  <div class="hs" id="s09-h1" style="margin-top:10px">Aise ads jo sirf</div>
  <div class="hi" id="s09-h2">serious buyers tak pahunchein.</div>
</div>
<div id="s09-card" class="card" style="left:170px;top:680px;width:740px;height:460px">
  <div class="kick" style="position:absolute;left:40px;top:36px">Audience</div>
  <div id="s09-ring" style="position:absolute;left:470px;top:120px;width:220px;height:220px;border-radius:50%;border:4px dashed var(--blue)"></div>
  __DOTS__
  <div id="s09-f" style="position:absolute;left:30px;top:330px;display:flex;gap:12px">
    <span class="chip" style="position:relative;font-size:24px;padding:10px 18px">Budget ✓</span>
    <span class="chip" style="position:relative;font-size:24px;padding:10px 18px">Location ✓</span>
    <span class="chip" style="position:relative;font-size:24px;padding:10px 18px">Timeline ✓</span>
  </div>
</div>
""".replace("__DOTS__", dots9),
css=r""".u9{position:absolute;width:44px;height:44px;border-radius:50%;background:#5b6280}""",
js=r"""
tl.fromTo("#s09-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s09-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},1.7);
tl.fromTo("#s09-card",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.1);
tl.fromTo("#s09-card .u9",{opacity:0,scale:0},{opacity:1,scale:1,duration:.25,stagger:.015,ease:"back.out(2)"},0.35);
tl.fromTo("#s09-ring",{opacity:0,scale:.6,rotation:0},{opacity:1,scale:1,rotation:90,duration:.6,ease:"power3.out"},1.0);
tl.to("#s09-card .u9:not(.s)",{opacity:.12,scale:.7,duration:.4,ease:"power2.out"},1.6);
const tgt=[[505,150],[585,150],[505,230],[585,230]];
gsap.utils.toArray("#s09-card .u9.s").forEach((el,i)=>{
  const x0=parseFloat(el.style.left), y0=parseFloat(el.style.top);
  tl.to(el,{x:tgt[i][0]-x0+38,y:tgt[i][1]-y0+0,background:"#3D5CFF",scale:1.15,duration:.55,ease:"power3.inOut"},1.75+i*0.06);
});
tl.fromTo("#s09-f .chip",{opacity:0,y:20},{opacity:1,y:0,duration:.25,stagger:.15,ease:"back.out(2)"},2.3);
""")

grid10b = "".join(f'<div class="t10 b"><b>{t}</b></div>' for t in ["FLAT AVAILABLE","CALL NOW","FLAT AVAILABLE","CALL NOW","FLAT AVAILABLE","CALL NOW"])
grid10a = "".join(f'<div class="t10 a" style="background:{bg}"><span>{ic}</span><i>{lb}</i></div>' for ic,lb,bg in [
    ("▶","Walkthrough","linear-gradient(160deg,#3D5CFF,#22308f)"),("▦","Carousel","linear-gradient(160deg,#1f2a55,#141a33)"),
    ("👤","Founder","linear-gradient(160deg,#2a2f49,#161926)"),("◎","Ads","linear-gradient(160deg,#16264f,#0f1730)"),
    ("🏗️","Site update","linear-gradient(160deg,#3D5CFF,#1c2a85)"),("★","Reviews","linear-gradient(160deg,#232842,#141726)")])
S["s10"] = dict(
html=r"""
<div class="hl">
  <div class="hs" id="s10-h1">Result?</div>
  <div class="hi" id="s10-h2">Listing nahi... <span id="s10-brand" class="hs blue" style="font-style:normal;font-size:76px;color:#5a76ff">brand.</span></div>
</div>
<div id="s10-card" class="card" style="left:170px;top:640px;width:740px;height:500px">
  <div id="s10-before" class="g10" data-layout-ignore>__B__</div>
  <div id="s10-after" class="g10">__A__</div>
  <div id="s10-scan" style="position:absolute;left:0;top:0;width:740px;height:8px;background:#8FA4FF;box-shadow:0 0 40px 10px rgba(61,92,255,.8);opacity:0"></div>
</div>
<div id="s10-stamp" class="stamp" style="left:640px;top:590px;font-size:44px;color:#5a76ff;background:rgba(10,10,15,.92)">BRAND ✓</div>
""".replace("__B__", grid10b).replace("__A__", grid10a),
css=r"""
.g10{position:absolute;left:24px;top:24px;width:692px;height:452px;display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.t10{border-radius:16px;position:relative;overflow:hidden}
.t10.b{background:linear-gradient(160deg,#2a2d3a,#1d1f29)}
.t10.b b{position:absolute;left:10px;right:10px;top:14px;text-align:center;font-weight:800;font-size:19px;background:#8f3a42;border-radius:6px;padding:3px 0;color:#ddd}
.t10.a span{position:absolute;left:0;right:0;top:52px;text-align:center;font-size:62px;color:#fff}
.t10.a i{position:absolute;left:0;right:0;bottom:20px;text-align:center;font-style:normal;font-weight:700;font-size:24px;color:#fff}
""",
js=r"""
tl.fromTo("#s10-h1",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s10-card",{opacity:0,y:50},{opacity:1,y:0,duration:.4,ease:"power3.out"},0.1);
tl.fromTo("#s10-before .t10",{opacity:0},{opacity:1,duration:.2,stagger:.04},0.2);
tl.fromTo("#s10-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},1.15);
tl.fromTo("#s10-brand",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.3,ease:"back.out(2.5)"},2.2);
tl.fromTo("#s10-scan",{opacity:0,y:0},{opacity:1,y:490,duration:.7,ease:"power2.inOut"},1.55);
tl.set("#s10-scan",{opacity:0},2.26);
tl.fromTo("#s10-after",{clipPath:"inset(0 0 100% 0)"},{clipPath:"inset(0 0 0% 0)",duration:.7,ease:"power2.inOut"},1.55);
tl.fromTo("#s10-stamp",{opacity:0,scale:2.2,rotation:-14},{opacity:1,scale:1,rotation:-7,duration:.28,ease:"power4.in"},2.27);
""")

S["s11"] = dict(
html=r"""
<div class="hl">
  <div class="hs" id="s11-h1">Aur DMs mein...</div>
  <div class="hi" id="s11-h2"><span class="red">"price?"</span> nahi.</div>
  <div class="hi" id="s11-h3" style="position:absolute;left:0;width:900px;top:76px;color:#fff">"Site visit <span style="color:#8FA4FF">kab?</span>"</div>
</div>
<div id="s11-chat" class="card" style="left:170px;top:640px;width:740px;height:500px">
  <div style="position:absolute;left:36px;top:28px;display:flex;align-items:center;gap:18px"><div class="av" style="width:60px;height:60px"></div><div><div style="font-weight:700;font-size:28px">priya.m</div><div style="font-size:20px;color:var(--mute)">Active now</div></div></div>
  <div id="s11-b1" class="bub in" style="top:140px">price?</div>
  <div id="s11-strike" style="position:absolute;left:46px;top:182px;width:190px;height:8px;border-radius:4px;background:var(--red);transform-origin:0 50%"></div>
  <div id="s11-type" class="bub in" style="top:250px;width:120px;letter-spacing:6px">•••</div>
  <div id="s11-b2" class="bub in hi2" style="top:250px"><span id="s11-txt"></span></div>
  <div id="s11-ok" class="chip" style="left:36px;top:380px;background:rgba(34,197,94,.15);border-color:rgba(34,197,94,.5);color:#7ef0a6">📅 Site visit request ✓</div>
</div>
""",
css=r"""
.bub{position:absolute;left:36px;padding:18px 30px;border-radius:30px 30px 30px 8px;font-weight:600;font-size:38px;background:var(--card2);border:1.5px solid var(--line);white-space:nowrap}
.bub.hi2{background:var(--blue);border-color:transparent}
""",
js=r"""
tl.fromTo("#s11-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s11-chat",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.1);
tl.fromTo("#s11-b1",{opacity:0,scale:.5,transformOrigin:"0% 100%"},{opacity:1,scale:1,duration:.3,ease:"back.out(2.2)"},1.05);
tl.fromTo("#s11-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},1.1);
tl.fromTo("#s11-strike",{scaleX:0},{scaleX:1,duration:.25,ease:"power3.out"},1.95);
tl.to("#s11-b1",{opacity:.35,duration:.3},2.1);
tl.to("#s11-h2",{opacity:0,y:-30,duration:.25,ease:"power2.in"},2.55);
tl.fromTo("#s11-h3",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},2.8);
tl.fromTo("#s11-type",{opacity:0},{opacity:1,duration:.15},2.15);
tl.to("#s11-type",{opacity:0,duration:.1},2.75);
tl.fromTo("#s11-b2",{opacity:0,scale:.6,transformOrigin:"0% 100%"},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},2.8);
const full="Site visit kab? 🙂"; const t0=2.85;
for(let i=1;i<=full.length;i++){ tl.set("#s11-txt",{textContent:full.slice(0,i)}, t0+i*0.045); }
tl.set("#s11-txt",{textContent:""},0);
tl.fromTo("#s11-ok",{opacity:0,y:20,scale:.8},{opacity:1,y:0,scale:1,duration:.35,ease:"back.out(2)"},3.6);
""")

S["s12"] = dict(
html=r"""
<div class="hl" id="s12-hA">
  <div class="hs" id="s12-h1">Free project page</div>
  <div class="hi" id="s12-h2">audit chahiye?</div>
</div>
<div class="hl" id="s12-hB">
  <div class="hs" id="s12-h3">Follow AcrossMedia</div>
  <div class="hi" id="s12-h4">for more insightful tips.</div>
</div>
<div id="s12-cmt" class="card" style="left:120px;top:700px;width:840px;height:190px">
  <div class="kick" style="position:absolute;left:40px;top:28px">Comment karo</div>
  <div style="position:absolute;left:40px;top:84px;width:640px;height:76px;border-radius:38px;background:var(--card2);border:1.5px solid var(--line)">
    <span id="s12-ph" style="position:absolute;left:30px;top:16px;font-size:30px;color:var(--mute)">Add a comment...</span>
    <span id="s12-typ" style="position:absolute;left:30px;top:10px;font-weight:800;font-size:40px;letter-spacing:.06em;color:#fff"></span>
    <span id="s12-car" style="position:absolute;left:30px;top:16px;width:4px;height:44px;background:#fff"></span>
  </div>
  <div id="s12-send" style="position:absolute;left:700px;top:84px;width:100px;height:76px;border-radius:38px;background:var(--blue);display:flex;align-items:center;justify-content:center;font-size:36px">➤</div>
</div>
<div id="s12-dm" class="card" style="left:120px;top:930px;width:840px;height:150px;background:#1a1d2b">
  <div style="position:absolute;left:30px;top:36px;width:78px;height:78px;border-radius:50%;background:#0A0A0F;border:3px solid var(--blue);display:flex;align-items:center;justify-content:center">
    <svg viewBox="0 0 400 400" width="54" height="54"><path d="M200 70 L120 330 M200 70 L280 330" stroke="#fff" stroke-width="34" stroke-linecap="round" fill="none"/><ellipse cx="200" cy="215" rx="170" ry="58" transform="rotate(-14 200 215)" fill="none" stroke="#3D5CFF" stroke-width="26"/></svg></div>
  <div style="position:absolute;left:132px;top:34px;font-weight:700;font-size:30px">acrossmedia <span style="font-weight:400;color:var(--mute);font-size:24px">sent you a message</span></div>
  <div style="position:absolute;left:132px;top:80px;font-size:28px;color:#d6d9e6">Ye rahi aapki free audit form 👇</div>
</div>
<div id="s12-prof" class="card" style="left:170px;top:720px;width:740px;height:400px;text-align:center">
  <div style="position:absolute;left:300px;top:40px;width:140px;height:140px;border-radius:50%;background:#0A0A0F;border:4px solid var(--blue);display:flex;align-items:center;justify-content:center">
    <svg viewBox="0 0 400 400" width="96" height="96"><path d="M200 70 L120 330 M200 70 L280 330" stroke="#fff" stroke-width="30" stroke-linecap="round" fill="none"/><ellipse cx="200" cy="215" rx="170" ry="58" transform="rotate(-14 200 215)" fill="none" stroke="#3D5CFF" stroke-width="24"/></svg></div>
  <div style="position:absolute;left:0;right:0;top:200px;font-weight:800;font-size:40px">AcrossMedia</div>
  <div style="position:absolute;left:0;right:0;top:252px;font-size:24px;color:var(--mute)">Reach. Resonate. Revolve.</div>
  <div id="s12-fb" style="position:absolute;left:220px;top:302px;width:300px;height:72px;border-radius:18px;background:var(--blue);display:flex;align-items:center;justify-content:center;font-weight:700;font-size:32px"><span id="s12-fl">Follow</span></div>
</div>
<div id="s12-cur" style="position:absolute;left:600px;top:1180px;width:70px;height:70px">
  <svg viewBox="0 0 24 24" width="70" height="70"><path d="M4 2l16 9-7 2-3 7z" fill="#fff" stroke="#0A0A0F" stroke-width="1.4"/></svg>
</div>
""",
js=r"""
tl.fromTo("#s12-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s12-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},1.1);
tl.fromTo("#s12-cmt",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.15);
tl.fromTo("#s12-car",{opacity:1},{opacity:0,duration:.01,repeat:9,yoyo:true,repeatDelay:.25},0.4);
tl.set("#s12-ph",{opacity:0},2.7);
const w="AUDIT"; for(let i=1;i<=w.length;i++){ tl.set("#s12-typ",{textContent:w.slice(0,i)},2.75+i*0.09); }
tl.set("#s12-typ",{textContent:""},0);
tl.set("#s12-car",{opacity:0},2.75);
tl.fromTo("#s12-send",{scale:1},{scale:.85,duration:.08,yoyo:true,repeat:1},3.4);
tl.fromTo("#s12-dm",{opacity:0,y:40,scale:.9},{opacity:1,y:0,scale:1,duration:.35,ease:"back.out(1.8)"},3.45);
// switch to follow card
tl.to(["#s12-cmt","#s12-dm"],{opacity:0,y:-40,duration:.25,ease:"power2.in"},4.45);
tl.to("#s12-hA",{opacity:0,y:-30,duration:.25,ease:"power2.in"},3.8);
tl.fromTo("#s12-hB",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},3.98);
tl.fromTo("#s12-h4",{opacity:0},{opacity:1,duration:.3},4.6);
tl.fromTo("#s12-prof",{opacity:0,y:60},{opacity:1,y:0,duration:.4,ease:"power3.out"},4.6);
tl.fromTo("#s12-cur",{opacity:0,x:120,y:120},{opacity:1,x:-110,y:-176,duration:.5,ease:"power3.out"},4.85);
tl.fromTo("#s12-fb",{scale:1},{scale:.9,duration:.08,yoyo:true,repeat:1},5.4);
tl.set("#s12-fl",{textContent:"Follow"},0);
tl.set("#s12-fl",{textContent:"Following ✓"},5.48);
tl.to("#s12-fb",{background:"#22263a",duration:.01},5.48);
tl.to("#s12-cur",{opacity:0,duration:.3},6.2);
""")

S["s13"] = dict(
html=r"""
<div id="s13-glow" style="position:absolute;left:140px;top:420px;width:800px;height:800px;border-radius:50%;background:radial-gradient(circle,rgba(61,92,255,.45),rgba(61,92,255,0) 65%)"></div>
<div id="s13-logo" style="position:absolute;left:390px;top:560px;width:300px;height:300px">
  <svg viewBox="0 0 400 400" width="300" height="300"><path d="M200 70 L120 330 M200 70 L280 330" stroke="#fff" stroke-width="30" stroke-linecap="round" fill="none"/><ellipse cx="200" cy="215" rx="170" ry="58" transform="rotate(-14 200 215)" fill="none" stroke="#3D5CFF" stroke-width="22"/></svg>
</div>
<div id="s13-w" style="position:absolute;left:0;width:1080px;top:890px;text-align:center;font-weight:800;font-size:92px;letter-spacing:-.03em">AcrossMedia</div>
<div id="s13-t" style="position:absolute;left:0;width:1080px;top:1010px;text-align:center" class="hi">Reach. Resonate. Revolve.</div>
<div id="s13-svc" style="position:absolute;left:90px;width:900px;top:1130px;display:flex;flex-wrap:wrap;justify-content:center;gap:14px">
  <span class="chip" style="position:relative;font-size:24px;padding:10px 20px">Social Media</span>
  <span class="chip" style="position:relative;font-size:24px;padding:10px 20px">Content</span>
  <span class="chip" style="position:relative;font-size:24px;padding:10px 20px">Performance Ads</span>
  <span class="chip" style="position:relative;font-size:24px;padding:10px 20px">Websites</span>
</div>
""",
js=r"""
tl.fromTo("#s13-glow",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.8,ease:"power2.out"},0);
tl.fromTo("#s13-logo",{opacity:0,scale:.5,rotation:-30},{opacity:1,scale:1,rotation:0,duration:.6,ease:"back.out(1.6)"},0.05);
tl.fromTo("#s13-w",{opacity:0,y:30},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.35);
tl.fromTo("#s13-t",{opacity:0,y:20},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.6);
tl.fromTo("#s13-svc .chip",{opacity:0,y:20},{opacity:1,y:0,duration:.3,stagger:.08,ease:"back.out(2)"},0.85);
tl.to("#s13-logo",{rotation:6,duration:1.6,ease:"sine.inOut"},0.7);
""")

import sys; sys.path.insert(0, ROOT)
import photo_scenes; photo_scenes.apply(S, labels)


# ---------------------------------------------------- white editorial theme
sys.path.insert(0, os.path.dirname(ROOT))
import theme_white as TW
FIGS = {
  "s01": "FIG. 01 — <b>PROJECT PAGE</b> — INSTAGRAM", "s02": "FIG. 02 — <b>THE FEED</b> — SCROLL",
  "s03": "FIG. 03 — DEVELOPER'S <b>WEEK</b>", "s04": "FIG. 04 — <b>DMS</b> — INBOX",
  "s06": "FIG. 05 — <b>CONTENT</b> — WALKTHROUGH", "s07": "FIG. 06 — <b>CAROUSELS</b>",
  "s08": "FIG. 07 — <b>TRUST</b> — FOUNDER &amp; TEAM", "s09": "FIG. 08 — <b>ADS</b> — SERIOUS BUYERS",
  "s10": "FIG. 09 — <b>RESULT</b>", "s11": "FIG. 10 — <b>DMS</b> — AFTER", "s12": "FIG. 11 — <b>FREE AUDIT</b>",
}
TEXT = {
  "s03": [('<div id="s03-h1" class="hs">Site ke liye time.<br/>Approvals ke liye time.</div>', '<div id="s03-h1" class="hs">Site ✓<br/>Approvals ✓</div>')],
  "s04": [('Wahi renders. Koi reel nahi.', 'Wahi renders.<br/>Koi reel nahi.')],
  "s07": [('Location. Connectivity.', 'Location.<br/>Connectivity.'), ('rgba(255,255,255,.25)', 'rgba(10,10,15,.15)'),
          ('{scale:.54,x:318,', '{scale:.44,x:262,'), ('{opacity:1,scale:.54,x:0,', '{opacity:1,scale:.44,x:0,'), ('{opacity:1,scale:.54,x:-318,', '{opacity:1,scale:.44,x:-262,')],
}
SCENE_CSS = r"""
.m04{color:#0A0A0F !important}
.c07 .map{background:#EEF1F8 !important} .c07 .road{background:#d5dbea !important}
.p8 b{color:#4a4f60 !important}
#s08-q{color:#0A0A0F !important}
.bub.hi2{color:#fff}
#s11-h3{color:#0A0A0F !important;top:118px !important}
#s11-ok{color:#15803d !important;background:rgba(34,197,94,.12) !important}
#s12-typ{color:#0A0A0F !important} #s12-car{background:#0A0A0F !important}
#s12-dm{background:#FFFFFF !important} #s12-dm div{color:#0A0A0F}
#s12-dm > div:nth-of-type(3){color:#4a4f60 !important}
#s12-fb{color:#fff}
#s12-cur path{fill:#0A0A0F;stroke:#fff}
#s13-logo path{stroke:#0A0A0F}
#s05-word{color:#fff}
#s05 .hl{text-align:center !important;left:90px !important;width:900px !important;top:300px}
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
KEY = {"instagram","flat","available","scroll","content","nahi.","nahi,","nahi...","price?","acrossmedia","cinematic","walkthrough",
       "location","connectivity","payment","carousels","chehra","trust","serious","buyers","brand","site","visit","kab?","free","audit","audit.","follow"}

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

# ------------------------------------------------------------- audio cues
# (id, file, time_of_hit, volume)  -> start = hit - onset
ONSET = {"whoosh": .04, "whoosh2": .005, "whoosh3": .005, "pop": .025, "pop2": .06, "pop3": .03, "click": .045,
         "ding": .19, "error": .005, "glitch": .0, "impact": .01, "riser": 1.95, "typing": .05, "tick": .005}
CUES = [
    ("pop3", 1.1, .3), ("pop3", 1.3, .3), ("pop3", 1.5, .3),
    ("impact", 3.55, .55),
    ("whoosh", 5.0, .45), ("whoosh2", 5.72, .5), ("error", 6.34, .5),
    ("whoosh3", 7.45, .4), ("pop", 9.2, .45), ("pop", 10.7, .45), ("error", 12.4, .6),
    ("whoosh", 13.2, .45), ("pop2", 15.0, .4), ("pop3", 16.2, .3), ("pop3", 16.5, .3), ("pop3", 16.8, .3), ("pop2", 17.12, .4),
    ("riser", 18.0, .45), ("glitch", 18.0, .4), ("impact", 19.28, .7),
    ("whoosh2", 21.8, .45), ("pop", 23.3, .35),
    ("whoosh3", 24.55, .35), ("whoosh2", 25.12, .35), ("whoosh2", 25.92, .35),
    ("whoosh", 28.4, .4), ("impact", 31.5, .45),
    ("whoosh3", 32.9, .4), ("pop", 35.2, .35),
    ("whoosh2", 36.25, .45), ("impact", 38.52, .6),
    ("whoosh", 39.45, .4), ("pop2", 40.5, .4), ("error", 41.4, .5), ("typing", 42.3, .25), ("ding", 43.05, .45),
    ("whoosh3", 44.2, .4), ("typing", 46.95, .3), ("click", 47.62, .6), ("ding", 47.68, .45),
    ("whoosh2", 48.8, .35), ("click", 49.6, .7), ("pop2", 49.68, .4),
    ("whoosh", 51.2, .45), ("impact", 51.3, .5),
]
DUR = {"typing": 0.6, "whoosh": .426, "whoosh2": .282, "whoosh3": .839, "pop": .116, "pop2": .211, "pop3": .1, "click": .092,
       "ding": .526, "error": .027, "glitch": 1.2, "impact": .273, "riser": 2.0, "tick": .02}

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
  <div id="cap-pill" style="position:absolute;left:30px;width:1020px;top:1128px;height:112px;border-radius:28px;background:rgba(255,255,255,.94);box-shadow:0 18px 40px rgba(10,20,80,.25);opacity:0"></div>
{cap_html}
  </div>
  <script>
    (function(){{
      const tl = gsap.timeline({{ paused: true }});
      {cap_js}
      tl.fromTo("#cap-pill",{{opacity:0,scale:.9}},{{opacity:1,scale:1,duration:.2,ease:"back.out(2)"}},18.05);
      tl.to("#cap-pill",{{opacity:0,duration:.15}},21.650000000000002);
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
    d = DUR.get(name)
    dd = f' data-duration="{d}"' if d else ""
    lane = 12
    while any(st < e and st + d > s0 for (l, s0, e) in placed if l == lane): lane += 1
    placed.append((lane, st, st + d))
    audio += f'      <audio id="sfx{i:02d}" class="clip" src="assets/sfx/{name}.ogg" data-start="{st}"{dd} data-track-index="{lane}" data-volume="{vol}"></audio>\n'

index = f"""<!doctype html>
<html lang="en" data-resolution="portrait"
  data-composition-variables='[
    {{"id":"color-ground","type":"color","label":"Background","default":"#0A0A0F"}},
    {{"id":"color-accent","type":"color","label":"Accent","default":"#3D5CFF"}},
    {{"id":"handle","type":"string","label":"Handle","default":"@acrossmedia"}}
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
        <div id="tb-r">PROJECT PAGE <div id="tb-bar"><div id="tb-fill"></div></div></div>
      </div>
{hosts}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" class="clip"
        data-start="0" data-duration="{TOTAL}" data-track-index="2" data-track-kind="captions"
        data-width="{W}" data-height="{H}" style="z-index:10;transform:translateY(184px)"></div>
      <audio id="vo" class="clip" src="assets/vo.mp3" data-start="0" data-track-index="10" data-volume="1"></audio>
      <audio id="music" class="clip" src="assets/music.mp3" data-start="0" data-duration="54.0" data-track-index="11" data-volume="0.16" data-fade-out="2.0"></audio>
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
index = TW.patch_index_v2(index, SCENES, TOTAL, "FIELD NOTES")
open(os.path.join(ROOT, "index.html"), "w").write(index)
print("ok", len(CAPS), "caption groups,", len(CUES), "sound cues")
