# Reel 03 scenes: "Leads aa rahe hain, par site visits kyun nahi?" (white editorial theme)
TOTAL = 45.8

SCENES = [
    ("s01", 0.00, 3.62),
    ("s02", 3.62, 6.28),
    ("s03", 6.28, 9.30),
    ("s04", 9.30, 16.22),
    ("s05", 16.22, 21.95),
    ("s06", 21.95, 26.46),
    ("s07", 26.46, 29.80),
    ("s08", 29.80, 34.10),
    ("s09", 34.10, 42.30),
    ("s10", 42.30, TOTAL),
]

EXTRA_CSS = r"""
.rail{position:absolute;left:150px;top:560px;display:flex;gap:12px}
.rail span{width:64px;height:64px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:28px;
  background:#FFFFFF;border:2px solid rgba(10,10,15,.12);color:rgba(10,10,15,.4);box-shadow:0 8px 20px rgba(30,40,90,.10)}
.rail span.done{background:#22C55E;border-color:#22C55E;color:#fff}
.rail span.on{background:#3D5CFF;border-color:#3D5CFF;color:#fff}
.bignum{position:absolute;right:60px;top:470px;font-family:'Poppins';font-weight:800;font-size:330px;line-height:1;letter-spacing:-.05em;
  color:transparent;-webkit-text-stroke:3px rgba(61,92,255,.35)}
.site{position:absolute;overflow:hidden;background:linear-gradient(180deg,#9fc0e6 0%,#d6e3f0 62%,#e8dcc6 100%)}
.tw{position:absolute;bottom:22px;display:flex;flex-direction:column-reverse;gap:6px}
.tw .fl{height:28px;border-radius:4px;background:repeating-linear-gradient(90deg,#e9eef7 0 22px,#2f3b52 22px 34px)}
.tw .fl.raw{background:repeating-linear-gradient(90deg,#9aa0ad 0 6px,transparent 6px 46px),linear-gradient(#5d6476,#4a5060)}
.crane{position:absolute;width:8px;background:#FFB020}
.crane::after{content:"";position:absolute;left:-130px;top:0;width:290px;height:8px;background:#FFB020}
.ground{position:absolute;left:0;right:0;bottom:0;height:22px;background:#3a3127}
.field{height:74px;border-radius:18px;background:#F1F3F9;display:flex;align-items:center;justify-content:space-between;padding:0 24px;font-size:28px;color:#6B7085;margin-top:14px}
.field b{font-weight:700;color:#0A0A0F}
.wa{position:absolute;border-radius:26px;overflow:hidden;background:#efe7dd}
.wab{position:absolute;max-width:470px;padding:14px 20px;border-radius:18px 18px 18px 6px;background:#fff;font-size:26px;line-height:1.3;color:#0A0A0F;box-shadow:0 2px 0 rgba(0,0,0,.06)}
"""

def rail(cur):
    out = '<div class="rail" id="RID">'
    for i in range(1, 6):
        cls = "done" if i < cur else ("on" if i == cur else "")
        out += f'<span class="{cls}">{"✓" if i < cur else i}</span>'
    return out + "</div>"

def tower(id_, floors, raw_from=None, width=180):
    fl = "".join(f'<div class="fl{" raw" if raw_from is not None and i >= raw_from else ""}"></div>' for i in range(floors))
    return f'<div class="tw" id="{id_}" style="width:{width}px">{fl}</div>'

LOGO = ('<svg viewBox="0 0 400 400" width="{w}" height="{w}"><path d="M200 70 L120 330 M200 70 L280 330" stroke="{c}" stroke-width="{sw}" '
        'stroke-linecap="round" fill="none"/><ellipse cx="200" cy="215" rx="170" ry="58" transform="rotate(-14 200 215)" fill="none" '
        'stroke="{e}" stroke-width="{ew}"/></svg>')

S = {}

