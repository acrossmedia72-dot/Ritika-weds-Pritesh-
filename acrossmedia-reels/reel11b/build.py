#!/usr/bin/env python3
"""Reel 11 (BLUEPRINT theme): "Launch se 30 din pehle ka Instagram plan" — comment keyword LAUNCH."""
import os, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(ROOT))
import blueprint as B
from blueprint import dim, draw_dim, note, stamp, stampin, print_, sheet, drawin, rise, pop, fade, type_, logo, cta

TOTAL = 49.9
SCENES = [
    ("s01", 0.00, 5.38), ("s02", 5.38, 7.70), ("s03", 7.70, 14.70), ("s04", 14.70, 18.10), ("s05", 18.10, 22.20),
    ("s06", 22.20, 28.10), ("s07", 28.10, 32.66), ("s08", 32.66, 36.76), ("s09", 36.76, 40.50), ("s10", 40.50, TOTAL),
]
FLOODS = [(14.70, 18.10), (36.76, 40.50)]
INK, YEL, RED, NAVY = B.INK, B.YEL, B.RED, B.NAVY

def person(color=INK, w=120):
    return (f'<svg viewBox="0 0 120 220" width="{w}" height="{int(w*1.83)}"><g fill="none" stroke="{color}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">'
            f'<circle class="pp" cx="60" cy="40" r="30"/><path class="pp" d="M10 210 V140 Q10 90 60 90 Q110 90 110 140 V210"/></g></svg>')

def weeks(cur):
    names = ["LOCATION", "TEASERS", "EARLY BIRD", "LAUNCH"]
    out = ""
    for i, n in enumerate(names):
        on = i + 1 == cur
        done = i + 1 < cur
        bg = YEL if on else ("rgba(255,216,74,.35)" if done else "transparent")
        col = NAVY if on else INK
        out += (f'<div class="wk" style="background:{bg};color:{col};border-color:{YEL if on or done else "rgba(242,246,255,.5)"}">'
                f'<b>WK {i+1}</b><span>{n}</span></div>')
    return f'<div class="wks" id="wks{cur}">{out}</div>'

WK_CSS = f""".wks{{position:absolute;left:70px;width:940px;top:470px;display:flex;gap:12px}}
.wk{{flex:1;border:3px solid;padding:8px 12px;font-family:'JetBrains Mono';font-weight:500;letter-spacing:.06em}}
.wk b{{display:block;font-size:30px}} .wk span{{display:block;font-size:22px;white-space:nowrap;overflow:hidden}}"""

S = {}

def tile(i, x, y, txt=""):
    inner = f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-align:center;font-family:Anton;font-size:46px;line-height:1;color:{NAVY}">{txt}</div>' if txt else ""
    bg = YEL if txt else "rgba(7,30,112,.08)"
    return f'<div class="tl" id="s01-t{i}" style="left:{x}px;top:{y}px;background:{bg}">{inner}</div>'

S["s01"] = dict(html=f"""
<div class="bh"><div class="bh1">Launch aa raha…</div><div class="bh2">page pe sirf "Coming Soon"?</div></div>
{sheet("s01-ph", 190, 540, 700, 800, f'''
  <div style="position:absolute;left:36px;top:90px;width:120px;height:120px;border-radius:50%;border:4px solid {NAVY}"></div>
  <div style="position:absolute;left:184px;top:104px;font-family:Anton;font-size:50px;color:{NAVY}">@YOURPROJECT</div>
  <div class="mono" style="position:absolute;left:186px;top:170px;font-size:28px;color:#3c4a86">1 POST · 38 FOLLOWERS</div>
  {"".join(tile(i, 36 + (i % 3) * 212, 250 + (i // 3) * 176, "COMING<br>SOON" if i == 0 else "") for i in range(9))}''', "INSTAGRAM · PROFILE")}
{note("s01-n", 620, 1240, "that's it?!", 60, YEL, -4)}
""", css=f""".tl{{position:absolute;width:200px;height:164px;border:3px solid {B.NAVY}}}""",
js=f"""
{rise("#s01-ph", 0.1, 100)}
tl.fromTo("#s01-t0",{{opacity:0,scale:.5}},{{opacity:1,scale:1,duration:.3,ease:"back.out(2.4)"}},3.95);
{fade("#s01-n", 4.5)}
""")

CHAIRS = "".join(f'<path class="ln th" d="M{80 + c*100} {240 + r*90} h50 v40 M{80 + c*100} {240 + r*90} v60"/>' for r in range(4) for c in range(8))

