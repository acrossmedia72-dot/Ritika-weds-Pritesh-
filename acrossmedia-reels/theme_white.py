"""White editorial theme for the AcrossMedia reels (shared by Reel 01 and Reel 02).

Look: white paper ground with a faint grid, huge left-aligned caps headlines, an italic
serif accent line in AcrossMedia blue, editorial "FIG." labels, glossy 3D objects drifting
around the frame (built in CSS, no generated images), a giant outline word in the
background, and short caps captions with the spoken word in a blue box.

Each reel's build.py calls:
  SHARED_CSS += theme_white.CSS
  theme_white.apply_scenes(S, FIGS, TEXT)      # restyle + per-scene label and copy fixes
  index = theme_white.patch_index(index, SCENES, TOTAL, label)
"""
import re

BLUE = "#3D5CFF"
INK = "#0A0A0F"

CSS = r"""
:root{--ground:#FAFAF8;--ink:#0A0A0F;--mute:#6B7085;--card:#FFFFFF;--card2:#F1F3F9;--line:rgba(10,10,15,.08);--blue2:#3D5CFF}
html,body{background:#FAFAF8}
body{color:#0A0A0F}
.hl{left:70px !important;width:940px !important;top:150px;text-align:left !important}
.hl .kick{display:none}
.hs{color:#0A0A0F;font-weight:800;font-size:96px;line-height:.98;letter-spacing:-.035em;text-transform:uppercase}
.hi{color:#3D5CFF;font-weight:500;font-size:62px;line-height:1.15;margin-top:14px}
.hi .hs{font-size:62px !important}
.white{color:#FFFFFF !important}
.stage{position:absolute;inset:0;transform:translateY(-10px) scale(1.16);transform-origin:540px 640px}
.fig{position:absolute;left:72px;top:104px;font-family:'JetBrains Mono';font-weight:500;font-size:24px;letter-spacing:.14em;color:#0A0A0F;text-transform:uppercase}
.fig b{color:#3D5CFF;font-weight:500}
.card{background:#FFFFFF;border:1.5px solid rgba(10,10,15,.07);box-shadow:0 30px 70px rgba(30,40,90,.14),0 4px 14px rgba(30,40,90,.06)}
.chip{background:#FFFFFF;color:#0A0A0F;border:1.5px solid rgba(10,10,15,.08);box-shadow:0 14px 30px rgba(30,40,90,.14)}
.kick{color:#3D5CFF}
.stamp{background:#FFFFFF !important;box-shadow:0 14px 30px rgba(30,40,90,.16)}
.av{background:linear-gradient(140deg,#dfe3ee,#c3c9d8);border-color:rgba(10,10,15,.08)}
"""

# ------------------------------------------------------------------ decor (index)
def _sphere(id_, x, y, d, kind, front=False):
    grads = {
        "blue": "radial-gradient(circle at 32% 28%,#ffffff 0,#c9d3ff 10%,#6d86ff 34%,#2f4cf0 62%,#14239c 100%)",
        "white": "radial-gradient(circle at 32% 28%,#ffffff 0,#f4f5f8 30%,#d6d9e2 70%,#a9aebb 100%)",
        "black": "radial-gradient(circle at 32% 28%,#9aa0ae 0,#3a3e48 22%,#121318 60%,#000 100%)",
    }
    z = 8 if front else 2
    blur = "filter:blur(1.5px);" if front else ""
    return (f'<div class="obj" id="{id_}" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;z-index:{z};'
            f'border-radius:50%;background:{grads[kind]};box-shadow:0 {d//5}px {d//3}px rgba(20,30,80,.22);{blur}"></div>')

def _torus(id_, x, y, d):
    return (f'<div class="obj" id="{id_}" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;z-index:2;border-radius:50%;'
            f'background:radial-gradient(circle,transparent 0 34%,#000 35%,#3c404b 45%,#16171c 55%,#000 63%,transparent 64%);'
            f'box-shadow:0 20px 40px rgba(20,30,80,.18)"></div>')