S["s01"] = dict(
html=r"""
<div class="hl">
  <div id="s01-h1" class="hs">Leads aa rahe hain...</div>
  <div id="s01-h2" class="hi">par site visit <span style="color:#FF4D5E">kyun nahi?</span></div>
</div>
<div id="s01-card" class="card" style="left:170px;top:640px;width:740px;height:500px">
  <div class="kick" style="position:absolute;left:40px;top:34px">This month</div>
  <div style="position:absolute;left:120px;bottom:90px;width:180px;height:330px;display:flex;align-items:flex-end">
    <div id="s01-b1" style="width:100%;height:100%;border-radius:18px 18px 6px 6px;background:linear-gradient(180deg,#6d86ff,#3D5CFF);transform-origin:50% 100%"></div></div>
  <div style="position:absolute;left:440px;bottom:90px;width:180px;height:330px;display:flex;align-items:flex-end">
    <div id="s01-b2" style="width:100%;height:30px;border-radius:12px 12px 6px 6px;background:#FF4D5E"></div></div>
  <div style="position:absolute;left:120px;bottom:36px;width:180px;text-align:center;font-weight:700;font-size:30px">Leads ↑</div>
  <div style="position:absolute;left:440px;bottom:36px;width:180px;text-align:center;font-weight:700;font-size:30px">Site visits</div>
  <div id="s01-q" style="position:absolute;left:480px;top:220px;font-weight:800;font-size:120px;color:#FF4D5E">?</div>
</div>
""",
js=r"""
tl.fromTo("#s01-h1",{opacity:1,scale:1.04},{scale:1,duration:.5,ease:"power3.out"},0);
tl.fromTo("#s01-h2",{opacity:1,scale:1.04},{scale:1,duration:.5,ease:"power3.out"},0);
tl.fromTo("#s01-card",{opacity:1,y:20},{opacity:1,y:0,duration:.5,ease:"power3.out"},0);
tl.fromTo("#s01-b1",{scaleY:.25},{scaleY:1,duration:1.4,ease:"power2.out"},0.2);
tl.fromTo("#s01-q",{opacity:0,scale:.3,rotation:-20},{opacity:1,scale:1,rotation:0,duration:.45,ease:"back.out(2.5)"},2.6);
tl.fromTo("#s01-q",{y:0},{y:-12,duration:.3,yoyo:true,repeat:1,ease:"sine.inOut"},3.05);
""")

drops = "".join(f'<div class="dp" id="s02-d{i}" style="left:{318+(i%3)*36}px;top:330px"></div>' for i in range(9))
S["s02"] = dict(
html=r"""
<div class="hl">
  <div id="s02-h1" class="hs">Problem ads mein nahi.</div>
  <div id="s02-h2" class="hi">System mein hai.</div>
</div>
<div id="s02-card" class="card" style="left:170px;top:640px;width:740px;height:500px;overflow:hidden">
  <svg width="740" height="500" style="position:absolute;left:0;top:0">
    <path d="M150 60 L590 60 L420 250 L420 330 L320 330 L320 250 Z" fill="rgba(61,92,255,.14)" stroke="#3D5CFF" stroke-width="5" stroke-linejoin="round"/>
  </svg>
  <div style="position:absolute;left:0;right:0;top:85px;text-align:center;font-weight:800;font-size:34px;color:#3D5CFF">LEADS</div>
  <div id="s02-leak" style="position:absolute;left:250px;top:290px;width:240px;text-align:center;font-weight:800;font-size:22px;color:#FF4D5E;letter-spacing:.1em">LEAK ↓</div>
  __DROPS__
  <div style="position:absolute;left:0;right:0;bottom:32px;text-align:center;font-weight:700;font-size:28px">Site visits: <span style="color:#FF4D5E">bahut kam</span></div>
</div>
""".replace("__DROPS__", drops),
css=r""".dp{position:absolute;width:26px;height:36px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:#3D5CFF}""",
js=r"""
tl.fromTo("#s02-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s02-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},1.45);
tl.fromTo("#s02-card",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.05);
gsap.utils.toArray("#s02-card .dp").forEach((el,i)=>{
  tl.fromTo(el,{y:0,opacity:0},{y:150,opacity:1,duration:.55,ease:"power2.in",repeat:3,repeatDelay:.05},0.4+i*0.11);
});
tl.fromTo("#s02-leak",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},0.6);
""")

S["s03"] = dict(
html=r"""
<div id="s03-flood" style="position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 40%,#4a66ff 0%,#2c47f0 55%,#1a2fc4 100%)"></div>
<div id="s03-k" style="position:absolute;left:0;width:1080px;top:330px;text-align:center;font-family:'JetBrains Mono';font-size:28px;letter-spacing:.2em;color:#fff">ACROSSMEDIA SYSTEM</div>
<div id="s03-n" style="position:absolute;left:0;width:1080px;top:420px;text-align:center;font-weight:800;font-size:520px;line-height:1;letter-spacing:-.06em;color:#fff">5</div>
<div id="s03-orb" style="position:absolute;left:190px;top:560px;width:700px;height:240px"><svg viewBox="0 0 700 240" width="700" height="240"><ellipse id="s03-el" cx="350" cy="120" rx="330" ry="90" transform="rotate(-10 350 120)" fill="none" stroke="#0A0A0F" stroke-width="22" stroke-dasharray="1700" stroke-dashoffset="1700"/></svg></div>
<div id="s03-t" style="position:absolute;left:0;width:1080px;top:990px;text-align:center;font-weight:800;font-size:72px;letter-spacing:-.03em;color:#fff;text-transform:uppercase">Step site visit system</div>
""",
js=r"""
tl.fromTo("#s03-flood",{opacity:0,scale:1.12},{opacity:1,scale:1,duration:.3,ease:"power3.out"},0);
tl.fromTo("#s03-k",{opacity:0,y:20},{opacity:1,y:0,duration:.3},0.1);
tl.fromTo("#s03-n",{opacity:0,scale:.3,rotation:-12},{opacity:1,scale:1,rotation:0,duration:.6,ease:"back.out(1.8)"},0.95);
tl.fromTo("#s03-el",{strokeDashoffset:1700},{strokeDashoffset:0,duration:.8,ease:"power2.inOut"},1.2);
tl.fromTo("#s03-t",{opacity:0,y:40},{opacity:1,y:0,duration:.45,ease:"expo.out"},1.45);
tl.fromTo("#s03-n",{y:0},{y:-12,duration:1.2,ease:"sine.inOut"},1.8);
""")

