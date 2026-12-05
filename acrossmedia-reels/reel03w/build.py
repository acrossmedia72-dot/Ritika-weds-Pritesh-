#!/usr/bin/env python3
"""Builds Reel 03 (AcrossMedia, "Leads aa rahe hain, par site visits kyun nahi?"). Scenes live in scenes03.py.

Same look and caption system as Reel 01. Voiceover + sound effects only: no music,
because trending audio is added on Instagram. Re-run after editing.
"""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
WORDS = json.load(open(os.path.join(ROOT, "assets/words.json")))

from scenes03 import *

SHARED_CSS = open(os.path.join(ROOT, "assets/fonts-local.css")).read() + r"""
:root{--ground:#0A0A0F;--ink:#FFFFFF;--mute:#8A8FA3;--card:#14151D;--card2:#1B1D28;--line:rgba(255,255,255,.09);
  --blue:#3D5CFF;--blue2:#8FA4FF;--red:#FF4D5E;--green:#22C55E;--amber:#FFB020}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#0A0A0F}
body{font-family:'Poppins',sans-serif;color:#fff;-webkit-font-smoothing:antialiased}
.hl{position:absolute;left:90px;width:900px;top:338px;text-align:center}
.hs{font-family:'Poppins';font-weight:800;font-size:70px;line-height:1.08;letter-spacing:-.025em;color:#fff}
.hi{font-family:'Playfair Display';font-style:italic;font-weight:600;font-size:70px;line-height:1.12;color:var(--blue2);letter-spacing:-.01em}
.kick{font-family:'JetBrains Mono';font-weight:500;font-size:24px;letter-spacing:.18em;text-transform:uppercase;color:var(--blue2)}
.red{color:var(--red)} .blue{color:var(--blue)} .green{color:var(--green)} .white{color:#fff}
.card{position:absolute;background:var(--card);border:1.5px solid var(--line);border-radius:30px;box-shadow:0 40px 90px rgba(0,0,0,.55)}
.chip{position:absolute;display:flex;align-items:center;gap:12px;padding:14px 24px;border-radius:999px;background:var(--card2);
  border:1.5px solid var(--line);font-weight:600;font-size:28px;color:#fff;white-space:nowrap;box-shadow:0 18px 40px rgba(0,0,0,.45)}
.dot{width:14px;height:14px;border-radius:50%;background:var(--blue);display:inline-block}
.av{border-radius:50%;background:linear-gradient(140deg,#2b2f44,#1a1c27);border:2px solid rgba(255,255,255,.12)}
.stamp{position:absolute;font-family:'Poppins';font-weight:800;letter-spacing:.06em;border:6px solid currentColor;border-radius:18px;padding:6px 26px}
.mono{font-family:'JetBrains Mono';font-weight:500}
.rtag{position:absolute;left:18px;top:16px;font-family:'JetBrains Mono';font-size:20px;letter-spacing:.15em;color:#0a2a4a;background:rgba(255,255,255,.85);padding:4px 12px;border-radius:6px}
/* a tower under construction: floors stack bottom-up */
.tw{position:absolute;bottom:0;display:flex;flex-direction:column-reverse;gap:6px}
.tw .fl{height:30px;border-radius:4px;background:repeating-linear-gradient(90deg,#e9eef7 0 22px,#2f3b52 22px 34px);box-shadow:0 0 0 2px rgba(0,0,0,.25) inset}
.tw .fl.raw{background:repeating-linear-gradient(90deg,#9aa0ad 0 6px,transparent 6px 46px),linear-gradient(#5d6476,#4a5060)}
.crane{position:absolute;width:8px;background:#FFB020}
.crane::after{content:"";position:absolute;left:-150px;top:0;width:330px;height:8px;background:#FFB020}
.ground{position:absolute;left:0;right:0;bottom:0;height:22px;background:#3a3127;border-radius:0 0 24px 24px}
"""

# ---------------------------------------------------- white editorial theme
import sys
sys.path.insert(0, os.path.dirname(ROOT))
import theme_white as TW
TEXT = {}
SCENE_CSS = EXTRA_CSS
TW.apply_scenes_v2(S, FIGS, TEXT, SCENES, json.load(open(os.path.join(ROOT, "assets/beats.json"))))
SHARED_CSS += TW.CSS + TW.GLASS_CSS + SCENE_CSS

