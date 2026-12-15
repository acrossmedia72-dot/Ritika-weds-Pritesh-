"""COMIC POP theme builder for AcrossMedia Reels 07-09 (one look across the third Instagram row).

Cream comic-paper ground with ben-day halftone dots and slow speed lines, a thick ink page
frame with an "ACROSSMEDIA COMICS #0X" masthead, Bangers headlines with blue misregistration
shadow, ink-outlined panels with a hard drop shadow and halftone photos, starburst "POW" stamps,
speech bubbles, slam-in scenes with a screen shake, diagonal comic-panel wipes on every cut, blue
"flood" splash pages with speed lines, and yellow narration-box captions where the spoken word
turns blue and kicks.

A reel's build.py defines SCENES, S (scene html/css/js), CUES, FLOODS and calls build(...).
"""
import json, math, os

W, H = 1080, 1920
INK = "#0A0A0F"
BLUE = "#3D5CFF"
YEL = "#FFD400"
RED = "#F2263F"
PAPER = "#F6EED8"

ONSET = {"whoosh": .04, "whoosh2": .005, "whoosh3": .005, "pop": .025, "pop2": .06, "pop3": .03, "click": .045,
         "ding": .19, "error": .005, "glitch": .0, "impact": .01, "riser": 1.95, "typing": .05, "tick": .005}
DUR = {"typing": 0.9, "whoosh": .426, "whoosh2": .282, "whoosh3": .839, "pop": .116, "pop2": .211, "pop3": .1, "click": .092,
       "ding": .526, "error": .027, "glitch": 1.2, "impact": .273, "riser": 2.0, "tick": .02}

LOGO = ('<svg viewBox="0 0 400 400" width="{w}" height="{w}">'
        '<path d="M200 70 L120 330 M200 70 L280 330" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" fill="none"/>'
        '<ellipse cx="200" cy="215" rx="170" ry="58" transform="rotate(-14 200 215)" fill="none" stroke="{e}" stroke-width="{ew}"/></svg>')

def logo(w, sw=34, ew=26, c=INK, e=BLUE):
    return LOGO.format(w=w, sw=sw, ew=ew, c=c, e=e)

# ---------- reusable comic pieces (return HTML strings) ----------

def burst(id_, x, y, w, text, fill=YEL, color=INK, fs=90, pts=13, h=None, stroke=9, extra=""):
    """Jagged starburst stamp with Bangers text."""
    h = h or int(w * 0.82)
    cx, cy = w / 2, h / 2
    jit = [1.0, .9, 1.06, .94, 1.02, .88]
    p = []
    for i in range(pts * 2):
        a = math.pi * i / pts - math.pi / 2
        k = jit[i % len(jit)]
        rx, ry = (cx - stroke) * (k if i % 2 == 0 else .66 * k), (cy - stroke) * (k if i % 2 == 0 else .66 * k)
        p.append(f"{cx + rx * math.cos(a):.1f},{cy + ry * math.sin(a):.1f}")
    return (f'<div id="{id_}" class="burst" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}">'
            f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="position:absolute;left:0;top:0;overflow:visible">'
            f'<polygon points="{" ".join(p)}" fill="{INK}" transform="translate(10 12)"/>'
            f'<polygon points="{" ".join(p)}" fill="{fill}" stroke="{INK}" stroke-width="{stroke}" stroke-linejoin="round"/></svg>'
            f'<span style="font-size:{fs}px;color:{color}">{text}</span></div>')