def _cube(id_, x, y, s, front=False):
    h = s / 2
    faces = [
        (f"translateZ({h}px)", "linear-gradient(145deg,#6d86ff,#2f4cf0)"),
        (f"rotateY(180deg) translateZ({h}px)", "linear-gradient(145deg,#2f4cf0,#1a2fc4)"),
        (f"rotateY(90deg) translateZ({h}px)", "linear-gradient(145deg,#4a66ff,#1f35c8)"),
        (f"rotateY(-90deg) translateZ({h}px)", "linear-gradient(145deg,#8fa4ff,#3d5cff)"),
        (f"rotateX(90deg) translateZ({h}px)", "linear-gradient(145deg,#c9d3ff,#7d93ff)"),
        (f"rotateX(-90deg) translateZ({h}px)", "linear-gradient(145deg,#1a2fc4,#101d80)"),
    ]
    f = "".join(f'<i style="position:absolute;inset:0;border-radius:{s//7}px;transform:{t};background:{g};box-shadow:inset 0 0 0 1px rgba(255,255,255,.18)"></i>'
                for t, g in faces)
    z = 8 if front else 2
    return (f'<div class="obj" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;z-index:{z};perspective:900px">'
            f'<div id="{id_}" style="position:absolute;inset:0;transform-style:preserve-3d">{f}</div></div>')

OBJECTS = [
    _sphere("ob-s1", 880, 470, 150, "blue"),
    _sphere("ob-s2", -50, 1420, 120, "white"),
    _sphere("ob-s3", 930, 1520, 70, "black"),
    _sphere("ob-s4", 420, 1790, 90, "black"),
    _sphere("ob-s5", 990, 230, 60, "white"),
    _torus("ob-t1", -70, 1060, 180),
    _cube("ob-c1", -40, 820, 120),
    _cube("ob-c2", 880, 1270, 150),
    _cube("ob-c3", 730, 1760, 110, front=True),
    _sphere("ob-s6", 60, 1740, 110, "blue", front=True),
]

def decor_html(total, label):
    objs = "\n        ".join(OBJECTS)
    return f"""
      <div id="bgwrap" class="clip" data-start="0" data-duration="{total}" data-track-index="0" style="position:absolute;inset:0;z-index:1" data-layout-ignore>
        <div style="position:absolute;inset:0;background:#FAFAF8"></div>
        <div style="position:absolute;inset:0;background-image:linear-gradient(rgba(10,10,15,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(10,10,15,.045) 1px,transparent 1px);background-size:72px 72px"></div>
        <div style="position:absolute;left:-200px;top:-300px;width:1500px;height:1500px;border-radius:50%;background:radial-gradient(circle,rgba(61,92,255,.10),rgba(61,92,255,0) 60%)"></div>
        <div id="bg-word" style="position:absolute;left:0;top:1290px;white-space:nowrap;font-family:'Poppins';font-weight:800;font-size:300px;letter-spacing:-.04em;color:transparent;-webkit-text-stroke:2.5px rgba(10,10,15,.08)">ACROSSMEDIA · ACROSSMEDIA · ACROSSMEDIA</div>
        <div style="position:absolute;left:26px;top:1240px;transform:rotate(-90deg);transform-origin:0 0;font-family:'JetBrains Mono';font-size:20px;letter-spacing:.2em;color:rgba(10,10,15,.45);white-space:nowrap">REAL ESTATE — INSTAGRAM — 2026</div>
        <div class="xh" style="left:1010px;top:150px"></div><div class="xh" style="left:50px;top:1560px"></div><div class="xh" style="left:1010px;top:1560px"></div>
      </div>
      <div id="decor" class="clip" data-start="0" data-duration="{total}" data-track-index="4" style="position:absolute;inset:0;z-index:2;pointer-events:none" data-layout-ignore>
        {objs}
      </div>
      <div id="topbar" class="clip" data-start="0" data-duration="{total}" data-track-index="3" data-layout-ignore>
        <div id="tb-l"><svg viewBox="0 0 400 400" width="40" height="40"><path d="M200 70 L120 330 M200 70 L280 330" stroke="#0A0A0F" stroke-width="34" stroke-linecap="round" fill="none"/><ellipse cx="200" cy="215" rx="170" ry="58" transform="rotate(-14 200 215)" fill="none" stroke="#3D5CFF" stroke-width="26"/></svg>ACROSSMEDIA <span class="tb-line"></span> {label}</div>
        <div id="tb-r"><span id="tb-n">01</span> / <span id="tb-t">01</span> <div id="tb-bar"><div id="tb-fill"></div></div></div>
      </div>
"""

