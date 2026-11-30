#!/usr/bin/env python3
"""Build ../buttons/buttons.html (self-contained component sheet) and a preview PNG."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sprite = open(os.path.join(ROOT, "icons", "sprite.inline.html")).read()
css = open(os.path.join(ROOT, "buttons", "buttons.css")).read()


def i(name, extra=""):
    return f'<svg class="rx-icon {extra}" aria-hidden="true"><use href="#{name}"/></svg>'


def row(title, body, note=""):
    return (f'<section><div class="rx-sectionlabel head"><span>{title}</span><span class="note">{note}</span></div>'
            f'<div class="stage">{body}</div></section>')


states = lambda cls, label: "".join(
    f'<div class="cell">{cls(s)}<small>{n}</small></div>' for s, n in [("", "default"), ("is-hover", "hover"), ("is-focus", "focus"), ("is-active", "pressed"), ("disabled", "disabled")])


def pill(kind):
    def f(s):
        dis = " disabled" if s == "disabled" else ""
        c = "" if s == "disabled" else s
        return f'<button class="rx-btn rx-btn--{kind} {c}"{dis}>Reserve a seat</button>'
    return f


def icon_btn(s):
    dis = " disabled" if s == "disabled" else ""
    c = "" if s == "disabled" else s
    return f'<button class="rx-icon-btn {c}"{dis} aria-label="Help">{i("help")}</button>'


def play(s):
    return f'<button class="rx-play {s}" aria-label="Play">{i("play")}</button>'


sections = []
sections.append(row("01 / Pill buttons — primary", states(pill("primary"), ""), "ember fill · mono caps"))
sections.append(row("02 / Pill buttons — secondary", states(pill("secondary"), ""), "outline · default for most actions"))
sections.append(row("03 / Pill buttons — cream · dark · ghost · sizes",
    f'<button class="rx-btn rx-btn--cream">{i("play")}Listen now</button>'
    f'<button class="rx-btn rx-btn--dark">Reserve a seat</button>'
    f'<button class="rx-btn rx-btn--ghost">Clear all</button>'
    f'<span class="gap"></span>'
    f'<button class="rx-btn rx-btn--primary rx-btn--sm">Small</button>'
    f'<button class="rx-btn rx-btn--primary">Medium</button>'
    f'<button class="rx-btn rx-btn--primary rx-btn--lg">Large {i("arrow-right")}</button>', "sm 34 · md 44 · lg 54"))
sections.append(row("04 / Round icon buttons", states(icon_btn, ""), "40px · also sm 32 / lg 48"))
sections.append(row("05 / Icon button sizes + toggles",
    f'<button class="rx-icon-btn rx-icon-btn--sm">{i("search")}</button>'
    f'<button class="rx-icon-btn">{i("zoom-in")}</button>'
    f'<button class="rx-icon-btn rx-icon-btn--lg">{i("globe")}</button>'
    f'<button class="rx-icon-btn rx-icon-btn--plain">{i("share")}</button>'
    f'<button class="rx-icon-btn rx-icon-btn--plain" aria-pressed="false">{i("heart")}</button>'
    f'<button class="rx-icon-btn" aria-pressed="true">{i("heart","rx-icon--fill-on-press")}</button>'
    f'<button class="rx-icon-btn" aria-pressed="true">{i("spin")}</button>'
    f'<button class="rx-icon-btn">{i("locate")}</button>'
    f'<button class="rx-icon-btn">{i("close")}</button>', "plain · outlined · pressed (ember)"))
sections.append(row("06 / Play button",
    f'<div class="cell"><button class="rx-play rx-play--sm">{i("play")}</button><small>sm 40</small></div>'
    f'<div class="cell"><button class="rx-play">{i("play")}</button><small>md 56</small></div>'
    f'<div class="cell"><button class="rx-play rx-play--lg">{i("play")}</button><small>lg 76</small></div>'
    f'<div class="cell"><button class="rx-play is-focus">{i("pause")}</button><small>focus ring</small></div>'
    f'<div class="cell"><button class="rx-play is-hover">{i("play")}</button><small>hover</small></div>'
    f'<div class="cell"><button class="rx-play rx-play--ember">{i("play")}</button><small>ember</small></div>', "cream disc · ink glyph"))
sections.append(row("07 / Transport",
    f'<button class="rx-transport" aria-pressed="false">{i("shuffle")}</button>'
    f'<button class="rx-transport">{i("rewind")}</button>'
    f'<button class="rx-transport">{i("prev")}</button>'
    f'<button class="rx-play rx-play--sm">{i("play")}</button>'
    f'<button class="rx-transport">{i("next")}</button>'
    f'<button class="rx-transport">{i("forward")}</button>'
    f'<button class="rx-transport" aria-pressed="true">{i("repeat")}</button>'
    f'<span class="gap"></span>'
    f'<button class="rx-transport">{i("volume")}</button><button class="rx-transport">{i("volume-low")}</button><button class="rx-transport">{i("mute")}</button><button class="rx-transport">{i("queue")}</button>', "mute → cream on hover · ember when on"))
sections.append(row("08 / Nav dock · decade selector · chips",
    f'<nav class="rx-dock"><button class="rx-dock__item" aria-current="page">{i("home")}home</button>'
    f'<button class="rx-dock__item">{i("explore")}explore</button><button class="rx-dock__item">{i("search")}search</button>'
    f'<button class="rx-dock__item">{i("saved")}saved</button></nav>'
    f'<button class="rx-select"><span class="rx-select__label">Travelling to</span><span class="rx-select__value">2020s</span>{i("chevron-down")}</button>'
    f'<button class="rx-select is-hover" aria-expanded="true"><span class="rx-select__label">Travelling to</span><span class="rx-select__value">1970s</span>{i("chevron-down")}</button>'
    f'<span class="gap"></span>'
    f'<button class="rx-chip">1950s</button><button class="rx-chip">1960s</button><button class="rx-chip" aria-pressed="true">1970s</button><button class="rx-chip">1980s</button>', "lowercase mono · active = dark pill"))
sections.append(row("09 / Sliders · status · hints",
    '<div class="w220"><input class="rx-slider" type="range" min="0" max="100" value="38" style="--fill:38%" aria-label="Seek"></div>'
    '<div class="w140"><input class="rx-slider" type="range" min="0" max="100" value="80" style="--fill:80%" aria-label="Volume"></div>'
    '<span class="gap"></span>'
    '<span class="rx-status">Earth online</span><span class="rx-status rx-status--live">Live archive</span>'
    f'<span class="gap"></span><span class="rx-hint">{i("drag")}Drag to explore<span class="rx-hint__rule"></span>Click a country</span>'
    '<span class="rx-eyebrow">Listen across time</span>', "ember thumb · hairline track"))
sections.append(row("10 / Player bar",
    f'<div class="rx-panel rx-player" style="width:100%"><div class="rx-player__meta"><div class="rx-cover">R</div><div><div class="rx-player__now">Now playing</div><div class="rx-player__title">Select a track</div><div class="rx-player__sub">Radiooo archive</div></div></div>'
    f'<div class="rx-player__center"><button class="rx-transport">{i("rewind")}</button><button class="rx-play rx-play--sm">{i("play")}</button><button class="rx-transport">{i("forward")}</button>'
    '<span class="rx-player__time">0:00</span><input class="rx-slider" type="range" value="0" style="--fill:0%"><span class="rx-player__time">0:00</span></div>'
    f'<div class="rx-player__right">{i("volume-low")}<input class="rx-slider" type="range" value="80" style="--fill:80%"></div></div>', "panel #171813 · 1px #262622"))

page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Radiooo UI kit — buttons & player</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&family=JetBrains+Mono:wght@400;500&family=Playfair+Display:ital,wght@0,400;0,500;1,400;1,500&display=swap" rel="stylesheet">
<style>
{css}
/* sheet layout (not part of the kit) */
*{{box-sizing:border-box}} body{{margin:0;background:var(--rx-ink-1);color:var(--rx-text);font-family:var(--rx-font-body);padding:48px 56px 64px}}
.wrap{{max-width:1320px;margin:0 auto}}
header{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:1px solid var(--rx-line);padding-bottom:22px;margin-bottom:8px}}
h1{{font:400 44px/1 var(--rx-font-display);color:var(--rx-cream);margin:0;letter-spacing:-.01em}} h1 em{{color:var(--rx-peach)}}
section{{padding:26px 0;border-bottom:1px solid var(--rx-line-soft)}}
.head{{display:flex;justify-content:space-between;margin-bottom:20px}} .note{{color:var(--rx-faint)}}
.stage{{display:flex;flex-wrap:wrap;align-items:center;gap:26px 30px}}
.cell{{display:flex;flex-direction:column;align-items:center;gap:14px}} .cell small{{font:500 9px/1 var(--rx-font-mono);letter-spacing:.14em;text-transform:uppercase;color:var(--rx-faint)}}
.gap{{width:20px}} .w220{{width:220px}} .w140{{width:140px}}
</style></head><body>
{sprite}
<div class="wrap">
<header><h1>Buttons <em>&amp; player</em></h1><div class="rx-sectionlabel" style="text-align:right;line-height:1.7">Radiooo UI kit · buttons.css<br>pill 999 · mono caps · ember accent</div></header>
{''.join(sections)}
</div></body></html>"""

out = os.path.join(ROOT, "buttons", "buttons.html")
open(out, "w").write(page)
print("wrote", os.path.abspath(out))

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=2)
    pg.goto("file://" + os.path.abspath(out))
    pg.wait_for_timeout(400)
    pg.screenshot(path=os.path.join(ROOT, "buttons", "buttons_sheet.png"), full_page=True)
    b.close()
print("wrote buttons_sheet.png")
