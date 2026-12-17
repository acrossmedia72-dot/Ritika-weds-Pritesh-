"""BLUEPRINT theme builder for AcrossMedia Reels 10-12 (one look across the fourth Instagram row).

Deep architect-blueprint blue with a drafting grid, a white title-block masthead (drawing number,
scale, sheet), double-line sheet border with grid references, line drawings that plot themselves
(stroke draw-on), dimension lines that extend with live measurements, red-pen markup callouts,
yellow highlighter keywords, pinned photo prints with tape, a drifting crosshair with X/Y readout,
"new sheet" wipes on every cut, and inverted white-print "flood" scenes.

A reel's build.py defines SCENES, S (scene html/css/js), CUES, FLOODS and calls build(...).
"""
import json, os
from comic import caption_groups, ONSET, DUR

W, H = 1080, 1920
BG = "#0B2C9E"
BG2 = "#1A45D0"
INK = "#F2F6FF"
YEL = "#FFD84A"
RED = "#FF5C6C"
NAVY = "#071E70"

LOGO = ('<svg viewBox="0 0 400 400" width="{w}" height="{w}">'
        '<path d="M200 70 L120 330 M200 70 L280 330" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" fill="none"/>'
        '<ellipse cx="200" cy="215" rx="170" ry="58" transform="rotate(-14 200 215)" fill="none" stroke="{e}" stroke-width="{ew}"/></svg>')

def logo(w, sw=30, ew=22, c=INK, e=YEL):
    return LOGO.format(w=w, sw=sw, ew=ew, c=c, e=e)

GRID = (f"linear-gradient(rgba(255,255,255,.17) 2px,transparent 2px) 0 0/120px 120px,"
        f"linear-gradient(90deg,rgba(255,255,255,.17) 2px,transparent 2px) 0 0/120px 120px,"
        f"linear-gradient(rgba(255,255,255,.07) 1px,transparent 1px) 0 0/24px 24px,"
        f"linear-gradient(90deg,rgba(255,255,255,.07) 1px,transparent 1px) 0 0/24px 24px")
GRID_INV = GRID.replace("255,255,255,.17", "11,44,158,.16").replace("255,255,255,.07", "11,44,158,.07")

# ---------- pieces ----------

def dim(id_, x, y, length, label, vertical=False, color=INK):
    """Dimension line with end ticks and a label; animate with draw_dim()."""
    if vertical:
        return (f'<div id="{id_}" class="dim" style="left:{x}px;top:{y}px;width:60px;height:{length}px">'
                f'<div class="dl-l" style="position:absolute;left:28px;top:0;width:3px;height:100%;background:{color};transform-origin:50% 0"></div>'
                f'<div style="position:absolute;left:10px;top:0;width:40px;height:3px;background:{color}"></div>'
                f'<div class="dl-e" style="position:absolute;left:10px;bottom:0;width:40px;height:3px;background:{color}"></div>'
                f'<div class="dl-t mono" style="position:absolute;left:44px;top:50%;margin-top:-20px;font-size:28px;color:{color};background:{BG};padding:2px 8px;white-space:nowrap">{label}</div></div>')
    return (f'<div id="{id_}" class="dim" style="left:{x}px;top:{y}px;width:{length}px;height:60px">'
            f'<div class="dl-l" style="position:absolute;left:0;top:28px;width:100%;height:3px;background:{color};transform-origin:0 50%"></div>'
            f'<div style="position:absolute;left:0;top:10px;width:3px;height:40px;background:{color}"></div>'
            f'<div class="dl-e" style="position:absolute;right:0;top:10px;width:3px;height:40px;background:{color}"></div>'
            f'<div class="dl-t mono" style="position:absolute;left:0;right:0;top:-12px;text-align:center"><span style="font-size:28px;color:{color};background:{BG};padding:2px 10px">{label}</span></div></div>')

