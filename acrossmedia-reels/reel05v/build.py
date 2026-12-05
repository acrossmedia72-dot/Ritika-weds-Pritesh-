#!/usr/bin/env python3
"""Reel 05 (VOLT theme): "50 ghar design kiye... par page pe sirf final photos?" — keyword DESIGN."""
import os, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ROOT))
import volt as V

TOTAL = 57.6
SCENES = [
    ("s01", 0.00, 5.40),
    ("s02", 5.40, 11.30),
    ("s03", 11.30, 15.46),
    ("s04", 15.46, 20.52),
    ("s05", 20.52, 24.18),
    ("s06", 24.18, 40.75),
    ("s07", 40.75, 47.78),
    ("s08", 47.78, TOTAL),
]
FLOODS = [(20.52, 40.75)]

S = {}

S["s01"] = dict(
html=r"""
<div class="vh"><div class="vh1">50 ghar design</div><div class="vh2" id="s01-h2">Sirf <span class="red2">final photo?</span></div></div>
<div id="s01-card" class="panel" style="left:140px;top:520px;width:440px;height:600px;overflow:hidden;transform-origin:50% 50%">
  <img src="assets/photos/l1.jpg" style="width:100%;height:100%;object-fit:cover"/>
  <div style="position:absolute;left:18px;top:18px;padding:6px 14px;border-radius:8px;background:rgba(0,0,0,.6);font-family:'JetBrains Mono';font-size:18px;letter-spacing:.12em">FINAL PHOTO</div>
</div>
<div id="s01-n" style="position:absolute;left:600px;top:520px;width:420px;text-align:center">
  <div class="big" style="font-size:300px" id="s01-c">0</div>
  <div class="mono" style="font-size:24px;color:#c9cfdc;margin-top:-10px">Homes designed</div></div>
<div id="s01-pills" style="position:absolute;left:600px;top:1010px;width:420px;display:flex;flex-wrap:wrap;justify-content:center;gap:12px">
  <span class="pill">SITE <b>✓</b></span><span class="pill">DESIGN <b>✓</b></span><span class="pill">CONTENT <b style="color:#FF4D5E">✕</b></span></div>
""",
js=r"""
tl.fromTo("#s01-h2",{opacity:1},{opacity:1,duration:.01},0);
tl.fromTo("#s01-card",{opacity:1,rotation:-6,scale:.96},{rotation:-3,scale:1,duration:1.2,ease:"expo.out"},0);
for(let i=0;i<=25;i++){ tl.set("#s01-c",{textContent:String(i*2)},0.15+i*0.05); }
tl.set("#s01-c",{textContent:"0"},0);
tl.fromTo("#s01-pills .pill",{opacity:0,y:20},{opacity:1,y:0,duration:.3,stagger:.25,ease:"back.out(2)"},1.6);
tl.fromTo("#s01-card",{boxShadow:"0 0 0 0px #FF4D5E"},{boxShadow:"0 0 0 8px #FF4D5E",duration:.2,yoyo:true,repeat:3},4.1);
""")

rows = [("09:00", "Site visit — Baner", "#4D6BFF"), ("12:00", "Vendor meeting", "#4D6BFF"), ("14:00", "Client call", "#4D6BFF"),
        ("16:00", "Site visit — Wakad", "#4D6BFF"), ("19:00", "Content shoot", "#FF4D5E")]
plan = "".join(f'<div class="pr" id="s02-r{i}"><span class="mono" style="font-size:22px;color:#9aa1b3;width:110px">{t}</span>'
               f'<span class="pb" style="border-left:6px solid {c}">{n}</span></div>' for i, (t, n, c) in enumerate(rows))
