# Photo versions of scenes 1, 2 and 6 (feedback: the scroll scene felt empty).
# Imported by build.py after the base scenes are defined; edits S in place.


def apply(S, labels):
    # s01: real photos behind the dull "Flat Available" stickers
    tiles = ""
    photos01 = ["p1", "p5", "p2", "p6", "p3", "p7"]
    for (a, b), ph in zip(labels, photos01):
        tiles += (f'<div class="t01"><img class="ph" src="assets/photos/{ph}.jpg"/><div class="shade"></div>'
                  f'<div class="tag">{a}</div><div class="sub">{b}</div></div>')
    head = S["s01"]["html"].split('<div id="s01-grid"')[0]
    S["s01"]["html"] = (head +
        '<div id="s01-grid" data-layout-ignore style="position:absolute;left:30px;top:146px;width:720px;height:384px;'
        'display:grid;grid-template-columns:repeat(3,1fr);gap:10px">' + tiles + '</div>\n</div>\n'
        '<div id="s01-cn" class="stamp red" style="left:600px;top:540px;font-size:44px;background:rgba(10,10,15,.85)">CALL NOW</div>\n')
    S["s01"]["css"] = """
.t01{position:relative;border-radius:14px;overflow:hidden;background:#1d1f29}
.t01 .ph{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.t01 .shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.15),rgba(0,0,0,.55))}
.t01 .tag{position:absolute;left:10px;right:10px;top:12px;text-align:center;font-weight:800;font-size:21px;letter-spacing:.02em;color:#fff;background:#D7263D;border-radius:8px;padding:4px 0;box-shadow:0 4px 12px rgba(0,0,0,.4)}
.t01 .sub{position:absolute;left:0;right:0;bottom:10px;text-align:center;font-weight:700;font-size:18px;color:#fff;text-shadow:0 2px 6px rgba(0,0,0,.8)}
"""

    # s02: a full Instagram-style feed of property posts that flies past
    feed = ""
    posts2 = [("p1", "FLAT AVAILABLE", "2 & 3 BHK · Call now"), ("p5", "CALL NOW", "Sample flat ready"),
              ("p2", "FLAT AVAILABLE", "Limited units"), ("p6", "BOOK NOW", "Best price"),
              ("p3", "FLAT AVAILABLE", "2 & 3 BHK"), ("p7", "CALL NOW", "Hurry, offer"),
              ("p4", "FLAT AVAILABLE", "Call now")]
    for ph, tag, sub in posts2:
        feed += (f'<div class="p02"><div class="hd"><span class="av"></span><b>skyline.residency</b><i>Sponsored</i></div>'
                 f'<div class="im"><img src="assets/photos/{ph}.jpg"/><span class="tg">{tag}</span>'
                 f'<span class="bt">📞 {sub}</span></div><div class="ac">♡ &nbsp; 💬 &nbsp; ➤</div></div>')
    S["s02"] = dict(
        html="""
<div class="hl">
  <div id="s02-h1" class="hs">Buyer bina ruke...</div>
  <div id="s02-h2" class="hi">scroll kar deta hai.</div>
</div>
<div id="s02-feed" style="position:absolute;left:150px;top:590px;width:780px;height:596px;overflow:hidden;border-radius:36px;border:1.5px solid rgba(255,255,255,.12);background:#0f1017;box-shadow:0 40px 90px rgba(0,0,0,.6)">
  <div id="s02-strip" data-layout-ignore style="position:absolute;left:20px;top:20px;width:740px">""" + feed + """</div>
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,16,23,0) 75%,rgba(15,16,23,.9))"></div>
</div>
<div id="s02-hand" style="position:absolute;left:700px;top:990px;width:130px;height:130px">
  <svg viewBox="0 0 120 120" width="130" height="130"><circle cx="60" cy="60" r="34" fill="rgba(255,255,255,.22)" stroke="#fff" stroke-width="4"/><circle cx="60" cy="60" r="12" fill="#fff"/></svg>
</div>
<div id="s02-skip" class="stamp red" style="left:560px;top:560px;font-size:46px;background:rgba(10,10,15,.88)">✕ SKIPPED</div>
""",
        css="""
.p02{width:740px;margin-bottom:22px;border-radius:24px;background:#171923;overflow:hidden}
.p02 .hd{height:76px;display:flex;align-items:center;gap:16px;padding:0 22px}
.p02 .hd .av{width:46px;height:46px;flex:none}
.p02 .hd b{font-weight:700;font-size:26px;color:#fff}
.p02 .hd i{font-style:normal;font-size:20px;color:#8A8FA3;margin-left:auto}
.p02 .im{position:relative;height:420px;overflow:hidden}
.p02 .im img{width:100%;height:100%;object-fit:cover;display:block}
.p02 .tg{position:absolute;left:22px;top:22px;font-weight:800;font-size:34px;color:#fff;background:#D7263D;padding:6px 18px;border-radius:10px;box-shadow:0 6px 18px rgba(0,0,0,.45)}
.p02 .bt{position:absolute;left:0;right:0;bottom:0;padding:14px 22px;font-weight:700;font-size:28px;color:#fff;background:linear-gradient(90deg,rgba(215,38,61,.95),rgba(215,38,61,.75))}
.p02 .ac{height:62px;display:flex;align-items:center;padding:0 24px;font-size:30px;color:#cfd3e2}
""",
        js="""
tl.fromTo("#s02-h1",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},0.05);
tl.fromTo("#s02-h2",{opacity:0,y:30},{opacity:1,y:0,duration:.35,ease:"power3.out"},1.2);
tl.fromTo("#s02-feed",{opacity:0,scale:.94,y:30},{opacity:1,scale:1,y:0,duration:.35,ease:"power3.out"},0);
tl.fromTo("#s02-strip",{y:0},{y:-3180,duration:1.55,ease:"power2.in"},0.7);
tl.fromTo("#s02-strip",{filter:"blur(0px)"},{filter:"blur(9px)",duration:.9,ease:"power2.in"},1.0);
tl.fromTo("#s02-hand",{opacity:0,y:60},{opacity:1,y:0,duration:.2},0.45);
tl.to("#s02-hand",{y:-360,duration:.45,ease:"power2.in"},0.72);
tl.to("#s02-hand",{opacity:0,duration:.15},1.17);
tl.fromTo("#s02-skip",{opacity:0,scale:2.2,rotation:-14},{opacity:1,scale:1,rotation:-7,duration:.26,ease:"power4.in"},1.34);
""")

    # s06: the walkthrough reel is a real interior with a slow cinematic push
    h = S["s06"]["html"]
    start = h.index('<div id="s06-room"')
    end = h.index('<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35)')
    S["s06"]["html"] = (h[:start] +
        '<div id="s06-room" style="position:absolute;inset:0">'
        '<img src="assets/photos/p6.jpg" style="position:absolute;left:-40%;top:0;width:180%;height:100%;object-fit:cover"/></div>\n  ' +
        h[end:])
    S["s06"]["js"] = S["s06"]["js"].replace(
        'tl.fromTo("#s06-room",{scale:1,x:0},{scale:1.16,x:-24,duration:2.6,ease:"none"},0.1);',
        'tl.fromTo("#s06-room",{scale:1.05,x:40},{scale:1.22,x:-60,duration:2.6,ease:"none"},0.1);')
