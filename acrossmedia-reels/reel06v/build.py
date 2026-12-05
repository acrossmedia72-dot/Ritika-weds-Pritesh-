#!/usr/bin/env python3
"""Reel 06 (VOLT theme): "Developers Instagram pe ye 3 galtiyan karte hain" — comment a number (1, 2 or 3)."""
import os, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ROOT))
import volt as V

TOTAL = 51.3
SCENES = [
    ("s01", 0.00, 6.50),
    ("s02", 6.50, 15.62),
    ("s03", 15.62, 28.68),
    ("s04", 28.68, 39.25),
    ("s05", 39.25, 44.98),
    ("s06", 44.98, TOTAL),
]
FLOODS = [(39.25, 44.98)]

CSS_COMMON = r"""
.tile{position:absolute;width:250px;height:300px;border-radius:30px;display:flex;align-items:center;justify-content:center;
  background:linear-gradient(150deg,#2b2e38 0%,#6b7286 30%,#e9edf5 48%,#8d95a8 62%,#20232b 100%);box-shadow:0 30px 70px rgba(0,0,0,.6),inset 0 0 0 3px rgba(255,255,255,.2)}
.tile b{font-family:'Anton';font-size:220px;line-height:1;color:#0A0A0F;text-shadow:0 2px 0 rgba(255,255,255,.4)}
.tile i{position:absolute;right:-20px;top:-20px;width:84px;height:84px;border-radius:50%;background:#FF4D5E;color:#fff;font-style:normal;font-weight:800;font-size:46px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 30px rgba(255,77,94,.7)}
.gx{position:absolute;left:60px;top:440px;display:flex;align-items:center;gap:18px}
.gx .bx{width:120px;height:120px;border-radius:24px;background:#FF4D5E;display:flex;align-items:center;justify-content:center;font-family:'Anton';font-size:90px;color:#fff;box-shadow:0 0 40px rgba(255,77,94,.6)}
.gx .ok{position:absolute;left:0;top:0;width:120px;height:120px;border-radius:24px;background:#22C55E;display:flex;align-items:center;justify-content:center;font-size:80px;color:#fff;opacity:0;box-shadow:0 0 40px rgba(34,197,94,.7)}
.gx .lb{font-family:'JetBrains Mono';font-size:26px;letter-spacing:.14em;color:#c9cfdc}
.fixc{position:absolute;left:150px;width:780px;height:120px;border-radius:24px;background:rgba(34,197,94,.12);border:2px solid #22C55E;display:flex;align-items:center;gap:22px;padding:0 30px;font-weight:700;font-size:38px}
.fixc span{width:64px;height:64px;border-radius:50%;background:#22C55E;display:flex;align-items:center;justify-content:center;font-size:34px;flex:none}
"""

def gx(sid, n, label):
    return (f'<div class="gx" id="{sid}-gx"><div style="position:relative"><div class="bx">{n}</div><div class="ok" id="{sid}-ok">✓</div></div>'
            f'<div class="lb">GALTI {n:02d} / 03<br/><span style="color:#fff;font-size:30px">{label}</span></div></div>')

S = {}

S["s01"] = dict(
html=r"""
<div class="vh"><div class="vh1">Developers ki</div><div class="vh2" id="s01-h2">3 galtiyan</div></div>
<div class="tile" id="s01-t1" style="left:60px;top:640px"><b>1</b><i>✕</i></div>
<div class="tile" id="s01-t2" style="left:415px;top:640px"><b>2</b><i>✕</i></div>
<div class="tile" id="s01-t3" style="left:770px;top:640px"><b>3</b><i>✕</i></div>
<div id="s01-tag" class="stampv" style="left:530px;top:1010px;font-size:76px">SABSE MEHENGI</div>
<div id="s01-pr" style="position:absolute;left:0;width:1080px;top:1180px;text-align:center"><span class="pill">INSTAGRAM <b>· REAL ESTATE</b></span></div>
""",
css=CSS_COMMON,
js=r"""
tl.fromTo("#s01-h2",{opacity:1},{opacity:1,duration:.01},0);
["#s01-t1","#s01-t2","#s01-t3"].forEach((s,i)=>tl.fromTo(s,{opacity:1,y:0,rotation:[-6,0,6][i]},{rotation:[-3,0,3][i],duration:1,ease:"expo.out"},0));
tl.fromTo("#s01-t1 i,#s01-t2 i,#s01-t3 i",{scale:0},{scale:1,duration:.25,stagger:.2,ease:"back.out(3)"},2.45);
tl.to(["#s01-t1","#s01-t2"],{opacity:.35,scale:.9,duration:.3},4.45);
tl.to("#s01-t3",{scale:1.18,boxShadow:"0 0 0 8px #FF4D5E, 0 0 80px rgba(255,77,94,.7)",duration:.35,ease:"back.out(2)"},4.45);
tl.fromTo("#s01-tag",{opacity:0,scale:2.4,rotation:-14},{opacity:1,scale:1,rotation:-6,duration:.26,ease:"power4.in"},5.45);
tl.fromTo("#s01-pr",{opacity:0,y:20},{opacity:1,y:0,duration:.3},0.6);
""")