def bubble(id_, x, y, w, h, text, fs=64, tail="left", fill="#fff", color=INK, think=False):
    """Speech (or thought) bubble with an ink outline and a tail."""
    rx, ry = w / 2 - 8, h / 2 - 8
    if think:
        tx = w * (.22 if tail == "left" else .78)
        tails = (f'<circle cx="{tx:.0f}" cy="{h + 22}" r="18" fill="{fill}" stroke="{INK}" stroke-width="7"/>'
                 f'<circle cx="{tx - (24 if tail == "left" else -24):.0f}" cy="{h + 62}" r="11" fill="{fill}" stroke="{INK}" stroke-width="6"/>')
        under = ""
    else:
        if tail == "left":
            pts = f"{w*.26:.0f},{h-30} {w*.12:.0f},{h+70} {w*.42:.0f},{h-22}"
        else:
            pts = f"{w*.74:.0f},{h-30} {w*.88:.0f},{h+70} {w*.58:.0f},{h-22}"
        under = f'<polygon points="{pts}" fill="{fill}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
        tails = f'<polygon points="{pts}" fill="{fill}"/>'
    return (f'<div id="{id_}" class="bub" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" style="position:absolute;left:0;top:0;overflow:visible">'
            f'<ellipse cx="{w/2+9}" cy="{h/2+10}" rx="{rx}" ry="{ry}" fill="{INK}"/>'
            f'{under}<ellipse cx="{w/2}" cy="{h/2}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{INK}" stroke-width="8"/>{tails}</svg>'
            f'<span style="font-size:{fs}px;color:{color}">{text}</span></div>')

def nbox(id_, x, y, text, fs=40, bg=YEL, color=INK, rot=-2):
    """Narration box (rectangular caption) like 'MEANWHILE...'."""
    return (f'<div id="{id_}" class="nbox" style="left:{x}px;top:{y}px;background:{bg};color:{color};font-size:{fs}px">'
            f'<span style="display:inline-block;transform:rotate({rot}deg)">{text}</span></div>')

def panel(id_, x, y, w, h, img, pos="50% 50%", label=None, label_side="bl", ht=True):
    lab = ""
    if label:
        lx = "left:-14px" if label_side[1] == "l" else "right:-14px"
        ly = "bottom:18px" if label_side[0] == "b" else "top:18px"
        lab = f'<div class="plab" style="{lx};{ly}">{label}</div>'
    return (f'<div id="{id_}" class="cp{" ht" if ht else ""}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<img src="assets/photos/{img}" style="object-position:{pos}"/>{lab}</div>')

def shake(sel, t, amp=14):
    a = amp
    return (f'tl.to("{sel}",{{keyframes:[{{x:{-a},y:{a*.4:.0f},duration:.035}},{{x:{a*.85:.0f},y:{-a*.5:.0f},duration:.035}},'
            f'{{x:{-a*.55:.0f},y:{a*.3:.0f},duration:.035}},{{x:{a*.3:.0f},y:{-a*.15:.0f},duration:.035}},{{x:0,y:0,duration:.04}}]}},{t});')

def slam(sel, t, rot=-8, s0=2.4, dur=.22):
    """Stamp slam: big + rotated -> lands with power4.in."""
    return f'tl.fromTo("{sel}",{{opacity:0,scale:{s0},rotation:{rot*2}}},{{opacity:1,scale:1,rotation:{rot},duration:{dur},ease:"power4.in"}},{t});'

def pop(sel, t, rot=0, dur=.32):
    return f'tl.fromTo("{sel}",{{opacity:0,scale:.3,rotation:{rot-12}}},{{opacity:1,scale:1,rotation:{rot},duration:{dur},ease:"back.out(2.6)"}},{t});'

def rise(sel, t, dy=60, dur=.4):
    return f'tl.fromTo("{sel}",{{opacity:0,y:{dy}}},{{opacity:1,y:0,duration:{dur},ease:"expo.out"}},{t});'