DECOR_CSS = r"""
      .obj { position:absolute; }
      .xh { position:absolute; width:34px; height:34px; z-index:1; }
      .xh::before,.xh::after { content:""; position:absolute; background:rgba(10,10,15,.35); }
      .xh::before { left:16px; top:0; width:2px; height:34px; } .xh::after { left:0; top:16px; width:34px; height:2px; }
      #topbar { position:absolute; left:60px; right:60px; top:44px; height:48px; z-index:20; }
      #tb-l { position:absolute; left:0; top:2px; font-family:'JetBrains Mono'; font-weight:500; font-size:22px; letter-spacing:.14em; color:#0A0A0F; display:flex; align-items:center; gap:14px; }
      .tb-line { display:inline-block; width:120px; height:2px; background:rgba(10,10,15,.3); }
      #tb-r { position:absolute; right:0; top:10px; background:none; border:none; padding:0; box-shadow:none; display:flex; align-items:center; gap:10px; font-family:'JetBrains Mono'; font-weight:500; font-size:22px; letter-spacing:.12em; color:#0A0A0F; }
      #tb-bar { width:110px; height:3px; background:rgba(10,10,15,.15); margin-left:10px; overflow:hidden; }
      #tb-fill { width:100%; height:100%; background:#3D5CFF; transform-origin:0 50%; }
"""

def decor_js(scenes, total):
    js = [f'tl.fromTo("#tb-fill",{{scaleX:0}},{{scaleX:1,duration:{total},ease:"none"}},0);',
          f'tl.fromTo("#bg-word",{{x:0}},{{x:-900,duration:{total},ease:"none"}},0);',
          f'tl.set("#tb-t",{{textContent:"{len(scenes):02d}"}},0);']
    for i, (sid, a, b) in enumerate(scenes):
        js.append(f'tl.set("#tb-n",{{textContent:"{i+1:02d}"}},{a});')
    # slow deterministic drift for every object, out of phase
    drift = [("ob-s1", 40, -60), ("ob-s2", 50, 30), ("ob-s3", -30, -50), ("ob-s4", 30, -40), ("ob-s5", -20, 40),
             ("ob-t1", 30, -60), ("ob-s6", 40, -30)]
    for i, (oid, dx, dy) in enumerate(drift):
        js.append(f'tl.fromTo("#{oid}",{{x:0,y:0}},{{x:{dx},y:{dy},duration:{total/2:.2f},ease:"sine.inOut",yoyo:true,repeat:1}},0);')
    js.append(f'tl.fromTo("#ob-t1",{{rotation:0}},{{rotation:120,duration:{total},ease:"none"}},0);')
    for i, cid in enumerate(["ob-c1", "ob-c2", "ob-c3"]):
        js.append(f'tl.fromTo("#{cid}",{{rotationX:{-20+i*15},rotationY:{30+i*20},y:0}},{{rotationX:{60+i*25},rotationY:{210+i*40},y:{-40+i*20},duration:{total},ease:"none"}},0);')
    return "\n      ".join(js)