S["s02"] = dict(html=f"""
<div class="bh"><div class="bh1">Launch day pe</div><div class="bh2">bheed kahan se aayegi?</div></div>
<svg id="s02-v" viewBox="0 0 900 640" width="900" height="640" style="position:absolute;left:90px;top:560px">
  <path class="ln fat" d="M200 40 H700 V150 H200 Z"/><path class="ln" d="M240 150 V190 M660 150 V190"/>
  <text x="450" y="112" text-anchor="middle" font-family="Anton" font-size="54" fill="{INK}">GRAND LAUNCH</text>{CHAIRS}</svg>
<div id="s02-c" class="mono" style="position:absolute;left:0;width:1080px;top:1230px;text-align:center;font-size:44px;color:{YEL}">VISITORS: 0</div>
{note("s02-n", 640, 1120, "…crickets", 56, INK, -3)}
""", js=f"""
{drawin("#s02-v .ln", 0.05, .9, .015, 400)}
{fade("#s02-c", 1.0)}{fade("#s02-n", 1.4)}
""")

S["s03"] = dict(html=f"""
<div class="bh"><div class="bh1">Launch day pe</div><div class="bh2">marketing shuru? late!</div></div>
<div id="s03-tl" style="position:absolute;left:90px;top:640px;width:900px;height:200px">
  <div class="tll" style="position:absolute;left:0;right:0;top:90px;height:4px;background:{INK};transform-origin:0 50%"></div>
  {"".join(f'<div class="mono tk" style="position:absolute;left:{i*225 - 40}px;top:110px;width:80px;text-align:center;font-size:26px;color:{INK}">{l}</div><div style="position:absolute;left:{i*225 - 2}px;top:76px;width:4px;height:32px;background:{INK}"></div>' for i, l in enumerate(["D-30", "D-20", "D-10", "D-5", "D-0"]))}
  <div id="s03-mk" style="position:absolute;left:840px;top:-10px;width:120px;text-align:center"><div style="width:30px;height:30px;margin:0 auto;border-radius:50%;background:{RED}"></div>
   <div class="mono" style="font-size:24px;color:{RED};margin-top:4px;white-space:nowrap;margin-left:-160px">MARKETING STARTS ▸</div></div>
</div>
<div id="s03-b" style="position:absolute;left:160px;top:900px">{person(YEL, 130)}</div>
{sheet("s03-o", 520, 920, 480, 330, f'<div style="position:absolute;left:30px;top:84px;font-family:Anton;font-size:56px;color:{NAVY}">OTHER PROJECT</div><div class="mono" style="position:absolute;left:32px;top:166px;font-size:28px;color:{NAVY}">EOI FORM · ₹1,00,000</div><div id="s03-ok" class="mono" style="position:absolute;left:32px;top:226px;font-size:34px;color:#1a8a4a">✓ SUBMITTED</div>', "COMPETITOR")}
{stamp("s03-st", 130, 1275, "TOO LATE", RED, 90, -6)}
""", js=f"""
tl.fromTo("#s03-tl .tll",{{scaleX:0}},{{scaleX:1,duration:.8,ease:"power3.inOut"}},0.1);
tl.fromTo("#s03-tl .tk",{{opacity:0}},{{opacity:1,duration:.2,stagger:.1}},0.4);
{pop("#s03-mk", 1.74)}
{drawin("#s03-b .pp", 3.3, .5, .05, 800)}
{rise("#s03-o", 4.4, 60)}
tl.fromTo("#s03-b",{{x:0}},{{x:250,duration:.8,ease:"power2.inOut"}},4.8);
tl.fromTo("#s03-ok",{{opacity:0,scale:2}},{{opacity:1,scale:1,duration:.2,ease:"power4.in"}},5.34);
{stampin("#s03-st", 6.2, -6)}
""")

S["s04"] = dict(html=f"""
<div class="bh"><div class="bh1 nv">Isliye hum</div><div class="bh2 rd">launch se pehle shuru karte hain</div></div>
<div id="s04-n" style="position:absolute;left:0;width:1080px;top:520px;text-align:center;font-family:Anton;font-size:520px;line-height:1;color:{NAVY}">30</div>
<div id="s04-d" style="position:absolute;left:0;width:1080px;top:1080px;text-align:center"><span class="hl" style="font-family:Marker;font-size:96px">din pehle!</span></div>
""", js=f"""
tl.fromTo("#s04-n",{{opacity:0,scale:2.2}},{{opacity:1,scale:1,duration:.3,ease:"power4.in"}},1.5);
tl.fromTo("#s04-d",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.35,ease:"back.out(2)"}},1.9);
""")

