# Radiooo — Design Handoff

*A musical time machine.* Spin a globe, pick a decade, hear the songs that shaped a place.

This file is the single source of truth for the **asset pack** (globe, icons, buttons/player, vibe).
It matches the **current build** — nothing here restyles the site; it only supplies pieces that fit it.

> Visual summary: `vibe/vibe_chart.png` · Live component sheet: `buttons/buttons.html` · Icon board: `icons/icons_sheet.png`

---

## 1. Vibe

**A nocturnal listening room.** Near-black surfaces, one ember accent, serif headlines for feeling, mono labels for the archive. The globe is the hero; every control stays thin and quiet at the edges.

| Dial | Target | In practice |
|---|---|---|
| Quiet ↔ Loud | **quiet** (22) | Nocturnal, never shouty. Motion is slow and eased. |
| Cool ↔ Warm | **warm** (72) | Ember/peach on near-black. Cool blue appears *only* on the globe rim. |
| Technical ↔ Editorial | **editorial** (68) | Serif headlines, mono micro-labels, generous margins. |
| Glossy ↔ Matte | **matte** (78) | Flat fills, 1px hairlines. No glass, no bevels, no gradients on UI. |
| Dense ↔ Airy | **airy** (74) | Big black fields, hairline rules between zones. |
| Static ↔ Kinetic | **a little kinetic** (42) | Slow globe drift, eased moves. Nothing bounces. |

**Keywords:** listening room at night · archival · field recordings · cinematic · time-travel · hairline · quiet confidence

**Do** — thin 1px lines, 999px pills, lots of black · orange only for the one thing to act on · serif for feeling / mono for labels / sans for reading · slow eased motion (180–600 ms) · globe is the hero, UI stays at the edges.

**Don't** — neon/glow-heavy "gamer" looks · drop shadows on cards or gradients on buttons · more than one orange element per cluster · bouncy/elastic easing · stars, satellites, orbit rings or sci-fi HUD clutter around the globe.

---

## 2. Design tokens

All tokens are CSS custom properties at the top of `buttons/buttons.css` (prefix `--rx-`). Colours were sampled from the live build.

### Colour

| Token | Hex | Role |
|---|---|---|
| `--rx-ink-0` | `#0e0e0c` | Deepest — behind the globe |
| `--rx-ink-1` | `#121210` | Page background |
| `--rx-ink-2` | `#171813` | Player bar, panels |
| `--rx-ink-3` | `#22221e` | Hover / active fill (nav active pill is `#2a2a26`) |
| `--rx-line-soft` | `#262622` | Panel borders |
| `--rx-line` | `#333331` | Hairlines, dividers |
| `--rx-line-strong` | `#4a4a44` | Outlined controls |
| `--rx-cream` | `#f3efe6` | Headlines, active text (play disc `#f4f1ea`) |
| `--rx-text` | `#cfc9bc` | Body copy |
| `--rx-mute` | `#8a8478` | Mono labels |
| `--rx-faint` | `#5d5a52` | Disabled, time stamps, tracks |
| `--rx-ember` | `#e07a4a` | Signature orange — thumbs, eyebrows, primary CTA, active states |
| `--rx-ember-hi / -lo` | `#ee8a5a` / `#b85d34` | Hover / pressed |
| `--rx-peach` | `#f2a382` | The *italic* word in display headlines |
| `--rx-live` | `#6f9a6e` | "Earth online" dot |

Rule: **ember appears once per cluster.** Everything else is cream, mute or line.

### Type

| Role | Family | Spec |
|---|---|---|
| Display | Playfair Display 400 (+ *italic* in peach) | `clamp(44px, 6vw, 84px)` / 0.98, tracking −2%. Old-style numerals for decades (`2020s`). |
| Body | DM Sans 400/500 | 15–16 / 1.55, colour `--rx-text` or `--rx-mute` |
| Label | JetBrains Mono 500 | 9.5–11 px, **UPPERCASE**, tracking +14–18%, colour `--rx-mute` |
| Nav items | JetBrains Mono 500 | 11 px, **lowercase**, tracking +6% |

Load via Google Fonts: `Playfair+Display:ital,wght@0,400;0,500;1,400;1,500`, `DM+Sans:wght@400;500;600`, `JetBrains+Mono:wght@400;500`.
(Previews in this pack were rendered offline with fallbacks — Georgia-style serif, Inter, DejaVu Sans Mono — so real fonts will look slightly more refined.)