CSS = r"""
@font-face{font-family:'Bangers';font-style:normal;font-weight:400;font-display:block;src:url('assets/fonts/Bangers-400.woff2') format('woff2');}
@font-face{font-family:'Marker';font-style:normal;font-weight:400;font-display:block;src:url('assets/fonts/PermanentMarker-Regular.ttf') format('truetype');}
@font-face{font-family:'Anton';font-style:normal;font-weight:400;font-display:block;src:url('assets/fonts/Anton-400.woff2') format('woff2');}
:root{--ink:#0A0A0F;--blue:#3D5CFF;--yel:#FFD400;--red:#F2263F;--paper:#F6EED8}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#F6EED8}
body{font-family:'Poppins',sans-serif;color:#0A0A0F;-webkit-font-smoothing:antialiased}
.ch{position:absolute;left:70px;width:940px;top:150px;text-align:center}
.ch1{font-family:'Bangers';font-size:150px;line-height:.92;letter-spacing:.02em;text-transform:uppercase;color:#0A0A0F;text-shadow:7px 7px 0 #3D5CFF}
.ch2{font-family:'Bangers';font-size:120px;line-height:.95;letter-spacing:.02em;text-transform:uppercase;color:#3D5CFF;text-shadow:6px 6px 0 #0A0A0F}
.red{color:#D9102C;text-shadow:6px 6px 0 #0A0A0F}
.wht{color:#ffffff;text-shadow:7px 7px 0 #0A0A0F}
.yel{color:#FFD400;text-shadow:7px 7px 0 #0A0A0F}
.mk{font-family:'Marker';text-transform:none}
.mono{font-family:'JetBrains Mono';font-weight:500;letter-spacing:.12em;text-transform:uppercase}
.sfx{position:absolute;font-family:'Bangers';line-height:1;letter-spacing:.03em;color:#FFD400;-webkit-text-stroke:6px #0A0A0F;paint-order:stroke fill;text-shadow:9px 9px 0 #3D5CFF}
.burst{position:absolute}
.burst span{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-align:center;font-family:'Bangers';line-height:.95;letter-spacing:.02em;padding:0 12%}
.bub{position:absolute}
.bub span{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;text-align:center;font-family:'Bangers';line-height:1;letter-spacing:.02em;padding:0 14%}
.nbox{position:absolute;font-family:'Bangers';letter-spacing:.04em;padding:8px 22px;border:6px solid #0A0A0F;box-shadow:8px 8px 0 #0A0A0F;white-space:nowrap}
.cp{position:absolute;background:#fff;border:9px solid #0A0A0F;box-shadow:16px 16px 0 #0A0A0F;overflow:hidden}
.cp img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:saturate(1.25) contrast(1.08)}
.cp.ht::after{content:"";position:absolute;inset:0;background:radial-gradient(circle,rgba(20,30,140,.30) 32%,transparent 35%) 0 0/10px 10px;mix-blend-mode:multiply}
.plab{position:absolute;z-index:3;font-family:'Bangers';font-size:50px;letter-spacing:.04em;background:#FFD400;color:#0A0A0F;border:6px solid #0A0A0F;padding:2px 20px;box-shadow:6px 6px 0 #0A0A0F}
.box{position:absolute;background:#fff;border:9px solid #0A0A0F;box-shadow:16px 16px 0 #0A0A0F}
.tick{display:inline-flex;align-items:center;justify-content:center;width:64px;height:64px;border:6px solid #0A0A0F;background:#fff;font-family:'Bangers';font-size:56px;color:#3D5CFF;flex:none}
.lines{position:absolute;inset:-400px;background:repeating-conic-gradient(from 0deg at 50% 50%,rgba(10,10,15,.10) 0deg 2.2deg,transparent 2.2deg 9deg)}
"""

def _doodle(id_, x, y, kind, s=70, color=BLUE):
    if kind == "bolt":
        svg = f'<svg viewBox="0 0 60 100" width="{s*.6:.0f}" height="{s}"><path d="M34 2 L6 56 L28 56 L20 98 L54 38 L32 38 L42 2 Z" fill="{color}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/></svg>'
    elif kind == "star":
        pts = " ".join(f"{50+46*(1 if i%2==0 else .42)*math.cos(math.pi*i/5-math.pi/2):.1f},{50+46*(1 if i%2==0 else .42)*math.sin(math.pi*i/5-math.pi/2):.1f}" for i in range(10))
        svg = f'<svg viewBox="0 0 100 100" width="{s}" height="{s}"><polygon points="{pts}" fill="{color}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></svg>'
    elif kind == "bang":
        svg = f'<svg viewBox="0 0 40 100" width="{s*.4:.0f}" height="{s}"><path d="M8 4 H32 L27 66 H13 Z" fill="{color}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><circle cx="20" cy="84" r="10" fill="{color}" stroke="{INK}" stroke-width="5"/></svg>'
    else:  # ring
        svg = f'<svg viewBox="0 0 100 100" width="{s}" height="{s}"><circle cx="50" cy="50" r="38" fill="none" stroke="{INK}" stroke-width="22"/><circle cx="50" cy="50" r="38" fill="none" stroke="{color}" stroke-width="12"/></svg>'
    return f'<div class="dd" id="{id_}" style="left:{x}px;top:{y}px">{svg}</div>'

