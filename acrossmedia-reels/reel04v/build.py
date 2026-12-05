#!/usr/bin/env python3
"""Reel 04 (VOLT theme): "Ads pe lakhon, aur website slow?" — comment keyword WEBSITE."""
import os, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ROOT))
import volt as V

TOTAL = 43.0
SCENES = [
    ("s01", 0.00, 4.86),
    ("s02", 4.86, 7.10),
    ("s03", 7.10, 11.55),
    ("s04", 11.55, 16.75),
    ("s05", 16.75, 20.95),
    ("s06", 20.95, 32.30),
    ("s07", 32.30, TOTAL),
]
FLOODS = [(20.95, 32.30)]

def gauge(id_, size=520):
    ticks = "".join(f'<line x1="260" y1="34" x2="260" y2="{58 if i % 5 == 0 else 48}" stroke="rgba(255,255,255,{.7 if i % 5 == 0 else .35})" stroke-width="{4 if i % 5 == 0 else 2}" transform="rotate({i*6} 260 260)"/>' for i in range(60))
    return f'''<svg viewBox="0 0 520 520" width="{size}" height="{size}">
      <defs><linearGradient id="{id_}-chr" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f6fa"/><stop offset=".35" stop-color="#6b7286"/>
      <stop offset=".55" stop-color="#dfe3ec"/><stop offset=".8" stop-color="#3a3e4a"/><stop offset="1" stop-color="#a9b0c0"/></linearGradient>
      <radialGradient id="{id_}-glass" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#2a2e3a"/><stop offset="1" stop-color="#0b0c10"/></radialGradient></defs>
      {ticks}
      <circle cx="260" cy="260" r="236" fill="none" stroke="rgba(77,107,255,.18)" stroke-width="16"/>
      <circle id="{id_}-arc" cx="260" cy="260" r="236" fill="none" stroke="#4D6BFF" stroke-width="16" stroke-linecap="round"
        stroke-dasharray="1483" stroke-dashoffset="1483" transform="rotate(-90 260 260)" style="filter:drop-shadow(0 0 14px rgba(77,107,255,.9))"/>
      <circle cx="260" cy="260" r="190" fill="url(#{id_}-glass)" stroke="url(#{id_}-chr)" stroke-width="26"/>
      <circle cx="260" cy="260" r="150" fill="none" stroke="rgba(255,255,255,.06)" stroke-width="2"/>
    </svg>'''

S = {}

S["s01"] = dict(
html=r"""
<div class="vh"><div class="vh1" id="s01-h1">Ads pe lakhon</div><div class="vh2" id="s01-h2">Website <span class="red2">8 sec?</span></div></div>
<div id="s01-g" style="position:absolute;left:280px;top:520px;width:520px;height:520px">__GAUGE__
  <div style="position:absolute;left:0;right:0;top:185px;text-align:center"><div class="mono" style="font-size:22px;color:#9aa1b3">Load time</div>
  <div id="s01-t" style="font-family:'Anton';font-size:120px;line-height:1.1;color:#fff">0.0s</div></div>
</div>
<div id="s01-num" style="position:absolute;left:0;width:1080px;top:1110px;text-align:center"><span class="big" id="s01-n">₹1,20,000</span></div>
<div id="s01-pills" style="position:absolute;left:0;width:1080px;top:1340px;display:flex;justify-content:center;gap:14px">
  <span class="pill">AD SPEND <b>/ MONTH</b></span><span class="pill">META <b>+ GOOGLE</b></span></div>
""".replace("__GAUGE__", gauge("s01g")),
js=r"""
tl.fromTo("#s01-h1",{opacity:1,y:0},{y:0,duration:.01},0);
tl.fromTo("#s01-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},2.7);
tl.fromTo("#s01-g",{opacity:1,scale:.92,rotation:-8},{scale:1,rotation:0,duration:.8,ease:"expo.out"},0);
const v=[120000,180000,240000,300000,360000,420000,480000];
v.forEach((n,i)=>tl.set("#s01-n",{textContent:"₹"+n.toLocaleString("en-IN")},0.15+i*0.3));
tl.set("#s01-n",{textContent:"₹1,20,000"},0);
tl.fromTo("#s01-pills .pill",{opacity:0,y:20},{opacity:1,y:0,duration:.3,stagger:.1,ease:"back.out(2)"},0.4);
tl.fromTo("#s01g-arc",{strokeDashoffset:1483},{strokeDashoffset:0,duration:2.0,ease:"none"},2.76);
for(let i=1;i<=16;i++){ tl.set("#s01-t",{textContent:(i*0.5).toFixed(1)+"s"},2.76+i*0.125); }
tl.set("#s01-t",{textContent:"0.0s",color:"#ffffff"},0);
tl.set("#s01-t",{color:"#FF4D5E"},4.3);
tl.to("#s01g-arc",{stroke:"#FF4D5E",duration:.2},4.3);
""")

