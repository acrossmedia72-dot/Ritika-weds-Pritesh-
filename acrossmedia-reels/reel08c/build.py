#!/usr/bin/env python3
"""Reel 08 (COMIC POP theme): "100 leads, 90 ne phone hi nahi uthaya" — comment keyword LEADS."""
import os, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ROOT))
import comic as C
from comic import burst, bubble, nbox, panel, shake, slam, pop, rise, logo, person, cta, phone

TOTAL = 46.0
SCENES = [
    ("s01", 0.00, 3.80), ("s02", 3.80, 7.10), ("s03", 7.10, 10.80), ("s04", 10.80, 13.55), ("s05", 13.55, 18.35),
    ("s06", 18.35, 24.35), ("s07", 24.35, 28.50), ("s08", 28.50, 32.60), ("s09", 32.60, 36.08), ("s10", 36.08, 38.92),
    ("s11", 38.92, TOTAL),
]
FLOODS = [(18.35, 24.35), (36.08, 38.92)]
INK, BLUE, YEL, RED = C.INK, C.BLUE, C.YEL, C.RED

PH = f'<svg viewBox="0 0 24 24" width="34" height="34"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z" fill="#fff"/></svg>'

def dots():
    out = ""
    keep = {3, 17, 22, 38, 41, 56, 64, 79, 85, 92}
    for i in range(100):
        x, y = (i % 10) * 84, (i // 10) * 78
        cls = "pd" if i in keep else "pd x"
        out += (f'<div class="{cls}" style="left:{x}px;top:{y}px">{PH}</div>')
    return out

S = {}

S["s01"] = dict(html=f"""
<div class="ch"><div class="ch1"><span id="s01-n">0</span> leads</div><div class="ch2 red" id="s01-h2" style="font-size:86px">90 ne phone nahi uthaya</div></div>
<div id="s01-g" class="box" style="left:90px;top:500px;width:900px;height:840px;background:#fff">
  <div style="position:absolute;left:46px;top:42px;width:840px;height:780px">{dots()}</div>
</div>
{burst("s01-b", 300, 760, 480, "NO ANSWER!", RED, "#fff", 84, 14)}
""", css=f""".pd{{position:absolute;width:62px;height:62px;border-radius:50%;background:{BLUE};border:5px solid {INK};display:flex;align-items:center;justify-content:center}}""",
js=f"""
{rise("#s01-g", 0.0, 100)}
const N=[0,10,25,40,60,80,100];N.forEach((n,i)=>tl.set("#s01-n",{{textContent:n}},0.2+i*0.1));
{pop("#s01-h2", 1.8, -2)}
tl.to("#s01-g .x",{{backgroundColor:"{RED}",scale:.82,duration:.08,stagger:.011,ease:"power2.out"}},1.84);
{slam("#s01-b", 2.84, -6, 2.4)}
{shake("#s01-pulse", 3.06, 16)}
""")

def drops():
    return "".join(f'<div class="drop" id="s02-d{i}" style="left:{300 + (i % 3) * 150 + (i // 3) * 40}px">₹</div>' for i in range(6))

S["s02"] = dict(html=f"""
<div class="ch"><div class="ch1">Sabse bada</div><div class="ch1 red" id="s02-h2">leak!</div></div>
<div id="s02-bk" style="position:absolute;left:220px;top:540px;width:640px;height:460px">
  <svg viewBox="0 0 640 460" width="640" height="460" style="overflow:visible"><g stroke="{INK}" stroke-width="12" stroke-linejoin="round">
   <path d="M60 60 Q320 -20 580 60" fill="none"/>
   <path d="M30 110 L610 110 L540 450 L100 450 Z" fill="{INK}" transform="translate(14 14)"/>
   <path d="M30 110 L610 110 L540 450 L100 450 Z" fill="{BLUE}"/>
   <ellipse cx="320" cy="110" rx="290" ry="34" fill="{YEL}"/></g>
   <text x="320" y="320" font-family="Bangers" font-size="92" fill="#fff" text-anchor="middle" stroke="{INK}" stroke-width="5" paint-order="stroke">AD BUDGET</text>
   <g fill="{INK}"><circle cx="210" cy="430" r="16"/><circle cx="330" cy="438" r="16"/><circle cx="440" cy="430" r="16"/></g></svg></div>
<div id="s02-drops" style="position:absolute;left:0;top:990px;width:1080px;height:420px;overflow:hidden">{drops()}</div>
{burst("s02-b", 600, 380, 420, "DRIP!", YEL, INK, 96, 12)}
""", css=f""".drop{{position:absolute;top:0;width:90px;height:110px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:{BLUE};border:6px solid {INK};
font-family:Bangers;font-size:60px;color:#fff;display:flex;align-items:center;justify-content:center}}""",
js=f"""
{rise("#s02-bk", 0.0, 100)}
for(let i=0;i<6;i++){{ tl.fromTo("#s02-d"+i,{{y:-120,opacity:1}},{{y:380,opacity:.2,duration:.8,ease:"power2.in",repeat:3}},0.2+i*0.13); }}
{pop("#s02-b", 0.6, 10)}
{slam("#s02-h2", 1.94, -4, 2.6)}
{shake("#s02-pulse", 2.16, 18)}
tl.to("#s02-bk",{{rotation:-3,duration:.08,yoyo:true,repeat:5}},2.2);
""")

S["s03"] = dict(html=f"""
<div class="ch"><div class="ch1">Sasti leads</div><div class="ch2">ke peeche!</div></div>
<div id="s03-sp" style="position:absolute;left:0;top:560px;width:1080px;height:760px;background:repeating-linear-gradient(0deg,transparent 0 46px,rgba(10,10,15,.14) 46px 52px)"></div>
<div id="s03-run" style="position:absolute;left:80px;top:760px">{person(330, YEL, BLUE)}</div>
<div id="s03-tag" style="position:absolute;left:600px;top:640px;width:380px;height:220px">
  <svg viewBox="0 0 380 220" width="380" height="220" style="overflow:visible"><g stroke="{INK}" stroke-width="10" stroke-linejoin="round">
  <path d="M70 20 H360 V200 H70 L10 110 Z" fill="{INK}" transform="translate(12 12)"/><path d="M70 20 H360 V200 H70 L10 110 Z" fill="#fff"/><circle cx="70" cy="110" r="16" fill="{YEL}"/></g>
  <text x="225" y="104" font-family="Bangers" font-size="74" text-anchor="middle" fill="{RED}">₹49</text><text x="225" y="168" font-family="Bangers" font-size="44" text-anchor="middle" fill="{INK}">/ LEAD</text></svg></div>
<div id="s03-ad" class="nbox" style="left:120px;top:690px;font-size:52px;background:{BLUE};color:#fff">REAL ESTATE ADS</div>
{burst("s03-b", 560, 1000, 420, "CHEAP!", RED, "#fff", 96, 13)}
""", js=f"""
tl.fromTo("#s03-sp",{{y:0}},{{y:-104,duration:.4,repeat:8,ease:"none"}},0);
tl.fromTo("#s03-run",{{x:-500}},{{x:200,duration:3.6,ease:"power1.out"}},0);
tl.fromTo("#s03-run",{{y:0}},{{y:-30,duration:.15,yoyo:true,repeat:23,ease:"sine.inOut"}},0);
tl.fromTo("#s03-ad",{{x:-500}},{{x:200,duration:3.6,ease:"power1.out"}},0);
tl.fromTo("#s03-tag",{{rotation:-10,y:0}},{{rotation:8,y:-20,duration:.3,yoyo:true,repeat:11,ease:"sine.inOut"}},0);
tl.fromTo("#s03-tag",{{opacity:0}},{{opacity:1,duration:.2}},0.3);
{slam("#s03-b", 1.78, -8, 2.4)}
{shake("#s03-pulse", 2.0, 14)}
""")

FORM = f"""<div style="position:absolute;inset:0;background:#EEF1FF">
 <div style="padding:90px 34px 0;font-family:Bangers;font-size:54px;color:{INK}">INSTANT FORM</div>
 <div class="fld">NAME</div><div class="fld">PHONE</div>
 <div id="s04-sub" style="margin:26px 34px;height:96px;border-radius:18px;background:{BLUE};border:6px solid {INK};font-family:Bangers;font-size:56px;color:#fff;text-align:center;line-height:84px">SUBMIT</div>
</div>"""

S["s04"] = dict(html=f"""
<div class="ch"><div class="ch1">Instant form</div><div class="ch2">ek click!</div></div>
{phone("s04-ph", 110, 480, FORM, 460, 840)}
<div id="s04-cur" style="position:absolute;left:330px;top:1040px"><svg viewBox="0 0 24 24" width="110" height="110"><path d="M4 2l16 9-7 2-3 7z" fill="#fff" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/></svg></div>
{burst("s04-b", 300, 860, 340, "CLICK!", YEL, INK, 84, 12)}
<div id="s04-lead" class="box" style="left:600px;top:620px;width:400px;height:300px;background:{YEL}">
  <div style="font-family:Bangers;font-size:56px;padding:20px 26px 0">NEW LEAD!</div>
  <div style="font-family:'JetBrains Mono';font-weight:500;font-size:34px;padding:10px 26px">+91 98XXX<br>XXXXX</div></div>
<div id="s04-q" class="sfx" style="left:640px;top:980px;font-size:200px;color:#fff;text-shadow:9px 9px 0 {RED}">?</div>
""", css=f""".fld{{margin:22px 34px 0;height:88px;border-radius:16px;background:#fff;border:5px solid {INK};font-family:Bangers;font-size:40px;color:#7b7f92;line-height:78px;padding-left:22px}}""",
js=f"""
{rise("#s04-ph", 0, 140)}
tl.fromTo("#s04-cur",{{opacity:0,x:300,y:200}},{{opacity:1,x:0,y:0,duration:.5,ease:"power3.out"}},0.5);
tl.fromTo("#s04-sub",{{scale:1}},{{scale:.88,duration:.08,yoyo:true,repeat:1}},1.22);
{slam("#s04-b", 1.24, -8, 2.2, .18)}
tl.fromTo("#s04-lead",{{opacity:0,x:400,rotation:12}},{{opacity:1,x:0,rotation:3,duration:.4,ease:"back.out(1.8)"}},1.72);
{pop("#s04-q", 2.3, 8)}
""")

FEED = "".join(f'<div style="height:300px;margin:18px;border-radius:20px;border:5px solid {INK};background:{c}"></div>' for c in [YEL, "#c9d3ff", "#ffd0d6", YEL, "#c9d3ff", "#ffd0d6", YEL, "#c9d3ff"])

S["s05"] = dict(html=f"""
<div class="ch"><div class="ch1">Buyer nahi...</div><div class="ch1 red" id="s05-h2" style="font-size:140px">scroller!</div></div>
<div id="s05-p" style="position:absolute;left:70px;top:820px">{person(360, "#9aa1b3", "#56586a", mouth="M78 138 h44")}</div>
{bubble("s05-z", 60, 520, 420, 260, "ZZZ…", 100, "left", think=True)}
{phone("s05-ph", 560, 500, f'<div id="s05-feed" style="position:absolute;left:0;right:0;top:0">{FEED}</div>', 420, 780)}
<div id="s05-sc" class="sfx" style="left:520px;top:1240px;font-size:96px">SCROLL! SCROLL!</div>
{burst("s05-b", 520, 760, 480, "FORM BHAR DIYA!", RED, "#fff", 66, 13)}
""", js=f"""
tl.fromTo("#s05-p",{{opacity:0,x:-300}},{{opacity:1,x:0,duration:.45,ease:"expo.out"}},0.1);
{pop("#s05-z", 0.7, -3)}
{rise("#s05-ph", 0.2, 140)}
tl.fromTo("#s05-feed",{{y:0}},{{y:-1600,duration:4.6,ease:"none"}},0.2);
{pop("#s05-sc", 2.7, -6)}
{slam("#s05-h2", 2.7, -3, 2)}
{slam("#s05-b", 3.95, 6, 2.4)}
{shake("#s05-pulse", 4.15, 14)}
""")

def qrow(i, text, y):
    return (f'<div id="s06-r{i}" style="position:absolute;left:40px;top:{y}px;display:flex;align-items:center;gap:24px">'
            f'<span class="tick"><span id="s06-k{i}" style="opacity:0">✓</span></span>'
            f'<span style="font-family:Bangers;font-size:66px;letter-spacing:.02em">{text}</span></div>')

S["s06"] = dict(html=f"""
<div class="ch"><div class="ch1 wht">Hum</div><div class="ch1 yel" id="s06-u" style="font-size:190px;line-height:.9">ulta!</div></div>
<div id="s06-f" class="box" style="left:110px;top:560px;width:860px;height:640px">
  <div style="height:110px;background:{YEL};border-bottom:8px solid {INK};font-family:Bangers;font-size:66px;line-height:104px;padding-left:36px">QUALIFY FORM ✍</div>
  {qrow(1, "BUDGET?", 170)}{qrow(2, "CONFIGURATION?", 320)}{qrow(3, "KAB TAK LENA HAI?", 470)}
</div>
{nbox("s06-n", 560, 500, "EXTRA SAWAAL!", 52, RED, "#fff", 4)}
""", js=f"""
tl.fromTo("#s06-u",{{opacity:0,rotation:180,scale:.4}},{{opacity:1,rotation:-4,scale:1,duration:.4,ease:"back.out(2)"}},0.4);
{shake("#s06-pulse", 0.75, 14)}
{rise("#s06-f", 1.4, 160)}
{slam("#s06-n", 2.33, 4, 2)}
{pop("#s06-r1", 1.6, 0)}{pop("#s06-r2", 1.7, 0)}{pop("#s06-r3", 1.8, 0)}
tl.fromTo("#s06-k1",{{opacity:0,scale:2.5}},{{opacity:1,scale:1,duration:.2,ease:"power4.in"}},3.45);
tl.fromTo("#s06-k2",{{opacity:0,scale:2.5}},{{opacity:1,scale:1,duration:.2,ease:"power4.in"}},4.25);
tl.fromTo("#s06-k3",{{opacity:0,scale:2.5}},{{opacity:1,scale:1,duration:.2,ease:"power4.in"}},4.89);
""")

S["s07"] = dict(html=f"""
<div class="ch"><div class="ch1">Leads kam...</div><div class="ch2" style="font-size:108px">par phone uthate!</div></div>
<div id="s07-ch" class="box" style="left:90px;top:500px;width:900px;height:640px">
  <div style="position:absolute;left:90px;bottom:90px;width:250px;height:450px;display:flex;align-items:flex-end">
    <div id="s07-b1" style="width:250px;height:450px;background:{BLUE};border:7px solid {INK};box-shadow:8px 8px 0 {INK};transform-origin:50% 100%"></div></div>
  <div style="position:absolute;left:520px;bottom:90px;width:250px;height:450px;display:flex;align-items:flex-end">
    <div id="s07-b2" style="width:250px;height:450px;background:{YEL};border:7px solid {INK};box-shadow:8px 8px 0 {INK};transform-origin:50% 100%"></div></div>
  <div style="position:absolute;left:0;right:0;bottom:0;height:80px;border-top:7px solid {INK};display:flex;font-family:Bangers;font-size:48px">
   <div style="width:450px;text-align:center;line-height:74px">LEADS</div><div style="width:450px;text-align:center;line-height:74px">CALLS PICKED</div></div>
</div>
{bubble("s07-h", 110, 540, 420, 250, "HELLO!", 110, "left")}
""", js=f"""
{rise("#s07-ch", 0, 120)}
tl.fromTo("#s07-b1",{{scaleY:1}},{{scaleY:.42,duration:.5,ease:"power3.inOut"}},0.6);
tl.fromTo("#s07-b2",{{scaleY:.12}},{{scaleY:.95,duration:.6,ease:"back.out(1.6)"}},1.9);
{pop("#s07-h", 2.92, 4)}
{shake("#s07-pulse", 3.1, 12)}
""")

def crowd():
    pos = [(60, 900), (230, 960), (720, 960), (890, 900), (140, 1150), (810, 1150)]
    return "".join(f'<div class="cl" id="s08-c{i}" style="position:absolute;left:{x}px;top:{y}px">{person(150, YEL, BLUE)}</div>' for i, (x, y) in enumerate(pos))

S["s08"] = dict(html=f"""
<div class="ch"><div class="ch1">Lookalike</div><div class="ch2">audiences</div></div>
<div id="s08-p" style="position:absolute;left:390px;top:620px">{person(300)}</div>
{burst("s08-s", 600, 560, 200, "BUYER", YEL, INK, 46, 10)}
{crowd()}
{nbox("s08-n", 280, 500, "NAYE BUYERS DHOONDHO", 50, YEL, INK, -2)}
""", js=f"""
tl.fromTo("#s08-p",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},0.1);
{pop("#s08-s", 0.6, 10)}
{slam("#s08-n", 1.42, -2, 2)}
tl.fromTo("#s08-pulse .cl",{{opacity:0,scale:0,x:0}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.4)",stagger:.07}},2.78);
{shake("#s08-pulse", 3.1, 10)}
""")

TARGET = f'''<svg viewBox="0 0 200 200" width="300" height="300"><g stroke="{INK}" stroke-width="8">
<circle cx="100" cy="100" r="90" fill="{RED}"/><circle cx="100" cy="100" r="64" fill="#fff"/><circle cx="100" cy="100" r="38" fill="{RED}"/><circle cx="100" cy="100" r="14" fill="#fff"/></g></svg>'''

S["s09"] = dict(html=f"""
<div class="ch"><div class="ch1">Website se gaye?</div><div class="ch2">retargeting!</div></div>
<div id="s09-w" class="box" style="left:80px;top:520px;width:600px;height:520px">
  <div style="height:70px;background:{YEL};border-bottom:7px solid {INK};display:flex;align-items:center;gap:12px;padding-left:22px">
   <span style="width:22px;height:22px;border-radius:50%;background:{RED};border:4px solid {INK}"></span><span style="width:22px;height:22px;border-radius:50%;background:#fff;border:4px solid {INK}"></span>
   <span style="font-family:Bangers;font-size:38px;margin-left:14px">YOURPROJECT.IN</span></div>
  <img src="assets/photos/t2.jpg" style="display:block;width:586px;height:443px;object-fit:cover;object-position:50% 30%"/></div>
<div id="s09-p" style="position:absolute;left:400px;top:820px">{person(220, YEL, BLUE)}</div>
{bubble("s09-bye", 640, 660, 300, 200, "BYE!", 90, "left")}
<div id="s09-t" style="position:absolute;left:690px;top:900px">{TARGET}</div>
{burst("s09-b", 90, 1080, 460, "WAPAS LAO!", YEL, INK, 78, 13)}
""", js=f"""
{rise("#s09-w", 0, 100)}
tl.fromTo("#s09-p",{{opacity:1,x:0}},{{x:500,opacity:0,duration:.9,ease:"power2.in"}},1.05);
{pop("#s09-bye", 1.0, 4)}
tl.to("#s09-bye",{{opacity:0,duration:.2}},2.0);
tl.fromTo("#s09-t",{{opacity:0,scale:2.6,rotation:-40}},{{opacity:1,scale:1,rotation:0,duration:.24,ease:"power4.in"}},2.34);
{shake("#s09-pulse", 2.58, 16)}
{pop("#s09-b", 2.6, -5)}
""")

S["s10"] = dict(html=f"""
<div id="s10-a" class="box" style="left:110px;top:360px;width:860px;height:340px;background:#fff">
  <div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:Bangers;font-size:150px;color:{INK}">SASTI LEAD</div>
  <div id="s10-x" style="position:absolute;left:40px;right:40px;top:150px;height:30px;background:{RED};border:6px solid {INK};transform-origin:0 50%"></div></div>
{burst("s10-b", 90, 780, 900, "SAHI LEAD!", YEL, INK, 150, 16)}
""", js=f"""
tl.fromTo("#s10-a",{{opacity:0,y:-200,rotation:-6}},{{opacity:1,y:0,rotation:-3,duration:.35,ease:"power4.in"}},0.05);
tl.fromTo("#s10-x",{{scaleX:0}},{{scaleX:1,duration:.25,ease:"power3.out"}},0.72);
tl.to("#s10-a",{{opacity:.55,scale:.92,duration:.3}},1.3);
{slam("#s10-b", 1.46, -4, 2.6)}
{shake("#s10-pulse", 1.68, 20)}
""")

S["s11"] = cta("s11", "Free ad audit", "chahiye?", "LEADS", 2.68, 3.64)

CUES = [("whoosh", a, .5) for sid, a, b in SCENES[1:]]
CUES += [("tick", .3, .4), ("tick", .5, .4), ("tick", .7, .4), ("error", 1.9, .5), ("impact", 2.84, .6),
         ("pop", 4.4, .4), ("impact", 5.76, .65), ("whoosh2", 7.5, .35), ("impact", 8.88, .55),
         ("click", 12.04, .6), ("impact", 12.04, .45), ("pop2", 12.56, .45), ("pop", 14.25, .4), ("whoosh2", 16.28, .4), ("impact", 17.5, .55),
         ("whoosh3", 18.7, .45), ("impact", 20.68, .45), ("pop3", 21.8, .5), ("pop3", 22.6, .5), ("pop3", 23.24, .5),
         ("whoosh2", 24.96, .4), ("pop2", 26.24, .45), ("ding", 27.28, .45), ("impact", 29.92, .4), ("pop", 31.28, .4), ("pop", 31.42, .35), ("pop", 31.56, .35),
         ("whoosh2", 33.7, .4), ("impact", 34.96, .6), ("glitch", 36.8, .2), ("impact", 37.56, .65),
         ("typing", 41.15, .5), ("impact", 41.6, .55), ("click", 43.66, .6), ("ding", 43.76, .4)]

if __name__ == "__main__":
    C.build(ROOT, "08", TOTAL, SCENES, S, CUES, FLOODS)