def draw_dim(id_, t, vertical=False, dur=.5):
    ax = "scaleY" if vertical else "scaleX"
    return (f'tl.fromTo("#{id_} .dl-l",{{{ax}:0}},{{{ax}:1,duration:{dur},ease:"power3.inOut"}},{t});'
            f'tl.fromTo("#{id_} .dl-e",{{opacity:0}},{{opacity:1,duration:.05}},{t + dur - .05:.2f});'
            f'tl.fromTo("#{id_} .dl-t",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.25,ease:"back.out(2)"}},{t + dur * .6:.2f});')

def note(id_, x, y, text, fs=50, color=YEL, rot=-3, side="left"):
    """Hand-lettered markup note with a red-pen circle dot + leader line."""
    lead = (f'<svg width="90" height="40" style="position:absolute;{"left:-96px" if side == "left" else "right:-96px"};top:18px;overflow:visible">'
            f'<path d="{"M0 30 Q40 30 86 10" if side == "left" else "M90 30 Q50 30 4 10"}" stroke="{RED}" stroke-width="5" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{0 if side == "left" else 90}" cy="30" r="9" fill="{RED}"/></svg>')
    return (f'<div id="{id_}" class="note" style="left:{x}px;top:{y}px;font-size:{fs}px;color:{color}">'
            f'{lead}<span style="display:inline-block;transform:rotate({rot}deg)">{text}</span></div>')

def stamp(id_, x, y, text, color=RED, fs=70, rot=-8):
    return (f'<div id="{id_}" class="stamp" style="left:{x}px;top:{y}px;color:{color};border-color:{color};font-size:{fs}px">'
            f'<span style="display:inline-block;transform:rotate({rot}deg)">{text}</span></div>')

def stampin(sel, t, rot=0):
    return f'tl.fromTo("{sel}",{{opacity:0,scale:2.4,rotation:{rot - 10}}},{{opacity:1,scale:1,rotation:{rot},duration:.2,ease:"power4.in"}},{t});'

def print_(id_, x, y, w, h, img, pos="50% 50%", label=None, tape=True):
    tp = ""
    if tape:
        tp = (f'<div style="position:absolute;left:-26px;top:-16px;width:120px;height:40px;background:rgba(255,236,170,.75);transform:rotate(-24deg)"></div>'
              f'<div style="position:absolute;right:-26px;top:-16px;width:120px;height:40px;background:rgba(255,236,170,.75);transform:rotate(24deg)"></div>')
    lab = f'<div class="mono" style="position:absolute;left:0;right:0;bottom:-2px;height:58px;line-height:58px;padding-left:18px;font-size:26px;color:{NAVY}">{label}</div>' if label else ""
    pad_b = 60 if label else 14
    return (f'<div id="{id_}" class="print" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;padding:14px 14px {pad_b}px">'
            f'<div style="position:relative;width:100%;height:100%;overflow:hidden"><img src="assets/photos/{img}" style="object-position:{pos}"/></div>{lab}{tp}</div>')

def sheet(id_, x, y, w, h, inner="", title=None):
    tt = f'<div class="mono" style="position:absolute;left:0;right:0;top:0;height:64px;line-height:62px;padding-left:24px;font-size:26px;color:{NAVY};border-bottom:3px solid {NAVY}">{title}</div>' if title else ""
    return f'<div id="{id_}" class="sheet" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{tt}{inner}</div>'

def drawin(sel, t, dur=1.0, stagger=0.1, length=3000):
    return (f'tl.fromTo("{sel}",{{strokeDasharray:{length},strokeDashoffset:{length}}},'
            f'{{strokeDashoffset:0,duration:{dur},stagger:{stagger},ease:"power2.inOut"}},{t});')

def rise(sel, t, dy=60, dur=.45):
    return f'tl.fromTo("{sel}",{{opacity:0,y:{dy}}},{{opacity:1,y:0,duration:{dur},ease:"expo.out"}},{t});'

def pop(sel, t, rot=0, dur=.32):
    return f'tl.fromTo("{sel}",{{opacity:0,scale:.4,rotation:{rot - 8}}},{{opacity:1,scale:1,rotation:{rot},duration:{dur},ease:"back.out(2.2)"}},{t});'