S["s02"] = dict(
html=r"""
<div class="vh"><div class="vh1">3 sec mein</div><div class="vh2"><span class="red2">Buyer gaya.</span></div></div>
<div id="s02-g" style="position:absolute;left:330px;top:560px;width:420px;height:420px">__GAUGE__
  <div style="position:absolute;left:0;right:0;top:140px;text-align:center;font-family:'Anton';font-size:110px;color:#FF4D5E">3.0s</div></div>
<div id="s02-u" style="position:absolute;left:470px;top:1040px;width:140px;height:200px">
  <div style="position:absolute;left:42px;top:0;width:56px;height:56px;border-radius:50%;background:#e6e9f2"></div>
  <div style="position:absolute;left:20px;top:66px;width:100px;height:130px;border-radius:50px 50px 14px 14px;background:#e6e9f2"></div></div>
<div id="s02-st" class="stampv" style="left:300px;top:1230px">BUYER GAYA</div>
""".replace("__GAUGE__", gauge("s02g", 420)),
js=r"""
tl.fromTo("#s02-g",{opacity:0,scale:.85},{opacity:1,scale:1,duration:.4,ease:"expo.out"},0);
tl.fromTo("#s02g-arc",{strokeDashoffset:1483,stroke:"#FF4D5E"},{strokeDashoffset:1483*0.62,duration:.5,ease:"power2.out"},0);
tl.fromTo("#s02-u",{opacity:1,x:0},{x:520,opacity:0,duration:1.1,ease:"power2.in"},0.5);
tl.fromTo("#s02-st",{opacity:0,scale:2.4,rotation:-14},{opacity:1,scale:1,rotation:-6,duration:.26,ease:"power4.in"},1.1);
""")