### Shape, space, motion

| | |
|---|---|
| Radii | Pills & circles `999px` · panels `4px` · album cover `2px` |
| Lines | `1px` everywhere. Focus ring = `1px` ember outline, `4px` offset |
| Spacing | 4 px base · page gutter ≈ 4% (55 px @ 1360) · cluster gap 24–30 px |
| Elevation | None on cards. Only the dark CTA pill and primary hover glow get a soft shadow |
| Easing | `cubic-bezier(.2,.7,.2,1)` · 90 ms press · 180 ms hover · 600 ms panels · 1.2–1.6 s globe fly-to |

---

## 3. Layout — home screen

Reference viewport 1360 × ~650. Numbers match `vibe/vibe_chart.png`.

```
┌──────────────────────────────────────────────────────────────────────────────────────┐
│ 1 LOGO            2 A MUSICAL TIME MACHINE · ● LIVE ARCHIVE                  3 (?)   │
│ ──────────────────────────────────────────────────────────────────────────────────── │
│                         ╭ 4 TRAVELLING TO  2020s  ⌄ ╮                                │
│  ── 5 LISTEN ACROSS TIME            ·····  GLOBE  ·····                              │
│  6  Where did                     ·    (three.js,    ·                               │
│     the sound  ← italic peach    ·      ~500 px,      ·                              │
│     begin?                        ·    right of centre) ·        ┃ 8 CURRENTLY       │
│  7 Spin the world. Pick a decade.  ·····················         ┃   EXPLORING       │
│     Find the songs…                 9 ⇠⇢ DRAG TO EXPLORE ── CLICK A COUNTRY          │
│ ┌──────────────────────────────────────────────────────────────────────────────────┐ │
│ │ 10 [R] NOW PLAYING   ⇠  (▶)  ⇢   0:00 ●───────────────  0:00   ◖ ────────●        │ │
│ └──────────────────────────────────────────────────────────────────────────────────┘ │
│  ╭ 11 ◒ home  ✧ explore  ⌕ search  ♡ saved ╮                 12 ● EARTH ONLINE        │
│                                                              SOUND IS A PLACE AND TIME │
└──────────────────────────────────────────────────────────────────────────────────────┘
     ▼ on country click: 01 / CONTEXT  |  02 / FIELD RECORDINGS  |  03 / TRACKS
```

| # | Zone | Component / asset | Notes |
|---|---|---|---|
| 1 | Logo | `equalizer` icon (ember) + wordmark | Wordmark sans 600, lowercase |
| 2 | Tagline + status | `.rx-status--live` | Mono caps, centred |
| 3 | Help | `.rx-icon-btn` + `help` icon | 36 px outlined circle |
| 4 | Decade selector | `.rx-select` | Opens a list of decade chips (`.rx-chip`) |
| 5 | Eyebrow | `.rx-eyebrow` | 30 px ember rule + mono caps |
| 6 | Headline | `.rx-display` | One italic peach phrase per headline |
| 7 | Subcopy | body sans, `--rx-mute` | Max ~34 ch wide |
| 8 | Currently exploring | `.rx-sectionlabel` + serif name + mono coords | 1px **ember** left rule. Updates on globe pick |
| 9 | Interaction hint | `.rx-hint` | `drag` icon in ember, 28 px rule between hints |
| 10 | Player bar | `.rx-panel .rx-player` | 3 columns: meta · transport + scrubber · volume |
| 11 | Nav dock | `.rx-dock` | Active item = dark pill `#2a2a26`, icon in peach |
| 12 | Status footer | `.rx-status` + mono caption | Right aligned. Second line in ember |
| — | Below the fold | `.rx-panel` ×3 | `01 / CONTEXT`, `02 / FIELD RECORDINGS`, `03 / TRACKS`, hairline separated |

**Stacking:** globe canvas (z 0) → hint + exploring card (z 2) → player bar (z 3) → dock/status (z 4) → overlays (z 10). The globe may sit partly *under* the player bar; that overlap is intentional.

**Responsive**
- ≥ 1100 px: as above.
- 700–1100 px: headline moves above the globe, globe centred at ~70 vw, exploring card drops under the globe.
- < 700 px: globe 88 vw; player bar becomes two rows (meta + play on top, scrubber below); dock fixed bottom-centre; mono labels drop to 9 px.