S["s02"] = dict(
html=r"""
<div class="vh"><div class="vh1" id="s02-h1">Kaam site pe</div><div class="vh2" id="s02-h2"><span class="red2">Content ka time nahi</span></div></div>
<div id="s02-p" class="panel" style="left:150px;top:520px;width:780px;height:720px;padding:40px">
  <div class="mono" style="font-size:22px;color:#9DB0FF">Designer's day</div>
  <div style="margin-top:20px">__PLAN__</div>
</div>
<div id="s02-x" class="stampv" style="left:560px;top:1060px;font-size:72px">✕ SKIPPED</div>
""".replace("__PLAN__", plan),
css=r""".pr{display:flex;align-items:center;gap:20px;margin-top:22px}
.pb{flex:1;height:96px;border-radius:16px;background:rgba(255,255,255,.06);display:flex;align-items:center;padding-left:24px;font-weight:700;font-size:32px}""",
js=r"""
tl.fromTo("#s02-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s02-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},4.3);
tl.fromTo("#s02-p",{opacity:0,y:80},{opacity:1,y:0,duration:.5,ease:"expo.out"},0.1);
tl.fromTo(".pr",{opacity:0,x:-60},{opacity:1,x:0,duration:.3,stagger:.45,ease:"power3.out"},0.6);
tl.to("#s02-r4 .pb",{opacity:.4,textDecoration:"line-through",duration:.2},4.4);
tl.fromTo("#s02-x",{opacity:0,scale:2.4,rotation:-14},{opacity:1,scale:1,rotation:-6,duration:.26,ease:"power4.in"},4.5);
""")

months = "".join(f'<div class="mo" id="s03-m{i}"><div class="mf"></div><span>M{i+1}</span></div>' for i in range(6))
S["s03"] = dict(
html=r"""
<div class="vh"><div class="vh1">6 mahine project</div><div class="vh2" id="s03-h2"><span class="red2">Page chup.</span></div></div>
<div id="s03-bar" class="panel" style="left:110px;top:540px;width:860px;height:300px;padding:40px">
  <div class="mono" style="font-size:22px;color:#9DB0FF">Project timeline</div>
  <div style="display:flex;gap:12px;margin-top:30px">__M__</div></div>
<div id="s03-ig" class="panel" style="left:230px;top:900px;width:620px;height:300px;padding:34px;display:flex;align-items:center;gap:30px">
  <div style="width:130px;height:130px;border-radius:50%;border:4px solid #3a3d4a;display:flex;align-items:center;justify-content:center;font-size:60px;opacity:.6">👻</div>
  <div><div style="font-weight:700;font-size:32px">studio.design</div><div class="mono" style="font-size:22px;color:#FF4D5E;margin-top:10px">Last post · <span id="s03-d">30</span> days ago</div></div></div>
""".replace("__M__", months),
css=r""".mo{flex:1;text-align:center}.mo .mf{height:40px;border-radius:10px;background:rgba(255,255,255,.08);position:relative;overflow:hidden}
.mo .mf::after{content:"";position:absolute;inset:0;background:#4D6BFF;transform:scaleX(var(--f,0));transform-origin:0 50%}
.mo span{display:block;margin-top:10px;font-family:'JetBrains Mono';font-size:20px;color:#9aa1b3}""",
js=r"""
tl.fromTo("#s03-bar",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"expo.out"},0.05);
for(let i=0;i<6;i++){ tl.fromTo("#s03-m"+i+" .mf",{"--f":0},{"--f":1,duration:.32,ease:"none"},0.5+i*0.3); }
tl.fromTo("#s03-ig",{opacity:0,y:60},{opacity:1,y:0,duration:.45,ease:"expo.out"},1.6);
[30,60,90,120,150,180].forEach((v,i)=>tl.set("#s03-d",{textContent:String(v)},1.9+i*0.25));
tl.set("#s03-d",{textContent:"30"},0);
tl.fromTo("#s03-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},3.4);
""")