S["s03"] = dict(
html=r"""
<div class="vh"><div class="vh1" id="s03-h1">Ad perfect hai</div><div class="vh2" id="s03-h2">Par click ke baad?</div></div>
<div id="s03-ad" class="panel" style="left:220px;top:520px;width:640px;height:820px;overflow:hidden">
  <div style="height:86px;display:flex;align-items:center;gap:16px;padding:0 26px"><span style="width:50px;height:50px;border-radius:50%;background:#2a2d38"></span><b style="font-size:26px">skyline.residency</b><i style="font-style:normal;font-size:20px;color:#8a90a3;margin-left:auto">Sponsored</i></div>
  <img src="assets/photos/t2.jpg" style="display:block;width:640px;height:520px;object-fit:cover;object-position:50% 30%"/>
  <div style="padding:22px 26px;display:flex;align-items:center;justify-content:space-between">
    <div><div style="font-weight:700;font-size:28px">2 & 3 BHK · Launch offer</div><div style="font-size:22px;color:#8a90a3">skylineresidency.in</div></div>
    <div id="s03-btn" style="padding:16px 28px;border-radius:14px;background:#4D6BFF;font-weight:700;font-size:26px">Learn more</div></div>
</div>
<div id="s03-ok" class="pill" style="position:absolute;left:600px;top:470px;background:#0A0A0F">AD <b>✓ PERFECT</b></div>
<div id="s03-cur" style="position:absolute;left:760px;top:1260px;width:80px;height:80px"><svg viewBox="0 0 24 24" width="80" height="80"><path d="M4 2l16 9-7 2-3 7z" fill="#fff" stroke="#0A0A0F" stroke-width="1.2"/></svg></div>
<div id="s03-q" style="position:absolute;left:0;width:1080px;top:1380px;text-align:center;font-family:'Anton';font-size:150px;color:#fff">?</div>
""",
js=r"""
tl.fromTo("#s03-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s03-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},2.1);
tl.fromTo("#s03-ad",{opacity:0,y:80,rotation:-3},{opacity:1,y:0,rotation:0,duration:.5,ease:"expo.out"},0.1);
tl.fromTo("#s03-ok",{opacity:0,scale:.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2.5)"},0.8);
tl.fromTo("#s03-cur",{opacity:0,x:140,y:160},{opacity:1,x:-30,y:-150,duration:.6,ease:"power3.out"},1.7);
tl.fromTo("#s03-btn",{scale:1},{scale:.88,duration:.08,yoyo:true,repeat:1},2.45);
tl.to("#s03-ad",{scale:.9,opacity:.35,filter:"blur(6px)",duration:.5,ease:"power2.in"},2.7);
tl.fromTo("#s03-q",{opacity:0,scale:.4},{opacity:1,scale:1,duration:.4,ease:"back.out(2.5)"},3.0);
""")

S["s04"] = dict(
html=r"""
<div class="vh"><div class="vh1">Slow website</div><div class="vh2"><span class="red2">Form khulta hi nahi</span></div></div>
<div id="s04-ph" class="phone" style="left:280px;top:480px;transform-origin:50% 0">
  <div class="notch"></div>
  <div class="scr" style="background:#e9eaee">
    <div id="s04-spin" style="position:absolute;left:200px;top:180px;width:90px;height:90px;border-radius:50%;border:10px solid #c9ccd6;border-top-color:#6b7286"></div>
    <div style="position:absolute;left:30px;right:30px;top:330px">
      <div class="tt"></div><div class="tt" style="width:80%"></div><div class="tt" style="width:90%"></div><div class="tt" style="width:60%"></div>
      <div class="tt"></div><div class="tt" style="width:75%"></div></div>
    <div id="s04-form" style="position:absolute;left:40px;width:560px;top:560px;height:300px;border-radius:18px;background:#fff;border:2px solid #FF4D5E;padding:24px">
      <div style="height:54px;border-radius:10px;background:#eef0f4;margin-bottom:16px"></div><div style="height:54px;border-radius:10px;background:#eef0f4;margin-bottom:16px"></div>
      <div style="height:60px;border-radius:12px;background:#b9bfcc"></div></div>
  </div>
</div>
<div id="s04-c1" class="stampv" style="left:60px;top:640px;font-size:64px">✕ SLOW</div>
<div id="s04-c2" class="stampv" style="left:640px;top:880px;font-size:64px">✕ TINY TEXT</div>
<div id="s04-c3" class="stampv" style="left:120px;top:1230px;font-size:64px">✕ FORM BROKEN</div>
""",
css=r""".tt{height:12px;border-radius:6px;background:#c9ccd6;margin-bottom:10px;width:100%}""",
js=r"""
tl.fromTo("#s04-ph",{opacity:0,y:120,rotation:4},{opacity:1,y:0,rotation:0,duration:.55,ease:"expo.out"},0.0);
tl.fromTo("#s04-spin",{rotation:0},{rotation:1440,duration:5,ease:"none"},0);
tl.fromTo("#s04-c1",{opacity:0,scale:2.2,rotation:-12},{opacity:1,scale:1,rotation:-5,duration:.24,ease:"power4.in"},0.33);
tl.fromTo("#s04-c2",{opacity:0,scale:2.2,rotation:12},{opacity:1,scale:1,rotation:4,duration:.24,ease:"power4.in"},1.33);
tl.fromTo("#s04-c3",{opacity:0,scale:2.2,rotation:-10},{opacity:1,scale:1,rotation:-4,duration:.24,ease:"power4.in"},2.6);
tl.to("#s04-form",{x:220,duration:.4,ease:"power2.in"},3.2);
tl.to("#s04-ph",{x:-10,duration:.05,yoyo:true,repeat:5,ease:"none"},4.45);
""")

