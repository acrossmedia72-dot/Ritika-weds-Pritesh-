#!/usr/bin/env python3
"""Reel 10 (BLUEPRINT theme): "What if AcrossMedia handled your bathware page?" — comment keyword BATH."""
import os, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ROOT))
import blueprint as B
from blueprint import dim, draw_dim, note, stamp, stampin, print_, sheet, drawin, rise, pop, fade, type_, logo, cta

TOTAL = 53.7
SCENES = [
    ("s01", 0.00, 6.60), ("s02", 6.60, 10.80), ("s03", 10.80, 15.48), ("s04", 15.48, 20.20), ("s05", 20.20, 23.90),
    ("s06", 23.90, 28.50), ("s07", 28.50, 31.65), ("s08", 31.65, 34.70), ("s09", 34.70, 38.35), ("s10", 38.35, 42.75),
    ("s11", 42.75, 47.30), ("s12", 47.30, TOTAL),
]
FLOODS = [(20.20, 23.90), (42.75, 47.30)]
INK, YEL, RED, NAVY = B.INK, B.YEL, B.RED, B.NAVY

BATHROOM = """<svg viewBox="0 0 800 640" width="__W__" height="__H__" style="overflow:visible">
 <path class="ln" d="M20 620 H780"/><path class="ln th" d="M20 20 V620 M780 20 V620"/>
 <path class="ln th" d="M40 80 H420 M40 140 H420 M40 200 H420 M40 260 H420 M40 320 H420 M120 20 V380 M220 20 V380 M320 20 V380"/>
 <path class="ln fat" d="M40 420 H460 V470 Q460 600 330 600 H170 Q40 600 40 470 Z"/>
 <path class="ln" d="M110 600 V620 M390 600 V620"/>
 <path class="ln" d="M380 420 V120 Q380 70 330 70 H290"/><path class="ln fat" d="M250 60 H330 M290 60 V80"/>
 <path class="ln y th" d="M260 100 L250 140 M290 100 L290 150 M320 100 L330 140"/>
 <path class="ln fat" d="M560 360 H740 Q740 430 650 430 Q560 430 560 360 Z"/><path class="ln" d="M650 430 V620 M620 620 H680"/>
 <path class="ln" d="M650 360 V320 H690"/><ellipse class="ln" cx="650" cy="180" rx="80" ry="110"/>
</svg>"""

def bathroom(w):
    return BATHROOM.replace("__W__", str(w)).replace("__H__", str(int(w * .8)))

ICON = {
 "tap": '<path class="ln n fat" d="M30 70 H110 Q140 70 140 100 V120"/><path class="ln n fat" d="M60 70 V40 M40 40 H80"/><path class="ln n" d="M140 135 V160"/>',
 "shower": '<path class="ln n fat" d="M30 160 V40 Q30 20 50 20 H110"/><path class="ln n fat" d="M90 20 H150 L140 40 H100 Z"/><path class="ln n th" d="M105 55 L100 80 M120 55 V85 M135 55 L140 80"/>',
 "basin": '<path class="ln n fat" d="M20 70 H160 Q160 140 90 140 Q20 140 20 70 Z"/><path class="ln n fat" d="M90 70 V40 H120"/><path class="ln n" d="M90 140 V170"/>',
}

def icon(k, s=170):
    return f'<svg viewBox="0 0 180 180" width="{s}" height="{s}">{ICON[k]}</svg>'

def cat_tile(i, x, k, label):
    return (f'<div id="s02-t{i}" style="position:absolute;left:{x}px;top:110px;width:260px;height:360px;background:#fff;border:3px solid {NAVY}">'
            f'<div style="position:absolute;left:45px;top:50px">{icon(k)}</div>'
            f'<div class="mono" style="position:absolute;left:0;right:0;bottom:20px;text-align:center;font-size:24px;color:{NAVY}">{label}</div></div>')

def person(color=INK):
    return (f'<svg viewBox="0 0 120 220" width="200" height="366"><g fill="none" stroke="{color}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">'
            f'<circle class="pp" cx="60" cy="40" r="30"/><path class="pp" d="M10 210 V140 Q10 90 60 90 Q110 90 110 140 V210"/></g></svg>')

