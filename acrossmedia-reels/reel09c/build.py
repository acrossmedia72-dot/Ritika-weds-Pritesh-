#!/usr/bin/env python3
"""Reel 09 (COMIC POP theme): "Buyer aapko call karne se pehle Google karta hai" — comment keyword TRUST."""
import os, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ROOT))
import comic as C
from comic import burst, bubble, nbox, panel, shake, slam, pop, rise, logo, person, cta, phone

TOTAL = 41.5
SCENES = [
    ("s01", 0.00, 4.00), ("s02", 4.00, 5.65), ("s03", 5.65, 9.30), ("s04", 9.30, 12.60), ("s05", 12.60, 15.08),
    ("s06", 15.08, 18.05), ("s07", 18.05, 28.10), ("s08", 28.10, 32.85), ("s09", 32.85, 36.50), ("s10", 36.50, TOTAL),
]
FLOODS = [(4.00, 5.65), (15.08, 18.05)]
INK, BLUE, YEL, RED = C.INK, C.BLUE, C.YEL, C.RED

MAG = f'<svg viewBox="0 0 24 24" width="70" height="70"><circle cx="10" cy="10" r="6.5" fill="none" stroke="{INK}" stroke-width="3"/><line x1="15" y1="15" x2="21" y2="21" stroke="{INK}" stroke-width="3.4" stroke-linecap="round"/></svg>'

def browser(id_, x, y, w, h, url, inner, bar=YEL):
    return (f'<div id="{id_}" class="box" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden">'
            f'<div style="height:72px;background:{bar};border-bottom:7px solid {INK};display:flex;align-items:center;gap:12px;padding-left:22px">'
            f'<span style="width:24px;height:24px;border-radius:50%;background:{RED};border:4px solid {INK}"></span>'
            f'<span style="width:24px;height:24px;border-radius:50%;background:#fff;border:4px solid {INK}"></span>'
            f'<span style="margin-left:14px;flex:1;margin-right:22px;height:44px;border-radius:22px;background:#fff;border:4px solid {INK};font-family:\'JetBrains Mono\';font-weight:500;font-size:28px;line-height:36px;padding-left:18px;color:#3a3d4a">{url}</span></div>'
            f'<div style="position:absolute;left:0;right:0;top:79px;bottom:0">{inner}</div></div>')

def result(i, y, title, line, star=False):
    st = f'<span style="color:{RED}">★★☆☆☆</span>' if star else ""
    return (f'<div class="res" id="s01-r{i}" style="top:{y}px"><div style="font-family:Bangers;font-size:44px;color:{BLUE}">{title}</div>'
            f'<div style="font-size:30px;font-weight:600;color:#3a3d4a">{line} {st}</div></div>')

S = {}

S["s01"] = dict(html=f"""
<div class="ch"><div class="ch1">Call se pehle</div><div class="ch2">search!</div></div>
<div id="s01-sb" class="box" style="left:80px;top:500px;width:920px;height:140px;border-radius:70px;display:flex;align-items:center;gap:20px;padding-left:40px">
  {MAG}<span style="font-family:Bangers;font-size:66px;color:{INK}"><span id="s01-ty"></span><span id="s01-car">|</span></span></div>
{result(1, 700, "YOUR BUILDER · REVIEWS", "Is this developer genuine?", True)}
{result(2, 860, "YOUR PROJECT · RERA?", "No official website found")}
{result(3, 1020, "SOCIAL PAGE", "Last post: 2 years ago")}
{burst("s01-b", 600, 1150, 400, "PEHLE GOOGLE!", RED, "#fff", 62, 12)}
""", css=f""".res{{position:absolute;left:110px;width:860px;height:140px;background:#fff;border:7px solid {INK};box-shadow:10px 10px 0 {INK};padding:18px 28px}}""",
js=f"""
{rise("#s01-sb", 0.05, 80)}
tl.set("#s01-ty",{{textContent:""}},0);
["Y","YO","YOU","YOUR","YOUR B","YOUR BUI","YOUR BUILD","YOUR BUILDER"].forEach((t,i)=>tl.set("#s01-ty",{{textContent:t}},0.4+i*.11));
tl.fromTo("#s01-car",{{opacity:1}},{{opacity:0,duration:.3,yoyo:true,repeat:10,ease:"steps(1)"}},0.1);
{slam("#s01-b", 2.72, 8, 2.4)}
{shake("#s01-pulse", 2.94, 14)}
tl.fromTo("#s01-pulse .res",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.3,stagger:.12,ease:"back.out(1.8)"}},3.1);
""")

S["s02"] = dict(html=f"""
{bubble("s02-q", 110, 400, 860, 480, "WAHAN KYA MILTA HAI?", 120, "right")}
<div id="s02-m" class="sfx" style="left:0;width:1080px;text-align:center;top:930px;font-size:420px">?!</div>
""", js=f"""
{pop("#s02-q", 0.05, -3, .36)}
{slam("#s02-m", 0.9, 6, 2.6, .2)}
{shake("#s02-pulse", 1.1, 18)}
""")