S["s05"] = dict(
html=r"""
<div class="vh"><div class="vh1" id="s05-h1">Paisa dekar bulaya</div><div class="vh2" id="s05-h2"><span class="red2">Darwaza band.</span></div></div>
<div id="s05-ad" style="position:absolute;left:110px;top:640px;width:340px;height:240px;border-radius:24px;border:6px solid #4D6BFF;box-shadow:0 0 40px rgba(77,107,255,.8),inset 0 0 30px rgba(77,107,255,.5);display:flex;align-items:center;justify-content:center;font-family:'Anton';font-size:130px;color:#fff;text-shadow:0 0 30px #4D6BFF">AD</div>
<div id="s05-ppl" style="position:absolute;left:140px;top:960px;width:400px;height:120px">__PPL__</div>
<div id="s05-door" style="position:absolute;left:600px;top:560px;width:330px;height:640px;border-radius:24px 24px 0 0;
  background:linear-gradient(90deg,#1a1c22 0%,#6b7286 20%,#e9edf5 42%,#8d95a8 60%,#2a2d36 100%);box-shadow:0 40px 80px rgba(0,0,0,.6)">
  <div style="position:absolute;left:30px;top:30px;right:30px;bottom:0;border-radius:14px 14px 0 0;border:4px solid rgba(0,0,0,.35)"></div>
  <div style="position:absolute;left:250px;top:330px;width:26px;height:26px;border-radius:50%;background:#2a2d36"></div>
  <div id="s05-lock" style="position:absolute;left:105px;top:250px;width:120px;height:140px">
    <div style="position:absolute;left:20px;top:0;width:80px;height:70px;border:14px solid #FF4D5E;border-bottom:none;border-radius:40px 40px 0 0"></div>
    <div style="position:absolute;left:0;top:56px;width:120px;height:86px;border-radius:16px;background:#FF4D5E;box-shadow:0 0 30px rgba(255,77,94,.7)"></div></div>
</div>
<div id="s05-st" class="stampv" style="left:250px;top:1270px">DARWAZA BAND</div>
""".replace("__PPL__", "".join(f'<div class="pp" style="left:{i*90}px"></div>' for i in range(4))),
css=r""".pp{position:absolute;top:0;width:60px;height:110px}
.pp::before{content:"";position:absolute;left:14px;top:0;width:32px;height:32px;border-radius:50%;background:#c9d3ff}
.pp::after{content:"";position:absolute;left:0;top:38px;width:60px;height:70px;border-radius:30px 30px 8px 8px;background:#c9d3ff}""",
js=r"""
tl.fromTo("#s05-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s05-ad",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.4,ease:"back.out(2)"},0.2);
tl.fromTo("#s05-ad",{boxShadow:"0 0 20px rgba(77,107,255,.5)"},{boxShadow:"0 0 70px rgba(77,107,255,1)",duration:.3,yoyo:true,repeat:5},0.6);
tl.fromTo("#s05-ppl .pp",{opacity:0,x:-80},{opacity:1,x:0,duration:.35,stagger:.12,ease:"power2.out"},0.6);
tl.to("#s05-ppl .pp",{x:260,duration:1.4,stagger:.1,ease:"power1.in"},1.4);
tl.fromTo("#s05-door",{opacity:0,x:120},{opacity:1,x:0,duration:.5,ease:"expo.out"},0.5);
tl.fromTo("#s05-lock",{opacity:0,scale:2,y:-60},{opacity:1,scale:1,y:0,duration:.3,ease:"bounce.out"},3.2);
tl.fromTo("#s05-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},2.6);
tl.fromTo("#s05-st",{opacity:0,scale:2.4,rotation:-14},{opacity:1,scale:1,rotation:-5,duration:.26,ease:"power4.in"},3.25);
tl.to("#s05-ppl .pp",{opacity:.25,duration:.3},3.0);
""")