def fade(sel, t, dur=.3):
    return f'tl.fromTo("{sel}",{{opacity:0}},{{opacity:1,duration:{dur}}},{t});'

def type_(sel, text, t, step=.06):
    steps = [text[:i + 1] for i in range(len(text))]
    return (f'tl.set("{sel}",{{textContent:""}},0);'
            f'{json.dumps(steps)}.forEach((s,i)=>tl.set("{sel}",{{textContent:s}},{t}+i*{step}));')

CSS = r"""
@font-face{font-family:'Anton';font-style:normal;font-weight:400;font-display:block;src:url('assets/fonts/Anton-400.woff2') format('woff2');}
@font-face{font-family:'Marker';font-style:normal;font-weight:400;font-display:block;src:url('assets/fonts/PermanentMarker-Regular.ttf') format('truetype');}
:root{--bg:#0B2C9E;--ink:#F2F6FF;--yel:#FFD84A;--red:#FF5C6C;--navy:#071E70}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#0B2C9E}
body{font-family:'Poppins',sans-serif;color:#F2F6FF;-webkit-font-smoothing:antialiased}
.bh{position:absolute;left:70px;width:940px;top:175px}
.bh1{font-family:'Anton';font-size:132px;line-height:.98;text-transform:uppercase;color:#F2F6FF;letter-spacing:.005em}
.bh2{font-family:'Marker';font-size:86px;line-height:1.05;color:#FFD84A;transform-origin:0 50%}
.bh1.nv{color:#071E70}
.bh2.rd{color:#E83A4C}
.hl{background:linear-gradient(transparent 12%,#FFD84A 12%,#FFD84A 88%,transparent 88%);color:#071E70;padding:0 .12em}
.mono{font-family:'JetBrains Mono';font-weight:500;letter-spacing:.1em;text-transform:uppercase}
.dim{position:absolute}
.note{position:absolute;font-family:'Marker';line-height:1.05;white-space:nowrap}
.stamp{position:absolute;font-family:'Anton';text-transform:uppercase;letter-spacing:.04em;border:7px solid;border-radius:12px;padding:4px 26px;line-height:1.05;background:rgba(11,44,158,.25)}
.print{position:absolute;background:#F7F4EA;box-shadow:0 30px 60px rgba(0,8,50,.55)}
.print img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.sheet{position:absolute;background:#F3F6FF;color:#071E70;box-shadow:0 30px 70px rgba(0,8,50,.5);overflow:hidden}
.sheet::before{content:"";position:absolute;inset:0;background:__GRID_INV__;pointer-events:none}
.chip{display:inline-flex;align-items:center;gap:12px;padding:10px 26px;border:3px solid #F2F6FF;border-radius:999px;font-family:'JetBrains Mono';font-weight:500;font-size:30px;letter-spacing:.08em;text-transform:uppercase;color:#F2F6FF;background:rgba(7,30,112,.6)}
.chip.on{background:#FFD84A;color:#071E70;border-color:#FFD84A}
.ln{fill:none;stroke:#F2F6FF;stroke-width:5;stroke-linecap:round;stroke-linejoin:round}
.ln.y{stroke:#FFD84A}.ln.r{stroke:#FF5C6C}.ln.n{stroke:#071E70}.ln.th{stroke-width:3}.ln.fat{stroke-width:8}
""".replace("__GRID_INV__", GRID_INV)