S["s04"] = dict(
html=r"""
<div class="hl">
  <div id="s04-h1" class="hs">Step 1. Asli site.</div>
  <div id="s04-h2" class="hi">Sirf render nahi.</div>
</div>
__RAIL__
<div class="bignum">01</div>
<div id="s04-ad" class="card" style="left:150px;top:660px;width:520px;height:500px;overflow:hidden">
  <div style="height:70px;display:flex;align-items:center;gap:14px;padding:0 20px"><span class="av" style="width:44px;height:44px"></span><b style="font-size:24px">skyline.residency</b><i style="font-style:normal;font-size:18px;color:#6B7085;margin-left:auto">Sponsored</i></div>
  <div class="site" style="left:0;top:70px;width:520px;height:330px">
    <div style="position:absolute;left:170px;bottom:0;width:180px;height:300px">__TOWER__</div>
    <div class="crane" style="left:390px;bottom:22px;height:300px"></div>
    <div class="ground"></div>
    <div style="position:absolute;left:16px;top:14px;padding:6px 14px;border-radius:10px;background:#FFB020;font-family:'JetBrains Mono';font-size:18px;color:#1b1200">● REAL SITE · LIVE</div>
  </div>
  <div style="position:absolute;left:20px;right:20px;bottom:20px;height:66px;border-radius:16px;background:#3D5CFF;color:#fff;font-weight:700;font-size:28px;display:flex;align-items:center;justify-content:center">Book site visit →</div>
</div>
<div id="s04-r" class="card" style="left:690px;top:720px;width:250px;height:300px;overflow:hidden">
  <img src="assets/photos/p2.jpg" style="width:100%;height:100%;object-fit:cover;filter:saturate(.5)"/>
  <div style="position:absolute;left:12px;top:12px;padding:4px 10px;border-radius:6px;background:rgba(255,255,255,.9);font-family:'JetBrains Mono';font-size:16px">RENDER</div>
</div>
<div id="s04-x" class="stamp red" style="left:700px;top:820px;font-size:40px">✕ ONLY RENDER</div>
<div id="s04-b" class="chip" style="left:600px;top:1080px">👀 Serious buyer</div>
""".replace("__RAIL__", rail(1).replace("RID", "s04-rail")).replace("__TOWER__", tower("s04-tw", 8, raw_from=5)),
js=r"""
tl.fromTo("#s04-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s04-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},2.9);
tl.fromTo("#s04-rail span",{opacity:0,scale:.4},{opacity:1,scale:1,duration:.25,stagger:.06,ease:"back.out(2.5)"},0.1);
tl.fromTo(".bignum",{opacity:0,x:60},{opacity:1,x:0,duration:.6,ease:"expo.out"},0.15);
tl.fromTo("#s04-ad",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.9);
tl.fromTo("#s04-tw .fl",{scaleY:0,transformOrigin:"50% 100%"},{scaleY:1,duration:.12,stagger:.08,ease:"power2.out"},1.2);
tl.fromTo("#s04-r",{opacity:0,x:60,rotation:6},{opacity:1,x:0,rotation:4,duration:.4,ease:"power3.out"},2.6);
tl.fromTo("#s04-x",{opacity:0,scale:2.2,rotation:-16},{opacity:1,scale:1,rotation:-9,duration:.26,ease:"power4.in"},3.5);
tl.fromTo("#s04-b",{opacity:0,y:30,scale:.6},{opacity:1,y:0,scale:1,duration:.35,ease:"back.out(2.4)"},4.35);
""")