grid2 = "".join(f'<div class="g2"><img src="assets/photos/{p}.jpg"/><span>RENDER</span></div>' for p in ["t1", "t2", "t3", "t4", "t2", "t1"])
S["s02"] = dict(
html=r"""
<div class="vh"><div class="vh1">Sirf renders</div><div class="vh2" id="s02-h2"><span style="color:#22C55E;text-shadow:0 0 28px rgba(34,197,94,.5)">Asli site dikhao</span></div></div>
__GX__
<div id="s02-grid" class="panel" style="left:150px;top:640px;width:780px;height:560px;padding:20px;display:grid;grid-template-columns:repeat(3,1fr);gap:12px">__G__</div>
<div id="s02-pf" class="stampv" style="left:560px;top:600px;font-size:64px;background:#0A0A0F;border:4px solid #fff">"PERFECT"</div>
<div class="fixc" id="s02-fx" style="top:1240px"><span>✓</span>Asli site + monthly progress</div>
""".replace("__GX__", gx("s02", 1, "Sirf renders")).replace("__G__", grid2),
css=CSS_COMMON + r""".g2{position:relative;border-radius:14px;overflow:hidden}.g2 img{width:100%;height:100%;object-fit:cover}
.g2 span{position:absolute;left:8px;top:8px;padding:2px 8px;border-radius:6px;background:rgba(255,255,255,.85);color:#0A0A0F;font-family:'JetBrains Mono';font-size:14px}""",
js=r"""
tl.fromTo("#s02-gx",{opacity:0,x:-60},{opacity:1,x:0,duration:.4,ease:"expo.out"},0.1);
tl.fromTo("#s02-grid",{opacity:0,y:80},{opacity:1,y:0,duration:.5,ease:"expo.out"},0.2);
tl.fromTo("#s02-grid .g2",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.25,stagger:.1,ease:"back.out(2)"},2.1);
tl.fromTo("#s02-pf",{opacity:0,scale:2.2,rotation:-12},{opacity:1,scale:1,rotation:-5,duration:.26,ease:"power4.in"},5.05);
tl.to("#s02-grid",{filter:"saturate(.2) brightness(.6)",duration:.4},6.4);
tl.fromTo("#s02-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},6.5);
tl.fromTo("#s02-ok",{opacity:0,rotationY:90},{opacity:1,rotationY:0,duration:.4,ease:"back.out(2)"},7.0);
tl.fromTo("#s02-fx",{opacity:0,y:40},{opacity:1,y:0,duration:.4,ease:"back.out(1.8)"},7.8);
""")