def decor_html(total, num, sheet_of="20"):
    refs_top = "".join(f'<div class="mono" style="position:absolute;top:0;left:{60 + i*240}px;width:240px;text-align:center;font-size:18px;color:rgba(242,246,255,.55)">{c}</div>' for i, c in enumerate("ABCD"))
    refs_side = "".join(f'<div class="mono" style="position:absolute;left:0;top:{180 + i*400}px;width:22px;text-align:center;font-size:18px;color:rgba(242,246,255,.55)">{i+1}</div>' for i in range(4))
    return f"""
      <div id="bbg" class="clip" data-start="0" data-duration="{total}" data-track-index="0" style="position:absolute;inset:0;z-index:1;overflow:hidden" data-layout-ignore>
        <div style="position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 40%,{BG2} 0%,{BG} 55%,{NAVY} 100%)"></div>
        <div id="bgrid" style="position:absolute;left:-120px;top:-120px;right:-120px;bottom:-120px;background:{GRID}"></div>
        <div id="bcomp" style="position:absolute;left:640px;top:1180px;width:640px;height:640px;opacity:.16">
          <svg viewBox="0 0 200 200" width="640" height="640"><g fill="none" stroke="#fff" stroke-width=".8"><circle cx="100" cy="100" r="96"/><circle cx="100" cy="100" r="70"/><circle cx="100" cy="100" r="40"/>
          {''.join(f'<line x1="100" y1="4" x2="100" y2="{14 if i % 3 else 22}" transform="rotate({i*10} 100 100)"/>' for i in range(36))}
          <path d="M100 8 L108 100 L100 192 L92 100 Z"/><path d="M8 100 L100 92 L192 100 L100 108 Z"/></g></svg></div>
        <div id="btri" style="position:absolute;left:-120px;top:1300px;width:420px;height:420px;opacity:.14">
          <svg viewBox="0 0 100 100" width="420" height="420"><path d="M2 98 L2 2 L98 98 Z M18 82 L18 40 L60 82 Z" fill="none" stroke="#fff" stroke-width=".9"/></svg></div>
      </div>
      <div id="bflood" class="clip" data-start="0" data-duration="{total}" data-track-index="4" style="position:absolute;inset:0;z-index:1;opacity:0;background:#F3F6FF" data-layout-ignore>
        <div style="position:absolute;inset:0;background:{GRID_INV}"></div>
        <div style="position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 40%,transparent 50%,rgba(11,44,158,.12) 100%)"></div>
      </div>
      <div id="bcross" class="clip" data-start="0" data-duration="{total}" data-track-index="5" style="position:absolute;inset:0;z-index:7;pointer-events:none" data-layout-ignore>
        <div id="bxh" style="position:absolute;left:0;top:0;width:1px;height:1px">
          <div style="position:absolute;left:-60px;top:-1px;width:120px;height:2px;background:{RED}"></div>
          <div style="position:absolute;left:-1px;top:-60px;width:2px;height:120px;background:{RED}"></div>
          <div style="position:absolute;left:-22px;top:-22px;width:44px;height:44px;border:2px solid {RED};border-radius:50%"></div>
          <div id="bxy" class="mono" style="position:absolute;left:30px;top:24px;font-size:18px;color:{RED};white-space:nowrap">X 540 · Y 960</div>
        </div>
      </div>
      <div id="bframe" class="clip" data-start="0" data-duration="{total}" data-track-index="3" style="position:absolute;inset:0;z-index:20;pointer-events:none" data-layout-ignore>
        <div style="position:absolute;left:22px;top:22px;right:22px;bottom:22px;border:3px solid rgba(242,246,255,.85)"></div>
        <div style="position:absolute;left:34px;top:34px;right:34px;bottom:34px;border:1.5px solid rgba(242,246,255,.45)"></div>
        <div style="position:absolute;left:34px;top:8px;right:34px;height:20px">{refs_top}</div>
        <div style="position:absolute;left:4px;top:34px;width:22px;bottom:34px">{refs_side}</div>
        <div id="btitle" style="position:absolute;left:54px;top:52px;right:54px;height:96px;border:3px solid {INK};display:flex;background:rgba(7,30,112,.55)">
          <div style="display:flex;align-items:center;gap:14px;padding:0 22px;border-right:3px solid {INK}">{logo(56)}<span style="font-family:Anton;font-size:44px;letter-spacing:.04em;color:{INK}">ACROSSMEDIA</span></div>
          <div class="tb"><span>DRG NO.</span><b>AM-{num}</b></div>
          <div class="tb"><span>SCALE</span><b>1 : 1</b></div>
          <div class="tb" style="border-right:none;flex:1"><span>SHEET</span><b><span id="bsheet">01</span> / {sheet_of}</b></div>
        </div>
        <div style="position:absolute;left:54px;right:54px;bottom:54px;height:150px;border:3px solid {INK};display:flex;background:rgba(7,30,112,.55)">
          <div class="tb" style="flex:1.3"><span>DRAWN BY</span><b>ACROSSMEDIA</b></div>
          <div class="tb"><span>CHECKED</span><b style="color:{YEL}">✓ OK</b></div>
          <div class="tb" style="border-right:none"><span>STATUS</span><b id="bstat" style="color:{YEL}">DRAFT</b></div>
        </div>
      </div>
"""