leads5 = "".join(f'<span class="u5{" ok" if i in (1, 4) else ""}" id="s05-u{i}"></span>' for i in range(6))
S["s05"] = dict(
html=r"""
<div class="hl">
  <div id="s05-h1" class="hs">Step 2. Budget poochho.</div>
  <div id="s05-h2" class="hi">Timepass wahin filter.</div>
</div>
__RAIL__
<div class="bignum">02</div>
<div id="s05-form" class="card" style="left:150px;top:660px;width:560px;height:480px;padding:34px">
  <div class="kick">Lead form</div>
  <div class="field">Name <b>Rahul S.</b></div>
  <div class="field" id="s05-f1">Budget <b id="s05-v1">Select ▾</b></div>
  <div class="field" id="s05-f2">Timeline <b id="s05-v2">Select ▾</b></div>
  <div style="margin-top:20px;height:70px;border-radius:16px;background:#3D5CFF;color:#fff;font-weight:700;font-size:28px;display:flex;align-items:center;justify-content:center">Submit</div>
</div>
<div id="s05-filter" class="card" style="left:730px;top:700px;width:220px;height:400px">
  <div class="kick" style="position:absolute;left:24px;top:22px">Leads</div>
  <div id="s05-us" style="position:absolute;left:24px;right:24px;top:80px;display:flex;flex-wrap:wrap;gap:14px">__LEADS__</div>
  <div id="s05-out" style="position:absolute;left:0;right:0;bottom:24px;text-align:center;font-weight:800;font-size:24px;color:#FF4D5E">✕ FILTERED</div>
</div>
""".replace("__RAIL__", rail(2).replace("RID", "s05-rail")).replace("__LEADS__", leads5),
css=r""".u5{width:70px;height:70px;border-radius:50%;background:#c3c9d8;border:3px solid #fff;box-shadow:0 6px 14px rgba(30,40,90,.12)}""",
js=r"""
tl.fromTo("#s05-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s05-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},3.6);
tl.fromTo("#s05-rail span",{scale:1},{scale:1,duration:.01},0);
tl.fromTo("#s05-rail span:nth-child(2)",{scale:.5},{scale:1,duration:.35,ease:"back.out(3)"},0.15);
tl.fromTo(".bignum",{opacity:0,x:60},{opacity:1,x:0,duration:.6,ease:"expo.out"},0.15);
tl.fromTo("#s05-form",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.6);
tl.fromTo("#s05-filter",{opacity:0,x:60},{opacity:1,x:0,duration:.45,ease:"power3.out"},1.0);
tl.set("#s05-v1",{textContent:"Select ▾",color:"#6B7085"},0);
tl.set("#s05-v1",{textContent:"₹80L – 1Cr ✓",color:"#3D5CFF"},1.8);
tl.fromTo("#s05-f1",{boxShadow:"0 0 0 0px #3D5CFF"},{boxShadow:"0 0 0 3px #3D5CFF",duration:.15,yoyo:true,repeat:1},1.75);
tl.set("#s05-v2",{textContent:"Select ▾",color:"#6B7085"},0);
tl.set("#s05-v2",{textContent:"3–6 months ✓",color:"#3D5CFF"},2.45);
tl.fromTo("#s05-f2",{boxShadow:"0 0 0 0px #3D5CFF"},{boxShadow:"0 0 0 3px #3D5CFF",duration:.15,yoyo:true,repeat:1},2.4);
tl.fromTo("#s05-us .u5",{opacity:0,scale:0},{opacity:1,scale:1,duration:.22,stagger:.07,ease:"back.out(2.5)"},1.2);
tl.to("#s05-us .u5:not(.ok)",{y:260,opacity:0,duration:.5,stagger:.06,ease:"power2.in"},4.6);
tl.to("#s05-us .u5.ok",{background:"#22C55E",duration:.2},4.6);
tl.fromTo("#s05-out",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.3,ease:"back.out(2)"},4.7);
""")