S = {}

S["s01"] = dict(html=f"""
<div class="bh"><div class="bh1">Bathroom pe <span class="hl">laakhon</span></div><div class="bh2" id="s01-h2">par page itna boring?</div></div>
<div id="s01-d" style="position:absolute;left:140px;top:560px">{bathroom(800)}</div>
{dim("s01-dw", 140, 1220, 800, "2400 MM")}
{dim("s01-dh", 960, 560, 640, "3000 MM", True)}
{stamp("s01-st", 330, 820, "BORING", B.RED, 130, -10)}
""", js=f"""
{drawin("#s01-d .ln", 0.2, 1.4, .05)}
{draw_dim("s01-dw", 1.2)}{draw_dim("s01-dh", 1.4, True)}
tl.fromTo("#s01-h2",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.4,ease:"expo.out"}},2.76);
{stampin("#s01-st", 5.28, -10)}
tl.to("#s01-d",{{opacity:.35,duration:.3}},5.3);
""")

S["s02"] = dict(html=f"""
<div class="bh"><div class="bh1">White background</div><div class="bh2">tap · shower · basin</div></div>
{sheet("s02-s", 80, 520, 920, 720, cat_tile(1, 40, "tap", "TAP · SKU 101") + cat_tile(2, 330, "shower", "SHOWER · SKU 102") + cat_tile(3, 620, "basin", "BASIN · SKU 103")
  + f'<div class="mono" style="position:absolute;left:40px;top:520px;font-size:30px;color:{NAVY}">PRODUCT CATALOGUE · PAGE 01 OF 80</div>'
  + f'<div style="position:absolute;left:40px;top:580px;width:840px;height:12px;background:rgba(7,30,112,.15)"></div><div style="position:absolute;left:40px;top:610px;width:600px;height:12px;background:rgba(7,30,112,.15)"></div>', "SHEET A-02 · CATALOGUE")}
{note("s02-n", 640, 1250, "yawn…", 60, YEL, -4, "left")}
""", js=f"""
{rise("#s02-s", 0.05, 100)}
{pop("#s02-t1", 1.54)}{pop("#s02-t2", 2.26)}{pop("#s02-t3", 3.22)}
{fade("#s02-n", 3.6)}
""")

def post(i, x, y):
    return (f'<div class="pst" id="s03-p{i}" style="left:{x}px;top:{y}px"><div style="position:absolute;left:62px;top:28px">{icon("tap", 150)}</div>'
            f'<div class="mono" style="position:absolute;left:0;right:0;bottom:12px;text-align:center;font-size:20px;color:{NAVY}">#NEWARRIVAL</div></div>')

S["s03"] = dict(html=f"""
<div class="bh"><div class="bh1">Copy · paste</div><div class="bh2">wahi photos, wahi captions</div></div>
<div id="s03-g" style="position:absolute;left:105px;top:520px;width:870px;height:870px">{"".join(post(i, (i % 3) * 290, (i // 3) * 290) for i in range(9))}</div>
{stamp("s03-a", 120, 760, "✕ NO FEEL", B.RED, 80, -8)}
{stamp("s03-b", 420, 1040, "✕ NO LIFESTYLE", B.RED, 80, 6)}
""", css=f""".pst{{position:absolute;width:270px;height:270px;background:#fff;border:3px solid {NAVY}}}""",
js=f"""
tl.fromTo("#s03-g .pst",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.2,stagger:.09,ease:"back.out(2)"}},0.1);
{stampin("#s03-a", 2.8, -8)}
{stampin("#s03-b", 3.64, 6)}
""")