# landing page building inside a white phone (blue flood scene)
S["s06"] = dict(
html=r"""
<div class="vh"><div class="vh1" style="color:#0A0A0F;text-shadow:none">Landing page</div>
  <div id="s06-pills" style="display:flex;justify-content:center;gap:12px;margin-top:18px">
    <span class="pill pi">01 <b>FAST</b></span><span class="pill pi">02 <b>MOBILE</b></span><span class="pill pi">03 <b>RERA</b></span><span class="pill pi">04 <b>WHATSAPP</b></span></div></div>
<div id="s06-ph" class="phone" style="left:280px;top:500px;width:520px;height:1040px">
  <div class="notch"></div>
  <div class="scr">
    <div style="position:absolute;left:0;right:0;top:350px"><div class="sk" style="width:60%"></div><div class="sk"></div><div class="sk" style="width:80%"></div>
      <div class="sk" style="height:120px"></div><div class="sk" style="width:70%"></div><div class="sk" style="height:60px;background:#dfe4f7"></div></div>
    <div id="s06-strip" style="position:absolute;left:0;top:0;width:488px">
      <div class="lp" id="s06-a" style="height:330px;position:relative;overflow:hidden"><img src="assets/photos/t1.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 35%"/>
        <div style="position:absolute;left:0;right:0;bottom:0;padding:18px 22px;background:linear-gradient(180deg,transparent,rgba(0,0,0,.8));color:#fff"><div style="font-weight:800;font-size:30px">Skyline Residency</div><div style="font-size:18px;opacity:.85">2 & 3 BHK · Baner, Pune</div></div>
        <div id="s06-sp" style="position:absolute;right:16px;top:60px;padding:6px 14px;border-radius:999px;background:#22C55E;color:#fff;font-weight:800;font-size:20px">⚡ 1.2s</div></div>
      <div class="lp" id="s06-b" style="padding:18px 22px;background:#f6f7fb"><div class="lk">Highlights</div><div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:8px"><span class="lc">🏊 Pool</span><span class="lc">🏋 Gym</span><span class="lc">🚇 Metro 5 min</span><span class="lc">🌳 Garden</span></div></div>
      <div class="lp" id="s06-c" style="background:#f6f7fb;padding:6px 22px 14px"><div class="lk">Price range</div><div style="font-weight:800;font-size:34px;color:#3D5CFF">₹85L – ₹1.4Cr</div></div>
      <div class="lp" id="s06-d" style="background:#f6f7fb;padding:6px 22px 14px"><div class="lk">RERA</div><div style="font-family:'JetBrains Mono';font-size:22px">P52100XXXXX ✓</div></div>
      <div class="lp" id="s06-e" style="margin:4px 22px 14px;height:150px;border-radius:16px;background:#dfe6f2;position:relative;overflow:hidden">
        <div style="position:absolute;left:-20px;top:60px;width:560px;height:14px;background:#fff;transform:rotate(-8deg)"></div><div style="position:absolute;left:220px;top:-20px;width:14px;height:220px;background:#fff;transform:rotate(12deg)"></div>
        <div style="position:absolute;left:200px;top:40px;font-size:50px">📍</div></div>
      <div class="lp" id="s06-f" style="background:#f6f7fb;padding:0 22px 12px"><div class="lk">Book a site visit</div><div class="lf">Name</div><div class="lf">Phone</div>
        <div style="height:56px;border-radius:12px;background:#3D5CFF;color:#fff;font-weight:700;font-size:24px;display:flex;align-items:center;justify-content:center">Get callback</div></div>
      <div class="lp" id="s06-g" style="margin:4px 22px 20px;height:64px;border-radius:999px;background:#25D366;color:#fff;font-weight:800;font-size:26px;display:flex;align-items:center;justify-content:center">💬 WhatsApp us</div>
    </div>
  </div>
</div>
""",
css=r""".pi{border-color:#0A0A0F;color:#0A0A0F;font-size:20px}.pi b{color:inherit}
.sk{height:22px;border-radius:8px;background:#e6e9f1;margin:14px 22px}
.lk{font-family:'JetBrains Mono';font-size:16px;letter-spacing:.12em;text-transform:uppercase;color:#6B7085}
.lc{padding:6px 12px;border-radius:999px;background:#eef1f8;font-size:19px;font-weight:600}
.lf{height:50px;border-radius:10px;background:#eef1f8;margin:8px 0;padding:12px 14px;font-size:20px;color:#8a90a3}""",
js=r"""
tl.fromTo("#s06-pills .pill",{opacity:.75},{opacity:.75,duration:.01},0);
tl.fromTo("#s06-ph",{opacity:0,y:200},{opacity:1,y:0,duration:.6,ease:"expo.out"},0.05);
tl.fromTo("#s06-a",{opacity:0,scale:.8},{opacity:1,scale:1,duration:.4,ease:"back.out(1.6)"},0.5);
tl.fromTo("#s06-sp",{opacity:0,scale:.3},{opacity:1,scale:1,duration:.3,ease:"back.out(3)"},1.5);
tl.to("#s06-pills .pill:nth-child(1)",{opacity:1,background:"#0A0A0F",color:"#fff",duration:.15},1.5);
tl.to("#s06-pills .pill:nth-child(2)",{opacity:1,background:"#0A0A0F",color:"#fff",duration:.15},2.1);
tl.fromTo("#s06-b",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"back.out(1.6)"},5.2);
tl.fromTo("#s06-c",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"back.out(1.6)"},6.05);
tl.fromTo("#s06-d",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"back.out(1.6)"},6.85);
tl.to("#s06-pills .pill:nth-child(3)",{opacity:1,background:"#0A0A0F",color:"#fff",duration:.15},6.85);
tl.fromTo("#s06-e",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"back.out(1.6)"},7.85);
tl.fromTo("#s06-f",{opacity:0,y:40},{opacity:1,y:0,duration:.35,ease:"back.out(1.6)"},9.1);
tl.fromTo("#s06-strip",{y:0},{y:-300,duration:1.0,ease:"power2.inOut"},8.5);
tl.fromTo("#s06-g",{opacity:0,y:40,scale:.8},{opacity:1,y:0,scale:1,duration:.4,ease:"back.out(2)"},10.15);
tl.to("#s06-pills .pill:nth-child(4)",{opacity:1,background:"#0A0A0F",color:"#fff",duration:.15},10.15);
tl.to("#s06-strip",{y:-460,duration:.6,ease:"power2.inOut"},10.1);
""")