S["s06"] = dict(
html=r"""
<div class="hl">
  <div id="s06-h1" class="hs">Step 3. 1 minute.</div>
  <div id="s06-h2" class="hi">WhatsApp pe brochure + video.</div>
</div>
__RAIL__
<div class="bignum">03</div>
<div id="s06-wa" class="card wa" style="left:220px;top:640px;width:640px;height:520px">
  <div style="position:absolute;left:0;right:0;top:0;height:84px;background:#075E54;display:flex;align-items:center;gap:16px;padding:0 24px;color:#fff">
    <div style="width:52px;height:52px;border-radius:50%;background:#0A0A0F;display:flex;align-items:center;justify-content:center">__LOGO__</div>
    <div><div style="font-weight:700;font-size:26px">Skyline Residency</div><div style="font-size:18px;opacity:.8">online</div></div>
    <div id="s06-t" style="margin-left:auto;padding:6px 14px;border-radius:12px;background:#22C55E;font-family:'JetBrains Mono';font-size:20px">⏱ 0:42</div>
  </div>
  <div id="s06-m1" class="wab" style="left:24px;top:110px">Namaste Rahul ji 🙏 Ye raha brochure:</div>
  <div id="s06-m2" class="wab" style="left:24px;top:190px;display:flex;align-items:center;gap:16px"><span style="width:60px;height:72px;border-radius:8px;background:#FF4D5E;color:#fff;font-weight:800;font-size:18px;display:flex;align-items:center;justify-content:center">PDF</span><span><b>Brochure.pdf</b><br/><span style="color:#6B7085;font-size:20px">12 pages</span></span></div>
  <div id="s06-m3" class="wab" style="left:24px;top:310px;padding:10px"><div style="position:relative;width:300px;height:170px;border-radius:12px;overflow:hidden"><img src="assets/photos/p6.jpg" style="width:100%;height:100%;object-fit:cover"/><span style="position:absolute;left:120px;top:55px;width:60px;height:60px;border-radius:50%;background:rgba(0,0,0,.55);color:#fff;font-size:28px;display:flex;align-items:center;justify-content:center">▶</span></div><div style="padding:6px 6px 0;font-size:22px">Walkthrough video</div></div>
</div>
""".replace("__RAIL__", rail(3).replace("RID", "s06-rail")).replace("__LOGO__", LOGO.format(w=36, c="#fff", sw=34, e="#3D5CFF", ew=26)),
js=r"""
tl.fromTo("#s06-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s06-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},1.95);
tl.fromTo("#s06-rail span:nth-child(3)",{scale:.5},{scale:1,duration:.35,ease:"back.out(3)"},0.15);
tl.fromTo(".bignum",{opacity:0,x:60},{opacity:1,x:0,duration:.6,ease:"expo.out"},0.15);
tl.fromTo("#s06-wa",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.3);
["0:42","0:43","0:44","0:45","0:46","0:47","0:48","0:49","0:50"].forEach((v,i)=>tl.set("#s06-t",{textContent:"⏱ "+v},0.5+i*0.45));
tl.set("#s06-t",{textContent:"⏱ 0:42"},0);
tl.fromTo("#s06-m1",{opacity:0,y:20,scale:.9},{opacity:1,y:0,scale:1,duration:.3,ease:"back.out(2)"},1.4);
tl.fromTo("#s06-m2",{opacity:0,y:20,scale:.9},{opacity:1,y:0,scale:1,duration:.3,ease:"back.out(2)"},2.5);
tl.fromTo("#s06-m3",{opacity:0,y:20,scale:.9},{opacity:1,y:0,scale:1,duration:.3,ease:"back.out(2)"},3.0);
""")

S["s07"] = dict(
html=r"""
<div class="hl">
  <div id="s07-h1" class="hs">Step 4. 5 minute.</div>
  <div id="s07-h2" class="hi">Sales team ka call.</div>
</div>
__RAIL__
<div class="bignum">04</div>
<div id="s07-call" class="card" style="left:270px;top:640px;width:540px;height:520px;text-align:center">
  <div id="s07-ring" style="position:absolute;left:170px;top:60px;width:200px;height:200px;border-radius:50%;border:6px solid rgba(61,92,255,.35)"></div>
  <div style="position:absolute;left:200px;top:90px;width:140px;height:140px;border-radius:50%;background:#0A0A0F;display:flex;align-items:center;justify-content:center">__LOGO__</div>
  <div style="position:absolute;left:0;right:0;top:290px;font-weight:800;font-size:38px">Sales team</div>
  <div id="s07-st" style="position:absolute;left:0;right:0;top:340px;font-size:26px;color:#6B7085">calling Rahul…</div>
  <div style="position:absolute;left:0;right:0;bottom:40px;display:flex;justify-content:center;gap:60px">
    <span style="width:86px;height:86px;border-radius:50%;background:#FF4D5E;color:#fff;font-size:40px;display:flex;align-items:center;justify-content:center">✆</span>
    <span id="s07-ok" style="width:86px;height:86px;border-radius:50%;background:#22C55E;color:#fff;font-size:40px;display:flex;align-items:center;justify-content:center">✆</span>
  </div>
</div>
<div id="s07-chip" class="chip" style="left:640px;top:620px;background:#22C55E;color:#fff;border-color:#22C55E">⏱ 4:12 · under 5 min ✓</div>
""".replace("__RAIL__", rail(4).replace("RID", "s07-rail")).replace("__LOGO__", LOGO.format(w=96, c="#fff", sw=30, e="#3D5CFF", ew=24)),
js=r"""
tl.fromTo("#s07-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s07-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},2.0);
tl.fromTo("#s07-rail span:nth-child(4)",{scale:.5},{scale:1,duration:.35,ease:"back.out(3)"},0.15);
tl.fromTo(".bignum",{opacity:0,x:60},{opacity:1,x:0,duration:.6,ease:"expo.out"},0.15);
tl.fromTo("#s07-call",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.25);
tl.fromTo("#s07-ring",{scale:1,opacity:1},{scale:1.35,opacity:0,duration:.8,repeat:3,ease:"power2.out"},0.5);
tl.fromTo("#s07-ok",{scale:1},{scale:1.12,duration:.25,yoyo:true,repeat:5,ease:"sine.inOut"},0.6);
tl.set("#s07-st",{textContent:"calling Rahul…"},0);
tl.set("#s07-st",{textContent:"connected · 00:04"},2.3);
tl.fromTo("#s07-chip",{opacity:0,scale:.5,rotation:6},{opacity:1,scale:1,rotation:3,duration:.35,ease:"back.out(2.4)"},1.7);
""")