COB = f'<svg viewBox="0 0 200 200" width="200" height="200"><g stroke="#56586a" stroke-width="3" fill="none"><path d="M0 0 L200 200 M0 0 L200 90 M0 0 L90 200 M0 0 L200 0 M0 0 L0 200"/><path d="M0 50 Q30 40 50 0 M0 100 Q60 80 100 0 M0 150 Q90 120 150 0 M0 200 Q120 160 200 0"/></g></svg>'

S["s03"] = dict(html=f"""
<div class="ch"><div class="ch1">Purani</div><div class="ch2">website...</div></div>
{browser("s03-w", 100, 500, 880, 800, "www.oldsite-2021.com", f'''
  <img src="assets/photos/t4.jpg" style="display:block;width:100%;height:420px;object-fit:cover;filter:grayscale(1) sepia(.5) contrast(.8) brightness(1.05)"/>
  <div style="padding:22px 34px;font-family:Bangers;font-size:54px;color:#7b7f92">LATEST PROJECT: 2021</div>
  <div style="position:absolute;left:34px;right:34px;bottom:30px;font-family:'JetBrains Mono';font-size:28px;color:#7b7f92">© 2021 · Best viewed in Internet Explorer</div>
  <div style="position:absolute;right:0;top:0">{COB}</div>''', "#d8d2bf")}
<div id="s03-tape" style="position:absolute;left:-60px;top:1000px;width:1200px;height:90px;background:repeating-linear-gradient(-45deg,{YEL} 0 50px,{INK} 50px 100px);border:6px solid {INK}">
  <div style="position:absolute;left:290px;top:8px;background:{YEL};border:5px solid {INK};padding:0 24px;font-family:Bangers;font-size:54px;line-height:60px">UNDER CONSTRUCTION</div></div>
{burst("s03-b", 520, 470, 480, "3 SAAL PURANA!", RED, "#fff", 64, 13)}
""", js=f"""
tl.fromTo("#s03-w",{{opacity:0,y:120,rotation:-4}},{{opacity:1,y:0,rotation:-1.5,duration:.5,ease:"expo.out"}},0.05);
tl.fromTo("#s03-tape",{{opacity:0,x:-1200,rotation:-8}},{{opacity:1,x:0,rotation:-8,duration:.35,ease:"power3.out"}},1.0);
{slam("#s03-b", 1.75, 6, 2.6)}
{shake("#s03-pulse", 1.97, 16)}
""")

SOCIAL = f'''<div style="height:150px;background:#c9d3ff;border-bottom:6px solid {INK}"></div>
 <div style="position:absolute;left:30px;top:100px;width:120px;height:120px;border-radius:50%;background:{YEL};border:6px solid {INK}"></div>
 <div style="padding:80px 30px 0;font-family:Bangers;font-size:48px">BUILDER PAGE</div>
 <div style="padding:6px 30px;font-size:26px;font-weight:600;color:#56586a">12 likes · last post 2 yrs ago</div>'''

S["s04"] = dict(html=f"""
<div class="ch"><div class="ch1">Website?</div><div class="ch2 red">hai hi nahi!</div></div>
{browser("s04-w", 80, 500, 920, 700, "www.yourproject.in", f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center"><div style="font-family:Bangers;font-size:300px;line-height:.9;color:{INK};text-shadow:12px 12px 0 {BLUE}">404</div><div style="font-family:Bangers;font-size:70px;color:{RED}">PAGE NOT FOUND</div></div>')}
<div id="s04-s" class="box" style="left:500px;top:880px;width:500px;height:400px;overflow:hidden">{SOCIAL}</div>
{nbox("s04-n", 90, 1300, "SIRF EK SOCIAL PAGE...", 54, YEL, INK, -2)}
""", js=f"""
tl.fromTo("#s04-w",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.35,ease:"back.out(1.8)"}},0.05);
{shake("#s04-pulse", 1.0, 10)}
tl.fromTo("#s04-s",{{opacity:0,x:500,rotation:14}},{{opacity:1,x:0,rotation:4,duration:.4,ease:"back.out(1.6)"}},1.95);
{slam("#s04-n", 2.5, -2, 2)}
""")

SHIELD = f'''<svg viewBox="0 0 300 360" width="460" height="552" style="overflow:visible"><g stroke="{INK}" stroke-width="14" stroke-linejoin="round">
<path d="M150 14 L280 64 V170 Q280 290 150 346 Q20 290 20 170 V64 Z" fill="{BLUE}"/></g>
<text x="150" y="215" text-anchor="middle" font-family="Bangers" font-size="96" fill="#fff" stroke="{INK}" stroke-width="6" paint-order="stroke">TRUST</text></svg>'''