---

## 4. Components (`buttons/buttons.css`)

Open `buttons/buttons.html` for every state (default · hover · focus · pressed · disabled).

| Class | What | Spec |
|---|---|---|
| `.rx-btn--primary` | Main CTA | Ember fill, ink text, 44 px, pill, mono caps +16%. Hover brightens + soft ember glow |
| `.rx-btn--secondary` | Default action | 1px `--rx-line-strong`, cream text. Hover fills `--rx-ink-3` |
| `.rx-btn--cream` / `--dark` / `--ghost` | Variants | Cream disc-style CTA · dark pill with hairline · text-only |
| `.rx-btn--sm / --lg` | Sizes | 34 / 44 / 54 px |
| `.rx-icon-btn` | Round icon button | 32 / 40 / 48 px, 1px outline, hover border → ember, `aria-pressed` → ember |
| `.rx-play` | Play/pause disc | Cream `#f4f1ea`, ink glyph. 40 / 56 / 76 px. **Focus = 1px ember ring, 4px offset** |
| `.rx-transport` | prev / next / shuffle / volume | Plain icon, mute → cream on hover, ember when on |
| `.rx-dock` | Bottom nav | Pill container, 6px padding, active item `#2a2a26` |
| `.rx-select` | Decade selector | Label (mono) + value (serif, old-style numerals) + chevron |
| `.rx-chip` | Filters | 30 px pill, `aria-pressed` → ember border + 9% ember wash |
| `.rx-slider` | Scrubber / volume | 1.5px track, cream fill, **14px ember thumb**, halo on hover |
| `.rx-eyebrow`, `.rx-status`, `.rx-hint` | Micro-labels | Mono caps, see sheet |
| `.rx-panel`, `.rx-player`, `.rx-cover` | Surfaces | `#171813`, 1px `#262622`, 4px radius |

Set a slider's filled portion with `style="--fill:38%"` (update on `input`).

---

## 5. Icons (`icons/`)

45 icons on a **24 px grid, 1.5 px stroke, round caps and joins**, `currentColor` so CSS `color` recolours them.
Fills are used only for: `play`, `pause`, `home` (lower half), `heart-fill`, `live`, `more`, and small dots.

- Groups — **transport** (play, pause, prev, next, rewind ⇠, forward ⇢, shuffle, repeat, volume ×3, queue) · **navigation** (home ◒, explore ✧, search, saved, heart, heart-fill, help, close, menu, more, chevrons ×4, arrows ×2) · **globe** (globe, time-machine, pin, drag ↔, zoom-in/out, spin, locate) · **music** (vinyl, note, headphones, equalizer, live, radio, share, download, external)
- Use: `svg/<name>.svg` (single), `sprite.svg` (`<svg class="rx-icon"><use href="sprite.svg#play"/></svg>` — serve from the same origin), or `png/<name>.png` (96 px cream on transparent).
- Sizes: 15 px in pills/dock, 18–21 px in icon buttons, 24 px standalone. Don't scale stroke — keep 1.5.

---

## 6. Globe (`globe/`)

**Look.** Just the Earth, sitting on near-black: deep navy oceans, muted biome-coloured land with baked relief, polar ice, and a thin drifting cloud layer. Lit from the upper left; the far side falls into night with soft city lights.

**Nothing else.** No glow, no atmosphere halo, no rim light, no stars, no satellites, no orbit rings, no floating shards, no grid lines. (`rings`, `crystals` and `graticule` exist as options but are **off by default**; the atmosphere shell was removed.)

**Files**
| File | Purpose |
|---|---|
| `globe.js` | `createGlobe(container, options)` — ES module, three.js **r186** |
| `geo.js` | Pure helpers: `latLonToXYZ`, `xyzToLatLon`, easing |
| `textures/earth_day_4096.jpg` · `earth_night_2048.jpg` · `earth_clouds_2048.png` · `earth_spec_2048.png` | Generated by `tools/make_textures.py` |
| `vendor/three.module.js`, `three.core.js` | Copy of the three.js build used for testing |
| `index.html` | Minimal demo wired to the import map |
| `stills/globe_*.png` | Transparent-background PNG renders (4 angles), made by `tools/render_globe_still.py` |