posts3 = "".join(f'<div class="g3"><img src="assets/photos/{p}.jpg"/><b>CALL NOW</b></div>' for p in ["t2", "t1", "t3"])
S["s03"] = dict(
html=r"""
<div class="vh"><div class="vh1">"Call now" spam</div><div class="vh2" id="s03-h2">Pehle value do</div></div>
__GX__
<div id="s03-row" style="position:absolute;left:150px;top:640px;width:780px;display:flex;gap:14px">__P__</div>
<div id="s03-fol" class="panel" style="left:150px;top:1010px;width:780px;height:150px;display:flex;align-items:center;gap:26px;padding:0 34px">
  <div class="mono" style="font-size:24px;color:#9aa1b3">FOLLOWERS</div>
  <div id="s03-n" style="font-family:'Anton';font-size:90px">12,480</div>
  <div id="s03-dn" style="font-family:'Anton';font-size:70px;color:#FF4D5E">↓</div></div>
<div class="fixc" id="s03-f1" style="top:1200px"><span>✓</span>Area guide</div>
<div class="fixc" id="s03-f2" style="top:1340px"><span>✓</span>Home loan tips</div>
<div class="fixc" id="s03-f3" style="top:1480px"><span>✓</span>Possession checklist</div>
""".replace("__GX__", gx("s03", 2, "Hard selling")).replace("__P__", posts3),
css=CSS_COMMON + r""".g3{position:relative;flex:1;height:330px;border-radius:18px;overflow:hidden}.g3 img{width:100%;height:100%;object-fit:cover}
.g3 b{position:absolute;left:0;right:0;bottom:0;padding:12px 0;text-align:center;background:#FF4D5E;font-family:'Anton';font-size:40px;letter-spacing:.02em}""",
js=r"""
tl.fromTo("#s03-gx",{opacity:0,x:-60},{opacity:1,x:0,duration:.4,ease:"expo.out"},0.1);
tl.fromTo("#s03-row .g3",{opacity:0,y:60},{opacity:1,y:0,duration:.35,stagger:.15,ease:"expo.out"},0.4);
tl.fromTo("#s03-row .g3 b",{scaleY:0},{scaleY:1,duration:.2,stagger:.2,ease:"back.out(3)"},2.4);
tl.to("#s03-row",{x:-12,duration:.05,yoyo:true,repeat:7,ease:"none"},3.3);
tl.fromTo("#s03-fol",{opacity:0,y:40},{opacity:1,y:0,duration:.4,ease:"expo.out"},4.5);
["12,480","12,102","11,640","11,017","10,390","9,804","9,211"].forEach((v,i)=>tl.set("#s03-n",{textContent:v},6.9+i*0.15));
tl.set("#s03-n",{textContent:"12,480"},0);
tl.fromTo("#s03-dn",{opacity:0,y:-20},{opacity:1,y:20,duration:.5,repeat:2,yoyo:true},6.9);
tl.to(["#s03-row","#s03-fol"],{opacity:0,y:-40,duration:.3,ease:"power2.in"},8.55);
tl.fromTo("#s03-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},8.6);
tl.fromTo("#s03-ok",{opacity:0,rotationY:90},{opacity:1,rotationY:0,duration:.4,ease:"back.out(2)"},8.9);
tl.fromTo("#s03-f1",{opacity:0,x:80},{opacity:1,x:0,y:-560,duration:.4,ease:"back.out(1.6)"},10.0);
tl.fromTo("#s03-f2",{opacity:0,x:80},{opacity:1,x:0,y:-560,duration:.4,ease:"back.out(1.6)"},10.8);
tl.fromTo("#s03-f3",{opacity:0,x:80},{opacity:1,x:0,y:-560,duration:.4,ease:"back.out(1.6)"},11.7);
""")

