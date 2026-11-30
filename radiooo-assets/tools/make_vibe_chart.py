#!/usr/bin/env python3
"""Render ../vibe/vibe_chart.png (+ .html): palette, type, vibe sliders and the screen layout map."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "vibe")
os.makedirs(OUT, exist_ok=True)

PALETTE = [
    ("ink-0", "#0e0e0c", "Behind the globe / deepest"), ("ink-1", "#121210", "Page background"),
    ("ink-2", "#171813", "Player bar, panels"), ("ink-3", "#22221e", "Hover / active fill"),
    ("line", "#333331", "Hairlines, dividers"), ("line-strong", "#4a4a44", "Outlined controls"),
    ("cream", "#f3efe6", "Headlines, active text"), ("text", "#cfc9bc", "Body copy"),
    ("mute", "#8a8478", "Mono labels"), ("ember", "#e07a4a", "Signature orange"),
    ("peach", "#f2a382", "Italic display accent"), ("live", "#6f9a6e", "Earth-online dot"),
]
SLIDERS = [  # left, right, value 0..100 (position of the dot), note
    ("Quiet", "Loud", 22, "nocturnal, never shouty"),
    ("Cool", "Warm", 72, "ember on near-black"),
    ("Technical", "Editorial", 68, "serif headlines, mono labels"),
    ("Glossy", "Matte", 78, "no glass buttons, no gradients on UI"),
    ("Dense", "Airy", 74, "big margins, hairline rules"),
    ("Static", "Kinetic", 42, "slow drift, eased moves only"),
]
KEYWORDS = ["listening room at night", "archival", "field recordings", "cinematic", "time-travel", "hairline", "quiet confidence"]
DO = ["Thin 1px lines, 999px pills, lots of black", "Orange only for the one thing to act on", "Serif for feeling, mono for labels, sans for reading", "Slow eased motion (180–600ms)", "Globe is the hero; UI stays at the edges"]
DONT = ["Neon / glow-heavy gamer looks", "Drop shadows on cards, gradients on buttons", "More than one orange element per cluster", "Bouncy or elastic easing", "Glow, stars, satellites or sci-fi HUD clutter around the globe"]

sw = "".join(f'<div class="sw"><i style="background:{h}"></i><b>{n}</b><span>{h}</span><em>{d}</em></div>' for n, h, d in PALETTE)
sl = "".join(
    f'<div class="sl"><span class="l">{a}</span><div class="bar"><div class="dot" style="left:{v}%"></div></div><span class="r">{b}</span><em>{n}</em></div>'
    for a, b, v, n in SLIDERS)
kw = "".join(f"<span>{k}</span>" for k in KEYWORDS)
dos = "".join(f"<li>{x}</li>" for x in DO)
donts = "".join(f"<li>{x}</li>" for x in DONT)

# Layout wireframe (1360x600 reference viewport scaled into an 880x400 SVG)
wire = """
<svg viewBox="0 0 1360 650" xmlns="http://www.w3.org/2000/svg" class="wire">
  <rect x="0.5" y="0.5" width="1359" height="649" fill="#121210" stroke="#333331"/>
  <circle cx="800" cy="330" r="250" fill="#171813" stroke="#e07a4a" stroke-width="1.5" stroke-dasharray="6 7"/>
  <text x="800" y="318" text-anchor="middle" class="t" fill="#e07a4a">GLOBE</text>
  <text x="800" y="342" text-anchor="middle" class="s">three.js canvas · ~500px</text>
  <text x="800" y="360" text-anchor="middle" class="s">right of centre, behind the UI</text>
  <rect x="55" y="22" width="1250" height="42" fill="none" stroke="#4a4a44"/>
  <text x="70" y="48" class="s">1 · LOGO</text><text x="680" y="48" text-anchor="middle" class="s">2 · TAGLINE + LIVE DOT</text><text x="1290" y="48" text-anchor="end" class="s">3 · HELP</text>
  <line x1="55" y1="86" x2="1305" y2="86" stroke="#333331"/>
  <rect x="590" y="104" width="180" height="42" rx="21" fill="none" stroke="#e07a4a"/>
  <text x="680" y="130" text-anchor="middle" class="s">4 · DECADE SELECT</text>
  <line x1="95" y1="186" x2="135" y2="186" stroke="#e07a4a"/><text x="145" y="190" class="s" style="fill:#e07a4a">5 · EYEBROW</text>
  <rect x="95" y="206" width="330" height="206" fill="none" stroke="#4a4a44" stroke-dasharray="3 5"/>
  <text x="110" y="268" class="d">Where did</text>
  <text x="110" y="328" class="d" style="fill:#f2a382;font-style:italic">the sound</text>
  <text x="110" y="388" class="d">begin?</text>
  <text x="418" y="224" text-anchor="end" class="s">6 · HEADLINE</text>
  <text x="95" y="436" class="s">7 · SUBCOPY (sans, mute)</text>
  <rect x="1130" y="392" width="190" height="60" fill="none" stroke="#4a4a44"/><line x1="1130" y1="392" x2="1130" y2="452" stroke="#e07a4a" stroke-width="2"/>
  <text x="1146" y="416" class="s">8 · CURRENTLY</text><text x="1146" y="434" class="s">EXPLORING · COORDS</text>
  <rect x="520" y="452" width="320" height="18" fill="#121210"/>
  <text x="680" y="465" text-anchor="middle" class="s">9 · DRAG TO EXPLORE — CLICK A COUNTRY</text>
  <rect x="55" y="478" width="1250" height="76" fill="#171813" stroke="#333331"/>
  <rect x="68" y="494" width="44" height="44" fill="none" stroke="#4a4a44"/><text x="124" y="520" class="s">10 · PLAYER BAR</text>
  <circle cx="534" cy="516" r="17" fill="#f4f1ea"/><line x1="660" y1="516" x2="1115" y2="516" stroke="#8a8478"/><circle cx="663" cy="516" r="7" fill="#e07a4a"/><circle cx="1253" cy="516" r="7" fill="#e07a4a"/>
  <rect x="55" y="574" width="318" height="48" rx="24" fill="none" stroke="#4a4a44"/><text x="214" y="602" text-anchor="middle" class="s">11 · NAV DOCK</text>
  <text x="1290" y="602" text-anchor="end" class="s">12 · EARTH ONLINE · SOUND IS A PLACE AND TIME</text>
  <text x="55" y="642" class="s" style="font-size:10.5px">▼ on click / scroll:  01 / CONTEXT  ·  02 / FIELD RECORDINGS  ·  03 / TRACKS   (3-column panel, hairline rules)</text>