DOODLES = [
    _doodle("dd1", 28, 560, "bolt", 84, YEL), _doodle("dd2", 990, 470, "star", 62, BLUE), _doodle("dd3", 18, 1180, "star", 54, RED),
    _doodle("dd4", 1012, 1080, "bang", 80, YEL), _doodle("dd5", 990, 1330, "ring", 56, BLUE), _doodle("dd6", 30, 880, "ring", 44, YEL),
]

def decor_html(total, issue):
    dd = "\n        ".join(DOODLES)
    dots_b = "radial-gradient(circle,rgba(61,92,255,.30) 30%,transparent 33%) 0 0/24px 24px"
    dots_r = "radial-gradient(circle,rgba(242,38,63,.22) 30%,transparent 33%) 0 0/20px 20px"
    return f"""
      <div id="cbg" class="clip" data-start="0" data-duration="{total}" data-track-index="0" style="position:absolute;inset:0;z-index:1;overflow:hidden" data-layout-ignore>
        <div style="position:absolute;inset:0;background:{PAPER}"></div>
        <div id="cbg-lines" class="lines"></div>
        <div style="position:absolute;inset:0;background:{dots_b};-webkit-mask-image:radial-gradient(circle at 100% 100%,#000 0,transparent 58%);mask-image:radial-gradient(circle at 100% 100%,#000 0,transparent 58%)"></div>
        <div style="position:absolute;inset:0;background:{dots_r};-webkit-mask-image:radial-gradient(circle at 0 0,#000 0,transparent 45%);mask-image:radial-gradient(circle at 0 0,#000 0,transparent 45%)"></div>
      </div>
      <div id="cflood" class="clip" data-start="0" data-duration="{total}" data-track-index="4" style="position:absolute;inset:0;z-index:1;opacity:0;overflow:hidden;background:{BLUE}" data-layout-ignore>
        <div id="cflood-lines" style="position:absolute;inset:-500px;background:repeating-conic-gradient(from 0deg at 50% 50%,rgba(255,255,255,.16) 0deg 2.5deg,transparent 2.5deg 8deg)"></div>
        <div style="position:absolute;inset:0;background:radial-gradient(circle,rgba(255,212,0,.55) 30%,transparent 33%) 0 0/26px 26px;-webkit-mask-image:radial-gradient(circle at 100% 100%,#000 0,transparent 55%);mask-image:radial-gradient(circle at 100% 100%,#000 0,transparent 55%)"></div>
        <div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 42%,rgba(255,255,255,.22),transparent 55%)"></div>
      </div>
      <div id="cdecor" class="clip" data-start="0" data-duration="{total}" data-track-index="5" style="position:absolute;inset:0;z-index:3;pointer-events:none" data-layout-ignore>
        {dd}
      </div>
      <div id="cframe" class="clip" data-start="0" data-duration="{total}" data-track-index="3" style="position:absolute;inset:0;z-index:20;pointer-events:none" data-layout-ignore>
        <div style="position:absolute;left:18px;top:18px;right:18px;bottom:18px;border:9px solid {INK}"></div>
        <div style="position:absolute;left:44px;top:34px;display:flex;align-items:center;gap:12px;background:{BLUE};border:6px solid {INK};box-shadow:7px 7px 0 {INK};padding:4px 22px 4px 12px">
          <div style="width:62px;height:62px;border-radius:50%;background:#fff;border:5px solid {INK};display:flex;align-items:center;justify-content:center">{logo(50)}</div>
          <div style="font-family:'Bangers';font-size:52px;letter-spacing:.05em;color:#fff;text-shadow:4px 4px 0 {INK};line-height:1">ACROSSMEDIA <span style="color:{YEL}">COMICS</span></div>
        </div>
        <div id="cissue" style="position:absolute;right:44px;top:26px;width:104px;height:104px;border-radius:50%;background:{YEL};border:6px solid {INK};box-shadow:6px 6px 0 {INK};text-align:center;font-family:'Bangers';color:{INK}">
          <div style="font-size:20px;letter-spacing:.1em;margin-top:14px">ISSUE</div><div style="font-size:52px;line-height:.9">#{issue}</div></div>
        <div style="position:absolute;left:27px;right:27px;bottom:27px;height:130px;background:{BLUE};border-top:9px solid {INK};overflow:hidden">
          <div style="position:absolute;inset:0;background:radial-gradient(circle,rgba(255,212,0,.5) 30%,transparent 33%) 0 0/22px 22px"></div>
          <div id="cmarq" style="position:absolute;left:0;top:30px;white-space:nowrap;font-family:'Bangers';font-size:56px;letter-spacing:.06em;color:#fff;text-shadow:4px 4px 0 {INK}">{"&nbsp;★&nbsp; ACROSSMEDIA COMICS &nbsp;★&nbsp; REAL ESTATE MARKETING &nbsp;★&nbsp; TO BE CONTINUED…" * 3}</div>
        </div>
      </div>
"""

