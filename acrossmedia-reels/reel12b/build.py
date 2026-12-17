#!/usr/bin/env python3
"""Reel 12 (BLUEPRINT theme): "Log building nahi, builder pe trust karte hain" — comment keyword FOUNDER."""
import os, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ROOT))
import blueprint as B
from blueprint import dim, draw_dim, note, stamp, stampin, print_, sheet, drawin, rise, pop, fade, type_, logo, cta

TOTAL = 44.1
SCENES = [
    ("s01", 0.00, 7.00), ("s02", 7.00, 14.00), ("s03", 14.00, 20.90), ("s04", 20.90, 24.10), ("s05", 24.10, 27.00),
    ("s06", 27.00, 29.00), ("s07", 29.00, 31.50), ("s08", 31.50, 33.90), ("s09", 33.90, 37.40), ("s10", 37.40, TOTAL),
]
FLOODS = [(20.90, 24.10), (33.90, 37.40)]
INK, YEL, RED, NAVY = B.INK, B.YEL, B.RED, B.NAVY

def tower(w=300, color=NAVY):
    win = "".join(f'<path d="M{70 + c*60} {80 + r*60} h30 v34 h-30 z"/>' for r in range(6) for c in range(3))
    return (f'<svg viewBox="0 0 300 480" width="{w}" height="{int(w*1.6)}"><g class="tw" fill="none" stroke="{color}" stroke-width="6" stroke-linejoin="round">'
            f'<path d="M40 470 V40 H260 V470 Z"/><path d="M10 470 H290"/>{win}<path d="M130 470 v-60 h40 v60"/></g></svg>')

def person(color=INK, w=120):
    return (f'<svg viewBox="0 0 120 220" width="{w}" height="{int(w*1.83)}"><g fill="none" stroke="{color}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">'
            f'<circle class="pp" cx="60" cy="40" r="30"/><path class="pp" d="M10 210 V140 Q10 90 60 90 Q110 90 110 140 V210"/></g></svg>')

CURSOR = f'<svg viewBox="0 0 24 24" width="100" height="100"><path d="M4 2l16 9-7 2-3 7z" fill="#fff" stroke="{NAVY}" stroke-width="1.4" stroke-linejoin="round"/></svg>'

S = {}

def card(i, x, title):
    return sheet(f"s01-c{i}", x, 560, 440, 760, f'''
  <div style="position:absolute;left:100px;top:66px">{tower(240)}</div>
  <div class="mono" style="position:absolute;left:30px;top:650px;font-size:28px;color:{NAVY}">📍 SAME LOCATION</div>
  <div class="mono" style="position:absolute;left:30px;top:696px;font-size:28px;color:{NAVY}">₹ SAME PRICE</div>
  <div id="s01-f{i}" style="position:absolute;left:145px;top:470px;width:150px;height:150px;border-radius:50%;overflow:hidden;border:6px solid {YEL};background:url(assets/photos/l1.jpg) 50% 18%/cover"></div>''', title)

S["s01"] = dict(html=f"""
<div class="bh"><div class="bh1">2 projects</div><div class="bh2">same sab… kisko chunega?</div></div>
{card(0, 70, "PROJECT A")}{card(1, 570, "PROJECT B")}
<div id="s01-vs" style="position:absolute;left:470px;top:880px;width:140px;height:140px;border-radius:50%;background:{YEL};color:{NAVY};font-family:Anton;font-size:72px;display:flex;align-items:center;justify-content:center">VS</div>
<div id="s01-cur" style="position:absolute;left:760px;top:1100px">{CURSOR}</div>
{stamp("s01-st", 620, 1330, "CHOSEN ✓", YEL, 66, -5)}
""", js=f"""
{rise("#s01-c0", 0.1, 100)}{rise("#s01-c1", 0.3, 100)}
{pop("#s01-vs", 1.3)}
tl.set("#s01-f0",{{opacity:0}},0);
tl.fromTo("#s01-f1",{{opacity:0,scale:0}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2.4)"}},4.88);
tl.fromTo("#s01-cur",{{opacity:0,x:-500,y:200}},{{opacity:1,x:0,y:0,duration:.6,ease:"power3.out"}},5.4);
tl.to("#s01-c0",{{opacity:.35,duration:.3}},6.0);
{stampin("#s01-st", 6.1, -5)}
""")