S["s04"] = dict(
html=r"""
<div class="vh"><div class="vh1">Pinterest photo</div><div class="vh2" id="s04-h2">"Par <span class="red2">budget</span> mein"</div></div>
<div id="s04-pin" class="panel" style="left:150px;top:540px;width:460px;height:640px;overflow:hidden">
  <img src="assets/photos/l3.jpg" style="width:100%;height:520px;object-fit:cover"/>
  <div style="padding:18px 22px;font-weight:700;font-size:26px">Luxury terrace lounge ✨</div>
  <div style="position:absolute;right:18px;top:18px;width:64px;height:64px;border-radius:50%;background:#E60023;display:flex;align-items:center;justify-content:center;font-family:'Anton';font-size:40px">P</div></div>
<div id="s04-b1" class="bub" style="left:500px;top:820px">Bilkul aisa chahiye 😍</div>
<div id="s04-b2" class="bub" style="left:540px;top:960px">...par budget mein 😅</div>
<div id="s04-st" class="stampv" style="left:560px;top:1120px">BUDGET?</div>
""",
css=r""".bub{position:absolute;padding:22px 30px;border-radius:30px 30px 30px 8px;background:#fff;color:#0A0A0F;font-weight:700;font-size:36px;white-space:nowrap;box-shadow:0 20px 40px rgba(0,0,0,.5)}""",
js=r"""
tl.fromTo("#s04-pin",{opacity:0,y:80,rotation:-6},{opacity:1,y:0,rotation:-3,duration:.5,ease:"expo.out"},0.05);
tl.fromTo("#s04-b1",{opacity:0,scale:.5,transformOrigin:"0% 100%"},{opacity:1,scale:1,duration:.3,ease:"back.out(2.2)"},2.55);
tl.fromTo("#s04-b2",{opacity:0,scale:.5,transformOrigin:"0% 100%"},{opacity:1,scale:1,duration:.3,ease:"back.out(2.2)"},3.75);
tl.fromTo("#s04-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},3.8);
tl.fromTo("#s04-st",{opacity:0,scale:2.4,rotation:-14},{opacity:1,scale:1,rotation:-6,duration:.26,ease:"power4.in"},4.3);
""")

S["s05"] = dict(
html=r"""
<div id="s05-k" class="mono" style="position:absolute;left:0;width:1080px;top:300px;text-align:center;font-size:30px;color:#fff">Ab socho...</div>
<div id="s05-logo" style="position:absolute;left:340px;top:440px;width:400px;height:400px">__LOGO__</div>
<div id="s05-w" style="position:absolute;left:0;width:1080px;top:870px;text-align:center;font-family:'Anton';font-size:150px;line-height:1;color:#fff">ACROSSMEDIA</div>
<div id="s05-q" style="position:absolute;left:0;width:1080px;top:1040px;text-align:center;font-family:'Anton';font-size:84px;line-height:1;color:#0A0A0F">AAPKA PAGE HANDLE KARE?</div>
""".replace("__LOGO__", V.logo(400, 30, 22, "f").replace('stroke="#4D6BFF"', 'stroke="#0A0A0F"')),
js=r"""
tl.fromTo("#s05-k",{opacity:0,y:20},{opacity:1,y:0,duration:.3},0.1);
tl.fromTo("#s05-logo",{opacity:0,scale:.4,rotation:-25},{opacity:1,scale:1,rotation:0,duration:.6,ease:"back.out(1.7)"},0.6);
tl.fromTo("#s05-w",{opacity:0,y:60,scale:1.15},{opacity:1,y:0,scale:1,duration:.45,ease:"expo.out"},1.4);
tl.fromTo("#s05-q",{opacity:0,y:40},{opacity:1,y:0,duration:.4,ease:"expo.out"},2.2);
tl.to("#s05-logo",{y:-14,rotation:6,duration:1.6,ease:"sine.inOut"},1.8);
""")

eps = "".join(f'<div class="ep" id="s06-e{i}">' + (f'<img src="assets/photos/l1.jpg"/>' if i == 5 else f'<div class="eg" style="opacity:{1-i*0.15}"></div>') +
              f'<span>EP {i+1}</span></div>' for i in range(6))