S["s05"] = dict(html=f"""
<div class="ch"><div class="ch1">Trust</div><div class="ch1 red" id="s05-h2">toot gaya!</div></div>
<div id="s05-l" style="position:absolute;left:310px;top:540px;width:460px;height:560px;clip-path:polygon(0 0,52% 0,44% 30%,56% 50%,42% 72%,50% 100%,0 100%)">{SHIELD}</div>
<div id="s05-r" style="position:absolute;left:310px;top:540px;width:460px;height:560px;clip-path:polygon(52% 0,100% 0,100% 100%,50% 100%,42% 72%,56% 50%,44% 30%)">{SHIELD}</div>
{burst("s05-b", 100, 1000, 460, "CRACK!", RED, "#fff", 110, 14)}
""", js=f"""
tl.fromTo("#s05-l, #s05-r",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},0.05);
tl.fromTo("#s05-l",{{x:0,rotation:0}},{{x:-70,y:40,rotation:-12,duration:.3,ease:"power3.out",immediateRender:false}},1.4);
tl.fromTo("#s05-r",{{x:0,rotation:0}},{{x:70,y:60,rotation:12,duration:.3,ease:"power3.out",immediateRender:false}},1.4);
{slam("#s05-h2", 1.4, -3, 2.2)}
{pop("#s05-b", 1.45, -8)}
{shake("#s05-pulse", 1.5, 20)}
""")

def windows():
    return "".join(f'<div class="win" style="left:{40 + (i % 5) * 150}px;top:{30 + (i // 5) * 120}px"></div>' for i in range(20))

S["s06"] = dict(html=f"""
<div class="ch"><div class="ch1 wht">Website =</div><div class="ch1 yel" style="font-size:136px">digital office</div></div>
{browser("s06-w", 120, 500, 840, 760, "www.yourbrand.in", f'<div style="position:absolute;left:0;right:0;top:0;bottom:0;background:#EEF1FF">{windows()}<div id="s06-door" style="position:absolute;left:330px;bottom:0;width:180px;height:150px;background:{BLUE};border:7px solid {INK};border-bottom:none"></div></div>')}
<div id="s06-sign" class="nbox" style="left:400px;top:1180px;font-size:64px;background:{RED};color:#fff">OPEN 24/7</div>
""", css=f""".win{{position:absolute;width:110px;height:84px;background:#c9ccd6;border:6px solid {INK}}}""",
js=f"""
{rise("#s06-w", 0.0, 160)}
tl.to("#s06-w .win",{{backgroundColor:"{YEL}",duration:.05,stagger:.06}},0.6);
{slam("#s06-sign", 2.0, -4, 2.2)}
{shake("#s06-pulse", 2.2, 12)}
""")

ITEMS = [("AAPKI STORY", 1.87, ""), ("DELIVERED PROJECTS", 2.51, ""), ("LIVE UPDATES", 3.79, "live"),
         ("RERA DETAILS", 5.87, ""), ("TESTIMONIALS", 6.99, "stars"), ("CLEAR CONTACT", 8.67, "")]

def item(i, text, kind):
    ext = ""
    if kind == "live":
        ext = f'<span id="s07-live" style="margin-left:18px;background:{RED};color:#fff;font-size:34px;padding:2px 14px;border:4px solid {INK}">● LIVE</span>'
    if kind == "stars":
        ext = f'<span style="margin-left:18px;color:{YEL};-webkit-text-stroke:3px {INK};paint-order:stroke fill;font-size:52px">★★★★★</span>'
    return (f'<div class="it" id="s07-i{i}" style="top:{120 + i * 118}px"><span class="tick"><span id="s07-k{i}">✓</span></span>'
            f'<span>{text}</span>{ext}</div>')

S["s07"] = dict(html=f"""
<div class="ch"><div class="ch1">Website mein</div><div class="ch2">hona chahiye!</div></div>
<div id="s07-l" class="box" style="left:80px;top:470px;width:920px;height:860px">
  <div style="height:96px;background:{YEL};border-bottom:8px solid {INK};font-family:Bangers;font-size:62px;line-height:92px;padding-left:34px">TRUST CHECKLIST</div>
  {"".join(item(i, t, k) for i, (t, _, k) in enumerate(ITEMS))}
</div>
""", css=f""".it{{position:absolute;left:34px;display:flex;align-items:center;gap:26px;font-family:Bangers;font-size:62px;letter-spacing:.02em}}""",
js=f"""
{rise("#s07-l", 0.1, 140)}
""" + "".join(f"""
{rise(f"#s07-i{i}", t - 0.25, 30, .25)}
tl.fromTo("#s07-k{i}",{{opacity:0,scale:2.6,rotation:-30}},{{opacity:1,scale:1,rotation:0,duration:.2,ease:"power4.in"}},{t:.2f});
{shake("#s07-pulse", t + 0.2, 6)}""" for i, (_, t, _k) in enumerate(ITEMS)) + f"""
tl.fromTo("#s07-live",{{opacity:1}},{{opacity:.35,duration:.4,yoyo:true,repeat:14,ease:"steps(1)"}},4.0);
""")