**Use**
```html
<script type="importmap">{ "imports": { "three": "./vendor/three.module.js" } }</script>
<div id="globe" style="position:fixed;inset:0"></div>
<script type="module">
  import { createGlobe } from './globe.js';
  const globe = createGlobe(document.getElementById('globe'), {
    markers: [{ id: 'uk', lat: 51.5, lon: -0.1 }],
    onPick: ({ lat, lon }) => { /* map to a country, update "Currently exploring" */ globe.flyTo(lat, lon); },
  });
</script>
```

**API** — `createGlobe(el, opts)` returns `{ ready(), flyTo(lat, lon, {duration, zoom}), setMarkers(list), setActiveMarker(id), setAutoRotate(bool), zoomTo(z), getView(), pause(), resume(), resize(), dispose() }`.
Options: `texturePath`, `autoRotate` (true), `rotateSpeed` (0.045 rad/s), `sunDirection`, `exposure`, `markers`, `initialView {lat, lon}`, `maxPixelRatio` (2), `onPick`, `onHover`, `onReady`.

**Behaviour**
- Transparent canvas — the page background shows through; the globe never draws its own background.
- Drag rotates with inertia; click (< 5 px movement) fires `onPick({lat, lon})`; wheel zooms 0.8–2.4×.
- `flyTo` is eased (cubic in-out, 1.6 s default) and takes the shortest way around.
- Markers: small cream dot + pulsing ring in peach; the active marker pulses larger and brighter.
- Respects `prefers-reduced-motion` (auto-rotate off).
- Lat/lon → country lookup is the site's job (use your existing country polygons / reverse-geocode).

**Performance.** One 4096×2048 JPEG (~0.7 MB) + three 2048 maps (~0.6 MB total). Pixel ratio capped at 2. Single draw per mesh, no post-processing.

**Known limit.** Land shapes come from hand-simplified outlines (no network was available while building). They are good at globe scale; for production-grade coastlines run `tools/make_land.py --geojson ne_110m_land.geojson` then `tools/make_textures.py`.

---

## 7. Motion

| Moment | Spec |
|---|---|
| Hover / press | 180 ms / 90 ms, `cubic-bezier(.2,.7,.2,1)`, press = scale .94–.985 |
| Decade change | Globe tint cross-fade 400 ms; headline italic word swaps with 250 ms fade |
| Country pick | Globe flies 1.2 s → context panel slides up 600 ms |
| Idle | Globe drifts 0.045 rad/s; markers pulse every 1.6 s |
| Reduced motion | No drift, no pulse, instant moves |

---

## 8. Accessibility

- Text contrast on `#121210`: cream 15:1, text 11:1, mute 5.2:1 (labels only, ≥ 9.5 px caps), faint ≈ 2.9:1 → decorative / disabled only.
- Every control has a visible 1px ember focus ring. Icon-only buttons need `aria-label`; toggles use `aria-pressed`; the active nav item uses `aria-current="page"`.
- The globe canvas needs a text alternative and a non-drag path: decade chips + a country list/search must reach every place the globe can.
- Keyboard: arrow keys can call `flyTo` to neighbouring markers; `Space` toggles play.

---

## 9. Asset manifest

```
radiooo-assets/
├─ design.md                  ← this file
├─ vibe/vibe_chart.png|html   ← palette · type · vibe dials · layout map
├─ globe/                     ← globe.js, geo.js, index.html, textures/, vendor/
├─ icons/                     ← svg/, png/, sprite.svg, icons_sheet.png
├─ buttons/                   ← buttons.css, buttons.html, buttons_sheet.png
├─ preview/                   ← globe screenshots from headless Chromium
└─ tools/                     ← Python generators (re-run to tweak anything)
```

**Regenerate**
```bash
python3 tools/make_land.py        # land mask  (optional: --geojson real_land.geojson)
python3 tools/make_textures.py    # earth day / night / clouds / spec
python3 tools/make_icons.py       # icons + sprite + sheet
python3 tools/make_buttons.py     # buttons.html + sheet
python3 tools/make_vibe_chart.py  # vibe chart
python3 tools/test_globe.py       # headless render + console-error check
python3 tools/render_globe_still.py  # transparent PNG stills of the globe
```
Requires Python 3.10+, `numpy`, `scipy`, `Pillow`, `playwright` (Chromium).