S["s06"] = dict(
html=r"""
<div class="vh"><div class="vh1" style="color:#0A0A0F;text-shadow:none">Project series</div>
  <div id="s06-pills" style="display:flex;justify-content:center;gap:10px;margin-top:18px">
    <span class="pill pi">01 <b>JOURNEY</b></span><span class="pill pi">02 <b>BEFORE/AFTER</b></span><span class="pill pi">03 <b>TIPS</b></span><span class="pill pi">04 <b>BUDGET</b></span><span class="pill pi">05 <b>CLIENT</b></span></div></div>
<div id="s06-ph" class="phone" style="left:280px;top:500px;width:520px;height:1040px">
  <div class="notch"></div>
  <div class="scr">
    <div class="sc" id="s06-a" style="padding:90px 24px 0">
      <div class="lk">Journey · khaali flat → dream home</div>
      <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:16px">__EPS__</div>
      <div id="s06-sr" style="margin-top:18px;padding:14px 18px;border-radius:14px;background:#0A0A0F;color:#fff;font-weight:700;font-size:22px">▶ Series: The Baner Home</div></div>
    <div class="sc" id="s06-b" style="padding:90px 0 0">
      <div class="lk" style="padding:0 24px">Before / After</div>
      <div style="position:relative;margin:16px 24px 0;height:560px;border-radius:18px;overflow:hidden">
        <img src="assets/photos/l2.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"/>
        <div id="s06-bf" style="position:absolute;left:0;top:0;bottom:0;width:100%;overflow:hidden">
          <div style="position:absolute;left:0;top:0;width:440px;height:560px;background:linear-gradient(180deg,#d9d6cf 0%,#cfcac1 62%,#a89f91 62%,#9d9485 100%)">
            <div style="position:absolute;left:120px;top:90px;width:200px;height:220px;border:8px solid #f1efe9;background:#bcd0e4"></div>
            <div style="position:absolute;left:30px;top:30px;padding:6px 12px;border-radius:8px;background:rgba(0,0,0,.6);color:#fff;font-family:'JetBrains Mono';font-size:16px">BEFORE</div></div></div>
        <div id="s06-ln" style="position:absolute;top:0;bottom:0;left:0;width:6px;background:#fff;box-shadow:0 0 20px rgba(0,0,0,.4)"></div>
        <div style="position:absolute;right:16px;top:16px;padding:6px 12px;border-radius:8px;background:#4D6BFF;color:#fff;font-family:'JetBrains Mono';font-size:16px">AFTER</div></div>
      <div style="margin:16px 24px;display:flex;gap:16px;font-size:24px;color:#6B7085"><span>♡ 2.1k</span><span>↗ 840 shares</span></div></div>
    <div class="sc" id="s06-c" style="padding:90px 24px 0">
      <div class="lk">Designer tip #12</div>
      <div style="margin-top:14px;font-family:'Anton';font-size:58px;line-height:1.05;color:#0A0A0F">CHHOTE FLAT KO BADA KAISE DIKHAYEIN</div>
      <div class="tp">1 · Light colours on walls</div><div class="tp">2 · Mirrors opposite windows</div><div class="tp">3 · Legged furniture</div><div class="tp">4 · Hidden storage</div></div>
    <div class="sc" id="s06-d" style="padding:90px 24px 0">
      <div class="lk">Budget breakdown · 2 BHK</div>
      <div style="margin-top:10px;font-family:'Anton';font-size:70px;color:#3D5CFF">₹12 LAKH</div>
      <div class="bd"><span>Furniture</span><div><i style="--w:.4"></i></div><b>40%</b></div>
      <div class="bd"><span>Kitchen</span><div><i style="--w:.25"></i></div><b>25%</b></div>
      <div class="bd"><span>Lighting</span><div><i style="--w:.15"></i></div><b>15%</b></div>
      <div class="bd"><span>Decor</span><div><i style="--w:.2"></i></div><b>20%</b></div>
      <div style="display:flex;justify-content:center;gap:8px;margin-top:20px"><span class="dt on"></span><span class="dt"></span><span class="dt"></span></div></div>
    <div class="sc" id="s06-e" style="padding:90px 24px 0">
      <div class="lk">Client walkthrough</div>
      <div style="position:relative;margin-top:16px;height:600px;border-radius:18px;overflow:hidden"><img src="assets/photos/l2.jpg" style="width:100%;height:100%;object-fit:cover;object-position:50% 20%"/>
        <div style="position:absolute;left:180px;top:250px;width:100px;height:100px;border-radius:50%;background:rgba(0,0,0,.55);color:#fff;font-size:44px;display:flex;align-items:center;justify-content:center">▶</div>
        <div style="position:absolute;left:0;right:0;bottom:0;padding:18px;background:linear-gradient(180deg,transparent,rgba(0,0,0,.8));color:#fff;font-weight:700;font-size:24px">"Bilkul waisa bana jaisa socha tha"<div style="font-weight:400;font-size:18px;opacity:.8;margin-top:4px">— Mehra family, Baner</div></div></div></div>
  </div>
</div>
""".replace("__EPS__", eps),
css=r""".pi{border-color:#0A0A0F;color:#0A0A0F;font-size:17px;padding:6px 12px}.pi b{color:inherit}
.sc{position:absolute;inset:0;opacity:0}
.lk{font-family:'JetBrains Mono';font-size:17px;letter-spacing:.12em;text-transform:uppercase;color:#6B7085}
.ep{position:relative;height:200px;border-radius:12px;overflow:hidden;background:#e4e1da}
.ep img{width:100%;height:100%;object-fit:cover}.ep .eg{position:absolute;inset:0;background:repeating-linear-gradient(45deg,#cfcac1 0 12px,#ddd9d1 12px 24px)}
.ep span{position:absolute;left:8px;bottom:8px;padding:2px 8px;border-radius:6px;background:rgba(0,0,0,.65);color:#fff;font-family:'JetBrains Mono';font-size:14px}
.tp{margin-top:16px;padding:18px 20px;border-radius:14px;background:#eef1f8;font-weight:700;font-size:26px;color:#0A0A0F}
.bd{display:flex;align-items:center;gap:14px;margin-top:22px;font-size:24px;color:#0A0A0F}.bd span{width:130px;font-weight:600}
.bd div{flex:1;height:26px;border-radius:13px;background:#eef1f8;overflow:hidden}.bd i{display:block;height:100%;width:100%;background:#3D5CFF;transform-origin:0 50%}
.bd b{width:70px;text-align:right}
.dt{width:12px;height:12px;border-radius:50%;background:#d5dbea}.dt.on{background:#3D5CFF}""",
js=r"""
tl.fromTo("#s06-pills .pill",{opacity:.75},{opacity:.75,duration:.01},0);
tl.fromTo("#s06-ph",{opacity:0,y:200},{opacity:1,y:0,duration:.6,ease:"expo.out"},0.0);
const on=(n,t)=>tl.to("#s06-pills .pill:nth-child("+n+")",{opacity:1,background:"#0A0A0F",color:"#fff",duration:.15},t);
const show=(id,t,prev)=>{ if(prev) tl.to(prev,{opacity:0,x:-60,duration:.25,ease:"power2.in"},t-0.05); tl.fromTo(id,{opacity:0,x:60},{opacity:1,x:0,duration:.3,ease:"power3.out"},t); };
show("#s06-a",0.5); on(1,0.75);
tl.fromTo("#s06-a .ep",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.25,stagger:.28,ease:"back.out(2)"},1.3);
tl.fromTo("#s06-sr",{opacity:0,y:20},{opacity:1,y:0,duration:.3,ease:"back.out(2)"},3.3);
show("#s06-b",4.6,"#s06-a"); on(2,4.6);
tl.fromTo("#s06-bf",{clipPath:"inset(0 0% 0 0)"},{clipPath:"inset(0 100% 0 0)",duration:1.4,ease:"power2.inOut"},5.1);
tl.fromTo("#s06-ln",{x:434},{x:0,duration:1.4,ease:"power2.inOut"},5.1);
show("#s06-c",7.4,"#s06-b"); on(3,7.4);
tl.fromTo("#s06-c .tp",{opacity:0,x:40},{opacity:1,x:0,duration:.25,stagger:.35,ease:"power2.out"},8.4);
show("#s06-d",10.75,"#s06-c"); on(4,10.75);
tl.fromTo("#s06-d .bd i",{scaleX:0},{scaleX:(i)=>[.4,.25,.15,.2][i],duration:.5,stagger:.15,ease:"power2.out"},11.2);
show("#s06-e",14.6,"#s06-d"); on(5,14.6);
""")