def decor_js(total, floods, scenes, xh_path):
    js = [f'tl.fromTo("#bgrid",{{x:0,y:0}},{{x:-120,y:-120,duration:{total},ease:"none"}},0);',
          f'tl.fromTo("#bcomp",{{rotation:0}},{{rotation:90,duration:{total},ease:"none"}},0);',
          f'tl.fromTo("#btri",{{rotation:0,y:0}},{{rotation:-20,y:-60,duration:{total},ease:"sine.inOut"}},0);',
          'tl.set("#bflood",{opacity:0},0);tl.set("#bsweep",{y:2000},0);']
    for a, b in floods:
        js.append(f'tl.set("#bflood",{{opacity:1}},{a});tl.set("#bflood",{{opacity:0}},{b});')
    for i, (sid, a, b) in enumerate(scenes):
        js.append(f'tl.set("#bsheet",{{textContent:"{i+1:02d}"}},{a});')
        if i:
            js.append(f'tl.fromTo("#bsweep",{{y:2000}},{{y:-2000,duration:.56,ease:"power2.inOut",immediateRender:false}},{a - 0.28:.3f});')
    js.append(f'tl.set("#bstat",{{textContent:"DRAFT"}},0);tl.set("#bstat",{{textContent:"APPROVED"}},{scenes[-1][1]});')
    # crosshair path: list of (t, x, y)
    js.append(f'tl.set("#bxh",{{x:{xh_path[0][1]},y:{xh_path[0][2]}}},0);')
    for (t0, x0, y0), (t1, x1, y1) in zip(xh_path, xh_path[1:]):
        js.append(f'tl.to("#bxh",{{x:{x1},y:{y1},duration:{min(1.0, t1 - t0):.2f},ease:"power3.inOut"}},{t0:.2f});')
        js.append(f'tl.set("#bxy",{{textContent:"X {x1} · Y {y1}"}},{t0 + min(1.0, t1 - t0):.2f});')
    return "\n      ".join(js)

def scene_file(sid, dur, body, beats, a):
    pulses = "".join(f'\n      tl.fromTo("#{sid}-pulse",{{scale:1}},{{scale:1.018,duration:.08,yoyo:true,repeat:1,ease:"power2.out"}},{bt-a:.3f});'
                     for i, bt in enumerate(beats) if i % 4 == 0 and a + 0.65 < bt < a + dur - 0.3)
    return f"""<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:hidden; }}
    .pulse {{ position:absolute; inset:0; transform-origin:540px 860px; }}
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
      tl.fromTo("#{sid}-pulse",{{y:90,scale:1.04}},{{y:0,scale:1,duration:.55,ease:"expo.out"}},0);
      tl.fromTo("#{sid}-pulse .bh1",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.4,ease:"expo.out",stagger:.08}},0.05);
      {body['js']}{pulses}
      tl.set({{}}, {{}}, {dur - 0.001:.3f});
      window.__timelines["{sid}"] = tl;
    }})();
  </script>
</template>
"""

