#!/usr/bin/env python3
"""Reel 07 (COMIC POP theme): "Ek sample flat shoot = 30 din ka content" — comment keyword SHOOT."""
import os, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ROOT))
import comic as C
from comic import burst, bubble, nbox, panel, shake, slam, pop, rise, logo

TOTAL = 43.4
SCENES = [
    ("s01", 0.00, 4.40), ("s02", 4.40, 6.10), ("s03", 6.10, 10.95), ("s04", 10.95, 15.30), ("s05", 15.30, 19.70),
    ("s06", 19.70, 22.10), ("s07", 22.10, 27.40), ("s08", 27.40, 32.36), ("s09", 32.36, 36.36), ("s10", 36.36, TOTAL),
]
FLOODS = [(4.40, 6.10), (32.36, 36.36)]
INK, BLUE, YEL, RED = C.INK, C.BLUE, C.YEL, C.RED

CAM = f'''<svg viewBox="0 0 300 220" width="__W__" height="__H__" style="overflow:visible">
  <rect x="18" y="52" width="270" height="160" rx="26" fill="{INK}"/>
  <rect x="96" y="14" width="100" height="56" rx="12" fill="{BLUE}" stroke="{INK}" stroke-width="9"/>
  <rect x="8" y="44" width="270" height="160" rx="26" fill="{BLUE}" stroke="{INK}" stroke-width="9"/>
  <circle cx="143" cy="124" r="66" fill="#fff" stroke="{INK}" stroke-width="9"/>
  <circle cx="143" cy="124" r="42" fill="{INK}"/><circle cx="128" cy="108" r="13" fill="#fff"/>
  <rect x="222" y="64" width="38" height="22" rx="5" fill="{YEL}" stroke="{INK}" stroke-width="6"/></svg>'''

def cam(w):
    return CAM.replace("__W__", str(w)).replace("__H__", str(int(w * .74)))

