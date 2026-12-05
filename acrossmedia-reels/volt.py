"""VOLT theme builder for AcrossMedia Reels 04-06 (one look across the whole Instagram row).

Black ground, electric-blue neon accent, Anton condensed caps headlines, camera corner
brackets, "ACROSSMEDIA > VOLT/0N" label and a running REC timecode, chrome and glass objects
(rings, capsules, faceted gems, glowing spheres) floating around, caps captions where the
spoken word turns blue and gets underlined, and accent "flood" scenes (full blue ground).

A reel's build.py defines SCENES, S (scene html/css/js), CUES, FLOODS and calls build(...).
"""
import json, os, re

W, H = 1080, 1920
ACC = "#4D6BFF"     # electric blue (AcrossMedia accent, brightened for black)
ACC2 = "#9DB0FF"    # light accent

ONSET = {"whoosh": .04, "whoosh2": .005, "whoosh3": .005, "pop": .025, "pop2": .06, "pop3": .03, "click": .045,
         "ding": .19, "error": .005, "glitch": .0, "impact": .01, "riser": 1.95, "typing": .05, "tick": .005}
DUR = {"typing": 0.9, "whoosh": .426, "whoosh2": .282, "whoosh3": .839, "pop": .116, "pop2": .211, "pop3": .1, "click": .092,
       "ding": .526, "error": .027, "glitch": 1.2, "impact": .273, "riser": 2.0, "tick": .02}

LOGO = ('<svg viewBox="0 0 400 400" width="{w}" height="{w}"><defs><linearGradient id="chr{id}" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#ffffff"/><stop offset=".45" stop-color="#9aa3b5"/><stop offset=".55" stop-color="#e9edf5"/>'
        '<stop offset="1" stop-color="#5d6475"/></linearGradient></defs>'
        '<path d="M200 70 L120 330 M200 70 L280 330" stroke="url(#chr{id})" stroke-width="{sw}" stroke-linecap="round" fill="none"/>'
        '<ellipse cx="200" cy="215" rx="170" ry="58" transform="rotate(-14 200 215)" fill="none" stroke="' + ACC + '" stroke-width="{ew}"/></svg>')

def logo(w, sw=30, ew=22, id_="a"):
    return LOGO.format(w=w, sw=sw, ew=ew, id=id_)

CSS = r"""
@font-face{font-family:'Anton';font-style:normal;font-weight:400;font-display:block;src:url('assets/fonts/Anton-400.woff2') format('woff2');}
:root{--acc:#4D6BFF;--acc2:#9DB0FF;--ink:#0A0A0F}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#050507}
body{font-family:'Poppins',sans-serif;color:#fff;-webkit-font-smoothing:antialiased}
.vh{position:absolute;left:60px;width:960px;top:150px;text-align:center}
.vh1{font-family:'Anton';font-size:128px;line-height:.98;letter-spacing:.005em;text-transform:uppercase;color:#fff;text-shadow:0 6px 30px rgba(0,0,0,.6)}
.vh2{font-family:'Anton';font-size:104px;line-height:1;text-transform:uppercase;color:var(--acc);text-shadow:0 0 28px rgba(77,107,255,.45)}
.red2{color:#FF4D5E;text-shadow:0 0 28px rgba(255,77,94,.4)}
.big{font-family:'Anton';font-size:200px;line-height:1;color:#fff;letter-spacing:-.01em}
.mono{font-family:'JetBrains Mono';font-weight:500;letter-spacing:.14em;text-transform:uppercase}
.pill{display:inline-flex;align-items:center;gap:8px;padding:8px 18px;border-radius:999px;border:2px solid var(--acc);font-family:'JetBrains Mono';font-size:20px;letter-spacing:.08em;color:#fff}
.pill b{color:var(--acc2);font-weight:500}
.panel{position:absolute;border-radius:28px;background:linear-gradient(160deg,rgba(32,34,44,.92),rgba(16,17,23,.92));border:1.5px solid rgba(255,255,255,.08);
  box-shadow:0 30px 80px rgba(0,0,0,.6),inset 0 1px 0 rgba(255,255,255,.08)}
.panel.hot{border:2px solid var(--acc);box-shadow:0 0 0 6px rgba(77,107,255,.12),0 30px 80px rgba(0,0,0,.6)}
.stampv{position:absolute;font-family:'Anton';font-size:88px;line-height:1;padding:6px 26px;background:#FF4D5E;color:#fff;transform-origin:50% 50%}
.phone{position:absolute;width:520px;height:1000px;border-radius:70px;background:#0A0A0F;padding:16px;box-shadow:0 50px 100px rgba(0,0,30,.55),inset 0 0 0 3px #2a2d38}
.phone .scr{position:absolute;inset:16px;border-radius:56px;overflow:hidden;background:#f6f7fb;color:#0A0A0F}
.phone .notch{position:absolute;left:190px;top:30px;width:140px;height:36px;border-radius:20px;background:#0A0A0F;z-index:5}
"""