S["s04"] = dict(
html=r"""
<div class="vh"><div class="vh1">Sirf launch pe</div><div class="vh2" id="s04-h2">Audience = buyer</div></div>
__GX__
<div id="s04-chart" class="panel" style="left:110px;top:640px;width:860px;height:520px;padding:30px">
  <div class="mono" style="font-size:22px;color:#9DB0FF">Page activity</div>
  <svg width="800" height="400" style="position:absolute;left:30px;top:90px">
    <line x1="0" y1="360" x2="800" y2="360" stroke="rgba(255,255,255,.15)" stroke-width="2"/>
    <path id="s04-ln" d="M0 340 L120 330 L200 90 L280 70 L340 300 L420 352 L800 352" fill="none" stroke="#4D6BFF" stroke-width="8" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="1300" stroke-dashoffset="1300" style="filter:drop-shadow(0 0 12px rgba(77,107,255,.8))"/>
    <line id="s04-mk" x1="200" y1="40" x2="200" y2="360" stroke="#FFB020" stroke-width="3" stroke-dasharray="8 8"/>
  </svg>
  <div id="s04-l1" class="pill" style="position:absolute;left:180px;top:80px;border-color:#FFB020">LAUNCH</div>
  <div id="s04-l2" class="pill" style="position:absolute;left:470px;top:330px;border-color:#FF4D5E;color:#FF4D5E">PAGE BAND</div>
  <div id="s04-z" style="position:absolute;right:40px;top:30px;text-align:right"><div class="mono" style="font-size:20px;color:#9aa1b3">NEXT PROJECT</div><div style="font-family:'Anton';font-size:110px;line-height:1;color:#FF4D5E" id="s04-zn">0</div></div>
</div>
<div class="fixc" id="s04-fx" style="top:1220px"><span>✓</span>Har mahine active = next buyers ready</div>
""".replace("__GX__", gx("s04", 3, "Sirf launch pe")),
css=CSS_COMMON,
js=r"""
tl.fromTo("#s04-gx",{opacity:0,x:-60},{opacity:1,x:0,duration:.4,ease:"expo.out"},0.1);
tl.fromTo("#s04-chart",{opacity:0,y:80},{opacity:1,y:0,duration:.5,ease:"expo.out"},0.2);
tl.fromTo("#s04-ln",{strokeDashoffset:1300},{strokeDashoffset:640,duration:1.0,ease:"power2.out"},1.6);
tl.fromTo("#s04-mk",{opacity:0},{opacity:1,duration:.2},2.4);
tl.fromTo("#s04-l1",{opacity:0,scale:.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2.5)"},2.44);
tl.to("#s04-ln",{strokeDashoffset:0,duration:1.4,ease:"power1.in"},3.6);
tl.to("#s04-ln",{stroke:"#FF4D5E",duration:.3},4.6);
tl.fromTo("#s04-l2",{opacity:0,scale:.5},{opacity:1,scale:1,duration:.3,ease:"back.out(2.5)"},5.05);
tl.fromTo("#s04-z",{opacity:0,y:20},{opacity:1,y:0,duration:.3},6.0);
["240","120","40","0"].forEach((v,i)=>tl.set("#s04-zn",{textContent:v},6.3+i*0.2));
tl.set("#s04-zn",{textContent:"0"},0);
tl.fromTo("#s04-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},8.4);
tl.fromTo("#s04-ok",{opacity:0,rotationY:90},{opacity:1,rotationY:0,duration:.4,ease:"back.out(2)"},8.5);
tl.fromTo("#s04-fx",{opacity:0,y:40},{opacity:1,y:0,duration:.4,ease:"back.out(1.8)"},8.7);
""")

S["s05"] = dict(
html=r"""
<div class="vh"><div class="vh1" style="color:#0A0A0F;text-shadow:none">Kaunsi galti?</div></div>
<div class="rc" id="s05-r1" style="top:470px"><b>1</b>Sirf renders</div>
<div class="rc" id="s05-r2" style="top:640px"><b>2</b>Har post "Call now"</div>
<div class="rc" id="s05-r3" style="top:810px"><b>3</b>Sirf launch pe active</div>
<div id="s05-in" style="position:absolute;left:150px;width:780px;top:1020px;height:110px;border-radius:55px;background:#fff;box-shadow:0 20px 50px rgba(0,0,40,.35)">
  <span id="s05-ph" style="position:absolute;left:44px;top:32px;font-size:36px;color:#8a90a3">Comment mein number likho...</span>
  <span id="s05-typ" style="position:absolute;left:44px;top:18px;font-family:'Anton';font-size:66px;color:#0A0A0F"></span>
  <span style="position:absolute;right:14px;top:14px;width:82px;height:82px;border-radius:50%;background:#0A0A0F;color:#fff;display:flex;align-items:center;justify-content:center;font-size:36px">➤</span></div>
""",
css=r""".rc{position:absolute;left:150px;width:780px;height:140px;border-radius:28px;background:#0A0A0F;display:flex;align-items:center;gap:28px;padding:0 30px;font-weight:700;font-size:42px;color:#fff}
.rc b{width:96px;height:96px;border-radius:20px;background:#4D6BFF;display:flex;align-items:center;justify-content:center;font-family:'Anton';font-size:70px;font-weight:400}""",
js=r"""
tl.fromTo(".rc",{opacity:0,x:100},{opacity:1,x:0,duration:.35,stagger:.18,ease:"back.out(1.6)"},0.3);
tl.fromTo("#s05-in",{opacity:0,y:40},{opacity:1,y:0,duration:.4,ease:"back.out(1.6)"},1.2);
tl.set("#s05-ph",{opacity:0},3.15);
tl.set("#s05-typ",{textContent:""},0);
tl.set("#s05-typ",{textContent:"3"},3.2);
tl.to("#s05-r3",{scale:1.05,boxShadow:"0 0 0 6px #fff",duration:.25,ease:"back.out(2)"},3.2);
""")