def build(root, num, total, scenes, S, cues, floods, xh_path, music=True, extra=None):
    words = json.load(open(os.path.join(root, "assets/words.json")))
    beats = json.load(open(os.path.join(root, "assets/beats.json")))
    fonts = open(os.path.join(root, "assets/fonts-local.css")).read()
    os.makedirs(os.path.join(root, "compositions"), exist_ok=True)
    for sid, a, b in scenes:
        open(os.path.join(root, f"compositions/{sid}.html"), "w").write(scene_file(sid, round(b - a, 3), S[sid], beats, a))

    caps = caption_groups(words)
    cap_html = ""
    for gi, g in enumerate(caps):
        spans = "".join(f'<span class="cw" id="cw{gi}_{wi}">{w["t"]}</span>' for wi, w in enumerate(g["words"]))
        cap_html += f'<div class="cg" id="cg{gi}"><div class="cbx"><i class="tk a"></i><i class="tk b"></i><i class="tk c"></i><i class="tk d"></i>{spans}</div></div>\n'
    cap_js = "const CAPS=" + json.dumps(caps) + ";\n" + r"""
CAPS.forEach((g,gi)=>{
  const gs="#cg"+gi;
  tl.fromTo(gs,{opacity:0,y:26},{opacity:1,y:0,duration:.16,ease:"power3.out"},g.start);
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
    .cg {{ position:absolute; left:40px; width:1000px; top:1440px; text-align:center; opacity:0; overflow:visible; }}
    .cbx {{ position:relative; display:inline-block; max-width:980px; background:rgba(7,30,112,.92); border:3px solid #F2F6FF; padding:12px 26px 10px;
            font-family:'Anton'; font-size:68px; line-height:1.1; text-transform:uppercase; letter-spacing:.01em; box-shadow:0 18px 40px rgba(0,8,50,.45); }}
    .tk {{ position:absolute; width:22px; height:22px; border-color:#FFD84A; border-style:solid; border-width:0; }}
    .tk.a {{ left:-12px; top:-12px; border-left-width:5px; border-top-width:5px; }}
    .tk.b {{ right:-12px; top:-12px; border-right-width:5px; border-top-width:5px; }}
    .tk.c {{ left:-12px; bottom:-12px; border-left-width:5px; border-bottom-width:5px; }}
    .tk.d {{ right:-12px; bottom:-12px; border-right-width:5px; border-bottom-width:5px; }}
    .cw {{ display:inline-block; color:rgba(242,246,255,.6); padding:0 .14em; margin:0 .02em; }}
    .cw[data-on="1"] {{ color:#071E70; background:#FFD84A; }}
    .cw[data-on="2"] {{ color:#F2F6FF; }}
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
    index = f"""<!doctype html>