S["s08"] = dict(
html=r"""
<div class="hl">
  <div id="s08-h1" class="hs">Step 5. Weekend slot.</div>
  <div id="s08-h2" class="hi">Ek din pehle reminder.</div>
</div>
__RAIL__
<div class="bignum">05</div>
<div id="s08-cal" class="card" style="left:150px;top:660px;width:780px;height:300px;padding:34px">
  <div class="kick">Book your site visit</div>
  <div style="display:flex;gap:18px;margin-top:26px">
    <div class="slot">Sat<br/><b>11:00 AM</b></div><div class="slot" id="s08-pick">Sat<br/><b>4:00 PM</b></div><div class="slot">Sun<br/><b>11:00 AM</b></div><div class="slot">Sun<br/><b>4:00 PM</b></div>
  </div>
</div>
<div id="s08-rem" class="card" style="left:150px;top:990px;width:780px;height:140px;display:flex;align-items:center;gap:22px;padding:0 30px">
  <div style="width:76px;height:76px;border-radius:20px;background:#3D5CFF;color:#fff;font-size:40px;display:flex;align-items:center;justify-content:center;flex:none">📍</div>
  <div><div style="font-weight:700;font-size:28px">Reminder · Skyline Residency</div><div style="font-size:26px;color:#4a4f60">Kal aapki site visit hai, 4:00 PM 🙂</div></div>
</div>
""".replace("__RAIL__", rail(5).replace("RID", "s08-rail")),
css=r""".slot{flex:1;height:130px;border-radius:20px;background:#F1F3F9;text-align:center;padding-top:22px;font-size:24px;color:#6B7085;line-height:1.5}
.slot b{font-size:28px;color:#0A0A0F}""",
js=r"""
tl.fromTo("#s08-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s08-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},2.75);
tl.fromTo("#s08-rail span:nth-child(5)",{scale:.5},{scale:1,duration:.35,ease:"back.out(3)"},0.15);
tl.fromTo(".bignum",{opacity:0,x:60},{opacity:1,x:0,duration:.6,ease:"expo.out"},0.15);
tl.fromTo("#s08-cal",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.4);
tl.fromTo("#s08-cal .slot",{opacity:0,y:20},{opacity:1,y:0,duration:.25,stagger:.08,ease:"back.out(2)"},0.7);
tl.to("#s08-pick",{background:"#3D5CFF",color:"#fff",scale:1.06,duration:.25,ease:"back.out(2)"},1.65);
tl.to("#s08-pick b",{color:"#fff",duration:.2},1.65);
tl.fromTo("#s08-rem",{opacity:0,y:50,scale:.9},{opacity:1,y:0,scale:1,duration:.4,ease:"back.out(1.8)"},2.8);
tl.to("#s08-rail span:nth-child(5)",{background:"#22C55E",borderColor:"#22C55E",duration:.2},3.9);
""")