def patch_index(index, scenes, total, label):
    # swap the dark background + top bar for the white editorial decor
    start = index.index('      <div id="bgwrap"')
    end = index.index('      <div id="s01"')
    index = index[:start] + decor_html(total, label) + index[end:]
    index = index.replace("    </style>\n  </head>", DECOR_CSS + "    </style>\n  </head>", 1)
    # replace the root timeline body
    a = index.index('      const tl = gsap.timeline({ paused: true });', index.index("<script>\n      const tl"))
    b = index.index('      window.__timelines["main"] = tl;')
    index = index[:a] + '      const tl = gsap.timeline({ paused: true });\n      ' + decor_js(scenes, total) + "\n" + index[b:]
    # scenes sit a little higher, captions move to the lower band like the reference
    index = index.replace("z-index:5;transform:translateY(110px)", "z-index:5;transform:translateY(90px)")
    index = re.sub(r"z-index:10;transform:translateY\(\d+px\)", "z-index:10;transform:translateY(470px)", index)
    return index

CAPTION_CSS_OLD = "font-family:'Poppins'; font-weight:700; font-size:50px; line-height:1.35; }}"
CAPTION_CSS_NEW = "font-family:'Poppins'; font-weight:800; font-size:58px; line-height:1.3; text-transform:uppercase; letter-spacing:-.01em; }}"

def _take_divs(html, marker):
    """Pull every balanced <div ...> block whose opening tag contains `marker` out of html."""
    out = []
    while True:
        i = html.find(marker)
        if i < 0: break
        start = html.rfind("<div", 0, i)
        depth, j = 0, start
        while True:
            o = html.find("<div", j); c = html.find("</div>", j)
            if o != -1 and o < c: depth += 1; j = o + 4
            else:
                depth -= 1; j = c + 6
                if depth == 0: break
        out.append(html[start:j]); html = html[:start] + html[j:]
    return out, html

def _stage(html, fig):
    heads, rest = _take_divs(html, 'class="hl"')
    return fig + "\n".join(heads) + '\n<div class="stage">' + rest + '</div>\n'

def apply_scenes(S, figs, text_fixes, extra_css=""):
    """Inject a FIG. label into every scene, apply copy fixes and white-ground colour fixes."""
    for sid in S:
        if sid in figs:
            S[sid]["html"] = _stage(S[sid]["html"], '<div class="fig">' + figs[sid] + '</div>\n')
    for sid, pairs in text_fixes.items():
        for a, b in pairs:
            for part in ("html", "css", "js"):
                if part in S[sid] and a in S[sid][part]:
                    S[sid][part] = S[sid][part].replace(a, b)
    if extra_css:
        first = next(iter(S))
        S[first]["css"] = S[first].get("css", "") + extra_css


# ====================================================================== v2: motion + texture
# Liquid glass, film grain, panel wipes, word-by-word headline reveals, blue full stops,
# beat-synced zoom pulses. Call apply_scenes_v2 / patch_index_v2 instead of the v1 pair.

GLASS_CSS = r"""
.card{background:linear-gradient(135deg,rgba(255,255,255,.78),rgba(255,255,255,.46)) !important;
  -webkit-backdrop-filter:blur(22px) saturate(170%);backdrop-filter:blur(22px) saturate(170%);
  border:1.5px solid rgba(255,255,255,.95) !important;
  box-shadow:0 30px 70px rgba(30,40,90,.16),0 4px 14px rgba(30,40,90,.06),inset 0 1px 0 rgba(255,255,255,1),inset 0 -10px 30px rgba(61,92,255,.05) !important}
.card::before{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;
  background:radial-gradient(120% 60% at 0% 0%,rgba(255,255,255,.75),rgba(255,255,255,0) 55%)}
.chip{background:linear-gradient(135deg,rgba(255,255,255,.85),rgba(255,255,255,.55));-webkit-backdrop-filter:blur(16px) saturate(170%);backdrop-filter:blur(16px) saturate(170%);
  border:1.5px solid rgba(255,255,255,.95);box-shadow:0 14px 30px rgba(30,40,90,.14),inset 0 1px 0 #fff}
.wm{display:inline-block;overflow:hidden;vertical-align:bottom;padding:0 .02em .1em;margin-bottom:-.1em}
.w{display:inline-block}
.stop{color:#3D5CFF}
.pulse{position:absolute;inset:0;transform-origin:540px 900px}
"""