S["s02"] = dict(html=f"""
<div class="bh"><div class="bh1">Life ki sabse badi khareed</div><div class="bh2">trust pehle, building baad mein</div></div>
<div id="s02-sc" style="position:absolute;left:90px;top:640px;width:900px;height:620px">
  <svg viewBox="0 0 900 620" width="900" height="620"><g class="ln fat"><path d="M450 40 V560"/><path d="M200 560 H700"/><path d="M110 150 H790"/>
   <path d="M110 150 L40 330 H180 Z"/><path d="M790 150 L720 330 H860 Z"/></g></svg>
  <div id="s02-l" style="position:absolute;left:40px;top:250px;width:140px;text-align:center"><div style="transform:translateY(-60px)">{tower(140, INK)}</div><div class="mono" style="font-size:24px;color:{INK}">BUILDING</div></div>
  <div id="s02-r" style="position:absolute;left:720px;top:150px;width:140px;text-align:center"><div style="font-family:Anton;font-size:84px;color:{YEL}">♥</div><div class="mono" style="font-size:24px;color:{YEL}">BUILDER<br>TRUST</div></div>
</div>
""", js=f"""
{drawin("#s02-sc .ln path", 0.1, .9, .08, 900)}
{fade("#s02-l", .7)}{fade("#s02-r", .9)}
tl.fromTo("#s02-sc svg",{{rotation:0}},{{rotation:-8,duration:.6,ease:"back.out(2)",transformOrigin:"450px 40px"}},5.48);
tl.fromTo("#s02-l",{{y:0}},{{y:-130,duration:.6,ease:"back.out(2)"}},5.48);
tl.fromTo("#s02-r",{{y:0}},{{y:120,duration:.6,ease:"back.out(2)"}},5.48);
""")

S["s03"] = dict(html=f"""
<div class="bh"><div class="bh1">Developers?</div><div class="bh2">camera ke peeche</div></div>
{sheet("s03-pg", 170, 560, 740, 820, f'''
  <div style="position:absolute;left:30px;top:80px;font-family:Anton;font-size:52px;color:{NAVY}">@BUILDERPAGE</div>
  {"".join(f'<div style="position:absolute;left:{30 + (i % 3)*226}px;top:{170 + (i // 3)*196}px;width:214px;height:184px;background:rgba(7,30,112,.08);display:flex;align-items:center;justify-content:center">{tower(90)}</div>' for i in range(6))}
  <div id="s03-r0" class="row3" style="top:580px">FOUNDER <b>?</b></div><div id="s03-r1" class="row3" style="top:650px">TEAM <b>?</b></div><div id="s03-r2" class="row3" style="top:720px">SOCH <b>?</b></div>''', "PROFILE AUDIT")}
{stamp("s03-st", 300, 1250, "FACELESS", RED, 100, -6)}
""", css=f""".row3{{position:absolute;left:30px;width:680px;height:60px;font-family:Anton;font-size:46px;color:{B.NAVY};border-bottom:2px dashed rgba(7,30,112,.3)}} .row3 b{{color:{B.RED};float:right}}""",
js=f"""
{rise("#s03-pg", 0.1, 100)}
""" + "".join(f'tl.fromTo("#s03-r{i}",{{opacity:0,x:-40}},{{opacity:1,x:0,duration:.25,ease:"back.out(2)"}},{t});' for i, t in enumerate([3.8, 5.32, 6.16])) + f"""
{stampin("#s03-st", 6.4, -6)}
""")

