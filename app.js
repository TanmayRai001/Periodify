import { createAudioController, DEMO_TRACKS } from './audio.js';
import { createGlobe } from './assets/globe/globe.js';

// Geographic helpers load from a CDN only when the globe starts, so the page renders without them.
const TOPO_URL = 'https://cdn.jsdelivr.net/npm/topojson-client@3.1.0/+esm';
const GEO_URL = 'https://cdn.jsdelivr.net/npm/d3-geo@3.1.1/+esm';
const WORLD_URL = 'https://cdn.jsdelivr.net/npm/world-atlas@2/countries-110m.json';
const ICONS = './assets/icons/sprite.svg';

// ---------------------------------------------------------------- archive data
const COUNTRY_META = {
  'United Kingdom': { short: 'UK', lat: 51.5, lng: -0.1, palette: ['#be765e', '#4b7070'], overview: 'From pirate radio to post-punk and the restless pulse of the underground, British music in this era kept reinventing the room it was played in.', genres: ['indie pop', 'post-punk', 'electronic'], artists: ['Little Simz', 'Burial'] },
  'United States of America': { display: 'United States', short: 'US', lat: 38.9, lng: -77, palette: ['#bf805c', '#7d8d78'], overview: 'A century of American sound moves from jazz clubs and jukeboxes to bedroom pop — a sprawling conversation between the local and the loud.', genres: ['hip-hop', 'jazz', 'alternative'], artists: ['Solange', 'Kendrick Lamar', 'Sufjan Stevens'] },
  'Brazil': { lat: -15.8, lng: -47.9, palette: ['#b8785a', '#789079'], overview: 'Brazilian music carries a whole landscape in its rhythm: samba, bossa nova, tropicalia, and a thousand local reinventions of the dance floor.', genres: ['MPB', 'samba', 'tropicalia'], artists: ['Milton Nascimento', 'Gal Costa', 'Tim Maia'] },
  'Japan': { lat: 35.7, lng: 139.7, palette: ['#a96d68', '#6d8190'], overview: 'In Japan, pop became a world of its own — precise, maximal, strange, and deeply attentive to the textures of a changing city.', genres: ['city pop', 'J-pop', 'ambient'], artists: ['Haruomi Hosono', 'Ryuichi Sakamoto', 'Sheena Ringo'] },
  'India': { lat: 28.6, lng: 77.2, palette: ['#bd835b', '#718777'], overview: 'Indian popular music has always moved between cinema, ceremony, and the street, folding classical lineages into new electric forms.', genres: ['film music', 'indie', 'qawwali'], artists: ['A.R. Rahman', 'Lata Mangeshkar', 'Ritviz'] },
  'France': { lat: 48.9, lng: 2.3, palette: ['#9d6f64', '#688083'], overview: 'French music is a study in atmosphere: chanson and synth-pop, poetic intimacy and a cool, luminous sense of the future.', genres: ['chanson', 'house', 'indie pop'], artists: ['Air', 'Christine and the Queens', 'Daft Punk'] },
  'Nigeria': { lat: 9.1, lng: 7.5, palette: ['#ad795b', '#6d8e78'], overview: 'Nigeria’s sound is built for movement. Highlife, afrobeat, and Afropop turn social commentary into rhythm with an unmistakable forward pull.', genres: ['Afrobeat', 'highlife', 'Afropop'], artists: ['Fela Kuti', 'Burna Boy', 'Ebo Taylor'] },
  'South Africa': { lat: -30.6, lng: 22.9, palette: ['#b17b5b', '#647d78'], overview: 'South African music holds memory and release in the same measure — from township jazz and mbaqanga to the deep, patient pulse of house.', genres: ['amapiano', 'jazz', 'house'], artists: ['Miriam Makeba', 'Hugh Masekela', 'Kabza De Small'] },
  'Mexico': { lat: 19.4, lng: -99.1, palette: ['#b77b5c', '#75886e'], overview: 'Mexican music carries a vivid dialogue between tradition and reinvention, from the brass of the plaza to the intimate scale of the bedroom.', genres: ['ranchera', 'rock en español', 'cumbia'], artists: ['Chavela Vargas', 'Café Tacvba', 'Natalia Lafourcade'] },
  'Jamaica': { lat: 18.1, lng: -77.3, palette: ['#c17d55', '#6f8c72'], overview: 'A small island with an outsized echo: ska, reggae, dub, dancehall — each one a new way of making space inside the beat.', genres: ['reggae', 'dub', 'dancehall'], artists: ['Lee “Scratch” Perry', 'Bob Marley', 'Grace Jones'] },
};
// world-atlas names the US "United States of America"; search and saved items may use the short name.
const COUNTRY_ALIASES = { 'United States': 'United States of America' };