</svg>"""

html = f"""<!doctype html><meta charset="utf-8"><title>Radiooo — vibe chart</title>
<style>
:root{{--ink:#121210;--p:#171813;--line:#333331;--ls:#4a4a44;--cream:#f3efe6;--text:#cfc9bc;--mute:#8a8478;--ember:#e07a4a;--peach:#f2a382}}
*{{box-sizing:border-box}} body{{margin:0;background:var(--ink);color:var(--text);font-family:"DM Sans",Inter,system-ui,sans-serif;width:1600px;padding:56px 64px 64px}}
.mono,.eyebrow,.lab,.sw span,.sw b,.sl .l,.sl .r,.sl em,.wire .s,.wire .t,figcaption,.tags span{{font-family:"JetBrains Mono","DejaVu Sans Mono",monospace}}
header{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:1px solid var(--line);padding-bottom:26px}}
h1{{font:400 74px/.98 "Playfair Display","GFS Baskerville",Georgia,serif;letter-spacing:-.02em;color:var(--cream);margin:12px 0 0}} h1 em{{color:var(--peach)}}
.eyebrow{{font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--ember);display:flex;align-items:center;gap:14px}} .eyebrow:before{{content:"";width:30px;height:1px;background:var(--ember)}}
.lede{{max-width:520px;color:var(--mute);font-size:15px;line-height:1.6}}
h2{{font:500 11px/1 "JetBrains Mono","DejaVu Sans Mono",monospace;letter-spacing:.18em;text-transform:uppercase;color:var(--mute);margin:0 0 18px;display:flex;gap:14px;align-items:center}} h2 b{{color:var(--ember);font-weight:500}}
section{{padding:34px 0;border-bottom:1px solid var(--line)}}
.row{{display:grid;gap:44px}} .two{{grid-template-columns:1.25fr 1fr}} .pal{{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}}
.sw{{display:grid;grid-template-columns:44px 1fr;grid-template-rows:auto auto auto;column-gap:12px;align-items:center}} .sw i{{grid-row:1/4;width:44px;height:44px;border-radius:6px;border:1px solid var(--ls)}}
.sw b{{font-size:11px;font-weight:500;color:var(--cream);letter-spacing:.04em}} .sw span{{font-size:10px;color:var(--mute);letter-spacing:.08em}} .sw em{{font-style:normal;font-size:11.5px;color:var(--mute)}}
.type div{{padding:16px 0;border-bottom:1px solid var(--line)}} .type div:last-child{{border:0}}
.lab{{font-size:9.5px;letter-spacing:.16em;color:var(--mute);text-transform:uppercase;margin-bottom:8px}}
.d1{{font:400 56px/1 "Playfair Display","GFS Baskerville",Georgia,serif;color:var(--cream);letter-spacing:-.02em}} .d1 em{{color:var(--peach)}}
.b1{{font-size:16px;line-height:1.55;color:var(--text)}} .m1{{font:500 12px/1 "JetBrains Mono","DejaVu Sans Mono",monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--mute)}}
.sl{{display:grid;grid-template-columns:78px 1fr 78px;align-items:center;gap:14px;margin-bottom:6px}} .sl .l{{font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--mute);text-align:right}} .sl .r{{font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:var(--mute)}}
.sl .bar{{position:relative;height:1.5px;background:#4a4a44}} .sl .dot{{position:absolute;top:50%;width:14px;height:14px;border-radius:50%;background:var(--ember);transform:translate(-50%,-50%);box-shadow:0 0 0 6px rgba(224,122,74,.14)}}
.sl em{{grid-column:2;font-style:normal;font-size:10px;letter-spacing:.06em;color:#6d6a61;margin:2px 0 14px;text-align:center}}
.tags{{display:flex;flex-wrap:wrap;gap:8px;margin-top:6px}} .tags span{{font-size:10px;letter-spacing:.12em;text-transform:uppercase;border:1px solid var(--ls);border-radius:999px;padding:8px 13px;color:var(--text)}}
ul{{margin:0;padding:0;list-style:none}} li{{font-size:14px;line-height:1.5;padding:8px 0 8px 22px;position:relative;border-bottom:1px solid #22221e}}
.do li:before{{content:"+";position:absolute;left:0;color:var(--ember)}} .dont li:before{{content:"–";position:absolute;left:0;color:#8a5a48}} .dont li{{color:var(--mute)}}
.wire{{width:100%;height:auto;display:block;border-radius:2px}} .wire .s{{font-size:11.5px;fill:#8a8478;letter-spacing:.1em}} .wire .t{{font-size:14px;letter-spacing:.2em}} .wire .d{{font:400 58px "Playfair Display","GFS Baskerville",Georgia,serif;fill:#f3efe6}}
figcaption{{font-size:10px;letter-spacing:.14em;color:#6d6a61;margin-top:12px;text-transform:uppercase}}
.spec{{display:grid;grid-template-columns:repeat(4,1fr);gap:24px}} .spec div{{border-left:1px solid var(--ember);padding-left:14px}} .spec b{{display:block;font:500 10px/1 "JetBrains Mono","DejaVu Sans Mono",monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--ember);margin-bottom:10px}} .spec p{{margin:0;font-size:13px;line-height:1.55;color:var(--text)}}
</style>
<header><div><div class="eyebrow">Radiooo · a musical time machine</div><h1>Vibe <em>&amp; layout</em></h1></div>
<p class="lede">A nocturnal listening room. Near-black surfaces, one ember accent, serif headlines for feeling, mono labels for the archive. The globe is the hero; every control stays thin and quiet at the edges.</p></header>

<section><h2><b>01</b> Palette</h2><div class="pal">{sw}</div></section>

<section class="row two"><div class="type"><h2><b>02</b> Type</h2>
<div><div class="lab">Display — Playfair Display 400, tight −2%</div><div class="d1">Where did <em>the sound</em> begin?</div></div>
<div><div class="lab">Body — DM Sans 400/500</div><div class="b1">Spin the world. Pick a decade. Find the songs that shaped a place.</div></div>
<div><div class="lab">Label — JetBrains Mono 500, caps, +16% tracking</div><div class="m1">Currently exploring &nbsp;·&nbsp; 51.5° N · 0.1° W &nbsp;·&nbsp; 02 / Field recordings</div></div></div>
<div><h2><b>03</b> Vibe dials</h2>{sl}<div class="tags">{kw}</div></div></section>

<section><h2><b>04</b> Home screen layout (1360 × 650 reference)</h2><figure style="margin:0">{wire}<figcaption>Numbers map to design.md · dashed circle = the globe asset · everything else is DOM</figcaption></figure></section>

<section class="row two"><div><h2><b>05</b> Do</h2><ul class="do">{dos}</ul></div><div><h2><b>06</b> Don't</h2><ul class="dont">{donts}</ul></div></section>

<section style="border:0;padding-bottom:0"><h2><b>07</b> Globe in one glance</h2><div class="spec">
<div><b>Look</b><p>Just the Earth: deep navy oceans, muted land, thin clouds. Lit from the upper left; the far side falls into night with soft city lights.</p></div>
<div><b>Edge</b><p>Crisp and clean. No glow, no atmosphere halo, no rim light.</p></div>
<div><b>Nothing else</b><p>No stars, satellites, rings, shards or glow. The globe stands alone on near-black.</p></div>
<div><b>Motion</b><p>Slow drift (~0.045 rad/s), drag with inertia, eased fly-to (1.2–1.6s), markers pulse in ember/peach.</p></div></div></section>
"""
open(os.path.join(OUT, "vibe_chart.html"), "w").write(html)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1600, "height": 1000}, device_scale_factor=1.5)
    pg.goto("file://" + os.path.abspath(os.path.join(OUT, "vibe_chart.html")))
    pg.wait_for_timeout(300)
    pg.screenshot(path=os.path.join(OUT, "vibe_chart.png"), full_page=True)
    b.close()
print("wrote", os.path.abspath(OUT))