def decor_js(total, floods, scenes):
    js = [f'tl.fromTo("#cbg-lines",{{rotation:0}},{{rotation:24,duration:{total},ease:"none"}},0);',
          f'tl.fromTo("#cflood-lines",{{rotation:0}},{{rotation:-60,duration:{total},ease:"none"}},0);',
          f'tl.fromTo("#cmarq",{{x:0}},{{x:-1400,duration:{total},ease:"none"}},0);',
          f'tl.fromTo("#cissue",{{rotation:-8}},{{rotation:8,duration:.9,yoyo:true,repeat:{int(total/0.9)},ease:"sine.inOut"}},0);']
    wig = [("dd1", 14, 10), ("dd2", -20, 30), ("dd3", 18, -25), ("dd4", -12, 12), ("dd5", 16, 40), ("dd6", -14, -30)]
    for i, (d, dy, rot) in enumerate(wig):
        per = 1.6 + i * 0.23
        js.append(f'tl.fromTo("#{d}",{{y:0,rotation:0}},{{y:{dy},rotation:{rot},duration:{per:.2f},yoyo:true,repeat:{int(total/per)},ease:"sine.inOut"}},0);')
    js.append('tl.set("#cflood",{opacity:0},0);tl.set("#cwipeA",{x:-2300},0);tl.set("#cwipeB",{x:-2300},0);')
    for a, b in floods:
        js.append(f'tl.set("#cflood",{{opacity:1}},{a});tl.set("#cflood",{{opacity:0}},{b});')
    for i, (sid, a, b) in enumerate(scenes[1:]):
        w = "#cwipeA" if i % 2 == 0 else "#cwipeB"
        js.append(f'tl.fromTo("{w}",{{x:-2300}},{{x:2300,duration:.5,ease:"power2.inOut",immediateRender:false}},{a-0.25:.3f});')
    return "\n      ".join(js)

def caption_groups(words):
    groups, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        t = w["text"]
        nxt = words[i + 1] if i + 1 < len(words) else None
        gap = (nxt["start"] - w["end"]) if nxt else 9
        if t[-1] in ".,?!\"" or t.endswith("...") or len(cur) >= 3 or gap > 0.3:
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    out = []
    for gi, g in enumerate(groups):
        start = max(0.1, g[0]["start"] - 0.06)
        nxt = groups[gi + 1][0]["start"] - 0.06 if gi + 1 < len(groups) else g[-1]["end"] + 0.5
        end = min(nxt, g[-1]["end"] + 0.6)
        out.append({"start": round(start, 3), "end": round(end, 3),
                    "words": [{"t": w["text"].strip('"'), "s": w["start"], "e": w["end"]} for w in g]})
    return out

