#!/usr/bin/env python3
"""
Generate the Radiooo icon set.

  python3 make_icons.py
Outputs (../icons/):
  svg/<name>.svg     24x24, stroke=currentColor, 1.5px, round caps/joins  (recolour with CSS `color`)
  sprite.svg         one <symbol id="name"> per icon  -> <svg><use href="sprite.svg#play"/></svg>
  png/<name>.png     96px, cream on transparent (via Chromium)
  icons_sheet.png    labelled overview board
Style rules: 24 grid, 1.5 stroke, round joins, no fills except where noted (play, live dot,
home half-circle, filled heart). Matches the thin, editorial UI of the Radiooo player.
"""
import os, sys, html

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "icons")

# name -> (svg inner markup, group)
# `F` = filled shape (uses currentColor fill, no stroke); everything else is stroked.
ICONS = {
    # transport
    "play": ('<path d="M8.2 5.6v12.8a.6.6 0 0 0 .9.5l10.3-6.4a.6.6 0 0 0 0-1L9.1 5.1a.6.6 0 0 0-.9.5z" fill="currentColor"/>', "transport"),
    "pause": ('<rect x="6.5" y="5" width="3.6" height="14" rx="1" fill="currentColor"/><rect x="13.9" y="5" width="3.6" height="14" rx="1" fill="currentColor"/>', "transport"),
    "prev": ('<path d="M18 6.2v11.6L9.4 12z"/><path d="M6 6v12"/>', "transport"),
    "next": ('<path d="M6 6.2v11.6L14.6 12z"/><path d="M18 6v12"/>', "transport"),
    "rewind": ('<path d="M9 7l-5 5 5 5"/><path d="M4 12h3M10.5 12h2.5M16.5 12H20"/>', "transport"),
    "forward": ('<path d="M15 7l5 5-5 5"/><path d="M20 12h-3M13.5 12H11M7.5 12H4"/>', "transport"),
    "shuffle": ('<path d="M4 7h3.2c4.6 0 3.8 10 8.6 10H20"/><path d="M4 17h3.2c1.7 0 2.8-.9 3.6-2.1"/><path d="M20 7h-4.2c-1.6 0-2.6.8-3.4 2"/><path d="M17.5 4.5L20 7l-2.5 2.5"/><path d="M17.5 14.5L20 17l-2.5 2.5"/>', "transport"),
    "repeat": ('<path d="M5 11V9.5A3.5 3.5 0 0 1 8.5 6H19"/><path d="M16 3l3 3-3 3"/><path d="M19 13v1.5a3.5 3.5 0 0 1-3.5 3.5H5"/><path d="M8 21l-3-3 3-3"/>', "transport"),
    "volume": ('<path d="M4 9.7v4.6h3.4L12 18V6L7.4 9.7z"/><path d="M15.4 9.2a4 4 0 0 1 0 5.6"/><path d="M18.2 6.6a7.6 7.6 0 0 1 0 10.8"/>', "transport"),
    "volume-low": ('<path d="M4 9.7v4.6h3.4L12 18V6L7.4 9.7z"/><path d="M15.4 9.2a4 4 0 0 1 0 5.6"/>', "transport"),
    "mute": ('<path d="M4 9.7v4.6h3.4L12 18V6L7.4 9.7z"/><path d="M16 9.6l4.6 4.8M20.6 9.6L16 14.4"/>', "transport"),
    "queue": ('<path d="M4 7h11M4 12h11M4 17h6"/><path d="M18.5 13.5v5.2"/><circle cx="16.6" cy="18.7" r="1.9"/><path d="M18.5 13.5l2.6.8"/>', "transport"),
    # navigation
    "home": ('<circle cx="12" cy="12" r="8"/><path d="M4 12h16a8 8 0 0 1-16 0z" fill="currentColor"/>', "navigation"),
    "explore": ('<path d="M12 3.2c.7 4.7 3.2 7.2 7.8 8.8-4.6 1.6-7.1 4.1-7.8 8.8-.7-4.7-3.2-7.2-7.8-8.8C8.8 10.4 11.3 7.9 12 3.2z"/>', "navigation"),
    "search": ('<circle cx="10.8" cy="10.8" r="6"/><path d="M15.2 15.2L20 20"/>', "navigation"),
    "saved": ('<path d="M12 19.6S4.6 15.2 4.6 9.6A3.9 3.9 0 0 1 12 7.7a3.9 3.9 0 0 1 7.4 1.9c0 5.6-7.4 10-7.4 10z"/>', "navigation"),
    "heart": ('<path d="M12 19.6S4.6 15.2 4.6 9.6A3.9 3.9 0 0 1 12 7.7a3.9 3.9 0 0 1 7.4 1.9c0 5.6-7.4 10-7.4 10z"/>', "navigation"),
    "heart-fill": ('<path d="M12 19.6S4.6 15.2 4.6 9.6A3.9 3.9 0 0 1 12 7.7a3.9 3.9 0 0 1 7.4 1.9c0 5.6-7.4 10-7.4 10z" fill="currentColor"/>', "navigation"),
    "help": ('<circle cx="12" cy="12" r="8.6"/><path d="M9.6 9.6a2.5 2.5 0 1 1 3.9 2c-.9.6-1.5 1.2-1.5 2.1"/><circle cx="12" cy="16.8" r=".7" fill="currentColor" stroke="none"/>', "navigation"),
    "close": ('<path d="M6.2 6.2l11.6 11.6M17.8 6.2L6.2 17.8"/>', "navigation"),
    "menu": ('<path d="M4 8h16M4 16h16"/>', "navigation"),
    "more": ('<circle cx="5.5" cy="12" r="1.3" fill="currentColor" stroke="none"/><circle cx="12" cy="12" r="1.3" fill="currentColor" stroke="none"/><circle cx="18.5" cy="12" r="1.3" fill="currentColor" stroke="none"/>', "navigation"),
    "chevron-down": ('<path d="M6 9.5l6 6 6-6"/>', "navigation"),
    "chevron-up": ('<path d="M6 14.5l6-6 6 6"/>', "navigation"),
    "chevron-left": ('<path d="M14.5 6l-6 6 6 6"/>', "navigation"),
    "chevron-right": ('<path d="M9.5 6l6 6-6 6"/>', "navigation"),
    "arrow-left": ('<path d="M20 12H4.5M10 6.5L4.5 12l5.5 5.5"/>', "navigation"),
    "arrow-right": ('<path d="M4 12h15.5M14 6.5l5.5 5.5-5.5 5.5"/>', "navigation"),
    # globe + time + place
    "globe": ('<circle cx="12" cy="12" r="8.6"/><path d="M3.4 12h17.2"/><path d="M12 3.4c2.6 2.4 3.9 5.3 3.9 8.6s-1.3 6.2-3.9 8.6c-2.6-2.4-3.9-5.3-3.9-8.6s1.3-6.2 3.9-8.6z"/>', "globe"),
    "time-machine": ('<path d="M4.4 12a7.6 7.6 0 1 0 2.3-5.4L4.4 8.8"/><path d="M4.4 4.6v4.2h4.2"/><path d="M12 8v4.4l3 1.8"/>', "globe"),
    "pin": ('<path d="M12 20.6s6.4-5.5 6.4-10.8a6.4 6.4 0 1 0-12.8 0c0 5.3 6.4 10.8 6.4 10.8z"/><circle cx="12" cy="9.8" r="2.3"/>', "globe"),
    "drag": ('<path d="M3.5 12h17M7 8.2L3.2 12 7 15.8M17 8.2l3.8 3.8-3.8 3.8"/>', "globe"),
    "zoom-in": ('<circle cx="10.8" cy="10.8" r="6"/><path d="M15.2 15.2L20 20M10.8 8.3v5M8.3 10.8h5"/>', "globe"),
    "zoom-out": ('<circle cx="10.8" cy="10.8" r="6"/><path d="M15.2 15.2L20 20M8.3 10.8h5"/>', "globe"),
    "spin": ('<path d="M19.6 12a7.6 7.6 0 1 1-2.2-5.4"/><path d="M19.8 4.2v4.4h-4.4"/><circle cx="12" cy="12" r="1.6" fill="currentColor" stroke="none"/>', "globe"),
    "locate": ('<circle cx="12" cy="12" r="5"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3"/><circle cx="12" cy="12" r="1.3" fill="currentColor" stroke="none"/>', "globe"),
    # music + status
    "vinyl": ('<circle cx="12" cy="12" r="8.6"/><circle cx="12" cy="12" r="2.9"/><circle cx="12" cy="12" r=".7" fill="currentColor" stroke="none"/><path d="M12 5.8a6.2 6.2 0 0 1 5.6 3.5"/>', "music"),
    "note": ('<path d="M9 17.4V6.2l10-2v11.2"/><circle cx="6.9" cy="17.6" r="2.2"/><circle cx="16.9" cy="15.6" r="2.2"/>', "music"),
    "headphones": ('<path d="M4.2 15.5V12a7.8 7.8 0 0 1 15.6 0v3.5"/><rect x="3.4" y="14.2" width="4" height="6" rx="1.6"/><rect x="16.6" y="14.2" width="4" height="6" rx="1.6"/>', "music"),
    "equalizer": ('<path d="M6 18.5V11M10 18.5V5.5M14 18.5v-9M18 18.5V13"/>', "music"),
    "live": ('<circle cx="12" cy="12" r="3.2" fill="currentColor" stroke="none"/><circle cx="12" cy="12" r="7" opacity=".4"/>', "music"),
    "radio": ('<rect x="3.5" y="8.5" width="17" height="11" rx="2.2"/><path d="M8 8.5L17.5 4"/><circle cx="15.5" cy="14" r="2.6"/><path d="M6.5 12.5h3M6.5 15.5h3"/>', "music"),
    "share": ('<path d="M12 15V4.2M8 8l4-3.8L16 8"/><path d="M5.5 12.5v5a2 2 0 0 0 2 2h9a2 2 0 0 0 2-2v-5"/>', "music"),
    "download": ('<path d="M12 4.5v10.3M8 11l4 4 4-4"/><path d="M5 19.5h14"/>', "music"),
    "external": ('<path d="M14 4.5h5.5V10M19.5 4.5L11 13"/><path d="M17.5 14v3.5a2 2 0 0 1-2 2h-9a2 2 0 0 1-2-2v-9a2 2 0 0 1 2-2H10"/>', "music"),
}