# local anchors: website 0.34, Comment 1.78, WEBSITE 2.34, free check 3.3, Follow 4.98, AcrossMedia 5.3, tips 6.98
S["s07"] = dict(
html=r"""
<div id="s07-logo" style="position:absolute;left:390px;top:170px;width:300px;height:300px">__LOGO__</div>
<div id="s07-brand" class="mono" style="position:absolute;left:0;width:1080px;top:470px;text-align:center;font-size:28px;color:#c9cfdc">AcrossMedia</div>
<div id="s07-c" style="position:absolute;left:0;width:1080px;top:600px;text-align:center;font-family:'Anton';font-size:210px;line-height:1;color:#fff">COMMENT</div>
<div id="s07-k" style="position:absolute;left:190px;width:700px;top:830px;height:220px;background:#4D6BFF;box-shadow:0 0 60px rgba(77,107,255,.6);display:flex;align-items:center;justify-content:center;font-family:'Anton';font-size:190px;color:#fff">WEBSITE</div>
<div id="s07-in" style="position:absolute;left:190px;width:700px;top:1110px;height:84px;border-radius:42px;border:2px solid #4D6BFF;background:rgba(255,255,255,.04)">
  <span id="s07-typ" style="position:absolute;left:34px;top:20px;font-weight:700;font-size:32px;color:#fff"></span>
  <span id="s07-ph" style="position:absolute;left:34px;top:22px;font-size:30px;color:#8a90a3">Add a comment...</span>
  <span style="position:absolute;right:10px;top:10px;width:64px;height:64px;border-radius:50%;background:#4D6BFF;display:flex;align-items:center;justify-content:center;font-size:28px">➤</span></div>
<div id="s07-f" style="position:absolute;left:400px;width:280px;top:1230px;height:66px;border-radius:999px;background:#4D6BFF;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:28px"><span id="s07-fl">Follow</span></div>
<div id="s07-sub" class="mono" style="position:absolute;left:0;width:1080px;top:1330px;text-align:center;font-size:24px;color:#c9cfdc">— Free speed check DM mein</div>
""".replace("__LOGO__", V.logo(300, 30, 22, "e")),
js=r"""
tl.fromTo("#s07-logo",{opacity:0,scale:.5,rotation:-25},{opacity:1,scale:1,rotation:0,duration:.6,ease:"back.out(1.6)"},0.05);
tl.fromTo("#s07-brand",{opacity:0,y:20},{opacity:1,y:0,duration:.35},0.3);
tl.fromTo("#s07-c",{opacity:0,y:60,scale:1.1},{opacity:1,y:0,scale:1,duration:.4,ease:"expo.out"},1.7);
tl.fromTo("#s07-k",{opacity:0,scaleX:0},{opacity:1,scaleX:1,duration:.35,ease:"expo.out"},2.3);
tl.fromTo("#s07-in",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},2.0);
tl.set("#s07-ph",{opacity:0},2.4);
const w="WEBSITE"; for(let i=1;i<=w.length;i++){ tl.set("#s07-typ",{textContent:w.slice(0,i)},2.4+i*0.08); }
tl.set("#s07-typ",{textContent:""},0);
tl.fromTo("#s07-sub",{opacity:0},{opacity:1,duration:.3},3.3);
tl.fromTo("#s07-f",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.35,ease:"back.out(2.4)"},4.9);
tl.set("#s07-fl",{textContent:"Follow"},0);
tl.set("#s07-fl",{textContent:"Following ✓"},5.5);
tl.fromTo("#s07-f",{scale:1},{scale:.9,duration:.08,yoyo:true,repeat:1},5.42);
tl.to("#s07-logo",{rotation:8,duration:2,ease:"sine.inOut"},1.0);
""")