S["s04"] = dict(html=f"""
<div class="bh"><div class="bh1">Koi yaad</div><div class="bh2">nahi rakhta…</div></div>
<div id="s04-a" class="who" style="left:70px">{person()}<div class="mono lab">ARCHITECT</div></div>
<div id="s04-b" class="who" style="left:410px">{person()}<div class="mono lab">CONTRACTOR</div></div>
<div id="s04-c" class="who" style="left:750px">{person()}<div class="mono lab">HOMEOWNER</div></div>
<div id="s04-q" style="position:absolute;left:0;width:1080px;top:560px;display:flex;justify-content:space-around;padding:0 80px">
  <span class="qq">?</span><span class="qq">?</span><span class="qq">?</span></div>
{stamp("s04-st", 200, 1180, "BRAND FORGOTTEN", B.RED, 84, -6)}
""", css=f""".who{{position:absolute;top:740px;width:260px;text-align:center}} .who svg{{display:block;margin:0 auto}}
.lab{{font-size:28px;color:{YEL};margin-top:14px}} .qq{{font-family:Marker;font-size:130px;color:{INK}}}""",
js=f"""
{drawin("#s04-a .pp", 0.1, .6, .05, 800)}{rise("#s04-a .lab", .4, 20)}
{drawin("#s04-b .pp", 0.88, .6, .05, 800)}{rise("#s04-b .lab", 1.2, 20)}
{drawin("#s04-c .pp", 1.9, .6, .05, 800)}{rise("#s04-c .lab", 2.2, 20)}
tl.fromTo("#s04-q .qq",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.3,stagger:.12,ease:"back.out(2)"}},2.7);
{stampin("#s04-st", 3.56, -6)}
""")

S["s05"] = dict(html=f"""
<div class="bh"><div class="bh1 nv">Ab socho…</div><div class="bh2 rd">agar AcrossMedia handle kare?</div></div>
<div id="s05-c" style="position:absolute;left:290px;top:560px;width:500px;height:500px;border-radius:50%;border:6px solid {NAVY};display:flex;align-items:center;justify-content:center;background:#fff">
  {logo(380, 30, 24, NAVY, B.BG2)}</div>
<svg id="s05-ring" viewBox="0 0 640 640" width="640" height="640" style="position:absolute;left:220px;top:490px"><circle cx="320" cy="320" r="310" fill="none" stroke="{NAVY}" stroke-width="3" stroke-dasharray="14 12"/></svg>
<div id="s05-tag" class="mono" style="position:absolute;left:0;width:1080px;top:1170px;text-align:center;font-size:40px;color:{NAVY}">@YOURBATHBRAND × ACROSSMEDIA</div>
""", js=f"""
tl.fromTo("#s05-c",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.5,ease:"back.out(1.8)"}},0.9);
tl.fromTo("#s05-ring",{{rotation:0,opacity:0}},{{rotation:120,opacity:1,duration:3.6,ease:"none"}},0.1);
{rise("#s05-tag", 2.6, 30)}
""")

AFTER = f"""<div style="position:absolute;inset:0;background:linear-gradient(160deg,#2a1e14 0%,#6b4a2a 55%,#c89a5a 100%)"></div>
<div style="position:absolute;left:300px;top:0;width:300px;height:360px;background:radial-gradient(ellipse at 50% 0,rgba(255,220,150,.8),transparent 70%)"></div>
<div style="position:absolute;left:0;right:0;top:0;bottom:0;opacity:.95">{bathroom(800).replace('class="ln', 'style="stroke:#FFD9A0" class="ln')}</div>"""

S["s06"] = dict(html=f"""
<div class="bh"><div class="bh1">Luxury makeovers</div><div class="bh2">before → after</div></div>
<div id="s06-box" style="position:absolute;left:100px;top:540px;width:880px;height:740px;border:4px solid {INK};overflow:hidden">
  <div style="position:absolute;left:40px;top:40px;opacity:.75">{bathroom(800)}</div>
  <div id="s06-after" style="position:absolute;inset:0">{AFTER.replace('<div style="position:absolute;left:0;right:0;top:0;bottom:0;opacity:.95">', '<div style="position:absolute;left:40px;top:40px">')}</div>
  <div id="s06-bar" style="position:absolute;left:0;top:0;width:8px;height:740px;background:{YEL};box-shadow:0 0 30px {YEL}"></div>
  <div class="mono tagb" style="left:24px">BEFORE</div><div class="mono tagb" id="s06-at" style="right:24px;background:{YEL};color:{NAVY}">AFTER</div>
</div>
""", css=f""".tagb{{position:absolute;top:24px;font-size:28px;padding:6px 16px;background:{NAVY};color:{INK}}}""",
js=f"""
{rise("#s06-box", 0.05, 100)}
tl.fromTo("#s06-after",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:1.6,ease:"power2.inOut"}},1.9);
tl.fromTo("#s06-bar",{{x:0}},{{x:872,duration:1.6,ease:"power2.inOut"}},1.9);
{fade("#s06-at", 3.3)}
""")