def scene_file(sid, dur, body, beats, a):
    pulses = "".join(f'\n      tl.fromTo("#{sid}-pulse",{{scale:1}},{{scale:1.03,duration:.07,yoyo:true,repeat:1,ease:"power2.out"}},{bt-a:.3f});'
                     for i, bt in enumerate(beats) if i % 4 == 0 and a + 0.4 < bt < a + dur - 0.3)
    return f"""<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:hidden; }}
    .pulse {{ position:absolute; inset:0; transform-origin:540px 800px; }}
    {body.get('css','')}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
    <div class="pulse" id="{sid}-pulse">
    {body['html']}
    </div>
  </div>
  <script>
    (function(){{
      const tl = gsap.timeline({{ paused: true }});
      tl.set("#{sid}-pulse",{{x:0,y:0}},0);
      tl.fromTo("#{sid}-pulse",{{scale:1.14,rotation:-1.6}},{{scale:1,rotation:0,duration:.42,ease:"expo.out"}},0);
      {shake(f"#{sid}-pulse", 0.06, 12)}
      {body['js']}{pulses}
      tl.set({{}}, {{}}, {dur - 0.001:.3f});
      window.__timelines["{sid}"] = tl;
    }})();
  </script>
</template>
"""

def build(root, issue, total, scenes, S, cues, floods, music=True):
    words = json.load(open(os.path.join(root, "assets/words.json")))
    beats = json.load(open(os.path.join(root, "assets/beats.json")))
    fonts = open(os.path.join(root, "assets/fonts-local.css")).read()
    os.makedirs(os.path.join(root, "compositions"), exist_ok=True)
    for sid, a, b in scenes:
        open(os.path.join(root, f"compositions/{sid}.html"), "w").write(scene_file(sid, round(b - a, 3), S[sid], beats, a))

    caps = caption_groups(words)
    cap_html = ""
    for gi, g in enumerate(caps):
        spans = " ".join(f'<span class="cw" id="cw{gi}_{wi}">{w["t"]}</span>' for wi, w in enumerate(g["words"]))
        rot = (-1.6, 1.2, -0.8, 1.6)[gi % 4]
        cap_html += f'<div class="cg" id="cg{gi}"><div class="cbx" style="transform:rotate({rot}deg)">{spans}</div></div>\n'
    cap_js = "const CAPS=" + json.dumps(caps) + ";\n" + r"""
CAPS.forEach((g,gi)=>{
  const gs="#cg"+gi;
  tl.fromTo(gs,{opacity:0,scale:.6,y:30},{opacity:1,scale:1,y:0,duration:.18,ease:"back.out(2.6)"},g.start);
  g.words.forEach((w,wi)=>{
    const ws="#cw"+gi+"_"+wi;
    tl.set(ws,{attr:{"data-on":"0"}},0);
    tl.set(ws,{attr:{"data-on":"1"}},w.s);
    const nextS = wi+1<g.words.length ? g.words[wi+1].s : g.end;
    tl.set(ws,{attr:{"data-on":"2"}},Math.max(w.s+0.1,nextS-0.02));
  });
  tl.to(gs,{opacity:0,duration:.08,ease:"power2.in"},g.end-0.08);
  tl.set(gs,{opacity:0,visibility:"hidden"},g.end);
});
"""
    open(os.path.join(root, "compositions/captions.html"), "w").write(f"""<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:visible; }}
    .cg {{ position:absolute; left:40px; width:1000px; top:1450px; text-align:center; opacity:0; overflow:visible; transform-origin:50% 50%; }}
    .cbx {{ display:inline-block; max-width:980px; background:#FFD400; border:7px solid #0A0A0F; box-shadow:11px 11px 0 #0A0A0F; padding:10px 28px 6px;
            font-family:'Bangers'; font-size:76px; line-height:1.05; letter-spacing:.03em; text-transform:uppercase; }}
    .cw {{ display:inline-block; color:#6E5F12; margin:0 .11em; }}
    .cw[data-on="1"] {{ color:#2440E0; transform:scale(1.14) rotate(-3deg); }}
    .cw[data-on="2"] {{ color:#0A0A0F; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
  <div id="cap" style="position:absolute;inset:0">
{cap_html}
  </div>
  </div>
  <script>
    (function(){{
      const tl = gsap.timeline({{ paused: true }});
      {cap_js}
      tl.set({{}}, {{}}, {total - 0.001:.3f});
      window.__timelines["captions"] = tl;
    }})();
  </script>
</template>
""")

    hosts = ""
    for sid, a, b in scenes:
        hosts += f"""      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" class="clip"
        data-start="{a}" data-duration="{round(b-a,3)}" data-track-index="1" data-track-kind="graphics"
        data-width="{W}" data-height="{H}" style="z-index:5"></div>
"""
    audio, placed = "", []
    for i, (name, hit, vol) in enumerate(cues):
        st = max(0, round(hit - ONSET[name], 3)); d = DUR[name]; lane = 12
        while any(st < e and st + d > s0 for (l, s0, e) in placed if l == lane): lane += 1
        placed.append((lane, st, st + d))
        audio += f'      <audio id="sfx{i:02d}" class="clip" src="assets/sfx/{name}.ogg" data-start="{st}" data-duration="{d}" data-track-index="{lane}" data-volume="{vol}"></audio>\n'
    mus = (f'      <audio id="music" class="clip" src="assets/music.mp3" data-start="0" data-duration="{min(total, 54.0)}" data-track-index="11" data-volume="0.16" data-fade-out="2.0"></audio>\n'
           if music else "")
    wipe_dots = "radial-gradient(circle,rgba(10,10,15,.22) 30%,transparent 33%) 0 0/22px 22px"
    index = f"""<!doctype html>
<html lang="en" data-resolution="portrait"
  data-composition-variables='[{{"id":"color-accent","type":"color","label":"Accent","default":"{BLUE}"}}]'>
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{fonts}{CSS}
      .dd {{ position:absolute; filter:drop-shadow(5px 5px 0 #0A0A0F); }}
      .cwipe {{ position:absolute; left:-460px; top:-300px; width:2000px; height:2520px; pointer-events:none; }}
      .cwipe > div {{ position:absolute; inset:0; transform:skewX(-14deg); border-left:16px solid #0A0A0F; border-right:16px solid #0A0A0F; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
{decor_html(total, issue)}
{hosts}
      <div id="cwipes" class="clip" data-start="0" data-duration="{total}" data-track-index="6" style="position:absolute;inset:0;z-index:9;pointer-events:none;overflow:hidden" data-layout-ignore>
        <div class="cwipe" id="cwipeA"><div style="background:{wipe_dots},{BLUE}"></div></div>
        <div class="cwipe" id="cwipeB"><div style="background:{wipe_dots},{YEL}"></div></div>
      </div>
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" class="clip"
        data-start="0" data-duration="{total}" data-track-index="2" data-track-kind="captions"
        data-width="{W}" data-height="{H}" style="z-index:10"></div>
      <audio id="vo" class="clip" src="assets/vo.mp3" data-start="0" data-track-index="10" data-volume="1"></audio>
{mus}{audio}    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {decor_js(total, floods, scenes)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    open(os.path.join(root, "index.html"), "w").write(index)
    print("ok", len(caps), "caption groups,", len(cues), "sound cues")


def person(w, shirt=BLUE, tie=RED, skin="#F4C9A0", hair=INK, mouth="M80 134 q20 16 40 0"):
    return (f'<svg viewBox="0 0 200 300" width="{w}" height="{int(w*1.5)}"><g stroke="{INK}" stroke-width="8" stroke-linejoin="round">'
            f'<path d="M20 300 v-70 q0 -60 80 -60 q80 0 80 60 v70 z" fill="{shirt}"/><path d="M100 172 l-14 22 14 70 14 -70 z" fill="{tie}"/>'
            f'<circle cx="100" cy="100" r="62" fill="{skin}"/><path d="M40 92 q10 -64 70 -58 q50 6 50 58 q-30 -26 -66 -20 q-30 4 -54 20z" fill="{hair}"/>'
            f'<circle cx="80" cy="108" r="7" fill="{INK}" stroke="none"/><circle cx="120" cy="108" r="7" fill="{INK}" stroke="none"/>'
            f'<path d="{mouth}" fill="none"/></g></svg>')

def cta(sid, h1, h2, word, t_type, t_follow, h_fs=128):
    """Comment-keyword + follow card ending. t_type / t_follow are scene-local seconds."""
    steps = [word[:i + 1] for i in range(len(word))]
    html = f"""