CUES = [
    ("impact", 2.76, .5), ("tick", 3.1, .4), ("tick", 3.6, .4), ("tick", 4.1, .4), ("error", 4.3, .55),
    ("whoosh", 4.86, .45), ("whoosh2", 5.4, .35), ("impact", 5.98, .6),
    ("whoosh3", 7.1, .4), ("pop", 7.92, .4), ("click", 9.56, .65), ("whoosh2", 9.85, .35), ("pop2", 10.12, .4),
    ("whoosh", 11.55, .4), ("impact", 11.9, .5), ("impact", 12.9, .5), ("impact", 14.17, .5),
    ("whoosh3", 16.75, .4), ("pop2", 17.0, .4), ("impact", 19.97, .65),
    ("riser", 20.95, .4), ("glitch", 20.95, .3), ("pop", 21.5, .4), ("ding", 22.45, .45), ("pop", 26.17, .35), ("pop", 27.02, .35),
    ("pop", 27.82, .35), ("pop", 28.82, .35), ("pop", 30.07, .35), ("ding", 31.12, .45),
    ("whoosh", 32.3, .45), ("impact", 34.02, .55), ("typing", 34.7, .3), ("click", 37.75, .65), ("pop2", 37.82, .4),
]

V.build(ROOT, "VOLT/04", TOTAL, SCENES, S, CUES, FLOODS)