S["s04"] = dict(html=f"""
<div class="bh"><div class="bh1 nv">Hum laate hain</div><div class="bh2 rd">camera pe — bina awkward</div></div>
<div id="s04-cam" style="position:absolute;left:240px;top:560px;width:600px;height:400px">
  <svg viewBox="0 0 600 400" width="600" height="400"><g fill="none" stroke="{NAVY}" stroke-width="10" stroke-linejoin="round">
   <path d="M40 110 H420 V350 H40 Z"/><path d="M420 180 L560 110 V350 L420 280"/><circle cx="130" cy="60" r="44"/><circle cx="290" cy="60" r="44"/></g>
   <circle id="s04-rec" cx="90" cy="160" r="18" fill="{RED}"/></svg></div>
<div id="s04-r" style="position:absolute;left:0;width:1080px;top:1040px;text-align:center"><span class="hl" style="font-family:Marker;font-size:90px">REC ● natural</span></div>
""", js=f"""
tl.fromTo("#s04-cam",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},0.1);
tl.fromTo("#s04-rec",{{opacity:1}},{{opacity:.2,duration:.35,yoyo:true,repeat:7,ease:"steps(1)"}},0.6);
tl.fromTo("#s04-r",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.35,ease:"back.out(2)"}},2.06);
""")

def fmt(cur):
    names = ["FOUNDER STORY", "SITE WALK", "BUYER Q&A", "TEAM BTS"]
    out = "".join(f'<div class="fm" style="background:{YEL if i == cur else "transparent"};color:{NAVY if i == cur else INK};border-color:{YEL if i <= cur else "rgba(242,246,255,.5)"}">{n}</div>' for i, n in enumerate(names))
    return f'<div class="fms" id="fms{cur}">{out}</div>'

FM_CSS = f""".fms{{position:absolute;left:70px;width:940px;top:470px;display:flex;gap:10px}}
.fm{{flex:1;border:3px solid;padding:12px 6px;text-align:center;font-family:'JetBrains Mono';font-weight:500;font-size:24px;white-space:nowrap}}"""

S["s05"] = dict(html=f"""
<div class="bh"><div class="bh1">Founder ki story</div><div class="bh2">kaise shuru hua</div></div>
{fmt(0)}
{print_("s05-p", 160, 620, 760, 620, "l1.jpg", "50% 25%", "EP. 01 · THE BEGINNING")}
{note("s05-n", 600, 1250, "real story", 60, YEL, -4)}
""", css=FM_CSS, js=f"""
tl.fromTo("#fms0 .fm",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.25,stagger:.06}},0.05);
{rise("#s05-p", 0.2, 80)}
{fade("#s05-n", 1.6)}
""")

S["s06"] = dict(html=f"""
<div class="bh"><div class="bh1">Site pe</div><div class="bh2">walk-and-talk reels</div></div>
{fmt(1)}
{print_("s06-p", 160, 620, 760, 620, "t2.jpg", "50% 40%", "SITE WALK · TOWER B")}
<div id="s06-w" style="position:absolute;left:160px;top:960px;width:760px;height:12px"><svg viewBox="0 0 760 12" width="760" height="12"><path d="M0 6 H760" stroke="{YEL}" stroke-width="6" stroke-dasharray="18 12"/></svg></div>
<div id="s06-m" style="position:absolute;left:160px;top:860px">{person(YEL, 80)}</div>
""", css=FM_CSS, js=f"""
tl.fromTo("#fms1 .fm",{{opacity:0}},{{opacity:1,duration:.2}},0.0);
{rise("#s06-p", 0.1, 80)}
tl.fromTo("#s06-m",{{x:0}},{{x:620,duration:1.8,ease:"none"}},0.2);
""")

S["s07"] = dict(html=f"""
<div class="bh"><div class="bh1">Buyer Q&amp;A</div><div class="bh2">seedhe jawaab</div></div>
{fmt(2)}
<div class="qa" id="s07-q1" style="left:90px;top:620px;background:{INK};color:{NAVY}">Possession kab milega?</div>
<div class="qa" id="s07-a1" style="left:300px;top:780px;background:{YEL};color:{NAVY}">Date RERA pe hai — check karo ✓</div>
<div class="qa" id="s07-q2" style="left:90px;top:960px;background:{INK};color:{NAVY}">Hidden charges?</div>
<div class="qa" id="s07-a2" style="left:420px;top:1120px;background:{YEL};color:{NAVY}">Zero. Full sheet yahan ✓</div>
""", css=FM_CSS + """ .qa{position:absolute;font-family:Anton;font-size:50px;padding:18px 28px;border-radius:28px;max-width:640px}""",
js=f"""
tl.fromTo("#fms2 .fm",{{opacity:0}},{{opacity:1,duration:.2}},0.0);
tl.fromTo("#s07-q1, #s07-a1, #s07-q2, #s07-a2",{{opacity:0,scale:.6}},{{opacity:1,scale:1,duration:.3,stagger:.45,ease:"back.out(2.4)"}},0.15);
""")