tiles = "".join(f'<div class="ct" id="s07-t{i}"></div>' for i in range(30))
S["s07"] = dict(
html=r"""
<div class="vh"><div class="vh1" id="s07-h1">1 project =</div><div class="vh2" id="s07-h2">30 din content</div></div>
<div id="s07-cal" class="panel" style="left:150px;top:540px;width:780px;height:560px;padding:34px">
  <div class="mono" style="font-size:22px;color:#9DB0FF">Content calendar · 30 days</div>
  <div style="display:grid;grid-template-columns:repeat(6,1fr);gap:12px;margin-top:22px">__T__</div></div>
<div id="s07-s" class="pill" style="position:absolute;left:180px;top:1160px;font-size:34px;padding:16px 30px;background:#4D6BFF;color:#fff">STYLE <b style="color:#fff">✓</b></div>
<div id="s07-d" class="pill" style="position:absolute;left:600px;top:1160px;font-size:34px;padding:16px 30px;border-color:#FF4D5E;color:#FF4D5E;text-decoration:line-through">DISCOUNT</div>
""".replace("__T__", tiles),
css=r""".ct{height:72px;border-radius:12px;background:rgba(255,255,255,.06)}""",
js=r"""
tl.fromTo("#s07-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.3);
tl.fromTo("#s07-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},1.85);
tl.fromTo("#s07-cal",{opacity:0,y:70},{opacity:1,y:0,duration:.45,ease:"expo.out"},0.1);
tl.to("#s07-cal .ct",{background:"#4D6BFF",boxShadow:"0 0 18px rgba(77,107,255,.6)",duration:.12,stagger:.045,ease:"power1.out"},1.9);
tl.fromTo("#s07-s",{opacity:0,scale:.5},{opacity:1,scale:1,duration:.35,ease:"back.out(2.4)"},4.35);
tl.fromTo("#s07-d",{opacity:0,scale:.5},{opacity:1,scale:1,duration:.35,ease:"back.out(2.4)"},5.85);
""")