# ------------------------------------------------------------- captions
def caption_groups():
    groups, cur = [], []
    for i, w in enumerate(WORDS):
        cur.append(w)
        t = w["text"]
        nxt = WORDS[i + 1] if i + 1 < len(WORDS) else None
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

CAPS = caption_groups()
cap_html = ""
for gi, g in enumerate(CAPS):
    spans = "".join(f'<span class="cw" id="cw{gi}_{wi}">{w["t"]}</span> ' for wi, w in enumerate(g["words"]))
    cap_html += f'<div class="cg" id="cg{gi}">{spans}</div>\n'
cap_js = "const CAPS=" + json.dumps(CAPS) + ";\n" + r"""
CAPS.forEach((g,gi)=>{
  const gs="#cg"+gi;
  tl.fromTo(gs,{opacity:0,y:18},{opacity:1,y:0,duration:.14,ease:"power2.out"},g.start);
  g.words.forEach((w,wi)=>{
    const ws="#cw"+gi+"_"+wi;
    tl.fromTo(ws,{color:"rgba(10,10,15,.32)",backgroundColor:"rgba(61,92,255,0)"},{color:"#ffffff",backgroundColor:"rgba(61,92,255,1)",duration:.06},w.s);
    const nextS = wi+1<g.words.length ? g.words[wi+1].s : g.end;
    tl.to(ws,{backgroundColor:"rgba(61,92,255,0)",color:"#0A0A0F",duration:.08},Math.max(w.s+0.1,nextS-0.02));
  });
  tl.to(gs,{opacity:0,duration:.1,ease:"power2.in"},g.end-0.1);
  tl.set(gs,{opacity:0,visibility:"hidden"},g.end);
});
"""

# ------------------------------------------------------------- sound effects (no music)
# ------------------------------------------------------------------ write
os.makedirs(os.path.join(ROOT, "compositions"), exist_ok=True)

def scene_file(sid, dur, body):
    return f"""<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:hidden; }}
    {body.get('css','')}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
    {body['html']}
  </div>
  <script>
    (function(){{
      const tl = gsap.timeline({{ paused: true }});
      {body['js']}
      tl.set({{}}, {{}}, {dur - 0.001:.3f});
      window.__timelines["{sid}"] = tl;
    }})();
  </script>
</template>
"""

for sid, a, b in SCENES:
    open(os.path.join(ROOT, f"compositions/{sid}.html"), "w").write(scene_file(sid, round(b - a, 3), S[sid]))

open(os.path.join(ROOT, "compositions/captions.html"), "w").write(f"""<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:visible; }}
    .cg {{ position:absolute; left:60px; width:960px; top:1146px; text-align:center; opacity:0; overflow:visible;
           font-family:'Poppins'; font-weight:800; font-size:58px; line-height:1.3; text-transform:uppercase; letter-spacing:-.01em; }}
    .cw {{ display:inline-block; padding:0 14px 2px; border-radius:6px; color:rgba(10,10,15,.32); }}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
  <div id="cap-pill" style="position:absolute;left:30px;width:1020px;top:1128px;height:112px;border-radius:28px;background:rgba(255,255,255,.94);box-shadow:0 18px 40px rgba(10,20,80,.25);opacity:0"></div>
{cap_html}
  </div>
  <script>
    (function(){{
      const tl = gsap.timeline({{ paused: true }});
      {cap_js}
      tl.fromTo("#cap-pill",{{opacity:0,scale:.9}},{{opacity:1,scale:1,duration:.2,ease:"back.out(2)"}},6.33);
      tl.to("#cap-pill",{{opacity:0,duration:.15}},9.15);
      tl.set({{}}, {{}}, {TOTAL - 0.001:.3f});
      window.__timelines["captions"] = tl;
    }})();
  </script>
</template>
""")

hosts = ""
for sid, a, b in SCENES:
    hosts += f"""      <div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" class="clip"
        data-start="{a}" data-duration="{round(b-a,3)}" data-track-index="1" data-track-kind="graphics"
        data-width="{W}" data-height="{H}" style="z-index:5;transform:translateY(110px)"></div>
"""
audio = ""
placed = []
for i, (name, hit, vol) in enumerate(CUES):
    st = max(0, round(hit - ONSET[name], 3))
    d = DUR[name]
    lane = 12
    while any(st < e and st + d > s0 for (l, s0, e) in placed if l == lane): lane += 1
    placed.append((lane, st, st + d))
    audio += f'      <audio id="sfx{i:02d}" class="clip" src="assets/sfx/{name}.ogg" data-start="{st}" data-duration="{d}" data-track-index="{lane}" data-volume="{vol}"></audio>\n'