<div class="ch"><div class="ch1" style="font-size:{h_fs}px">{h1}</div><div class="ch2" style="font-size:{h_fs}px">{h2}</div></div>
<div id="{sid}-cm" class="box" style="left:80px;top:520px;width:920px;height:230px;border-radius:30px">
  <div style="position:absolute;left:30px;top:40px;width:140px;height:140px;border-radius:50%;background:{YEL};border:7px solid {INK}"></div>
  <div style="position:absolute;left:200px;top:34px;font-family:Bangers;font-size:40px;color:#56586a;letter-spacing:.04em">ADD A COMMENT…</div>
  <div style="position:absolute;left:200px;top:84px;font-family:Bangers;font-size:110px;line-height:1;color:{BLUE};text-shadow:5px 5px 0 {INK}"><span id="{sid}-ty"></span><span id="{sid}-car" style="color:{INK}">|</span></div>
</div>
{burst(f"{sid}-b", 560, 690, 460, f"COMMENT<br>{word}!", RED, "#fff", 70, 13)}
<div id="{sid}-f" class="box" style="left:140px;top:1000px;width:800px;height:340px;border-radius:34px;background:{BLUE}">
  <div style="position:absolute;left:34px;top:40px;width:150px;height:150px;border-radius:50%;background:#fff;border:7px solid {INK};display:flex;align-items:center;justify-content:center">{logo(120)}</div>
  <div style="position:absolute;left:214px;top:38px;font-family:Bangers;font-size:72px;line-height:1;color:#fff;text-shadow:5px 5px 0 {INK}">ACROSSMEDIA</div>
  <div style="position:absolute;left:216px;top:118px;font-family:Bangers;font-size:36px;color:{YEL};letter-spacing:.05em">REAL ESTATE MARKETING TIPS</div>
  <div id="{sid}-btn" style="position:absolute;left:214px;top:200px;width:330px;height:96px;border-radius:20px;background:{YEL};border:7px solid {INK};box-shadow:7px 7px 0 {INK};font-family:Bangers;font-size:60px;text-align:center;line-height:84px;color:{INK}">FOLLOW</div>