def feat(i, x, inner, label):
    return (f'<div class="ft" id="s07-f{i}" style="left:{x}px"><svg viewBox="0 0 200 240" width="250" height="300">{inner}</svg>'
            f'<div class="mono" style="font-size:26px;color:{YEL};text-align:center;margin-top:10px">{label}</div></div>')

RAIN = '<path class="ln fat" d="M30 40 H170"/><path class="ln" d="M100 10 V40"/>' + "".join(f'<path class="drp ln y" id="s07-d{i}" d="M{45 + i*22} 60 V80"/>' for i in range(6))
SEAT = '<path class="ln fat" d="M30 170 H170 Q170 220 100 220 Q30 220 30 170 Z"/><g id="s07-lid"><path class="ln fat" d="M30 160 H170"/></g><path class="ln" d="M40 170 V140"/>'
SENS = '<path class="ln fat" d="M20 60 H120 Q150 60 150 90 V110"/><path class="ln fat" d="M50 60 V30"/><circle class="ln y" cx="90" cy="45" r="6"/>' + "".join(f'<path class="sw ln y th" d="M150 {130 + i*20} V{140 + i*20}"/>' for i in range(4))

S["s07"] = dict(html=f"""
<div class="bh"><div class="bh1">Satisfying reels</div><div class="bh2">slow-mo, ASMR, loops</div></div>
{feat(1, 60, RAIN, "RAIN SHOWER")}
{feat(2, 415, SEAT, "SOFT-CLOSE SEAT")}
{feat(3, 770, SENS, "SENSOR TAP")}
""", css=f""".ft{{position:absolute;top:640px;width:250px}} #s07-lid{{transform-origin:40px 160px}}""",
js=f"""
{pop("#s07-f1", 0.05)}{pop("#s07-f2", 1.0)}{pop("#s07-f3", 2.1)}
for(let i=0;i<6;i++){{ tl.fromTo("#s07-d"+i,{{y:0,opacity:1}},{{y:120,opacity:0,duration:.6,repeat:4,ease:"power1.in"}},0.1+i*.09); }}
tl.fromTo("#s07-lid",{{rotation:-80}},{{rotation:0,duration:1.4,ease:"power1.inOut"}},1.2);
tl.fromTo("#s07-f3 .sw",{{opacity:0}},{{opacity:1,duration:.1,stagger:.1,repeat:2,yoyo:true}},2.3);
""")

S["s08"] = dict(html=f"""
<div class="bh"><div class="bh1">Collabs</div><div class="bh2">architects × designers</div></div>
<div id="s08-a" class="av" style="left:110px">{person(YEL)}<div class="mono" style="font-size:28px;color:{INK};margin-top:10px">@ARCHITECT</div></div>
<div id="s08-x" style="position:absolute;left:470px;top:700px;font-family:Anton;font-size:180px;color:{INK}">×</div>
<div id="s08-b" class="av" style="left:700px">{person(YEL)}<div class="mono" style="font-size:28px;color:{INK};margin-top:10px">@DESIGNER</div></div>
{stamp("s08-st", 300, 1180, "CO-CREATED", YEL, 84, -5)}
""", css=""".av{position:absolute;top:640px;width:280px;text-align:center} .av svg{display:block;margin:0 auto}""",
js=f"""
{drawin("#s08-a .pp", 0.05, .6, .05, 800)}{drawin("#s08-b .pp", 0.6, .6, .05, 800)}
{pop("#s08-x", 1.0)}
{stampin("#s08-st", 2.1, -5)}
""")