def _words(inner, stop):
    out = []
    parts = re.split(r'(<[^>]+>)', inner)
    texts = [i for i, p in enumerate(parts) if p and not p.startswith("<") and p.strip()]
    last = texts[-1] if texts else -1
    for i, p in enumerate(parts):
        if not p or p.startswith("<"):
            out.append(p); continue
        toks = re.split(r'(\s+)', p)
        words = [k for k, t in enumerate(toks) if t and not t.isspace()]
        for k, t in enumerate(toks):
            if not t or t.isspace():
                out.append(t); continue
            if stop and i == last and k == words[-1] and t[-1] in ".?":
                t = t[:-1] + f'<span class="stop">{t[-1]}</span>'
            out.append(f'<span class="wm"><span class="w">{t}</span></span>')
    return "".join(out)

def apply_scenes_v2(S, figs, text_fixes, scenes, beats, skip_reveal=("s01",)):
    apply_scenes(S, figs, text_fixes)
    for sid, a, b in scenes:
        sc = S[sid]
        # word-by-word reveal + blue stop on every headline line
        for m in list(re.finditer(r'<div id="(%s-h\d)" class="(hs|hi)([^"]*)"([^>]*)>(.*?)</div>' % sid, sc["html"], re.S)):
            hid, cls, more, attrs, inner = m.groups()
            new = f'<div id="{hid}" class="{cls}{more}"{attrs}>{_words(inner, cls == "hs")}</div>'
            sc["html"] = sc["html"].replace(m.group(0), new, 1)
            t = re.search(r'tl\.fromTo\("#%s",\{[^}]*\},\{[^}]*\},([\d.]+)\);' % hid, sc["js"])
            if t and sid not in skip_reveal:
                sc["js"] += f'\ntl.fromTo("#{hid} .w",{{yPercent:115}},{{yPercent:0,duration:.55,stagger:.07,ease:"expo.out"}},{t.group(1)});'
        # zoom pulse on every bar of the music
        sc["html"] = f'<div class="pulse" id="{sid}-pulse">' + sc["html"] + '</div>'
        for i, bt in enumerate(beats):
            if i % 4 == 0 and a + 0.25 < bt < b - 0.3:
                sc["js"] += f'\ntl.fromTo("#{sid}-pulse",{{scale:1}},{{scale:1.022,duration:.08,yoyo:true,repeat:1,ease:"power2.out"}},{bt - a:.3f});'