S["s08"] = dict(html=f"""
<div class="ch"><div class="ch1">Search kare</div><div class="ch2">toh lage...</div></div>
<div id="s08-res" class="box" style="left:80px;top:500px;width:920px;height:230px;padding:22px 30px">
  <div style="font-family:Bangers;font-size:56px;color:{BLUE}">YOUR BRAND · OFFICIAL SITE</div>
  <div style="font-family:Bangers;font-size:50px;color:{INK}"><span style="color:{YEL};-webkit-text-stroke:3px {INK};paint-order:stroke fill">★★★★★</span> 4.9 · RERA ✓ · 12 DELIVERED</div></div>
<div id="s08-p" style="position:absolute;left:90px;top:900px">{person(330, BLUE, YEL)}</div>
{bubble("s08-t", 420, 780, 600, 380, "YE SERIOUS BUILDER HAI!", 80, "left", think=True)}
""", js=f"""
{rise("#s08-res", 1.0, 100)}
tl.fromTo("#s08-p",{{opacity:0,y:200}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},0.2);
{pop("#s08-t", 3.0, -3, .38)}
{shake("#s08-pulse", 3.3, 10)}
""")

S["s09"] = dict(html=f"""
<div class="ch"><div class="ch1">Trust jeet rahi</div><div class="ch2 red" id="s09-h2">ya kho rahi?</div></div>
<div id="s09-sw" style="position:absolute;left:90px;top:620px;width:900px;height:300px;border-radius:150px;border:10px solid {INK};box-shadow:14px 14px 0 {INK};overflow:hidden;display:flex">
  <div style="flex:1;background:{BLUE};font-family:Bangers;font-size:110px;color:#fff;text-align:center;line-height:280px;text-shadow:5px 5px 0 {INK}">JEET</div>
  <div style="flex:1;background:{RED};font-family:Bangers;font-size:110px;color:#fff;text-align:center;line-height:280px;text-shadow:5px 5px 0 {INK}">KHO</div></div>
<div id="s09-k" style="position:absolute;left:470px;top:600px;width:340px;height:340px;border-radius:50%;background:#fff;border:10px solid {INK};box-shadow:10px 10px 0 {INK};
  display:flex;align-items:center;justify-content:center;font-family:Bangers;font-size:190px;color:{INK}">?</div>
{burst("s09-b", 300, 1010, 480, "AAPKI WEBSITE?", YEL, INK, 68, 13)}
""", js=f"""
{rise("#s09-sw", 0.1, 100)}
tl.fromTo("#s09-k",{{x:-330}},{{x:-330,duration:.01}},0);
tl.to("#s09-k",{{x:-200,duration:.3,ease:"back.out(2)"}},0.3);
tl.to("#s09-k",{{x:-400,duration:.3,ease:"back.out(2)"}},1.65);
{slam("#s09-h2", 2.62, -3, 2)}
tl.to("#s09-k",{{x:0,duration:.35,ease:"back.out(2)"}},2.62);
tl.to("#s09-k",{{x:-100,duration:.45,ease:"elastic.out(1,.4)"}},3.0);
{pop("#s09-b", 1.0, -4)}
""")

S["s10"] = cta("s10", "Trust check", "karwao!", "TRUST", 0.7, 1.66)

CUES = [("whoosh", a, .5) for sid, a, b in SCENES[1:]]
CUES += [("typing", .4, .45), ("impact", 2.72, .55), ("pop3", 3.12, .4), ("pop3", 3.24, .4), ("pop3", 3.36, .4),
         ("pop", 4.05, .45), ("impact", 4.9, .6), ("whoosh2", 6.65, .4), ("impact", 7.4, .6),
         ("error", 9.4, .5), ("whoosh2", 11.25, .4), ("impact", 11.8, .45), ("glitch", 13.9, .25), ("impact", 14.0, .65),
         ("pop", 15.7, .35), ("impact", 17.08, .5)] + \
        [("pop3" if i % 2 else "impact", 18.05 + t, .45) for i, (_, t, _k) in enumerate(ITEMS)] + \
        [("pop2", 29.1, .45), ("pop", 31.1, .5), ("impact", 35.47, .5), ("pop", 33.85, .4),
         ("typing", 36.75, .5), ("impact", 37.2, .55), ("click", 38.7, .6), ("ding", 38.8, .4)]

if __name__ == "__main__":
    C.build(ROOT, "09", TOTAL, SCENES, S, CUES, FLOODS)