S["s09"] = dict(html=f"""
<div class="bh"><div class="bh1" style="font-size:112px">Ceramic ya stone?</div><div class="bh2">comparison carousels</div></div>
{sheet("s09-a", 70, 540, 440, 560, f'<div style="position:absolute;left:110px;top:120px">{icon("basin", 220)}</div><div style="position:absolute;left:0;right:0;bottom:40px;text-align:center;font-family:Anton;font-size:64px;color:{NAVY}">CERAMIC</div>', "SLIDE 1 / 5")}
{sheet("s09-b", 570, 540, 440, 560, f'<div style="position:absolute;left:110px;top:120px">{icon("basin", 220)}</div><div style="position:absolute;left:0;right:0;bottom:40px;text-align:center;font-family:Anton;font-size:64px;color:{NAVY}">STONE</div>', "SLIDE 2 / 5")}
<div id="s09-vs" style="position:absolute;left:460px;top:740px;width:160px;height:160px;border-radius:50%;background:{YEL};font-family:Anton;font-size:72px;color:{NAVY};text-align:center;line-height:160px">VS</div>
<div id="s09-dots" style="position:absolute;left:0;width:1080px;top:1150px;display:flex;justify-content:center;gap:16px">{"".join(f'<span style="width:22px;height:22px;border-radius:50%;background:{YEL if i == 0 else "transparent"};border:3px solid {YEL}"></span>' for i in range(5))}<span class="mono" style="font-size:28px;color:{YEL};margin-left:18px">SWIPE →</span></div>
""", js=f"""
{rise("#s09-a", 0.05, 80)}{rise("#s09-b", 0.82, 80)}
{pop("#s09-vs", 1.2)}
{fade("#s09-dots", 2.7)}
tl.to("#s09-a, #s09-b",{{x:-30,duration:.25,yoyo:true,repeat:1,ease:"sine.inOut"}},2.9);
""")

S["s10"] = dict(html=f"""
<div class="bh"><div class="bh1">Locator ads</div><div class="bh2">lead → nearest showroom</div></div>
<div id="s10-m" style="position:absolute;left:80px;top:520px;width:920px;height:780px;border:4px solid {INK};overflow:hidden">
  <svg viewBox="0 0 920 780" width="920" height="780"><g class="rd">
   <path class="ln th" d="M0 200 H920 M0 520 H920 M240 0 V780 M640 0 V780 M0 700 L920 60"/></g>
   <path id="s10-route" class="ln y fat" stroke-dasharray="18 14" d="M160 640 L240 520 L640 520 L640 260"/></svg>
  <div id="s10-me" style="position:absolute;left:136px;top:616px;width:48px;height:48px;border-radius:50%;background:{INK};border:8px solid {B.BG2}"></div>
  <div class="pin" id="s10-p1" style="left:610px;top:180px"></div><div class="pin" id="s10-p2" style="left:820px;top:610px;opacity:.5"></div><div class="pin" id="s10-p3" style="left:330px;top:90px;opacity:.5"></div>
</div>
<div id="s10-l" class="mono" style="position:absolute;left:260px;top:1320px;background:{YEL};color:{NAVY};font-size:30px;padding:10px 18px">NEAREST SHOWROOM · 2.4 KM</div>
""", css=f""".pin{{position:absolute;width:60px;height:60px}} .pin::before{{content:"";position:absolute;inset:0;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:{B.RED};border:5px solid {INK}}}""",
js=f"""
{rise("#s10-m", 0.05, 80)}
{drawin("#s10-m .rd .ln", 0.3, .9, .08, 1400)}
tl.fromTo("#s10-m .pin",{{opacity:0,y:-120}},{{opacity:1,y:0,duration:.35,stagger:.15,ease:"bounce.out"}},0.9);
tl.set("#s10-p2, #s10-p3",{{opacity:.5}},1.6);
tl.fromTo("#s10-route",{{opacity:0}},{{opacity:1,duration:.1}},1.93);
tl.fromTo("#s10-route",{{strokeDashoffset:900}},{{strokeDashoffset:0,duration:1.2,ease:"power2.out"}},1.93);
{pop("#s10-l", 3.25)}
""")