def tiles(prefix, n=30, cols=10, size=78, gap=10, fill=BLUE):
    out = ""
    for i in range(n):
        x, y = (i % cols) * (size + gap), (i // cols) * (size + gap)
        out += (f'<div id="{prefix}{i}" style="position:absolute;left:{x}px;top:{y}px;width:{size}px;height:{size}px;background:{fill};'
                f'border:5px solid {INK};box-shadow:5px 5px 0 {INK};font-family:Bangers;font-size:38px;color:#fff;display:flex;align-items:center;justify-content:center">{i+1}</div>')
    return out

ICON = {
 "kitchen": f'<svg viewBox="0 0 120 120" width="150" height="150"><rect x="20" y="52" width="70" height="36" rx="8" fill="#fff" stroke="{INK}" stroke-width="7"/><rect x="88" y="62" width="26" height="12" rx="5" fill="#fff" stroke="{INK}" stroke-width="6"/><path d="M38 40 q-6 -10 0 -20 M55 40 q-6 -10 0 -20 M72 40 q-6 -10 0 -20" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/></svg>',
 "bed": f'<svg viewBox="0 0 120 120" width="150" height="150"><rect x="12" y="60" width="96" height="30" rx="6" fill="#fff" stroke="{INK}" stroke-width="7"/><rect x="12" y="36" width="12" height="64" rx="4" fill="#fff" stroke="{INK}" stroke-width="6"/><rect x="30" y="46" width="30" height="16" rx="7" fill="{YEL}" stroke="{INK}" stroke-width="6"/></svg>',
 "tap": f'<svg viewBox="0 0 120 120" width="120" height="120"><path d="M20 50 h50 a22 22 0 0 1 22 22 v10" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M20 50 h50 a22 22 0 0 1 22 22 v10" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/><rect x="34" y="26" width="26" height="14" rx="4" fill="{YEL}" stroke="{INK}" stroke-width="5"/><path d="M92 92 q-6 10 0 14 q6 -4 0 -14" fill="{BLUE}" stroke="{INK}" stroke-width="3"/></svg>',
 "floor": f'<svg viewBox="0 0 120 120" width="120" height="120"><g stroke="{INK}" stroke-width="6"><rect x="12" y="12" width="48" height="48" fill="#fff"/><rect x="60" y="12" width="48" height="48" fill="{YEL}"/><rect x="12" y="60" width="48" height="48" fill="{YEL}"/><rect x="60" y="60" width="48" height="48" fill="#fff"/></g></svg>',
 "switch": f'<svg viewBox="0 0 120 120" width="120" height="120"><rect x="22" y="14" width="76" height="92" rx="12" fill="#fff" stroke="{INK}" stroke-width="7"/><rect x="44" y="34" width="32" height="52" rx="8" fill="{YEL}" stroke="{INK}" stroke-width="6"/><rect x="48" y="38" width="24" height="22" rx="5" fill="{INK}"/></svg>',
 "ward": f'<svg viewBox="0 0 120 120" width="120" height="120"><rect x="20" y="10" width="80" height="100" rx="6" fill="#fff" stroke="{INK}" stroke-width="7"/><line x1="60" y1="10" x2="60" y2="110" stroke="{INK}" stroke-width="6"/><circle cx="52" cy="62" r="5" fill="{INK}"/><circle cx="68" cy="62" r="5" fill="{INK}"/></svg>',
}

def person(w, shirt=BLUE):
    return (f'<svg viewBox="0 0 200 300" width="{w}" height="{int(w*1.5)}"><g stroke="{INK}" stroke-width="8" stroke-linejoin="round">'
            f'<path d="M20 300 v-70 q0 -60 80 -60 q80 0 80 60 v70 z" fill="{shirt}"/><path d="M100 172 l-14 22 14 70 14 -70 z" fill="{RED}"/>'
            f'<circle cx="100" cy="100" r="62" fill="#F4C9A0"/><path d="M40 92 q10 -64 70 -58 q50 6 50 58 q-30 -26 -66 -20 q-30 4 -54 20z" fill="{INK}"/>'
            f'<circle cx="80" cy="108" r="7" fill="{INK}" stroke="none"/><circle cx="120" cy="108" r="7" fill="{INK}" stroke="none"/>'
            f'<path d="M80 134 q20 16 40 0" fill="none"/></g></svg>')

S = {}

S["s01"] = dict(html=f"""
<div class="ch"><div class="ch1" id="s01-h1">Ek shoot</div><div class="ch2" id="s01-h2">= 30 din content!</div></div>
{panel("s01-p", 80, 520, 430, 560, "t3.jpg", "50% 40%", "SAMPLE FLAT")}
<div id="s01-cam" style="position:absolute;left:560px;top:560px">{cam(420)}</div>
{burst("s01-b", 640, 830, 330, "CLICK!", YEL, INK, 74, 12)}
<div id="s01-cal" style="position:absolute;left:100px;top:1130px;width:880px;height:270px">{tiles("s01t")}</div>
""", js=f"""
{rise("#s01-h1", 0.05)}
{pop("#s01-h2", 2.56, -2)}
tl.fromTo("#s01-p",{{opacity:0,x:-200,rotation:-14}},{{opacity:1,x:0,rotation:-4,duration:.5,ease:"expo.out"}},0.25);
tl.fromTo("#s01-p img",{{scale:1.25}},{{scale:1,duration:4,ease:"none"}},0.25);
{slam("#s01-cam", 1.84, 6, 2.2)}
{shake("#s01-pulse", 2.08, 16)}
{pop("#s01-b", 2.0, 8)}
tl.fromTo("#s01-cal > div",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.18,ease:"back.out(3)",stagger:.042}},2.88);
""")

S["s02"] = dict(html=f"""
{bubble("s02-q", 150, 420, 780, 430, "KAISE?", 190, "left")}
{burst("s02-b", 130, 860, 820, "DEKHO!", YEL, INK, 210, 15)}
""", js=f"""
{pop("#s02-q", 0.05, -4, .36)}
{slam("#s02-b", 0.86, -5, 2.6, .2)}
{shake("#s02-pulse", 1.06, 20)}
tl.fromTo("#s02-q",{{y:0}},{{y:-14,duration:.3,yoyo:true,repeat:3,ease:"sine.inOut"}},.4);
""")

S["s03"] = dict(html=f"""
<div class="ch"><div class="ch1">Shoot day!</div><div class="ch2">Morning light</div></div>
<div id="s03-sun" style="position:absolute;left:700px;top:430px;width:260px;height:260px">
  <svg viewBox="0 0 200 200" width="260" height="260"><g stroke="{INK}" stroke-width="7">
  {''.join(f'<rect x="94" y="0" width="12" height="40" rx="5" fill="{YEL}" transform="rotate({i*30} 100 100)"/>' for i in range(12))}
  <circle cx="100" cy="100" r="54" fill="{YEL}"/></g></svg></div>
{panel("s03-p", 170, 520, 740, 860, "l1.jpg", "50% 35%")}
<div id="s03-vf" style="position:absolute;left:170px;top:520px;width:740px;height:860px">
  <div style="position:absolute;left:40px;top:40px;width:70px;height:70px;border-left:8px solid #fff;border-top:8px solid #fff"></div>
  <div style="position:absolute;right:40px;top:40px;width:70px;height:70px;border-right:8px solid #fff;border-top:8px solid #fff"></div>
  <div style="position:absolute;left:40px;bottom:40px;width:70px;height:70px;border-left:8px solid #fff;border-bottom:8px solid #fff"></div>
  <div style="position:absolute;right:40px;bottom:40px;width:70px;height:70px;border-right:8px solid #fff;border-bottom:8px solid #fff"></div>
  <div style="position:absolute;left:130px;top:52px;display:flex;align-items:center;gap:12px;font-family:Bangers;font-size:46px;color:#fff;text-shadow:3px 3px 0 {INK}"><span id="s03-dot" style="width:26px;height:26px;border-radius:50%;background:{RED};border:4px solid {INK}"></span>REC 4K</div>
</div>
{nbox("s03-n", 90, 470, "DAY 1 · 7:00 AM", 50, YEL, INK, -3)}
{burst("s03-b", 560, 1140, 440, "CINEMATIC!", BLUE, "#fff", 64, 12)}
""", js=f"""
tl.fromTo("#s03-p",{{opacity:0,y:140,rotation:5}},{{opacity:1,y:0,rotation:1.5,duration:.55,ease:"expo.out"}},0.05);
tl.fromTo("#s03-vf",{{opacity:0,rotation:5}},{{opacity:1,rotation:1.5,duration:.55,ease:"expo.out"}},0.05);
tl.fromTo("#s03-p img",{{scale:1.3,x:-30}},{{scale:1.05,x:20,duration:4.8,ease:"none"}},0);
tl.fromTo("#s03-sun",{{y:240,rotation:0}},{{y:0,rotation:90,duration:1.2,ease:"power2.out"}},2.4);
tl.fromTo("#s03-dot",{{opacity:1}},{{opacity:.15,duration:.35,yoyo:true,repeat:12,ease:"steps(1)"}},0.6);
{slam("#s03-n", 0.35, -3, 2)}
{pop("#s03-b", 3.5, 6)}
{shake("#s03-pulse", 3.7, 10)}
""")

def reelcard(id_, x, inner, label, n):
    return (f'<div id="{id_}" class="box" style="left:{x}px;top:560px;width:290px;height:516px;overflow:hidden;border-radius:26px;background:{BLUE}">'
            f'{inner}<div style="position:absolute;left:16px;top:14px;font-family:Bangers;font-size:34px;color:#fff;text-shadow:3px 3px 0 {INK}">REEL #{n}</div>'
            f'<div style="position:absolute;left:105px;top:208px;width:80px;height:80px;border-radius:50%;background:rgba(255,255,255,.92);border:6px solid {INK}">'
            f'<div style="position:absolute;left:26px;top:17px;width:0;height:0;border-left:30px solid {INK};border-top:17px solid transparent;border-bottom:17px solid transparent"></div></div>'
            f'<div class="plab" style="left:0;right:0;bottom:0;text-align:center;border-width:6px 0 0 0;box-shadow:none">{label}</div></div>')

S["s04"] = dict(html=f"""
<div class="ch"><div class="ch1">Har room</div><div class="ch2">= alag reel</div></div>
{reelcard("s04-r1", 60, f'<div style="position:absolute;left:70px;top:110px">{ICON["kitchen"]}</div>', "KITCHEN", 1)}
{reelcard("s04-r2", 395, f'<div style="position:absolute;left:70px;top:110px">{ICON["bed"]}</div>', "BEDROOM", 2)}
{reelcard("s04-r3", 730, '<img src="assets/photos/l3.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:70% 40%"/>', "BALCONY", 3)}
{burst("s04-b", 330, 1150, 420, "3 REELS!", YEL, INK, 84, 12)}
""", js=f"""
tl.fromTo("#s04-r1",{{opacity:0,y:-500,rotation:-20}},{{opacity:1,y:0,rotation:-4,duration:.3,ease:"power4.in"}},1.4);
{shake("#s04-pulse", 1.7, 12)}
tl.fromTo("#s04-r2",{{opacity:0,y:-500,rotation:16}},{{opacity:1,y:0,rotation:2,duration:.3,ease:"power4.in"}},2.32);
{shake("#s04-pulse", 2.62, 12)}
tl.fromTo("#s04-r3",{{opacity:0,y:-500,rotation:-16}},{{opacity:1,y:0,rotation:5,duration:.3,ease:"power4.in"}},3.02);
{shake("#s04-pulse", 3.32, 14)}
{pop("#s04-b", 3.6, -5)}
""")

def dtile(id_, x, y, icon, label):
    return (f'<div id="{id_}" class="box" style="left:{x}px;top:{y}px;width:420px;height:300px;background:#fff">'
            f'<div style="position:absolute;left:150px;top:36px">{ICON[icon]}</div>'
            f'<div class="plab" style="left:-14px;bottom:22px">{label}</div></div>')

S["s05"] = dict(html=f"""
<div class="ch"><div class="ch1">Detail</div><div class="ch2">shots!</div></div>
{dtile("s05-a", 80, 520, "tap", "FITTINGS")}
{dtile("s05-b", 560, 540, "floor", "FLOORING")}
{dtile("s05-c", 80, 900, "switch", "SWITCHES")}
{dtile("s05-d", 560, 920, "ward", "WARDROBE")}
<div id="s05-mag" style="position:absolute;left:380px;top:640px;width:320px;height:420px">
  <svg viewBox="0 0 200 260" width="320" height="416"><g stroke="{INK}" stroke-width="10">
  <line x1="138" y1="150" x2="190" y2="240" stroke-width="30" stroke-linecap="round"/><line x1="138" y1="150" x2="190" y2="240" stroke="{RED}" stroke-width="16" stroke-linecap="round"/>
  <circle cx="86" cy="90" r="74" fill="rgba(255,255,255,.35)"/><path d="M44 70 q14 -34 50 -40" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round"/></g></svg></div>
""", js=f"""
{pop("#s05-a", 1.46, -3)}
{pop("#s05-b", 2.18, 3)}
{pop("#s05-c", 2.90, 2)}
{pop("#s05-d", 3.54, -2)}
tl.fromTo("#s05-mag",{{opacity:0,x:-300,y:-120,rotation:-20}},{{opacity:1,x:-260,y:-130,rotation:0,duration:.4,ease:"expo.out"}},0.6);
tl.to("#s05-mag",{{x:200,y:-110,duration:.35,ease:"power3.inOut"}},2.0);
tl.to("#s05-mag",{{x:-250,y:250,duration:.35,ease:"power3.inOut"}},2.72);
tl.to("#s05-mag",{{x:220,y:270,duration:.35,ease:"power3.inOut"}},3.36);
""")

S["s06"] = dict(html=f"""
<div class="ch"><div class="ch1">Carousels</div><div class="ch2">floor plan</div></div>
<div id="s06-c3" class="box" style="left:250px;top:560px;width:640px;height:720px;background:{YEL}"></div>
<div id="s06-c2" class="box" style="left:220px;top:540px;width:640px;height:720px;background:{BLUE}"></div>
<div id="s06-c1" class="box" style="left:190px;top:520px;width:640px;height:720px;background:#fff">
  <svg viewBox="0 0 600 600" width="600" height="600" style="position:absolute;left:12px;top:20px"><g fill="none" stroke="{BLUE}" stroke-width="10" stroke-linecap="square">
   <path class="fp" d="M40 40 H560 V560 H40 Z" stroke="{INK}" stroke-width="14"/>
   <path class="fp" d="M40 300 H300 V40"/><path class="fp" d="M300 300 V560"/><path class="fp" d="M300 380 H560"/><path class="fp" d="M420 380 V560"/></g>
   <g font-family="Bangers" font-size="40" fill="{INK}"><text x="90" y="180">BEDROOM</text><text x="370" y="200">LIVING</text><text x="80" y="440">KITCHEN</text><text x="320" y="490">BATH</text><text x="440" y="490">BALC.</text></g></svg>
  <div style="position:absolute;left:0;right:0;bottom:22px;display:flex;justify-content:center;gap:12px">
   <span style="width:20px;height:20px;border-radius:50%;background:{BLUE};border:4px solid {INK}"></span>{''.join(f'<span style="width:20px;height:20px;border-radius:50%;background:#fff;border:4px solid {INK}"></span>' for _ in range(4))}</div>
</div>
<div id="s06-sw" class="sfx" style="left:700px;top:1150px;font-size:110px">SWIPE →</div>
""", js=f"""
{rise("#s06-c3", .0, 80)}
{rise("#s06-c2", .08, 80)}
{rise("#s06-c1", .16, 80)}
tl.fromTo("#s06-c1 .fp",{{strokeDasharray:2200,strokeDashoffset:2200}},{{strokeDashoffset:0,duration:1.0,stagger:.12,ease:"power2.out"}},0.9);
{pop("#s06-sw", 1.6, -6)}
tl.fromTo("#s06-sw",{{x:0}},{{x:-30,duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},1.95);
""")

S["s07"] = dict(html=f"""
<div class="ch"><div class="ch1">Day in</div><div class="ch2">the life</div></div>
{panel("s07-a", 70, 480, 940, 430, "l3.jpg", "60% 40%", "SUBAH · CHAI ☕", "bl")}
{panel("s07-b", 70, 960, 940, 430, "t3.jpg", "50% 75%", "SHAAM · KIDS PLAY", "br")}
{burst("s07-sun", 830, 430, 200, "AM", YEL, INK, 60, 10)}
{burst("s07-moon", 60, 910, 200, "PM", BLUE, "#fff", 60, 10)}
""", js=f"""
tl.fromTo("#s07-a",{{opacity:0,x:-1100}},{{opacity:1,x:0,duration:.4,ease:"expo.out"}},1.7);
tl.fromTo("#s07-a img",{{scale:1.2}},{{scale:1,duration:3.6,ease:"none"}},1.7);
{pop("#s07-sun", 2.2, 8)}
tl.fromTo("#s07-b",{{opacity:0,x:1100}},{{opacity:1,x:0,duration:.4,ease:"expo.out"}},3.35);
tl.fromTo("#s07-b img",{{scale:1.25}},{{scale:1.05,duration:2,ease:"none"}},3.35);
{pop("#s07-moon", 3.5, -8)}
{shake("#s07-pulse", 3.6, 10)}
""")

S["s08"] = dict(html=f"""
<div class="ch"><div class="ch1">Sales team</div><div class="ch2">short tips</div></div>
<div id="s08-p" style="position:absolute;left:370px;top:1010px">{person(340)}</div>
{bubble("s08-a", 60, 520, 440, 300, "2 BHK?", 110, "right")}
{bubble("s08-b", 580, 520, 440, 300, "3 BHK?", 110, "left")}
{burst("s08-vs", 430, 600, 220, "VS", RED, "#fff", 90, 11)}
<div id="s08-q" class="sfx" style="left:0;width:1080px;text-align:center;top:845px;font-size:120px;color:#fff;text-shadow:9px 9px 0 {RED}">KAUNSA LEIN?</div>
""", js=f"""
tl.fromTo("#s08-p",{{opacity:0,y:300}},{{opacity:1,y:0,duration:.5,ease:"expo.out"}},0.6);
{pop("#s08-a", 2.42, -4)}
{pop("#s08-b", 3.46, 4)}
{slam("#s08-vs", 3.1, -8, 2.6)}
{slam("#s08-q", 4.14, -3, 2.2)}
{shake("#s08-pulse", 4.36, 14)}
""")

S["s09"] = dict(html=f"""
<div class="ch"><div class="ch1 wht" id="s09-h1">1 din shoot</div><div class="ch1 yel" id="s09-h2" style="font-size:132px">30 din active!</div></div>
<div id="s09-cal" class="box" style="left:80px;top:540px;width:920px;height:410px;background:#fff">
  <div style="position:absolute;left:0;right:0;top:0;height:86px;background:{RED};border-bottom:8px solid {INK};font-family:Bangers;font-size:60px;color:#fff;text-align:center;line-height:86px;text-shadow:4px 4px 0 {INK}">CONTENT CALENDAR</div>
  <div style="position:absolute;left:24px;top:112px">{tiles("s09t", 30, 10, 76, 10, YEL).replace("color:#fff", "color:" + INK)}</div>
</div>
{burst("s09-b", 250, 1000, 580, "PAGE ACTIVE!", YEL, INK, 92, 14)}
""", js=f"""
{rise("#s09-h1", 0.05)}
{slam("#s09-h2", 1.5, -2, 2)}
{rise("#s09-cal", 0.2, 120)}
tl.fromTo("#s09-cal [id^=s09t]",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.16,ease:"back.out(3)",stagger:.05}},1.6);
{slam("#s09-b", 3.22, -4, 2.4)}
{shake("#s09-pulse", 3.44, 16)}
""")

S["s10"] = dict(html=f"""
<div class="ch"><div class="ch1" style="font-size:128px">Shoot plan</div><div class="ch2" style="font-size:128px">chahiye?</div></div>
<div id="s10-cm" class="box" style="left:80px;top:520px;width:920px;height:230px;border-radius:30px">
  <div style="position:absolute;left:30px;top:40px;width:140px;height:140px;border-radius:50%;background:{YEL};border:7px solid {INK}"></div>
  <div style="position:absolute;left:200px;top:34px;font-family:Bangers;font-size:40px;color:#56586a;letter-spacing:.04em">ADD A COMMENT…</div>
  <div style="position:absolute;left:200px;top:84px;font-family:Bangers;font-size:110px;line-height:1;color:{BLUE};text-shadow:5px 5px 0 {INK}"><span id="s10-ty"></span><span id="s10-car" style="color:{INK}">|</span></div>
</div>
{burst("s10-b", 560, 690, 460, "COMMENT<br>SHOOT!", RED, "#fff", 70, 13)}
<div id="s10-f" class="box" style="left:140px;top:1000px;width:800px;height:340px;border-radius:34px;background:{BLUE}">
  <div style="position:absolute;left:34px;top:40px;width:150px;height:150px;border-radius:50%;background:#fff;border:7px solid {INK};display:flex;align-items:center;justify-content:center">{logo(120)}</div>
  <div style="position:absolute;left:214px;top:38px;font-family:Bangers;font-size:72px;line-height:1;color:#fff;text-shadow:5px 5px 0 {INK}">ACROSSMEDIA</div>
  <div style="position:absolute;left:216px;top:118px;font-family:Bangers;font-size:36px;color:{YEL};letter-spacing:.05em">REAL ESTATE MARKETING TIPS</div>
  <div id="s10-btn" style="position:absolute;left:214px;top:200px;width:330px;height:96px;border-radius:20px;background:{YEL};border:7px solid {INK};box-shadow:7px 7px 0 {INK};font-family:Bangers;font-size:60px;text-align:center;line-height:84px;color:{INK}">FOLLOW</div>
</div>
<div id="s10-cur" style="position:absolute;left:600px;top:1250px"><svg viewBox="0 0 24 24" width="110" height="110"><path d="M4 2l16 9-7 2-3 7z" fill="#fff" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/></svg></div>
""", js=f"""
{rise("#s10-cm", 0.2, 80)}
tl.set("#s10-ty",{{textContent:""}},0);
["S","SH","SHO","SHOO","SHOOT"].forEach((t,i)=>tl.set("#s10-ty",{{textContent:t}},2.7+i*.1));
tl.fromTo("#s10-car",{{opacity:1}},{{opacity:0,duration:.3,yoyo:true,repeat:14,ease:"steps(1)"}},0.3);
{slam("#s10-b", 3.1, 8, 2.4)}
{shake("#s10-pulse", 3.32, 14)}
{rise("#s10-f", 3.65, 160)}
tl.fromTo("#s10-cur",{{opacity:0,x:260,y:200}},{{opacity:1,x:-180,y:0,duration:.5,ease:"power3.out"}},4.3);
tl.fromTo("#s10-btn",{{scale:1}},{{scale:.86,duration:.08,yoyo:true,repeat:1}},4.85);
tl.set("#s10-btn",{{textContent:"FOLLOWING ✓",background:"#ffffff",fontSize:"46px"}},4.95);
{shake("#s10-pulse", 4.95, 8)}
""")

CUES = []
for sid, a, b in SCENES[1:]:
    CUES.append(("whoosh", a, .5))
CUES += [("impact", 1.86, .55), ("click", 2.0, .5), ("pop", 2.6, .4), ("pop", 4.48, .5), ("impact", 5.28, .6),
         ("impact", 6.48, .45), ("pop2", 9.62, .45), ("impact", 12.62, .5), ("impact", 13.56, .5), ("impact", 14.27, .5), ("pop", 14.6, .4),
         ("pop3", 16.78, .45), ("pop3", 17.5, .45), ("pop3", 18.22, .45), ("pop3", 18.86, .45), ("whoosh2", 21.3, .45),
         ("whoosh2", 23.8, .4), ("whoosh2", 25.45, .4), ("pop", 29.84, .45), ("impact", 30.52, .5), ("pop", 30.88, .45), ("impact", 31.56, .6),
         ("impact", 33.88, .5), ("impact", 35.6, .6), ("typing", 39.06, .5), ("impact", 39.48, .55), ("click", 41.22, .6), ("ding", 41.32, .4)]

if __name__ == "__main__":
    C.build(ROOT, "07", TOTAL, SCENES, S, CUES, FLOODS)