</div>
<div id="{sid}-cur" style="position:absolute;left:600px;top:1250px"><svg viewBox="0 0 24 24" width="110" height="110"><path d="M4 2l16 9-7 2-3 7z" fill="#fff" stroke="{INK}" stroke-width="1.6" stroke-linejoin="round"/></svg></div>
"""
    js = f"""
{rise(f"#{sid}-cm", 0.2, 80)}
tl.set("#{sid}-ty",{{textContent:""}},0);
{json.dumps(steps)}.forEach((t,i)=>tl.set("#{sid}-ty",{{textContent:t}},{t_type - 0.45}+i*.09));
tl.fromTo("#{sid}-car",{{opacity:1}},{{opacity:0,duration:.3,yoyo:true,repeat:14,ease:"steps(1)"}},0.3);
{slam(f"#{sid}-b", t_type, 8, 2.4)}
{shake(f"#{sid}-pulse", t_type + 0.22, 14)}
{rise(f"#{sid}-f", t_follow - 0.1, 160)}
tl.fromTo("#{sid}-cur",{{opacity:0,x:260,y:200}},{{opacity:1,x:-180,y:0,duration:.5,ease:"power3.out"}},{t_follow + 0.55});
tl.fromTo("#{sid}-btn",{{scale:1}},{{scale:.86,duration:.08,yoyo:true,repeat:1}},{t_follow + 1.1});
tl.set("#{sid}-btn",{{textContent:"FOLLOWING ✓",background:"#ffffff",fontSize:"46px"}},{t_follow + 1.2});
{shake(f"#{sid}-pulse", t_follow + 1.2, 8)}
"""
    return dict(html=html, js=js)

def phone(id_, x, y, inner, w=470, h=860, rot=0):
    return (f'<div id="{id_}" class="box" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:56px;background:{INK};padding:16px">'
            f'<div style="position:absolute;inset:16px;border-radius:42px;overflow:hidden;background:#fff">{inner}</div>'
            f'<div style="position:absolute;left:{w/2-60:.0f}px;top:28px;width:120px;height:30px;border-radius:15px;background:{INK};z-index:4"></div></div>')