S["s08"] = dict(
html=r"""
<div id="s08-logo" style="position:absolute;left:390px;top:170px;width:300px;height:300px">__LOGO__</div>
<div class="mono" style="position:absolute;left:0;width:1080px;top:470px;text-align:center;font-size:28px;color:#c9cfdc">AcrossMedia</div>
<div id="s08-c" style="position:absolute;left:0;width:1080px;top:600px;text-align:center;font-family:'Anton';font-size:210px;line-height:1;color:#fff">COMMENT</div>
<div id="s08-k" style="position:absolute;left:230px;width:620px;top:830px;height:220px;background:#4D6BFF;box-shadow:0 0 60px rgba(77,107,255,.6);display:flex;align-items:center;justify-content:center;font-family:'Anton';font-size:190px;color:#fff">DESIGN</div>
<div id="s08-in" style="position:absolute;left:190px;width:700px;top:1110px;height:84px;border-radius:42px;border:2px solid #4D6BFF;background:rgba(255,255,255,.04)">
  <span id="s08-typ" style="position:absolute;left:34px;top:20px;font-weight:700;font-size:32px;color:#fff"></span>
  <span id="s08-ph" style="position:absolute;left:34px;top:22px;font-size:30px;color:#8a90a3">Add a comment...</span>
  <span style="position:absolute;right:10px;top:10px;width:64px;height:64px;border-radius:50%;background:#4D6BFF;display:flex;align-items:center;justify-content:center;font-size:28px">➤</span></div>
<div id="s08-f" style="position:absolute;left:400px;width:280px;top:1230px;height:66px;border-radius:999px;background:#4D6BFF;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:28px"><span id="s08-fl">Follow</span></div>
<div class="mono" id="s08-sub" style="position:absolute;left:0;width:1080px;top:1330px;text-align:center;font-size:24px;color:#c9cfdc">— Free page audit DM mein</div>
""".replace("__LOGO__", V.logo(300, 30, 22, "g")),
js=r"""
tl.fromTo("#s08-logo",{opacity:0,scale:.5,rotation:-25},{opacity:1,scale:1,rotation:0,duration:.6,ease:"back.out(1.6)"},0.05);
tl.fromTo("#s08-c",{opacity:0,y:60,scale:1.1},{opacity:1,y:0,scale:1,duration:.4,ease:"expo.out"},2.0);
tl.fromTo("#s08-k",{opacity:0,scaleX:0},{opacity:1,scaleX:1,duration:.35,ease:"expo.out"},2.6);
tl.fromTo("#s08-in",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},2.3);
tl.set("#s08-ph",{opacity:0},2.65);
const w="DESIGN"; for(let i=1;i<=w.length;i++){ tl.set("#s08-typ",{textContent:w.slice(0,i)},2.65+i*0.08); }
tl.set("#s08-typ",{textContent:""},0);
tl.fromTo("#s08-sub",{opacity:0},{opacity:1,duration:.3},0.8);
tl.fromTo("#s08-f",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.35,ease:"back.out(2.4)"},3.5);
tl.set("#s08-fl",{textContent:"Follow"},0);
tl.set("#s08-fl",{textContent:"Following ✓"},4.1);
tl.fromTo("#s08-f",{scale:1},{scale:.9,duration:.08,yoyo:true,repeat:1},4.02);
tl.to("#s08-logo",{rotation:8,duration:2,ease:"sine.inOut"},1.0);
""")