# s09 local anchors: Comment 2.14, VISIT 2.7, hum poora system 3.3, Follow 5.34, AcrossMedia 5.78, tips 7.54
S["s09"] = dict(
html=r"""
<div class="hl" id="s09-hA">
  <div class="hs" id="s09-h1">Leads ko site visit banana hai?</div>
</div>
<div class="hl" id="s09-hB">
  <div class="hs">Follow AcrossMedia</div>
  <div class="hi" id="s09-h4">for more insightful tips.</div>
</div>
<div id="s09-cmt" class="card" style="left:120px;top:690px;width:840px;height:190px">
  <div class="kick" style="position:absolute;left:40px;top:28px">Comment karo</div>
  <div style="position:absolute;left:40px;top:84px;width:640px;height:76px;border-radius:38px;background:#F1F3F9;border:1.5px solid rgba(10,10,15,.08)">
    <span id="s09-ph" style="position:absolute;left:30px;top:16px;font-size:30px;color:#6B7085">Add a comment...</span>
    <span id="s09-typ" style="position:absolute;left:30px;top:10px;font-weight:800;font-size:40px;letter-spacing:.06em;color:#0A0A0F"></span>
    <span id="s09-car" style="position:absolute;left:30px;top:16px;width:4px;height:44px;background:#0A0A0F"></span>
  </div>
  <div id="s09-send" style="position:absolute;left:700px;top:84px;width:100px;height:76px;border-radius:38px;background:#3D5CFF;color:#fff;display:flex;align-items:center;justify-content:center;font-size:36px">➤</div>
</div>
<div id="s09-dm" class="card" style="left:120px;top:910px;width:840px;height:150px">
  <div style="position:absolute;left:30px;top:36px;width:78px;height:78px;border-radius:50%;background:#0A0A0F;display:flex;align-items:center;justify-content:center">__LOGO_S__</div>
  <div style="position:absolute;left:132px;top:34px;font-weight:700;font-size:30px">acrossmedia <span style="font-weight:400;color:#6B7085;font-size:24px">sent you a message</span></div>
  <div style="position:absolute;left:132px;top:80px;font-size:28px;color:#4a4f60">Ye raha poora 5-step system 👇</div>
</div>
<div id="s09-prof" class="card" style="left:170px;top:700px;width:740px;height:400px">
  <div style="position:absolute;left:300px;top:40px;width:140px;height:140px;border-radius:50%;background:#0A0A0F;display:flex;align-items:center;justify-content:center">__LOGO_M__</div>
  <div style="position:absolute;left:0;right:0;top:200px;text-align:center;font-weight:800;font-size:40px">AcrossMedia</div>
  <div style="position:absolute;left:0;right:0;top:252px;text-align:center;font-size:24px;color:#6B7085">Reach. Resonate. Revolve.</div>
  <div id="s09-fb" style="position:absolute;left:220px;top:302px;width:300px;height:72px;border-radius:18px;background:#3D5CFF;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:32px"><span id="s09-fl">Follow</span></div>
</div>
<div id="s09-cur" style="position:absolute;left:600px;top:1160px;width:70px;height:70px">
  <svg viewBox="0 0 24 24" width="70" height="70"><path d="M4 2l16 9-7 2-3 7z" fill="#0A0A0F" stroke="#fff" stroke-width="1.4"/></svg>
</div>
""".replace("__LOGO_S__", LOGO.format(w=54, c="#fff", sw=34, e="#3D5CFF", ew=26)).replace("__LOGO_M__", LOGO.format(w=96, c="#fff", sw=30, e="#3D5CFF", ew=24)),
js=r"""
tl.fromTo("#s09-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s09-cmt",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.15);
tl.fromTo("#s09-car",{opacity:1},{opacity:0,duration:.01,repeat:7,yoyo:true,repeatDelay:.25},0.4);
tl.set("#s09-ph",{opacity:0},2.15);
const w="VISIT"; for(let i=1;i<=w.length;i++){ tl.set("#s09-typ",{textContent:w.slice(0,i)},2.2+i*0.09); }
tl.set("#s09-typ",{textContent:""},0);
tl.set("#s09-car",{opacity:0},2.2);
tl.fromTo("#s09-send",{scale:1},{scale:.85,duration:.08,yoyo:true,repeat:1},2.85);
tl.fromTo("#s09-dm",{opacity:0,y:40,scale:.9},{opacity:1,y:0,scale:1,duration:.35,ease:"back.out(1.8)"},3.0);
tl.to(["#s09-cmt","#s09-dm"],{opacity:0,y:-40,duration:.22,ease:"power2.in"},5.05);
tl.to("#s09-hA",{opacity:0,y:-30,duration:.25,ease:"power2.in"},5.1);
tl.fromTo("#s09-hB",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},5.3);
tl.fromTo("#s09-h4",{opacity:0},{opacity:1,duration:.3},6.2);
tl.fromTo("#s09-prof",{opacity:0,y:60},{opacity:1,y:0,duration:.35,ease:"power3.out"},5.35);
tl.fromTo("#s09-cur",{opacity:0,x:120,y:120},{opacity:1,x:-110,y:-176,duration:.5,ease:"power3.out"},5.6);
tl.fromTo("#s09-fb",{scale:1},{scale:.9,duration:.08,yoyo:true,repeat:1},6.15);
tl.set("#s09-fl",{textContent:"Follow"},0);
tl.set("#s09-fl",{textContent:"Following ✓"},6.23);
tl.to("#s09-fb",{background:"#22263a",duration:.01},6.23);
tl.to("#s09-cur",{opacity:0,duration:.3},7.0);
""")