BOARD = [("l3.jpg", 60, 560, 440, 360, -4, "60% 40%"), ("l2.jpg", 560, 520, 420, 380, 3, "50% 40%"), ("l1.jpg", 120, 960, 380, 330, 3, "50% 30%"), ("t1.jpg", 560, 940, 420, 340, -3, "50% 40%")]

S["s11"] = dict(html=f"""
<div class="bh"><div class="bh1 nv">Catalogue nahi…</div><div class="bh2 rd" id="s11-h2">inspiration board!</div></div>
{sheet("s11-cat", 200, 600, 680, 600, f'<div style="position:absolute;left:60px;top:120px;font-family:Anton;font-size:96px;color:{NAVY}">CATALOGUE</div><div class="mono" style="position:absolute;left:64px;top:250px;font-size:28px;color:{NAVY}">PG 01 · SKU 101-180</div>', "OLD PAGE")}
<svg id="s11-x" viewBox="0 0 680 600" width="680" height="600" style="position:absolute;left:200px;top:600px"><path class="ln r fat" d="M40 40 L640 560 M640 40 L40 560" style="stroke-width:16"/></svg>
{"".join(print_(f"s11-p{i}", x, y, w, h, img, pos) for i, (img, x, y, w, h, r, pos) in enumerate(BOARD))}
""", js=f"""
{rise("#s11-cat", 0.05, 60)}
{drawin("#s11-x .ln", 1.65, .4, .12, 900)}
tl.to("#s11-cat, #s11-x",{{opacity:0,scale:.9,duration:.3}},2.4);
""" + "".join(f'tl.fromTo("#s11-p{i}",{{opacity:0,y:-300,rotation:{r*4}}},{{opacity:1,y:0,rotation:{r},duration:.4,ease:"back.out(1.4)"}},{2.6 + i*.15:.2f});' for i, (img, x, y, w, h, r, pos) in enumerate(BOARD)))

S["s12"] = cta("s12", "Free page audit", "chahiye?", "BATH", 2.22, 3.10)

XH = [(0, 300, 700), (3, 820, 1100), (7, 540, 900), (11, 260, 1200), (15, 800, 700), (20, 540, 820), (24, 300, 1000), (29, 760, 760),
      (33, 540, 820), (37, 300, 900), (40, 700, 700), (44, 540, 1000), (48, 800, 640), (52, 540, 1200)]

CUES = [("whoosh", a, .45) for sid, a, b in SCENES[1:]]
CUES += [("riser", 1.9, .25), ("impact", 5.28, .6), ("pop", 8.16, .45), ("pop", 8.88, .45), ("pop", 9.84, .45), ("tick", 10.9, .4),
         ("impact", 13.6, .55), ("impact", 14.44, .55), ("pop3", 15.64, .4), ("pop3", 16.42, .4), ("pop3", 17.44, .4), ("impact", 19.04, .55),
         ("ding", 21.1, .45), ("whoosh3", 25.8, .4), ("ding", 27.1, .35), ("pop2", 28.6, .4), ("pop2", 29.56, .4), ("pop2", 30.64, .4),
         ("pop", 32.6, .4), ("impact", 33.76, .55), ("pop", 34.72, .4), ("pop", 35.52, .4), ("whoosh2", 37.5, .4),
         ("pop3", 39.25, .4), ("pop3", 39.4, .4), ("pop3", 39.55, .4), ("ding", 41.6, .45), ("glitch", 44.4, .25), ("pop", 45.36, .4), ("pop", 45.66, .4),
         ("typing", 49.15, .5), ("impact", 49.52, .55), ("click", 51.5, .6), ("ding", 51.6, .4)]

if __name__ == "__main__":
    B.build(ROOT, "10", TOTAL, SCENES, S, CUES, FLOODS, XH)