def _gem(id_, x, y, s, front=False):
    # faceted dark glass gem (SVG facets + specular)
    tris = [("M50 2 L98 40 L50 50 Z", "#7d8396"), ("M50 2 L50 50 L2 40 Z", "#454a59"), ("M2 40 L50 50 L20 92 Z", "#262a33"),
            ("M98 40 L80 92 L50 50 Z", "#5d6375"), ("M20 92 L50 50 L80 92 Z", "#14161c"), ("M50 2 L70 20 L50 30 Z", "#c9cfdc"),
            ("M30 22 L50 30 L40 44 Z", "#9aa1b3")]
    paths = "".join(f'<path d="{d}" fill="{c}" stroke="rgba(255,255,255,.25)" stroke-width=".6"/>' for d, c in tris)
    z = 8 if front else 2
    blur = "filter:blur(2px);" if front else ""
    return (f'<div class="vo" id="{id_}" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;z-index:{z};{blur}">'
            f'<svg viewBox="0 0 100 96" width="{s}" height="{s*0.96:.0f}" style="filter:drop-shadow(0 20px 30px rgba(0,0,0,.6))">{paths}</svg></div>')

def _torus(id_, x, y, d, front=False):
    z = 8 if front else 2
    return (f'<div class="vo" id="{id_}" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;z-index:{z};border-radius:50%;'
            f'background:radial-gradient(circle,transparent 0 33%,#1a1c22 34%,#8d95a8 41%,#f2f4f8 46%,#6b7286 52%,#16181e 60%,transparent 61%);'
            f'box-shadow:0 24px 40px rgba(0,0,0,.55)"></div>')

def _capsule(id_, x, y, w, h, rot):
    return (f'<div class="vo" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;z-index:2;border-radius:{w//2}px;'
            f'background:linear-gradient(90deg,#14161c 0%,#6b7286 22%,#f2f4f8 40%,#8d95a8 58%,#1a1c22 100%);'
            f'transform:rotate({rot}deg);box-shadow:0 20px 40px rgba(0,0,0,.5)"></div>')

def _orb(id_, x, y, d, kind="acc", front=False):
    g = {"acc": "radial-gradient(circle at 32% 28%,#ffffff 0,#c9d3ff 18%,#6d86ff 48%,#2f4cf0 80%,#1a2fc4 100%)",
         "pale": "radial-gradient(circle at 32% 28%,#ffffff 0,#e6ebff 30%,#b9c6ff 70%,#8ea2ff 100%)",
         "glass": "radial-gradient(circle at 30% 25%,rgba(255,255,255,.9) 0,rgba(255,255,255,.15) 18%,rgba(255,255,255,.04) 60%,rgba(255,255,255,.3) 100%)"}[kind]
    z = 8 if front else 2
    glow = "box-shadow:0 0 40px rgba(77,107,255,.45);" if kind != "glass" else "border:1.5px solid rgba(255,255,255,.35);"
    return f'<div class="vo" id="{id_}" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;z-index:{z};border-radius:50%;background:{g};{glow}"></div>'

OBJECTS = [
    _gem("vg-1", -60, 120, 220), _torus("vt-1", 820, 360, 210), _capsule("vc-1", 760, 40, 70, 210, 28),
    _orb("vs-1", 900, 700, 80, "pale"), _orb("vs-2", -30, 1180, 130, "pale"), _gem("vg-2", 830, 1260, 240),
    _torus("vt-2", -50, 1620, 170, front=True), _orb("vs-3", 470, 1760, 60, "acc"), _orb("vs-4", 150, 520, 50, "acc"),
    _orb("vb-1", 860, 1560, 150, "glass", front=True),
]

def _brackets():
    out = ""
    for (x, y, r) in ((40, 80, 0), (1000, 80, 90), (1000, 1840, 180), (40, 1840, 270)):
        out += (f'<div style="position:absolute;left:{x}px;top:{y}px;width:40px;height:40px;transform:rotate({r}deg);transform-origin:20px 20px">'
                f'<div style="position:absolute;left:0;top:0;width:40px;height:4px;background:{ACC}"></div>'
                f'<div style="position:absolute;left:0;top:0;width:4px;height:40px;background:{ACC}"></div></div>')
    return out