<html lang="en" data-resolution="portrait"
  data-composition-variables='[{{"id":"color-accent","type":"color","label":"Accent","default":"{YEL}"}}]'>
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{fonts}{CSS}
      .tb {{ display:flex; flex-direction:column; justify-content:center; padding:0 18px; border-right:3px solid #F2F6FF; }}
      .tb > span {{ font-family:'JetBrains Mono'; font-weight:500; font-size:16px; letter-spacing:.14em; color:rgba(242,246,255,.7); }}
      .tb b {{ font-family:'Anton'; font-weight:400; font-size:36px; letter-spacing:.04em; color:#F2F6FF; line-height:1.05; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
{decor_html(total, num)}
{hosts}
{(f'      <div id="bextra" class="clip" data-start="0" data-duration="{total}" data-track-index="7" style="position:absolute;inset:0;z-index:8;pointer-events:none" data-layout-ignore>{extra[0]}</div>' if extra else '')}
      <div id="bsweeps" class="clip" data-start="0" data-duration="{total}" data-track-index="6" style="position:absolute;inset:0;z-index:9;pointer-events:none;overflow:hidden" data-layout-ignore>
        <div id="bsweep" style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:{NAVY}">
          <div style="position:absolute;inset:0;background:{GRID}"></div>
          <div style="position:absolute;left:0;right:0;top:0;height:10px;background:{YEL};box-shadow:0 0 40px {YEL}"></div>
          <div style="position:absolute;left:0;right:0;bottom:0;height:10px;background:{YEL};box-shadow:0 0 40px {YEL}"></div>
          <div class="mono" style="position:absolute;left:0;right:0;top:900px;text-align:center;font-size:40px;color:rgba(242,246,255,.6)">— NEW SHEET —</div>
        </div>
      </div>
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" class="clip"
        data-start="0" data-duration="{total}" data-track-index="2" data-track-kind="captions"
        data-width="{W}" data-height="{H}" style="z-index:10"></div>
      <audio id="vo" class="clip" src="assets/vo.mp3" data-start="0" data-track-index="10" data-volume="1"></audio>
{mus}{audio}    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {decor_js(total, floods, scenes, xh_path)}
      {extra[1] if extra else ''}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
    open(os.path.join(root, "index.html"), "w").write(index)
    print("ok", len(caps), "caption groups,", len(cues), "sound cues")


def cta(sid, h1, h2, word, t_type, t_follow):
    """Ending: comment box typing the keyword, APPROVED stamp, follow card. Scene-local seconds."""
    html = f"""
<div class="bh"><div class="bh1">{h1}</div><div class="bh2">{h2}</div></div>
{sheet(f"{sid}-cm", 80, 560, 920, 250, f'''
  <div style="position:absolute;left:34px;top:48px;width:150px;height:150px;border-radius:50%;border:5px solid {NAVY};background:#fff"></div>
  <div class="mono" style="position:absolute;left:214px;top:46px;font-size:26px;color:#3c4a86">ADD A COMMENT…</div>
  <div style="position:absolute;left:212px;top:92px;font-family:Anton;font-size:104px;line-height:1;color:{NAVY}"><span id="{sid}-ty" class="hl"></span><span id="{sid}-car">|</span></div>''')}
{stamp(f"{sid}-st", 560, 760, f"COMMENT {word}", RED, 66, -8)}
<div id="{sid}-f" style="position:absolute;left:120px;top:1000px;width:840px;height:330px;border:4px solid {INK};background:rgba(7,30,112,.7)">
  <div style="position:absolute;left:36px;top:40px;width:150px;height:150px;border-radius:50%;border:4px solid {INK};display:flex;align-items:center;justify-content:center">{logo(118)}</div>
  <div style="position:absolute;left:220px;top:40px;font-family:Anton;font-size:76px;line-height:1;color:{INK}">ACROSSMEDIA</div>
  <div class="mono" style="position:absolute;left:222px;top:130px;font-size:26px;color:{YEL}">REAL ESTATE MARKETING TIPS</div>
  <div id="{sid}-btn" style="position:absolute;left:220px;top:196px;width:330px;height:92px;background:{YEL};font-family:Anton;font-size:52px;text-align:center;line-height:92px;color:{NAVY}">FOLLOW</div>
</div>
<div id="{sid}-cur" style="position:absolute;left:600px;top:1240px"><svg viewBox="0 0 24 24" width="100" height="100"><path d="M4 2l16 9-7 2-3 7z" fill="#fff" stroke="{NAVY}" stroke-width="1.4" stroke-linejoin="round"/></svg></div>
"""
    js = f"""
{rise(f"#{sid}-cm", 0.15, 80)}
{type_(f"#{sid}-ty", word, t_type - 0.4, .08)}
tl.fromTo("#{sid}-car",{{opacity:1}},{{opacity:0,duration:.3,yoyo:true,repeat:14,ease:"steps(1)"}},0.3);
{stampin(f"#{sid}-st", t_type, -8)}
{rise(f"#{sid}-f", t_follow - 0.1, 140)}
tl.fromTo("#{sid}-cur",{{opacity:0,x:260,y:200}},{{opacity:1,x:-170,y:0,duration:.5,ease:"power3.out"}},{t_follow + 0.55});
tl.fromTo("#{sid}-btn",{{scale:1}},{{scale:.88,duration:.08,yoyo:true,repeat:1}},{t_follow + 1.1});
tl.set("#{sid}-btn",{{textContent:"FOLLOWING ✓",background:"#F2F6FF",fontSize:"42px"}},{t_follow + 1.2});
"""
    return dict(html=html, js=js)