const CURRENT_YEAR = new Date().getFullYear();
const CURRENT_DECADE = Math.floor(CURRENT_YEAR / 10) * 10;
const DECADES = Array.from({ length: (CURRENT_DECADE - 1900) / 10 + 1 }, (_, index) => 1900 + index * 10);
const DECADE_CONTEXT = {
  1900: 'The recording era begins to turn fleeting performances into objects that can travel.', 1910: 'Ragtime, early jazz, and the gramophone bring new syncopations into living rooms.', 1920: 'Radio makes music a shared public experience, while jazz begins to travel at speed.', 1930: 'Big bands and the cinema create lush new arrangements through a decade of uncertainty.', 1940: 'Swing, folk, and songs of separation carry memory through a world at war.', 1950: 'The 45 rpm and the teenager reshape the scale, speed, and commerce of popular music.', 1960: 'Studios become instruments; pop, soul, folk, and psychedelia push against the edges.', 1970: 'The decade stretches the groove: disco, punk, dub, and electronic music find new bodies.', 1980: 'Synthesizers and music television turn pop into a bright, visual, global language.', 1990: 'Sampling, rave culture, and independent scenes make the edges of music porous.', 2000: 'The internet changes how music is discovered, shared, and made intimate.', 2010: 'Streaming collapses distance; local scenes speak directly to a global audience.', 2020: 'The present archive is still being written — a polyphony of scenes, rooms, and algorithms.',
};

// ---------------------------------------------------------------- state
const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const state = {
  country: 'United Kingdom', decade: CURRENT_DECADE, tracks: DEMO_TRACKS, trackIndex: -1,
  isPlaying: false, audioStatus: 'idle', currentTime: 0, duration: 0, volume: 0.72,
  activeView: 'home', countriesGeo: [], countryCoords: null, saved: loadSaved(), globeReady: false,
};
const $ = (id) => document.getElementById(id);
const audio = $('audio');
let earth = null;
let geo = null; // { feature, geoContains, geoCentroid } once loaded

const playback = createAudioController(audio, {
  onChange(snapshot) {
    const previousStatus = state.audioStatus;
    const wasPlaying = state.isPlaying;
    Object.assign(state, { isPlaying: snapshot.isPlaying, audioStatus: snapshot.status, currentTime: snapshot.currentTime, duration: snapshot.duration, volume: snapshot.volume });
    updatePlayerUI();
    if (previousStatus !== snapshot.status || wasPlaying !== snapshot.isPlaying) renderTracks();
  },
  onError(error) { showToast(error.message); },
  onEnded() { nextTrack(1); },
});