S["s10"] = dict(
html=r"""
<div id="s10-glow" style="position:absolute;left:140px;top:400px;width:800px;height:800px;border-radius:50%;background:radial-gradient(circle,rgba(61,92,255,.30),rgba(61,92,255,0) 65%)"></div>
<div id="s10-logo" style="position:absolute;left:390px;top:540px;width:300px;height:300px">__LOGO__</div>
<div id="s10-w" style="position:absolute;left:0;width:1080px;top:860px;text-align:center;font-weight:800;font-size:92px;letter-spacing:-.03em">AcrossMedia</div>
<div id="s10-t" style="position:absolute;left:0;width:1080px;top:972px;text-align:center" class="hi">Reach. Resonate. Revolve.</div>
<div id="s10-svc" style="position:absolute;left:60px;width:960px;top:1092px;display:flex;flex-wrap:nowrap;justify-content:center;gap:10px">
  <span class="chip" style="position:relative;font-size:26px;padding:10px 18px">Social Media</span>
  <span class="chip" style="position:relative;font-size:26px;padding:10px 18px">Content</span>
  <span class="chip" style="position:relative;font-size:26px;padding:10px 18px">Performance Ads</span>
  <span class="chip" style="position:relative;font-size:26px;padding:10px 18px">Websites</span>
</div>
""".replace("__LOGO__", LOGO.format(w=300, c="#0A0A0F", sw=30, e="#3D5CFF", ew=22)),
js=r"""
tl.fromTo("#s10-glow",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.8,ease:"power2.out"},0);
tl.fromTo("#s10-logo",{opacity:0,scale:.5,rotation:-30},{opacity:1,scale:1,rotation:0,duration:.6,ease:"back.out(1.6)"},0.05);
tl.fromTo("#s10-w",{opacity:0,y:30},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.3);
tl.fromTo("#s10-t",{opacity:0,y:20},{opacity:1,y:0,duration:.45,ease:"power3.out"},0.5);
tl.fromTo("#s10-svc .chip",{opacity:0,y:20},{opacity:1,y:0,duration:.3,stagger:.08,ease:"back.out(2)"},0.6);
tl.to("#s10-logo",{rotation:6,duration:1.6,ease:"sine.inOut"},0.7);
""")

FIGS = {
    "s01": "FIG. 01 — <b>LEADS</b> VS <b>VISITS</b>", "s02": "FIG. 02 — <b>THE LEAK</b> — FUNNEL",
    "s04": "FIG. 03 — STEP <b>01</b> — THE AD", "s05": "FIG. 04 — STEP <b>02</b> — LEAD FORM",
    "s06": "FIG. 05 — STEP <b>03</b> — WHATSAPP", "s07": "FIG. 06 — STEP <b>04</b> — CALL",
    "s08": "FIG. 07 — STEP <b>05</b> — SITE VISIT", "s09": "FIG. 08 — <b>COMMENT VISIT</b>",
}

ONSET = {"whoosh": .04, "whoosh2": .005, "whoosh3": .005, "pop": .025, "pop2": .06, "pop3": .03, "click": .045,
         "ding": .19, "error": .005, "glitch": .0, "impact": .01, "riser": 1.95, "typing": .05, "tick": .005}
DUR = {"typing": 0.9, "whoosh": .426, "whoosh2": .282, "whoosh3": .839, "pop": .116, "pop2": .211, "pop3": .1, "click": .092,
       "ding": .526, "error": .027, "glitch": 1.2, "impact": .273, "riser": 2.0, "tick": .02}
CUES = [
    ("pop2", 2.85, .4),
    ("pop3", 4.1, .25), ("pop3", 4.45, .25), ("pop3", 4.8, .25),
    ("riser", 6.28, .4), ("impact", 7.24, .6),
    ("pop", 9.45, .35), ("pop", 10.4, .35), ("error", 12.8, .55), ("pop2", 13.65, .4),
    ("pop", 16.4, .35), ("click", 18.02, .55), ("click", 18.67, .55), ("error", 20.92, .5),
    ("pop", 22.15, .35), ("ding", 23.35, .4), ("pop2", 24.6, .4), ("pop2", 24.95, .4),
    ("pop", 26.6, .35), ("ding", 28.15, .45),
    ("pop", 29.95, .35), ("click", 31.45, .55), ("ding", 32.6, .45),
    ("typing", 36.3, .3), ("click", 36.95, .55), ("ding", 37.1, .4),
    ("whoosh2", 39.4, .35), ("click", 40.3, .6), ("pop2", 40.38, .4),
    ("impact", 42.4, .45),
]