S["s05"] = dict(html=f"""
<div class="bh"><div class="bh1">Week 1</div><div class="bh2">location ki story</div></div>
{weeks(1)}
<div id="s05-m" style="position:absolute;left:90px;top:620px;width:900px;height:640px;border:4px solid {INK};overflow:hidden">
  <svg viewBox="0 0 900 640" width="900" height="640"><path class="ln th" d="M0 160 H900 M0 460 H900 M280 0 V640 M620 0 V640 M0 600 L900 40"/>
   <path id="s05-g" class="ln y fat" d="M80 560 L260 470 L420 490 L600 330 L820 120"/><path id="s05-ga" class="ln y fat" d="M770 120 H820 V170"/></svg>
  <div style="position:absolute;left:420px;top:280px;width:60px;height:60px"><div style="position:absolute;inset:0;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:{RED};border:5px solid {INK}"></div></div>
  <div class="mono" id="s05-l" style="position:absolute;left:520px;top:440px;background:{YEL};color:{NAVY};font-size:30px;padding:8px 14px">AREA GROWTH +38%</div>
</div>
""", css=WK_CSS, js=f"""
tl.fromTo("#wks1 .wk",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.25,stagger:.06}},0.1);
{rise("#s05-m", 0.3, 80)}
{drawin("#s05-m .th", 0.6, .8, .05, 1400)}
{drawin("#s05-g, #s05-ga", 2.4, 1.1, .9, 1200)}
{pop("#s05-l", 3.0)}
""")

TEASE = [("t2.jpg", "VIEW", 2.04, "50% 20%"), ("l2.jpg", "AMENITIES", 2.64, "50% 40%"), ("l3.jpg", "LIFESTYLE", 3.59, "60% 40%")]
S["s06"] = dict(html=f"""
<div class="bh"><div class="bh1">Week 2</div><div class="bh2">sirf teasers</div></div>
{weeks(2)}
{"".join(print_(f"s06-p{i}", 70 + i*320, 660, 300, 520, img, pos, lab) for i, (img, lab, t, pos) in enumerate(TEASE))}
{"".join(f'<div class="cov" id="s06-c{i}" style="left:{84 + i*320}px;top:674px"></div>' for i in range(3))}
{stamp("s06-st", 250, 1170, "TEASER ONLY", RED, 90, -6)}
""", css=WK_CSS + f""" .cov{{position:absolute;width:272px;height:300px;background:repeating-linear-gradient(45deg,{B.NAVY} 0 22px,{B.BG} 22px 44px);opacity:.92}}""",
js=f"""
tl.fromTo("#wks2 .wk",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.25,stagger:.06}},0.1);
""" + "".join(f'tl.fromTo("#s06-p{i}, #s06-c{i}",{{opacity:0,y:120,rotation:{(i-1)*4}}},{{opacity:1,y:0,rotation:{(i-1)*2},duration:.4,ease:"back.out(1.6)"}},{t});' for i, (img, lab, t, pos) in enumerate(TEASE)) + f"""
{stampin("#s06-st", 5.08, -6)}
""")

NAMES = ["Rohit · 3BHK", "Priya · 2BHK", "Amit · 3BHK", "Neha · 2BHK", "Karan · 4BHK"]
S["s07"] = dict(html=f"""
<div class="bh"><div class="bh1">Week 3</div><div class="bh2">early bird list</div></div>
{weeks(3)}
{sheet("s07-s", 120, 620, 840, 650, "".join(f'<div class="rw" id="s07-r{i}" style="top:{90 + i*100}px"><span class="ck">✓</span>{n}<i>INTERESTED</i></div>' for i, n in enumerate(NAMES)), "EARLY BIRD · BROADCAST LIST")}
<div id="s07-c" style="position:absolute;left:0;width:1080px;top:1290px;text-align:center;font-family:Anton;font-size:72px;color:{YEL}">POOL: <span id="s07-n">0</span> BUYERS</div>
""", css=WK_CSS + f""" .rw{{position:absolute;left:30px;right:30px;height:84px;border-bottom:2px solid rgba(7,30,112,.2);display:flex;align-items:center;gap:22px;font-family:Anton;font-size:48px;color:{B.NAVY}}}
.rw i{{margin-left:auto;font-style:normal;font-family:'JetBrains Mono';font-size:26px;background:{B.YEL};padding:4px 10px}} .ck{{width:56px;height:56px;border-radius:50%;background:#1a8a4a;color:#fff;font-size:34px;display:flex;align-items:center;justify-content:center}}""",
js=f"""
tl.fromTo("#wks3 .wk",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.25,stagger:.06}},0.1);
{rise("#s07-s", 0.3, 80)}
tl.fromTo("#s07-s .rw",{{opacity:0,x:-60}},{{opacity:1,x:0,duration:.25,stagger:.35,ease:"back.out(2)"}},1.2);
{fade("#s07-c", 2.9)}
[0,40,90,150,210,248].forEach((n,i)=>tl.set("#s07-n",{{textContent:n}},3.0+i*.12));
""")