// ---------------------------------------------------------------- helpers
const icon = (name, cls = 'ui-icon') => `<svg class="${cls}" aria-hidden="true"><use href="${ICONS}#${name}"></use></svg>`;
const escapeHTML = (value) => String(value).replace(/[&<>"']/g, (char) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[char]);
const formatCoords = (lat, lng) => `${Math.abs(lat).toFixed(1)}° ${lat >= 0 ? 'N' : 'S'} · ${Math.abs(lng).toFixed(1)}° ${lng >= 0 ? 'E' : 'W'}`;
const decadeRange = (decade) => (decade === CURRENT_DECADE ? `${decade} – now` : `${decade} – ${decade + 9}`);

function loadSaved() {
  try {
    const saved = JSON.parse(localStorage.getItem('radiooo-saved') || '[]'); // storage key kept so earlier saves survive the rename
    return Array.isArray(saved) ? saved.filter((item) => item && typeof item.country === 'string' && /^[\p{L}\p{M}\s.,'’()-]+$/u.test(item.country) && Number.isInteger(item.decade) && item.decade >= 1900 && item.decade <= CURRENT_DECADE && typeof item.key === 'string' && typeof item.genres === 'string') : [];
  } catch { return []; }
}
function saveSaved() { try { localStorage.setItem('radiooo-saved', JSON.stringify(state.saved)); } catch { /* private mode */ } }

function metaFor(name = state.country) {
  if (COUNTRY_META[name]) return COUNTRY_META[name];
  const point = name === state.country ? state.countryCoords : null;
  return {
    display: name, lat: point?.lat ?? null, lng: point?.lng ?? null, palette: ['#88746a', '#526966'],
    overview: 'This country is mapped on the Periodify globe, but its decade-specific editorial notes are still being researched. The archive will grow here without filling gaps with guesses.',
    genres: [], artists: [], archivePending: true,
  };
}
const displayCountry = (name = state.country) => metaFor(name).display || name;
const coordsFor = (meta) => (Number.isFinite(meta.lat) && Number.isFinite(meta.lng) ? formatCoords(meta.lat, meta.lng) : 'Coordinates pending');
function formatTime(seconds) { if (!Number.isFinite(seconds) || seconds < 0) return '0:00'; const m = Math.floor(seconds / 60); const s = Math.floor(seconds % 60).toString().padStart(2, '0'); return `${m}:${s}`; }
function showToast(message) { const toast = $('toast'); toast.textContent = message; toast.classList.add('show'); clearTimeout(showToast.timer); showToast.timer = setTimeout(() => toast.classList.remove('show'), 2600); }

// Short, purposeful swap: the old value leaves, the new one arrives from the direction of travel.
function swapIn(element, direction = 1) {
  if (reducedMotion || !element.animate) return;
  element.animate([{ opacity: 0, transform: `translateY(${direction * 38}%)` }, { opacity: 1, transform: 'none' }], { duration: 420, easing: 'cubic-bezier(.16,1,.3,1)' });
}
function fadeIn(element) {
  if (reducedMotion || !element.animate) return;
  element.animate([{ opacity: 0.15, transform: 'translateY(6px)' }, { opacity: 1, transform: 'none' }], { duration: 380, easing: 'cubic-bezier(.16,1,.3,1)' });
}

// ---------------------------------------------------------------- timeline
let indicator;
function buildTimeline() {
  const list = $('timelineList');
  list.innerHTML = DECADES.map((decade) => `<button class="decade-button" role="radio" data-decade="${decade}" aria-label="${decade}s"><span class="decade-label">${decade}</span></button>`).join('');
  indicator = document.createElement('span');
  indicator.className = 'ruler-indicator';
  indicator.setAttribute('aria-hidden', 'true');
  list.append(indicator);
  list.addEventListener('click', (event) => { const button = event.target.closest('[data-decade]'); if (button) selectDecade(Number(button.dataset.decade)); });
  list.addEventListener('keydown', (event) => {
    const index = DECADES.indexOf(state.decade);
    const next = { ArrowRight: index + 1, ArrowDown: index + 1, ArrowLeft: index - 1, ArrowUp: index - 1, Home: 0, End: DECADES.length - 1 }[event.key];
    if (next === undefined) return;
    event.preventDefault();
    const decade = DECADES[Math.max(0, Math.min(DECADES.length - 1, next))];
    if (decade !== state.decade) selectDecade(decade);
    list.querySelector(`[data-decade="${decade}"]`)?.focus();
  });
}
function renderTimeline() {
  const index = DECADES.indexOf(state.decade);
  $('timelineList').querySelectorAll('[data-decade]').forEach((button) => {
    const active = Number(button.dataset.decade) === state.decade;
    button.setAttribute('aria-checked', String(active));
    button.tabIndex = active ? 0 : -1;
  });
  indicator.style.setProperty('--i', index);
  const readout = $('selectedDecade');
  const label = `${state.decade}s`;
  if (readout.textContent !== label) {
    const direction = renderTimeline.last !== undefined && state.decade < renderTimeline.last ? -1 : 1;
    readout.innerHTML = `<span>${label}</span>`;
    if (renderTimeline.last !== undefined) swapIn(readout.firstElementChild, direction);
  }
  renderTimeline.last = state.decade;
  $('decadeRange').textContent = decadeRange(state.decade);
  syncRulerOverflow();
  revealActiveDecade(renderTimeline.ready && !reducedMotion ? 'smooth' : 'auto');
  renderTimeline.ready = true;
}

function syncRulerOverflow() { const ruler = document.querySelector('.ruler'); ruler.classList.toggle('is-scrollable', ruler.scrollWidth > ruler.clientWidth + 1); }
// keep the selected decade and its indicator in view on narrow, scrolling rulers
function revealActiveDecade(behavior = 'auto') {
  const ruler = document.querySelector('.ruler');
  const active = $('timelineList').querySelector('[aria-checked="true"]');
  if (!active || ruler.scrollWidth <= ruler.clientWidth) return;
  const left = active.offsetLeft - ruler.clientWidth / 2 + active.offsetWidth / 2;
  ruler.scrollTo({ left, behavior });
  // some browsers (and background tabs) skip smooth scrolling; make sure the decade still lands in view
  clearTimeout(revealActiveDecade.timer);
  revealActiveDecade.timer = setTimeout(() => {
    const a = active.getBoundingClientRect(); const r = ruler.getBoundingClientRect();
    if (a.left < r.left || a.right > r.right) ruler.scrollTo({ left });
  }, behavior === 'smooth' ? 700 : 0);
}
if ('ResizeObserver' in window) new ResizeObserver(() => { syncRulerOverflow(); revealActiveDecade(); }).observe(document.querySelector('.ruler'));
window.addEventListener('load', () => revealActiveDecade());

// ---------------------------------------------------------------- station + context
function renderStation(animate) {
  const meta = metaFor();
  const station = $('locationChip');
  station.classList.toggle('is-pending', Boolean(meta.archivePending));
  $('chipCountry').textContent = displayCountry();
  $('chipCoordinates').textContent = coordsFor(meta);
  $('stationDecade').textContent = `${state.decade}s`;
  $('stationNote').textContent = meta.archivePending ? 'Notes for this place are still being researched. The globe selection is real; the cultural record stays open until it is sourced.' : meta.overview;
  $('stationDecadeLabel').textContent = `The ${state.decade}s`;
  $('stationDecadeNote').textContent = DECADE_CONTEXT[state.decade];
  $('stationGenres').textContent = meta.genres.length ? meta.genres.join(', ') : 'Pending research';
  $('stationArtists').textContent = meta.artists.length ? meta.artists.join(', ') : 'Pending research';
  if (animate) fadeIn($('stationBody'));
}

function renderLocation() {
  $('tracksHeading').textContent = `${displayCountry()} · ${state.decade}s`;
  $('trackCount').textContent = `${state.tracks.length} preview${state.tracks.length === 1 ? '' : 's'}`;
  document.title = `Periodify — ${displayCountry()} in the ${state.decade}s`;
}

function renderHistory() {
  const meta = metaFor();
  const country = escapeHTML(displayCountry());
  $('historyContent').innerHTML = `<h2 class="context-title">${country}</h2><p class="context-sub">${meta.archivePending ? 'Being traced · ' : ''}<span class="nowrap">${coordsFor(meta)}</span></p>`;
  const facts = meta.archivePending
    ? `<dl class="context-facts"><div><dt>Genres in focus</dt><dd>Pending research</dd></div><div><dt>Artists to trace</dt><dd>Pending research</dd></div></dl>`
    : `<dl class="context-facts"><div><dt>Genres in focus</dt><dd>${meta.genres.map(escapeHTML).join(', ')}</dd></div><div><dt>Artists to trace</dt><dd>${meta.artists.map(escapeHTML).join(', ')}</dd></div></dl>`;
  const decadeNote = meta.archivePending ? '' : `<p class="decade-note">${DECADE_CONTEXT[state.decade]}<small>The ${state.decade}s, across the archive</small></p>`;
  $('historyFacts').innerHTML = `<p class="context-deck">${escapeHTML(meta.overview)}</p>${decadeNote}${facts}`;
  $('sourceLine').innerHTML = meta.archivePending
    ? 'Archive note: no editorial entry has been verified for this place yet.'
    : `Context references: <a href="https://en.wikipedia.org/wiki/${encodeURIComponent(`${state.decade}s_in_music`)}" target="_blank" rel="noreferrer">${state.decade}s in music</a> · <a href="https://www.loc.gov/collections/sound-recordings/" target="_blank" rel="noreferrer">Library of Congress sound archive</a>`;
}

function renderTracks() {
  $('trackList').innerHTML = state.tracks.map((track, index) => {
    const selected = index === state.trackIndex;
    const playing = selected && state.isPlaying;
    const loading = selected && (state.audioStatus === 'loading' || state.audioStatus === 'buffering') && !playing;
    const marker = playing ? '<span class="bars" aria-hidden="true"><i></i><i></i><i></i></span>' : loading ? '<span class="loader" aria-hidden="true"></span>' : String(index + 1).padStart(2, '0');
    return `<li><button class="track-row ${selected ? 'playing' : ''}" data-track="${index}" aria-label="${playing ? 'Pause' : 'Play'} ${escapeHTML(track.title)}"><span class="track-index">${marker}</span><span class="track-main"><span class="track-title">${escapeHTML(track.title)}</span><span class="track-artist">${escapeHTML(track.artist)}</span></span><span class="track-year">${track.year || 'Preview'}</span><span class="track-play">${icon(playing ? 'pause' : 'play')}</span></button></li>`;
  }).join('');
}

function renderSavedButton() {
  const saved = state.saved.some((item) => item.key === `${state.country}-${state.decade}`);
  const button = $('saveDiscovery');
  button.setAttribute('aria-pressed', String(saved));
  button.setAttribute('aria-label', saved ? 'Remove this saved discovery' : 'Save this discovery');
  button.querySelector('span').textContent = saved ? 'Saved' : 'Save';
}

function renderAll({ animate = false } = {}) { renderTimeline(); renderStation(animate); renderLocation(); renderHistory(); renderTracks(); renderSavedButton(); }

function renderArchiveStats() {
  const researched = Object.keys(COUNTRY_META).length;
  $('archiveStats').innerHTML = `<span><b>${researched}</b> countries with notes</span><span><b>${DECADES.length}</b> decades, 1900 to now</span><span>Every country selectable</span>`;
  $('introPlaces').textContent = `${researched} countries with notes · ${DECADES.length} decades`;
}

// ---------------------------------------------------------------- globe
function initGlobe() {
  return (async () => {
    try {
      const [{ feature }, { geoContains, geoCentroid }, world] = await Promise.all([
        import(TOPO_URL), import(GEO_URL),
        fetch(WORLD_URL).then((response) => { if (!response.ok) throw new Error(`Country data request failed (${response.status})`); return response.json(); }),
      ]);
      geo = { geoContains, geoCentroid };
      state.countriesGeo = feature(world, world.objects.countries).features;
      const markers = Object.entries(COUNTRY_META).map(([id, meta]) => ({ id, lat: meta.lat, lon: meta.lng, color: 0xc8a96e }));
      earth = createGlobe($('globe'), {
        texturePath: './assets/globe/textures/',
        markers,
        maxPixelRatio: 1.75,
        initialView: { lat: 24, lon: 8 },
        onReady: () => { state.globeReady = true; setStatus('Earth online', 'online'); },
        onHover: handleGlobeHover,
        onPick: ({ lat, lon }) => {
          const country = findCountryAt(lat, lon);
          if (country) selectCountry(country.properties.name, { coords: { lat, lng: lon } });
        },
      });
      await earth.ready();
      $('globeWrap').classList.remove('globe-fallback');
      const meta = metaFor();
      flyToPlace(meta.lat, meta.lng, 0);
      earth.setActiveMarker(matchCountry(state.country));
      // draw a couple of frames so textures are on the GPU, then rest while the opening scene covers the Earth
      requestAnimationFrame(() => requestAnimationFrame(syncGlobeRunning));
    } catch (error) {
      $('globeWrap').classList.add('globe-fallback');
      $('globe').innerHTML = '<div class="fallback-earth"><span>The Earth could not load.<br />Search still reaches every place.</span></div>';
      setStatus('Earth unavailable', 'offline');
      console.warn('Periodify globe unavailable:', error);
    }
  })();
}
// threshold.js reports whether the globe is behind the opening scene; no point rendering it there
function syncGlobeRunning() {
  if (!earth || !state.globeReady) return;
  if (window.periodifyThreshold?.globeVisible === false) earth.pause(); else earth.resume();
}
document.addEventListener('periodify:globe-visibility', syncGlobeRunning);
function setStatus(text, mode) { $('appStatus').textContent = text; document.body.classList.toggle('earth-online', mode === 'online'); document.body.classList.toggle('earth-offline', mode === 'offline'); }
// Keep the camera tilt modest so high-latitude places sit above centre instead of turning the pole toward the viewer.
const VIEW_TILT_LIMIT = 25;
function flyToPlace(lat, lng, duration) { earth?.flyTo(Math.max(-VIEW_TILT_LIMIT, Math.min(VIEW_TILT_LIMIT, lat)), lng, { duration, zoom: 1.08 }); }
const findCountryAt = (lat, lon) => (geo ? state.countriesGeo.find((candidate) => geo.geoContains(candidate, [lon, lat])) : null);

// Hover names the country under the pointer; throttled to one lookup per frame.
let hoverPoint = null; let hoverFrame = 0; let hoverName = '';
function handleGlobeHover(point) {
  hoverPoint = point;
  if (hoverFrame) return;
  hoverFrame = requestAnimationFrame(() => {
    hoverFrame = 0;
    const country = hoverPoint ? findCountryAt(hoverPoint.lat, hoverPoint.lon) : null;
    const name = country ? displayCountry(matchCountry(country.properties.name) || country.properties.name) : '';
    if (name === hoverName) return;
    hoverName = name;
    $('globeHint').textContent = name ? `${name} · click to tune in` : 'Drag to turn the Earth · click a country';
    $('globeCaption').classList.toggle('is-hovering', Boolean(name));
  });
}

function normalizeCountry(name = '') { return name.toLowerCase().replace(/\s+of\s+america$/, '').replace(/\s+/g, ' ').trim(); }
function matchCountry(name) {
  if (COUNTRY_META[name]) return name;
  if (COUNTRY_ALIASES[name]) return COUNTRY_ALIASES[name];
  const normalized = normalizeCountry(name);
  return Object.keys(COUNTRY_META).find((key) => normalizeCountry(key) === normalized) || null;
}

function resetPlaybackForContext() {
  playback.reset();
  state.trackIndex = -1;
  $('playerTitle').textContent = 'Choose a preview';
  $('playerArtist').textContent = 'SoundHelix demonstration';
}

function selectCountry(name, { coords = null, announce = true } = {}) {
  const matched = matchCountry(name) || name;
  const changed = matched !== state.country;
  state.country = matched;
  let target = coords;
  if (!COUNTRY_META[matched] && !target && geo) {
    const polygon = state.countriesGeo.find((item) => normalizeCountry(item.properties.name) === normalizeCountry(matched));
    if (polygon) { const [lng, lat] = geo.geoCentroid(polygon); target = { lat, lng }; }
  }
  state.countryCoords = COUNTRY_META[matched] ? null : target;
  if (!target && COUNTRY_META[matched]) target = { lat: COUNTRY_META[matched].lat, lng: COUNTRY_META[matched].lng };
  resetPlaybackForContext();
  renderAll({ animate: changed });
  if (target) flyToPlace(target.lat, target.lng, reducedMotion ? 0 : 1.2);
  if (earth) earth.setActiveMarker(COUNTRY_META[matched] ? matched : null);
  if (announce && changed) showToast(`Tuned to ${displayCountry()}`);
}

function selectDecade(decade) {
  if (decade === state.decade) return;
  state.decade = decade;
  resetPlaybackForContext();
  renderAll({ animate: true });
}

// ---------------------------------------------------------------- playback
function loadTrack(index) {
  const track = state.tracks[index]; if (!track) return;
  state.trackIndex = index; state.currentTime = 0; state.duration = 0; state.isPlaying = false;
  playback.load(track);
  const [c1] = metaFor().palette;
  $('playerTitle').textContent = track.title;
  $('playerArtist').textContent = track.artist;
  $('albumArt').style.setProperty('--c1', c1);
  renderTracks(); updatePlayerUI();
}
function playTrack(index = state.trackIndex) {
  const target = index < 0 ? 0 : index; // play with nothing chosen starts the first preview
  if (!state.tracks[target]) return;
  if (target !== state.trackIndex) loadTrack(target);
  playback.play();
}
function pauseTrack() { playback.pause(); }
function nextTrack(step = 1) { if (!state.tracks.length) return; const next = state.trackIndex < 0 ? 0 : (state.trackIndex + step + state.tracks.length) % state.tracks.length; playTrack(next); }

const STATUS_TEXT = { idle: 'Technical preview', loading: 'Loading…', buffering: 'Buffering…', playing: 'Playing · technical preview', paused: 'Paused · technical preview', error: 'Couldn’t load this preview. Press play to retry.' };
let lastPlayIcon = '';
function updatePlayerUI() {
  const player = $('player');
  const playIcon = state.isPlaying ? 'pause' : 'play';
  if (playIcon !== lastPlayIcon) { // only touch the icons when play state flips, not on every timeupdate
    $('playButton').querySelector('use').setAttribute('href', `${ICONS}#${playIcon}`);
    $('playButton').setAttribute('aria-label', state.isPlaying ? 'Pause' : 'Play');
    $('listenButton').querySelector('use').setAttribute('href', `${ICONS}#${playIcon}`);
    $('listenButton').querySelector('span').textContent = state.isPlaying ? 'Pause preview' : 'Play a preview';
    lastPlayIcon = playIcon;
  }
  $('currentTime').textContent = formatTime(state.currentTime);
  $('duration').textContent = formatTime(state.duration);
  const fill = state.duration ? (state.currentTime / state.duration) * 100 : 0;
  const progress = $('progress');
  if (document.activeElement !== progress || !progress.matches(':active')) progress.value = fill;
  progress.style.setProperty('--fill', `${fill}%`);
  player.classList.toggle('has-track', state.trackIndex >= 0);
  if (player.dataset.status !== state.audioStatus) {
    player.dataset.status = state.audioStatus;
    $('playerStatus').textContent = STATUS_TEXT[state.audioStatus] || '';
  }
}
function syncVolumeFill() { const volume = $('volume'); volume.style.setProperty('--fill', `${Number(volume.value) * 100}%`); }

// ---------------------------------------------------------------- views
function setView(view) {
  state.activeView = view;
  document.querySelectorAll('.nav-item').forEach((item) => {
    const active = item.dataset.view === view || (view === 'home' && item.dataset.view === 'home');
    item.classList.toggle('active', active);
    if (active) item.setAttribute('aria-current', 'page'); else item.removeAttribute('aria-current');
  });
  $('searchPanel').hidden = view !== 'search';
  $('savedPanel').hidden = view !== 'saved';
  if (view === 'search') { $('searchInput').value = ''; renderSearch(''); requestAnimationFrame(() => $('searchInput').focus()); }
  if (view === 'saved') { renderSaved(); requestAnimationFrame(() => $('closeSaved').focus()); }
}
function scrollToContext() { $('exploreContent').scrollIntoView({ behavior: reducedMotion ? 'auto' : 'smooth', block: 'start' }); $('exploreContent').focus({ preventScroll: true }); }
// "top" of the app is the end of the opening runway; the very top of the page is the opening itself
function appTop() { return window.periodifyThreshold?.appTop() ?? 0; }
function scrollToTop() { window.scrollTo({ top: appTop(), behavior: reducedMotion ? 'auto' : 'smooth' }); }
function scrollToOpening() { window.scrollTo({ top: 0, behavior: reducedMotion ? 'auto' : 'smooth' }); }

function openDiscovery(country, decade) {
  state.decade = decade;
  setView('home');
  selectCountry(country, { announce: false });
  scrollToTop();
}

function renderSaved() {
  const content = $('savedContent');
  if (!state.saved.length) { content.innerHTML = '<p class="saved-content-empty">No discoveries saved yet.<span>When a place and decade stay with you, save them from the listening list.</span></p>'; return; }
  content.innerHTML = `<div class="saved-list">${state.saved.map((item) => `<div class="saved-item"><div><strong>${escapeHTML(displayCountry(item.country))} · ${item.decade}s</strong><small>${escapeHTML(item.genres)}</small></div><button data-open-saved="${escapeHTML(item.key)}"><span>Open</span>${icon('arrow-right')}</button></div>`).join('')}</div>`;
  content.querySelectorAll('[data-open-saved]').forEach((button) => button.addEventListener('click', () => {
    const item = state.saved.find((saved) => saved.key === button.dataset.openSaved);
    if (item) openDiscovery(item.country, item.decade);
  }));
}

function toggleSave() {
  const key = `${state.country}-${state.decade}`;
  const index = state.saved.findIndex((item) => item.key === key);
  if (index >= 0) { state.saved.splice(index, 1); showToast('Discovery removed'); }
  else { const meta = metaFor(); state.saved.push({ key, country: state.country, decade: state.decade, genres: meta.genres.length ? meta.genres.join(' · ') : 'Notes pending' }); showToast('Discovery saved'); }
  saveSaved(); renderSavedButton();
}

function renderSearch(query) {
  const normalized = query.trim().toLowerCase();
  const results = [];
  if (normalized) {
    Object.entries(COUNTRY_META).forEach(([country, meta]) => {
      const haystack = [country, meta.display || '', meta.short || '', ...meta.artists, ...meta.genres].join(' ').toLowerCase();
      if (haystack.includes(normalized)) results.push({ type: 'country', label: meta.display || country, sub: `${meta.genres.join(', ')} · ${meta.artists.join(', ')}`, value: country });
    });
    DECADES.forEach((decade) => { if (`${decade}s`.includes(normalized)) results.push({ type: 'decade', label: `The ${decade}s`, sub: DECADE_CONTEXT[decade], value: decade }); });
  }
  const box = $('searchResults');
  box.innerHTML = !normalized ? '<p class="search-hint">Search by country, artist, genre or decade. Try “jazz”, “Japan” or “1970”.</p>'
    : results.length ? results.slice(0, 8).map((result) => `<button class="search-result" data-search-type="${result.type}" data-search-value="${escapeHTML(result.value)}"><span><strong>${escapeHTML(result.label)}</strong><small>${escapeHTML(result.sub)}</small></span>${icon('arrow-right')}</button>`).join('')
      : '<p class="search-hint">Nothing in this part of the archive yet.</p>';
  box.querySelectorAll('[data-search-type]').forEach((button) => button.addEventListener('click', () => {
    if (button.dataset.searchType === 'country') { setView('home'); selectCountry(button.dataset.searchValue); }
    else { setView('home'); selectDecade(Number(button.dataset.searchValue)); }
    scrollToTop();
  }));
}

// ---------------------------------------------------------------- events
function bindEvents() {
  $('homeButton').addEventListener('click', () => { setView('home'); scrollToOpening(); });
  $('aboutButton').addEventListener('click', () => $('aboutDialog').showModal());
  $('closeAbout').addEventListener('click', () => $('aboutDialog').close());
  $('aboutDialog').addEventListener('click', (event) => { if (event.target === $('aboutDialog')) $('aboutDialog').close(); });
  document.querySelectorAll('.nav-item').forEach((item) => item.addEventListener('click', () => {
    const view = item.dataset.view;
    if (view === 'explore') { setView('home'); setNavActive('explore'); scrollToContext(); return; }
    setView(view);
    if (view === 'home') scrollToTop();
  }));
  $('closeSaved').addEventListener('click', () => setView('home'));
  $('closeSearch').addEventListener('click', () => setView('home'));
  $('searchInput').addEventListener('input', (event) => renderSearch(event.target.value));
  $('collapseHistory').addEventListener('click', () => {
    const collapsed = $('historyPanel').classList.toggle('collapsed');
    $('collapseHistory').setAttribute('aria-expanded', String(!collapsed));
    $('collapseHistory').querySelector('span').textContent = collapsed ? 'Expand' : 'Collapse';
  });
  $('listenButton').addEventListener('click', () => (state.isPlaying ? pauseTrack() : playTrack()));
  $('readContext').addEventListener('click', () => { setNavActive('explore'); scrollToContext(); });
  $('saveDiscovery').addEventListener('click', toggleSave);
  $('trackList').addEventListener('click', (event) => {
    const button = event.target.closest('[data-track]'); if (!button) return;
    const index = Number(button.dataset.track);
    if (index === state.trackIndex && state.isPlaying) pauseTrack(); else playTrack(index);
  });
  $('playButton').addEventListener('click', () => (state.isPlaying ? pauseTrack() : playTrack()));
  $('previousTrack').addEventListener('click', () => nextTrack(-1));
  $('nextTrack').addEventListener('click', () => nextTrack(1));
  $('progress').addEventListener('input', (event) => { event.target.style.setProperty('--fill', `${event.target.value}%`); playback.seek(Number(event.target.value) / 100); });
  $('volume').addEventListener('input', (event) => { state.volume = Number(event.target.value); playback.setVolume(state.volume); syncVolumeFill(); });
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') { if ($('aboutDialog').open) return; if (state.activeView === 'search' || state.activeView === 'saved') setView('home'); }
    const tag = document.activeElement?.tagName;
    if (event.key === ' ' && tag !== 'INPUT' && tag !== 'BUTTON' && !$('aboutDialog').open) { event.preventDefault(); state.isPlaying ? pauseTrack() : playTrack(); }
  });
  // highlight "Context" in the nav while the context section is on screen
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(([entry]) => { if (state.activeView === 'home' || state.activeView === 'explore') setNavActive(entry.isIntersecting ? 'explore' : 'home'); }, { threshold: 0.35 }).observe($('exploreContent'));
  }
}
function setNavActive(view) {
  state.activeView = view;
  document.querySelectorAll('.nav-item').forEach((item) => {
    const active = item.dataset.view === view;
    item.classList.toggle('active', active);
    if (active) item.setAttribute('aria-current', 'page'); else item.removeAttribute('aria-current');
  });
}

buildTimeline();
bindEvents();
playback.setVolume(state.volume);
syncVolumeFill();
renderArchiveStats();
renderAll();
updatePlayerUI();
initGlobe();