index = f"""<!doctype html>
<html lang="en" data-resolution="portrait"
  data-composition-variables='[
    {{"id":"color-ground","type":"color","label":"Background","default":"#0A0A0F"}},
    {{"id":"color-accent","type":"color","label":"Accent","default":"#3D5CFF"}}
  ]'>
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{SHARED_CSS}
      #bg {{ position:absolute; inset:0; background:#0A0A0F; }}
      #bg-glow {{ position:absolute; left:-200px; top:-300px; width:1480px; height:1480px; border-radius:50%;
                 background:radial-gradient(circle, rgba(61,92,255,.20) 0%, rgba(61,92,255,0) 60%); }}
      #bg-grid {{ position:absolute; inset:0; opacity:.5;
                 background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);
                 background-size:60px 60px; }}
      #topbar {{ position:absolute; left:120px; right:120px; top:300px; height:44px; z-index:20; }}
      #tb-l {{ position:absolute; left:0; top:4px; font-family:'JetBrains Mono'; font-size:22px; letter-spacing:.12em; color:#c9cde0; display:flex; align-items:center; gap:12px; }}
      #tb-r {{ position:absolute; right:0; top:0; display:flex; align-items:center; gap:14px; padding:8px 18px; border-radius:999px; border:1.5px solid rgba(255,255,255,.12); background:rgba(20,21,29,.8);
               font-family:'JetBrains Mono'; font-size:18px; letter-spacing:.12em; color:#c9cde0; }}
      #tb-bar {{ width:90px; height:6px; border-radius:3px; background:rgba(255,255,255,.15); overflow:hidden; }}
      #tb-fill {{ width:100%; height:100%; background:#3D5CFF; transform-origin:0 50%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
      <div id="bgwrap" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="0" style="position:absolute;inset:0;z-index:1" data-layout-ignore>
        <div id="bg"></div><div id="bg-glow"></div><div id="bg-grid"></div>
        <svg id="bg-rings" width="1080" height="1920" style="position:absolute;left:0;top:0">
          <g fill="none" stroke="rgba(143,164,255,.10)" stroke-width="2">
            <circle cx="900" cy="420" r="260"/><circle cx="900" cy="420" r="420"/><circle cx="900" cy="420" r="600"/>
          </g>
        </svg>
      </div>
      <div id="topbar" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-layout-ignore>
        <div id="tb-l"><span class="dot"></span>ACROSSMEDIA</div>
        <div id="tb-r">SITE UPDATES <div id="tb-bar"><div id="tb-fill"></div></div></div>
      </div>
{hosts}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" class="clip"
        data-start="0" data-duration="{TOTAL}" data-track-index="2" data-track-kind="captions"
        data-width="{W}" data-height="{H}" style="z-index:10;transform:translateY(184px)"></div>
      <audio id="vo" class="clip" src="assets/vo.mp3" data-start="0" data-track-index="10" data-volume="1"></audio>
      <audio id="music" class="clip" src="assets/music.mp3" data-start="0" data-duration="{TOTAL}" data-track-index="11" data-volume="0.16" data-fade-out="2.0"></audio>
{audio}    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#tb-fill", {{scaleX:0}}, {{scaleX:1, duration:{TOTAL}, ease:"none"}}, 0);
      tl.fromTo("#bg-rings", {{rotation:0, transformOrigin:"900px 420px"}}, {{rotation:25, duration:{TOTAL}, ease:"none"}}, 0);
      tl.fromTo("#bg-glow", {{x:0, y:0}}, {{x:260, y:700, duration:{TOTAL}, ease:"sine.inOut"}}, 0);
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
index = TW.patch_index_v2(index, SCENES, TOTAL, "FIELD NOTES", wipe_skip=("s03",))
open(os.path.join(ROOT, "index.html"), "w").write(index)
print("ok", len(CAPS), "caption groups,", len(CUES), "sound cues")