S["s08"] = dict(html=f"""
<div class="bh"><div class="bh1">Week 4</div><div class="bh2">countdown + live</div></div>
{weeks(4)}
{print_("s08-p", 120, 640, 840, 620, "t4.jpg", "50% 50%", "LAUNCH EVENT · LIVE")}
<div id="s08-live" style="position:absolute;left:160px;top:680px;background:{RED};color:#fff;font-family:Anton;font-size:52px;padding:4px 22px">● LIVE</div>
<div id="s08-cd" style="position:absolute;left:0;width:1080px;top:760px;text-align:center;font-family:Anton;font-size:360px;line-height:1;color:{INK};text-shadow:0 10px 40px rgba(0,8,50,.6)">3</div>
""", css=WK_CSS, js=f"""
tl.fromTo("#wks4 .wk",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:.25,stagger:.06}},0.1);
{rise("#s08-p", 0.3, 80)}
tl.set("#s08-cd",{{textContent:"3"}},0);tl.set("#s08-cd",{{textContent:"2"}},1.9);tl.set("#s08-cd",{{textContent:"1"}},2.4);
tl.fromTo("#s08-cd",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:.25,ease:"power4.in"}},1.4);
tl.to("#s08-cd",{{opacity:0,scale:.6,duration:.2}},2.9);
tl.fromTo("#s08-live",{{opacity:0}},{{opacity:1,duration:.1}},3.0);
tl.to("#s08-live",{{opacity:.4,duration:.3,yoyo:true,repeat:3,ease:"steps(1)"}},3.2);
""")

S["s09"] = dict(html=f"""
<div class="bh"><div class="bh1 nv">Leads nahi…</div><div class="bh2 rd">line lagi hogi!</div></div>
<div id="s09-q" style="position:absolute;left:60px;top:700px;width:960px;height:500px">{"".join(f'<div class="qp" style="left:{i*78}px;top:{(i % 2)*30}px">{person(NAVY, 110)}</div>' for i in range(12))}</div>
<svg viewBox="0 0 960 20" width="960" height="20" style="position:absolute;left:60px;top:1130px"><path d="M0 10 H960" stroke="{NAVY}" stroke-width="4" stroke-dasharray="20 12"/></svg>
{stamp("s09-st", 240, 1180, "HOUSEFULL!", RED, 110, -6)}
""", css=""".qp{position:absolute}""",
js=f"""
tl.fromTo("#s09-q .qp",{{opacity:0,x:700}},{{opacity:1,x:0,duration:.6,stagger:.12,ease:"power3.out"}},0.2);
{stampin("#s09-st", 2.6, -6)}
""")

S["s10"] = cta("s10", "Launch aa raha?", "30-din plan lo!", "LAUNCH", 2.46, 5.94)

CD_HTML = (f'<div id="cdw" style="position:absolute;left:690px;top:1596px;width:330px;height:96px;border:3px solid {YEL};background:rgba(7,30,112,.92);'
           f'display:flex;align-items:center;gap:14px;padding:0 18px"><span class="mono" style="font-size:22px;color:{YEL}">LAUNCH IN</span>'
           f'<span id="cdn" style="font-family:Anton;font-size:58px;color:{INK};line-height:1">T-30</span></div>')
CD_JS = "".join(f'tl.set("#cdn",{{textContent:"T-{30 - i}"}},{i * 36.7 / 30:.2f});' for i in range(30)) + 'tl.set("#cdn",{textContent:"LIVE!"},36.76);tl.set("#cdw",{borderColor:"#FF5C6C"},36.76);'

XH = [(0, 300, 760), (4, 800, 1000), (8, 540, 760), (12, 760, 1100), (16, 300, 800), (20, 600, 700), (24, 260, 900), (28, 800, 900),
      (32, 540, 760), (36, 300, 1000), (40, 760, 760), (44, 540, 1000), (48, 800, 640)]

CUES = [("whoosh", a, .45) for sid, a, b in SCENES[1:]]
CUES += [("pop", 3.95, .45), ("tick", 6.4, .3), ("pop", 9.44, .45), ("whoosh2", 12.5, .35), ("pop2", 13.04, .45), ("impact", 13.9, .6),
         ("impact", 16.2, .6), ("whoosh3", 20.5, .35), ("ding", 21.1, .35), ("pop", 24.24, .4), ("pop", 24.84, .4), ("pop", 25.79, .4), ("impact", 27.28, .55),
         ("pop3", 29.3, .4), ("pop3", 29.65, .4), ("pop3", 30.0, .4), ("pop3", 30.35, .4), ("pop3", 30.7, .4), ("tick", 34.06, .5), ("tick", 34.56, .5), ("tick", 35.06, .5), ("ding", 35.68, .45),
         ("whoosh3", 37.0, .4), ("impact", 39.36, .6), ("typing", 42.55, .5), ("impact", 42.96, .55), ("click", 47.54, .6), ("ding", 47.64, .4)]

if __name__ == "__main__":
    B.build(ROOT, "11", TOTAL, SCENES, S, CUES, FLOODS, XH, extra=(CD_HTML, CD_JS))