S["s06"] = dict(
html=r"""
<div id="s06-logo" style="position:absolute;left:390px;top:170px;width:300px;height:300px">__LOGO__</div>
<div class="mono" style="position:absolute;left:0;width:1080px;top:470px;text-align:center;font-size:28px;color:#c9cfdc">AcrossMedia</div>
<div id="s06-c" style="position:absolute;left:0;width:1080px;top:600px;text-align:center;font-family:'Anton';font-size:210px;line-height:1;color:#fff">COMMENT</div>
<div id="s06-k" style="position:absolute;left:230px;width:620px;top:830px;height:220px;background:#4D6BFF;box-shadow:0 0 60px rgba(77,107,255,.6);display:flex;align-items:center;justify-content:center;font-family:'Anton';font-size:170px;color:#fff;letter-spacing:.04em">1 · 2 · 3</div>
<div id="s06-f" style="position:absolute;left:400px;width:280px;top:1110px;height:66px;border-radius:999px;background:#4D6BFF;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:28px"><span id="s06-fl">Follow</span></div>
<div class="mono" id="s06-sub" style="position:absolute;left:0;width:1080px;top:1210px;text-align:center;font-size:24px;color:#c9cfdc">— Fix DM mein milega</div>
""".replace("__LOGO__", V.logo(300, 30, 22, "h")),
js=r"""
tl.fromTo("#s06-logo",{opacity:0,scale:.5,rotation:-25},{opacity:1,scale:1,rotation:0,duration:.6,ease:"back.out(1.6)"},0.05);
tl.fromTo("#s06-c",{opacity:0,y:60,scale:1.1},{opacity:1,y:0,scale:1,duration:.4,ease:"expo.out"},0.15);
tl.fromTo("#s06-k",{opacity:0,scaleX:0},{opacity:1,scaleX:1,duration:.35,ease:"expo.out"},0.35);
tl.fromTo("#s06-f",{opacity:0,scale:.6},{opacity:1,scale:1,duration:.35,ease:"back.out(2.4)"},0.25);
tl.set("#s06-fl",{textContent:"Follow"},0);
tl.set("#s06-fl",{textContent:"Following ✓"},0.75);
tl.fromTo("#s06-f",{scale:1},{scale:.9,duration:.08,yoyo:true,repeat:1},0.67);
tl.fromTo("#s06-sub",{opacity:0},{opacity:1,duration:.3},1.0);
tl.to("#s06-logo",{rotation:8,duration:2,ease:"sine.inOut"},1.0);
""")

CUES = [
    ("pop", 2.47, .35), ("pop", 2.67, .35), ("pop", 2.87, .35), ("impact", 4.48, .6), ("impact", 5.5, .55),
    ("whoosh", 6.5, .45), ("pop3", 8.6, .3), ("pop3", 8.8, .3), ("pop3", 9.0, .3), ("pop3", 9.2, .3), ("impact", 11.57, .5), ("ding", 13.5, .45), ("pop2", 14.3, .4),
    ("whoosh3", 15.62, .4), ("error", 18.05, .5), ("error", 18.25, .5), ("error", 18.45, .5), ("glitch", 18.92, .3), ("tick", 22.5, .35), ("tick", 22.8, .35), ("tick", 23.1, .35),
    ("whoosh2", 24.17, .4), ("ding", 24.55, .45), ("pop2", 25.65, .4), ("pop2", 26.45, .4), ("pop2", 27.35, .4),
    ("whoosh", 28.68, .45), ("pop", 31.12, .4), ("error", 33.73, .55), ("tick", 34.98, .35), ("tick", 35.18, .35), ("impact", 35.6, .5), ("ding", 37.2, .45),
    ("riser", 39.25, .35), ("pop", 39.55, .35), ("pop", 39.73, .35), ("pop", 39.91, .35), ("click", 42.45, .6),
    ("whoosh", 44.98, .45), ("impact", 45.2, .55), ("click", 45.65, .65), ("pop2", 45.73, .4),
]

V.build(ROOT, "VOLT/06", TOTAL, SCENES, S, CUES, FLOODS)