def decor_html(total, label):
    objs = "\n        ".join(OBJECTS)
    return f"""
      <div id="vbg" class="clip" data-start="0" data-duration="{total}" data-track-index="0" style="position:absolute;inset:0;z-index:1" data-layout-ignore>
        <div style="position:absolute;inset:0;background:#050507"></div>
        <div id="vglow" style="position:absolute;left:-160px;top:380px;width:1400px;height:1400px;border-radius:50%;background:radial-gradient(circle,rgba(77,107,255,.20),rgba(77,107,255,0) 62%)"></div>
        <div style="position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,transparent 55%,rgba(0,0,0,.75) 100%)"></div>
      </div>
      <div id="vflood" class="clip" data-start="0" data-duration="{total}" data-track-index="4" style="position:absolute;inset:0;z-index:1;opacity:0;background:radial-gradient(110% 80% at 50% 45%,#5a77ff 0%,#3D5CFF 55%,#2238d9 100%)" data-layout-ignore></div>
      <div id="vdecor" class="clip" data-start="0" data-duration="{total}" data-track-index="5" style="position:absolute;inset:0;z-index:2;pointer-events:none" data-layout-ignore>
        {objs}
      </div>
      <div id="vframe" class="clip" data-start="0" data-duration="{total}" data-track-index="3" style="position:absolute;inset:0;z-index:20;pointer-events:none" data-layout-ignore>
        {_brackets()}
        <div style="position:absolute;left:44px;top:36px;display:flex;align-items:center;gap:12px;font-family:'JetBrains Mono';font-weight:500;font-size:22px;letter-spacing:.12em;color:#e6e9f2">{logo(34, 34, 26, "t")}ACROSSMEDIA ▸ {label}</div>
        <div style="position:absolute;right:44px;top:40px;display:flex;align-items:center;gap:10px;font-family:'JetBrains Mono';font-weight:500;font-size:22px;letter-spacing:.12em;color:#e6e9f2"><span id="vrec-dot" style="width:14px;height:14px;border-radius:50%;background:{ACC}"></span>REC <span id="vtc">00:00:00:00</span></div>
      </div>
"""

def decor_js(total, floods, scenes):
    js = []
    n = int(total * 10)
    js.append(f'for(let i=0;i<{n};i++){{const t=i/10,s=Math.floor(t),f=Math.floor((t-s)*30);tl.set("#vtc",{{textContent:"00:00:"+String(s).padStart(2,"0")+":"+String(f).padStart(2,"0")}},t);}}')
    js.append(f'tl.fromTo("#vrec-dot",{{opacity:1}},{{opacity:.2,duration:.5,yoyo:true,repeat:{int(total)},ease:"steps(1)"}},0);')
    js.append(f'tl.fromTo("#vglow",{{x:0,y:0}},{{x:180,y:-300,duration:{total/2:.2f},yoyo:true,repeat:1,ease:"sine.inOut"}},0);')
    drift = [("vg-1", 40, 60, 25), ("vt-1", -40, 80, 70), ("vc-1", 30, 50, -20), ("vs-1", -30, -60, 0), ("vs-2", 40, -50, 0),
             ("vg-2", -40, -70, -30), ("vt-2", 50, -40, 60), ("vs-3", -30, -40, 0), ("vs-4", 30, 40, 0), ("vb-1", -40, -60, 0)]
    for oid, dx, dy, rot in drift:
        js.append(f'tl.fromTo("#{oid}",{{x:0,y:0,rotation:0}},{{x:{dx},y:{dy},rotation:{rot},duration:{total/2:.2f},yoyo:true,repeat:1,ease:"sine.inOut"}},0);')
    for a, b in floods:
        js.append(f'tl.fromTo("#vflood",{{opacity:0,scale:1.12}},{{opacity:1,scale:1,duration:.25,ease:"power3.out",immediateRender:false}},{a});')
        js.append(f'tl.to("#vflood",{{opacity:0,duration:.2,ease:"power2.in"}},{b-0.2});')
    # quick white flash + zoom kick on every cut (the reference's hard cuts)
    js.append('tl.set("#vflash",{opacity:0},0);tl.set("#vflood",{opacity:0},0);')
    for sid, a, b in scenes[1:]:
        js.append(f'tl.fromTo("#vflash",{{opacity:.55}},{{opacity:0,duration:.18,ease:"power2.out",immediateRender:false}},{a});')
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
    pulses = "".join(f'\n      tl.fromTo("#{sid}-pulse",{{scale:1}},{{scale:1.025,duration:.08,yoyo:true,repeat:1,ease:"power2.out"}},{bt-a:.3f});'
                     for i, bt in enumerate(beats) if i % 4 == 0 and a + 0.25 < bt < a + dur - 0.3)
    return f"""<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:hidden; }}
    .pulse {{ position:absolute; inset:0; transform-origin:540px 960px; }}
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
      tl.fromTo("#{sid}-pulse",{{scale:1.06}},{{scale:1,duration:.35,ease:"expo.out"}},0);
      {body['js']}{pulses}
      tl.set({{}}, {{}}, {dur - 0.001:.3f});
      window.__timelines["{sid}"] = tl;
    }})();
  </script>
</template>
"""

