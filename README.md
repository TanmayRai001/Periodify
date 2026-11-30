# Periodify

Periodify (formerly Radiooo) is a browser-based musical time machine: rotate a supplied textured Earth, select a country, choose a decade, read a short editorial context, and play a technical audio preview from the archive.

## Run locally

There is no build step or package install. It uses browser ES modules (three.js is vendored; topojson-client, d3-geo, world-atlas and Google Fonts load from public CDNs), so it runs as a small static site.

From the project directory, use any static file server (ES modules and the country-data request need HTTP rather than `file://`):

```bash
python -m http.server 4174
```

Then open <http://localhost:4174>.

If Python is not installed, VS Code Live Server or another static server works as well.

## Architecture

- `index.html` — semantic app shell and accessible controls.
- `styles.css` — design tokens, responsive composition, top bar, station panel, decade timeline, player, and reduced-motion rules.
- `app.js` — shared state, supplied globe integration, geographic country lookup, timeline, archive panels, search, saved discoveries, UI navigation, and audio-player integration.
- `audio.js` — native audio controller with loading, buffering, playback, seeking, volume, error, and completion states.
- `assets/globe/globe.js` — supplied custom Earth renderer, wired through the import map in `index.html`.

### Adding archive content

1. Add a country to `COUNTRY_META` with `coords`, `lat`, `lng`, `overview`, `genres`, and `artists`.
2. Add a verified track catalogue and source metadata to `DEMO_TRACKS` or a future archive data module.
3. Link the contextual note to a source in `renderHistory()` when a more specific source is available.

The current audio previews are SoundHelix demonstration files and are labelled as preview sources in the player data. Historical context is deliberately concise and links to public reference archives rather than presenting invented listening statistics.

## Notes

- Country selection is backed by the supplied globe's lat/lon picking and the `world-atlas` geographic polygons.
- Supplied day, night, cloud, and specular maps are served from `assets/globe/textures/`.
- Supplied icon SVGs and sprite are served from `assets/icons/` and used by the wordmark, help, dock, globe hint, transport, and volume controls.
- The current audio previews are technical SoundHelix samples, not historical songs, and are labelled accordingly.
- Without network access, the layout remains available; remote audio playback will report a truthful error state.