CREAM = "#f3efe6"


def svg_file(name, inner, size=24):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" '
            f'role="img" aria-label="{name}">{inner}</svg>\n')


def main():
    os.makedirs(os.path.join(OUT, "svg"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "png"), exist_ok=True)

    sprite = ['<svg xmlns="http://www.w3.org/2000/svg" style="display:none" fill="none" stroke="currentColor" '
              'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">']
    for name, (inner, _g) in ICONS.items():
        with open(os.path.join(OUT, "svg", f"{name}.svg"), "w") as f:
            f.write(svg_file(name, inner))
        sprite.append(f'<symbol id="{name}" viewBox="0 0 24 24">{inner}</symbol>')
    sprite.append("</svg>")
    open(os.path.join(OUT, "sprite.svg"), "w").write("\n".join(sprite) + "\n")
    # helper used by make_buttons.py
    open(os.path.join(OUT, "sprite.inline.html"), "w").write("\n".join(sprite).replace('style="display:none"', 'style="position:absolute;width:0;height:0;overflow:hidden" aria-hidden="true"'))

    # ---- overview sheet + PNG exports via Chromium ----
    groups = {}
    for name, (inner, g) in ICONS.items():
        groups.setdefault(g, []).append((name, inner))
    cells = []
    for g, items in groups.items():
        cells.append(f'<h3>{g}</h3><div class="grid">')
        for name, inner in items:
            cells.append(f'<figure id="i-{name}"><div class="tile"><svg width="28" height="28" viewBox="0 0 24 24">{inner}</svg>'
                         f'<svg class="sm" width="16" height="16" viewBox="0 0 24 24">{inner}</svg></div><figcaption>{html.escape(name)}</figcaption></figure>')
        cells.append("</div>")
    sheet = f"""<!doctype html><meta charset=utf-8><style>
    :root{{--ink:#121210;--panel:#171813;--line:#333331;--cream:{CREAM};--mute:#8a8478;--ember:#e07a4a}}
    *{{box-sizing:border-box}} body{{margin:0;background:var(--ink);color:var(--cream);font-family:Inter,system-ui,sans-serif;padding:44px 52px 52px;width:1400px}}
    header{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:1px solid var(--line);padding-bottom:20px;margin-bottom:6px}}
    h1{{font:400 40px/1 "Playfair Display","GFS Baskerville",Georgia,serif;margin:0}} h1 i{{color:#f2a382}}
    .meta{{font:500 10px/1.6 "JetBrains Mono","DejaVu Sans Mono",monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--mute);text-align:right}}
    h3{{font:500 10px/1 "JetBrains Mono","DejaVu Sans Mono",monospace;letter-spacing:.18em;text-transform:uppercase;color:var(--ember);margin:30px 0 14px;display:flex;align-items:center;gap:12px}}
    h3:before{{content:"";width:26px;height:1px;background:var(--ember)}}
    .grid{{display:grid;grid-template-columns:repeat(8,1fr);gap:12px}}
    figure{{margin:0}} .tile{{height:84px;background:var(--panel);border:1px solid var(--line);border-radius:12px;display:flex;align-items:center;justify-content:center;gap:16px;color:var(--cream)}}
    .tile svg{{fill:none;stroke:currentColor;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}} .tile .sm{{color:var(--mute)}}
    figure:hover .tile{{color:var(--ember)}}
    figcaption{{font:500 9.5px/1 "JetBrains Mono","DejaVu Sans Mono",monospace;letter-spacing:.1em;color:var(--mute);margin-top:9px;text-align:center;text-transform:uppercase}}
    </style>
    <header><h1>Icon <i>set</i></h1><div class="meta">{len(ICONS)} icons · 24px grid · 1.5 stroke · round caps<br>colour via CSS <b style="color:var(--cream)">color</b> (currentColor)</div></header>
    {''.join(cells)}"""
    sheet_path = os.path.join(OUT, "_sheet.html")
    open(sheet_path, "w").write(sheet)

    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1504, "height": 800}, device_scale_factor=2)
        pg.goto("file://" + os.path.abspath(sheet_path))
        pg.screenshot(path=os.path.join(OUT, "icons_sheet.png"), full_page=True)
        # individual cream PNGs @96px
        pg2 = b.new_page(viewport={"width": 200, "height": 200}, device_scale_factor=1)
        for name, (inner, _g) in ICONS.items():
            pg2.set_content(f'<body style="margin:0;background:transparent"><svg width="96" height="96" viewBox="0 0 24 24" fill="none" stroke="{CREAM}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" style="display:block;color:{CREAM}">{inner}</svg>')
            pg2.screenshot(path=os.path.join(OUT, "png", f"{name}.png"), omit_background=True, clip={"x": 0, "y": 0, "width": 96, "height": 96})
        b.close()
    os.remove(sheet_path)
    print(f"{len(ICONS)} icons -> {os.path.abspath(OUT)}")


if __name__ == "__main__":
    main()