def build(root, label, total, scenes, S, cues, floods, music=True):
    words = json.load(open(os.path.join(root, "assets/words.json")))
    beats = json.load(open(os.path.join(root, "assets/beats.json")))
    fonts = open(os.path.join(root, "assets/fonts-local.css")).read()
    os.makedirs(os.path.join(root, "compositions"), exist_ok=True)
    for sid, a, b in scenes:
        open(os.path.join(root, f"compositions/{sid}.html"), "w").write(scene_file(sid, round(b - a, 3), S[sid], beats, a))

    caps = caption_groups(words)
    cap_html = ""
    for gi, g in enumerate(caps):
        spans = "".join(f'<span class="cw" id="cw{gi}_{wi}">{w["t"]}</span> ' for wi, w in enumerate(g["words"]))
        cap_html += f'<div class="cg" id="cg{gi}">{spans}</div>\n'
    cap_js = "const CAPS=" + json.dumps(caps) + ";\n" + r"""
CAPS.forEach((g,gi)=>{
  const gs="#cg"+gi;
  tl.fromTo(gs,{opacity:0,y:24,scale:.92},{opacity:1,y:0,scale:1,duration:.16,ease:"back.out(2.2)"},g.start);
  g.words.forEach((w,wi)=>{
    const ws="#cw"+gi+"_"+wi;
    tl.set(ws,{attr:{"data-on":"0"}},0);
    tl.set(ws,{attr:{"data-on":"1"}},w.s);
    const nextS = wi+1<g.words.length ? g.words[wi+1].s : g.end;
    tl.set(ws,{attr:{"data-on":"2"}},Math.max(w.s+0.1,nextS-0.02));
  });
  tl.to(gs,{opacity:0,duration:.1,ease:"power2.in"},g.end-0.1);
  tl.set(gs,{opacity:0,visibility:"hidden"},g.end);
});
"""
    flood_js = "".join(f'tl.set("#cap",{{"--acc":"#0A0A0F","--idle":"rgba(255,255,255,.6)"}},{fa});tl.set("#cap",{{"--acc":"#4D6BFF","--idle":"rgba(255,255,255,.45)"}},{fb});'
                       for fa, fb in floods)
    open(os.path.join(root, "compositions/captions.html"), "w").write(f"""<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:visible; }}
    .cg {{ position:absolute; left:60px; width:960px; top:1600px; text-align:center; opacity:0; overflow:visible;
           font-family:'Poppins'; font-weight:800; font-size:58px; line-height:1.3; text-transform:uppercase; letter-spacing:-.01em; }}
    .cw {{ display:inline-block; position:relative; padding:0 8px; color:var(--idle,rgba(255,255,255,.45)); }}
    .cw[data-on="1"] {{ color:var(--acc,#4D6BFF); }}
    .cw[data-on="1"]::after {{ content:""; position:absolute; left:8px; right:8px; bottom:2px; height:7px; background:var(--acc,#4D6BFF); }}
    .cw[data-on="2"] {{ color:#ffffff; }}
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
      {flood_js}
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
  data-composition-variables='[{{"id":"color-accent","type":"color","label":"Accent","default":"{ACC}"}}]'>
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{fonts}{CSS}
      .vo {{ position:absolute; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
{decor_html(total, label)}
{hosts}
      <div id="vflash" class="clip" data-start="0" data-duration="{total}" data-track-index="6" style="position:absolute;inset:0;z-index:9;background:#fff;opacity:0;pointer-events:none" data-layout-ignore></div>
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