CUES = [
    ("pop3", 0.6, .3), ("pop", 1.62, .35), ("pop", 1.87, .35), ("error", 2.12, .5), ("impact", 4.16, .55),
    ("whoosh", 5.4, .45), ("pop3", 6.0, .3), ("pop3", 6.45, .3), ("pop3", 6.9, .3), ("pop3", 7.35, .3), ("pop3", 7.8, .3), ("impact", 9.92, .55),
    ("whoosh3", 11.3, .4), ("tick", 11.85, .35), ("tick", 12.45, .35), ("tick", 13.05, .35), ("impact", 14.72, .55),
    ("whoosh", 15.46, .45), ("pop", 15.6, .35), ("pop2", 18.02, .4), ("pop2", 19.22, .4), ("impact", 19.77, .6),
    ("riser", 20.52, .4), ("impact", 21.96, .65),
    ("whoosh2", 24.18, .4), ("pop", 24.7, .35), ("pop3", 25.5, .3), ("pop3", 25.8, .3), ("pop3", 26.1, .3), ("pop3", 26.4, .3), ("pop3", 26.7, .3),
    ("whoosh2", 28.78, .4), ("whoosh3", 29.3, .35), ("whoosh2", 31.58, .4), ("pop", 32.6, .3), ("pop", 32.95, .3), ("pop", 33.3, .3), ("pop", 33.65, .3),
    ("whoosh2", 34.93, .4), ("pop2", 35.4, .35), ("whoosh2", 38.78, .4), ("ding", 39.3, .4),
    ("whoosh", 40.75, .45), ("typing", 42.65, .25), ("ding", 45.12, .45), ("error", 46.64, .5),
    ("whoosh", 47.78, .45), ("impact", 49.85, .55), ("typing", 50.45, .3), ("click", 51.8, .65), ("pop2", 51.88, .4),
]

V.build(ROOT, "VOLT/05", TOTAL, SCENES, S, CUES, FLOODS)