S["s08"] = dict(html=f"""
<div class="bh"><div class="bh1">Team ke saath</div><div class="bh2">behind the scenes</div></div>
{fmt(3)}
{print_("s08-p", 160, 620, 760, 620, "l2.jpg", "50% 50%", "BTS · TEAM DAY")}
<div id="s08-t" style="position:absolute;left:200px;top:1060px;display:flex;gap:10px">{"".join(f'<div class="tp">{person(NAVY, 76)}</div>' for _ in range(5))}</div>
""", css=FM_CSS + f""" .tp{{background:{B.YEL};padding:10px 8px 0;border-radius:50% 50% 0 0}}""",
js=f"""
tl.fromTo("#fms3 .fm",{{opacity:0}},{{opacity:1,duration:.2}},0.0);
{rise("#s08-p", 0.1, 80)}
tl.fromTo("#s08-t .tp",{{opacity:0,y:60}},{{opacity:1,y:0,duration:.3,stagger:.1,ease:"back.out(2)"}},0.9);
""")

S["s09"] = dict(html=f"""
<div class="bh"><div class="bh1 nv">Log jaante hain…</div><div class="bh2 rd">wo aapse khareedte hain</div></div>
<div id="s09-a" style="position:absolute;left:120px;top:640px;width:250px;height:250px;border-radius:50%;overflow:hidden;border:8px solid {NAVY};background:url(assets/photos/l1.jpg) 50% 18%/cover"></div>
<svg id="s09-ar" viewBox="0 0 340 60" width="340" height="60" style="position:absolute;left:390px;top:735px"><path class="ln n fat" d="M10 30 H320 M290 8 L322 30 L290 52"/></svg>
<div id="s09-k" style="position:absolute;left:740px;top:610px;width:240px;height:300px">{tower(190, NAVY)}</div>
<div id="s09-sold" style="position:absolute;left:0;width:1080px;top:1020px;text-align:center;font-family:Anton;font-size:112px;color:{NAVY}">KNOW · TRUST · <span style="color:{B.RED}">BUY</span></div>
""", js=f"""
tl.fromTo("#s09-a",{{opacity:0,scale:.4}},{{opacity:1,scale:1,duration:.35,ease:"back.out(2)"}},0.1);
{drawin("#s09-ar .ln", 0.6, .5, 0, 600)}
{rise("#s09-k", 1.0, 60)}
tl.fromTo("#s09-sold",{{opacity:0,scale:1.8}},{{opacity:1,scale:1,duration:.3,ease:"power4.in"}},2.1);
""")

S["s10"] = cta("s10", "Founder-led?", "content shuru karein!", "FOUNDER", 2.52, 3.52)

XH = [(0, 300, 760), (4, 800, 1000), (8, 540, 760), (12, 760, 1100), (16, 300, 800), (20, 600, 700), (24, 260, 900), (28, 800, 900),
      (32, 540, 760), (36, 300, 1000), (40, 760, 760), (44, 540, 900)]

CUES = [("whoosh", a, .45) for sid, a, b in SCENES[1:]]
CUES += [("pop", 1.3, .45), ("pop2", 4.88, .5), ("whoosh2", 5.4, .35), ("impact", 6.1, .55), ("impact", 12.48, .5),
         ("pop", 17.8, .4), ("pop", 19.32, .4), ("pop", 20.16, .4), ("impact", 20.4, .55), ("ding", 22.96, .4),
         ("pop3", 29.15, .4), ("pop3", 29.6, .4), ("pop3", 30.05, .4), ("pop3", 30.5, .4), ("pop", 32.4, .35),
         ("impact", 36.0, .6), ("typing", 39.5, .5), ("impact", 39.92, .55), ("click", 42.02, .6), ("ding", 42.12, .4)]

if __name__ == "__main__":
    B.build(ROOT, "12", TOTAL, SCENES, S, CUES, FLOODS, XH)