def patch_index_v2(index, scenes, total, label, wipe_skip=("s05",)):
    index = patch_index(index, scenes, total, label)
    blobs = """
        <div class="blob" id="bl-1" style="left:-160px;top:620px;width:760px;height:760px;background:radial-gradient(circle,rgba(61,92,255,.30),rgba(61,92,255,0) 65%)"></div>
        <div class="blob" id="bl-2" style="left:480px;top:900px;width:820px;height:820px;background:radial-gradient(circle,rgba(143,120,255,.22),rgba(143,120,255,0) 65%)"></div>"""
    lenses = """
        <div class="lens" id="ln-1" style="left:905px;top:1395px;width:190px;height:190px"></div>
        <div class="lens" id="ln-2" style="left:-50px;top:560px;width:150px;height:150px"></div>"""
    index = index.replace('<div id="decor" class="clip"', '<div id="blobs" class="clip" data-start="0" data-duration="%s" data-track-index="5" style="position:absolute;inset:0;z-index:1" data-layout-ignore>%s\n      </div>\n      <div id="decor" class="clip"' % (total, blobs), 1)
    over = f"""
      <div id="lenses" class="clip" data-start="0" data-duration="{total}" data-track-index="6" style="position:absolute;inset:0;z-index:8;pointer-events:none" data-layout-ignore>{lenses}
      </div>
      <div id="wipes" class="clip" data-start="0" data-duration="{total}" data-track-index="7" style="position:absolute;inset:0;z-index:9;pointer-events:none;overflow:hidden" data-layout-ignore>
        <div id="wp-a" style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#3D5CFF"></div>
        <div id="wp-b" style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#0A0A0F"></div>
      </div>
      <div id="grain" class="clip" data-start="0" data-duration="{total}" data-track-index="8" style="position:absolute;inset:-40px;z-index:30;pointer-events:none;background-image:url('assets/grain.png');background-size:384px 384px;opacity:.075;mix-blend-mode:multiply" data-layout-ignore></div>
"""
    index = index.replace('      <div id="captions"', over + '      <div id="captions"', 1)
    index = index.replace("    </style>\n  </head>", r"""      .blob { position:absolute; border-radius:50%; }
      .lens { position:absolute; border-radius:50%; -webkit-backdrop-filter:blur(10px) saturate(180%); backdrop-filter:blur(10px) saturate(180%);
              background:radial-gradient(circle at 30% 25%,rgba(255,255,255,.75),rgba(255,255,255,.12) 40%,rgba(255,255,255,.05) 70%,rgba(255,255,255,.35) 100%);
              border:1.5px solid rgba(255,255,255,.9); box-shadow:0 20px 50px rgba(30,40,90,.18), inset 0 -8px 20px rgba(61,92,255,.18), inset 0 6px 14px rgba(255,255,255,.8); }
    </style>
  </head>""", 1)
    js = []
    js.append(f'tl.fromTo("#bl-1",{{x:0,y:0}},{{x:220,y:-260,duration:{total/2:.2f},ease:"sine.inOut",yoyo:true,repeat:1}},0);')
    js.append(f'tl.fromTo("#bl-2",{{x:0,y:0}},{{x:-260,y:-380,duration:{total/2:.2f},ease:"sine.inOut",yoyo:true,repeat:1}},0);')
    js.append(f'tl.fromTo("#ln-1",{{x:0,y:0}},{{x:-40,y:-60,duration:{total/2:.2f},ease:"sine.inOut",yoyo:true,repeat:1}},0);')
    js.append(f'tl.fromTo("#ln-2",{{x:0,y:0}},{{x:30,y:80,duration:{total/2:.2f},ease:"sine.inOut",yoyo:true,repeat:1}},0);')
    # grain: jump the texture 12 times a second (deterministic offsets)
    n = int(total * 12)
    js.append(f'for(let i=0;i<{n};i++){{ tl.set("#grain",{{backgroundPosition:((i*137)%384)+"px "+((i*251)%384)+"px"}},i/12); }}')
    # panel wipes covering each cut: alternate horizontal / vertical
    js.append('tl.set(["#wp-a","#wp-b"],{xPercent:-101},0);')
    k = 0
    for sid, a, b in scenes[1:]:
        if sid in wipe_skip: continue
        ax = "xPercent" if k % 2 == 0 else "yPercent"
        other = "yPercent" if ax == "xPercent" else "xPercent"
        sign = 1 if k % 4 < 2 else -1
        for el, lag in (("#wp-b", 0.0), ("#wp-a", 0.05)):
            js.append(f'tl.fromTo("{el}",{{{ax}:{-101*sign},{other}:0}},{{{ax}:0,duration:.2,ease:"power3.in"}},{a-0.22+lag:.3f});')
            js.append(f'tl.to("{el}",{{{ax}:{101*sign},duration:.24,ease:"power3.out"}},{a+lag:.3f});')
        k += 1
    a0 = index.index('      window.__timelines["main"] = tl;')
    index = index[:a0] + "      " + "\n      ".join(js) + "\n" + index[a0:]
    index = index.replace(".card{", ".card{", 1)
    return index
