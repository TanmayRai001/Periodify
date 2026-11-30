import { createAudioController, DEMO_TRACKS } from './audio.js';
import { createGlobe } from './assets/globe/globe.js';
import { feature } from 'https://cdn.jsdelivr.net/npm/topojson-client@3.1.0/+esm';
import { geoContains } from 'https://cdn.jsdelivr.net/npm/d3-geo@3.1.1/+esm';

const COUNTRY_META = {
  'United Kingdom': { short: 'UK', coords: '51.5° N  ·  0.1° W', lat: 51.5, lng: -0.1, palette: ['#be765e', '#4b7070'], overview: 'From pirate radio to post-punk and the restless pulse of the underground, British music in this era kept reinventing the room it was played in.', genres: ['indie pop', 'post-punk', 'electronic'], artists: ['Little Simz', 'Burial', 'Fontaines D.C.'] },
  'United States of America': { display: 'United States', short: 'US', coords: '38.9° N  ·  77.0° W', lat: 38.9, lng: -77, palette: ['#bf805c', '#7d8d78'], overview: 'A century of American sound moves from jazz clubs and jukeboxes to bedroom pop — a sprawling conversation between the local and the loud.', genres: ['hip-hop', 'jazz', 'alternative'], artists: ['Solange', 'Kendrick Lamar', 'Sufjan Stevens'] },
  'United States': { display: 'United States', short: 'US', coords: '38.9° N  ·  77.0° W', lat: 38.9, lng: -77, palette: ['#bf805c', '#7d8d78'], overview: 'A century of American sound moves from jazz clubs and jukeboxes to bedroom pop — a sprawling conversation between the local and the loud.', genres: ['hip-hop', 'jazz', 'alternative'], artists: ['Solange', 'Kendrick Lamar', 'Sufjan Stevens'] },
  'Brazil': { coords: '15.8° S  ·  47.9° W', lat: -15.8, lng: -47.9, palette: ['#b8785a', '#789079'], overview: 'Brazilian music carries a whole landscape in its rhythm: samba, bossa nova, tropicalia, and a thousand local reinventions of the dance floor.', genres: ['MPB', 'samba', 'tropicalia'], artists: ['Milton Nascimento', 'Gal Costa', 'Tim Maia'] },
  'Japan': { coords: '35.7° N  ·  139.7° E', lat: 35.7, lng: 139.7, palette: ['#a96d68', '#6d8190'], overview: 'In Japan, pop became a world of its own — precise, maximal, strange, and deeply attentive to the textures of a changing city.', genres: ['city pop', 'J-pop', 'ambient'], artists: ['Haruomi Hosono', 'Ryuichi Sakamoto', 'Sheena Ringo'] },
  'India': { coords: '28.6° N  ·  77.2° E', lat: 28.6, lng: 77.2, palette: ['#bd835b', '#718777'], overview: 'Indian popular music has always moved between cinema, ceremony, and the street, folding classical lineages into new electric forms.', genres: ['film music', 'indie', 'qawwali'], artists: ['A.R. Rahman', 'Lata Mangeshkar', 'Ritviz'] },
  'France': { coords: '48.9° N  ·  2.3° E', lat: 48.9, lng: 2.3, palette: ['#9d6f64', '#688083'], overview: 'French music is a study in atmosphere: chanson and synth-pop, poetic intimacy and a cool, luminous sense of the future.', genres: ['chanson', 'house', 'indie pop'], artists: ['Air', 'Christine and the Queens', 'Daft Punk'] },
  'Nigeria': { coords: '9.1° N  ·  7.5° E', lat: 9.1, lng: 7.5, palette: ['#ad795b', '#6d8e78'], overview: 'Nigeria’s sound is built for movement. Highlife, afrobeat, and Afropop turn social commentary into rhythm with an unmistakable forward pull.', genres: ['Afrobeat', 'highlife', 'Afropop'], artists: ['Fela Kuti', 'Burna Boy', 'Ebo Taylor'] },
  'South Africa': { coords: '30.6° S  ·  22.9° E', lat: -30.6, lng: 22.9, palette: ['#b17b5b', '#647d78'], overview: 'South African music holds memory and release in the same measure — from township jazz and mbaqanga to the deep, patient pulse of house.', genres: ['amapiano', 'jazz', 'house'], artists: ['Miriam Makeba', 'Hugh Masekela', 'Kabza De Small'] },
  'Mexico': { coords: '19.4° N  ·  99.1° W', lat: 19.4, lng: -99.1, palette: ['#b77b5c', '#75886e'], overview: 'Mexican music carries a vivid dialogue between tradition and reinvention, from the brass of the plaza to the intimate scale of the bedroom.', genres: ['ranchera', 'rock en español', 'cumbia'], artists: ['Chavela Vargas', 'Café Tacvba', 'Natalia Lafourcade'] },
  'Jamaica': { coords: '18.1° N  ·  77.3° W', lat: 18.1, lng: -77.3, palette: ['#c17d55', '#6f8c72'], overview: 'A small island with an outsized echo: ska, reggae, dub, dancehall — each one a new way of making space inside the beat.', genres: ['reggae', 'dub', 'dancehall'], artists: ['Lee “Scratch” Perry', 'Bob Marley', 'Grace Jones'] },
};

const CURRENT_YEAR = new Date().getFullYear();
const CURRENT_DECADE = Math.floor(CURRENT_YEAR / 10) * 10;
const DECADES = Array.from({ length: (CURRENT_DECADE - 1900) / 10 + 1 }, (_, index) => 1900 + index * 10);
const DECADE_CONTEXT = {
  1900: 'The recording era begins to turn fleeting performances into objects that can travel.', 1910: 'Ragtime, early jazz, and the gramophone bring new syncopations into living rooms.', 1920: 'Radio makes music a shared public experience, while jazz begins to travel at speed.', 1930: 'Big bands and the cinema create lush new arrangements through a decade of uncertainty.', 1940: 'Swing, folk, and songs of separation carry memory through a world at war.', 1950: 'The 45 rpm and the teenager reshape the scale, speed, and commerce of popular music.', 1960: 'Studios become instruments; pop, soul, folk, and psychedelia push against the edges.', 1970: 'The decade stretches the groove: disco, punk, dub, and electronic music find new bodies.', 1980: 'Synthesizers and music television turn pop into a bright, visual, global language.', 1990: 'Sampling, rave culture, and independent scenes make the edges of music porous.', 2000: 'The internet changes how music is discovered, shared, and made intimate.', 2010: 'Streaming collapses distance; local scenes speak directly to a global audience.', 2020: 'The present archive is still being written — a polyphony of scenes, rooms, and algorithms.',
};

const state = { country: 'United Kingdom', decade: CURRENT_DECADE, tracks: [], trackIndex: -1, isPlaying: false, audioStatus: 'idle', currentTime: 0, duration: 0, volume: 0.72, activeView: 'home', hoverCountry: '', countriesGeo: [], countryCoords: null, saved: loadSaved(), globeReady: false };
const $ = (id) => document.getElementById(id);
const audio = $('audio');
let earth, selectedFeature;
const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const playback = createAudioController(audio, {
  onChange(snapshot) {
    const previousStatus = state.audioStatus;
    Object.assign(state, { isPlaying: snapshot.isPlaying, audioStatus: snapshot.status, currentTime: snapshot.currentTime, duration: snapshot.duration, volume: snapshot.volume });
    updatePlayerUI();
    if (previousStatus !== snapshot.status) renderTracks();
  },
  onError(error) { showToast(error.message); },
  onEnded() { nextTrack(1); },
});

function loadSaved() { try { const saved = JSON.parse(localStorage.getItem('radiooo-saved') || '[]'); return Array.isArray(saved) ? saved.filter(item => item && typeof item.country === 'string' && /^[-\w\s.]+$/.test(item.country) && Number.isInteger(item.decade) && item.decade >= 1900 && item.decade <= CURRENT_DECADE && typeof item.key === 'string' && typeof item.genres === 'string') : []; } catch { return []; } }
function saveSaved() { try { localStorage.setItem('radiooo-saved', JSON.stringify(state.saved)); } catch { /* private mode */ } }
function metaFor(name = state.country) { if (COUNTRY_META[name]) return COUNTRY_META[name]; const coords = name === state.country && state.countryCoords ? state.countryCoords : { lat: 0, lng: 0, coords: 'location indexed' }; return { display: name, coords: coords.coords, lat: coords.lat, lng: coords.lng, palette: ['#88746a', '#526966'], overview: 'This country is mapped in the Radiooo globe, but its decade-specific editorial notes are still being researched. The archive will grow here without filling gaps with guesses.', genres: ['source review pending'], artists: ['archive contributors pending', 'archive contributors pending', 'archive contributors pending'], archivePending: true }; }
function displayCountry(name = state.country) { return metaFor(name).display || name; }
function formatTime(seconds) { if (!Number.isFinite(seconds) || seconds < 0) return '0:00'; const m = Math.floor(seconds / 60); const s = Math.floor(seconds % 60).toString().padStart(2, '0'); return `${m}:${s}`; }
function showToast(message) { const toast = $('toast'); toast.textContent = message; toast.classList.add('show'); clearTimeout(showToast.timer); showToast.timer = setTimeout(() => toast.classList.remove('show'), 2400); }

function buildTracks() {
  state.tracks = DEMO_TRACKS;
  if (state.trackIndex >= state.tracks.length) state.trackIndex = -1;
}

function renderTimeline() {
  $('selectedDecade').textContent = `${state.decade}s${state.decade === CURRENT_DECADE ? ` · ${CURRENT_YEAR}` : ''}`;
  $('timelineList').innerHTML = DECADES.map((decade) => `<button class="decade-button ${decade === state.decade ? 'active' : ''}" data-decade="${decade}" aria-pressed="${decade === state.decade}">${decade}s</button>`).join('');
  $('timelineList').querySelectorAll('[data-decade]').forEach((button) => button.addEventListener('click', () => selectDecade(Number(button.dataset.decade))));
}

function renderLocation() {
  const meta = metaFor();
  $('chipCountry').textContent = displayCountry(); $('chipCoordinates').textContent = meta.coords;
  $('tracksHeading').textContent = `${displayCountry()} · ${state.decade}s`;
  $('trackCount').textContent = `${String(state.tracks.length).padStart(2, '0')} samples`;
  document.title = `Radiooo — ${displayCountry()} in the ${state.decade}s`;
}

function renderHistory() {
  const meta = metaFor();
  $('historyContent').innerHTML = `<span class="muted-label">${state.decade}s · ${displayCountry()}</span><h2>${displayCountry()}<br /><em>${meta.archivePending ? 'being traced.' : 'in motion.'}</em></h2><p class="history-deck">${meta.overview}</p><div class="history-facts"><div class="fact"><span>genres in focus</span><span>${meta.genres.join(' · ')}</span></div><div class="fact"><span>artists to trace</span><span>${meta.artists.join(' · ')}</span></div></div>`;
  $('sourceLine').innerHTML = meta.archivePending ? `Archive note · editorial entry not yet verified for this place.<br /><br />The globe selection is real; the cultural record is intentionally left open until sourced.` : `Archive note · ${DECADE_CONTEXT[state.decade]}<br /><br />Context references: <a href="https://en.wikipedia.org/wiki/${encodeURIComponent(state.decade + 's_in_music')}" target="_blank" rel="noreferrer">decade in music ↗</a> · <a href="https://www.loc.gov/collections/sound-recordings/" target="_blank" rel="noreferrer">Library of Congress sound archive ↗</a>`;
}

function renderTracks() {
  const status = state.audioStatus === 'buffering' && state.trackIndex === -1 ? 'loading' : state.audioStatus;
  $('trackList').innerHTML = state.tracks.map((track, index) => {
    const selected = index === state.trackIndex;
    const playing = selected && state.isPlaying;
    const year = track.year ? track.year : 'preview';
    return `<button class="track-row ${selected ? 'playing' : ''}" data-track="${index}" aria-label="${playing ? 'Pause' : 'Play'} ${track.title}"><span class="track-index">0${index + 1}</span><span class="track-main"><span class="track-title">${track.title}</span><span class="track-artist">${track.artist}</span></span><span class="track-year">${year}</span><span class="track-play">${playing ? 'Ⅱ' : status === 'loading' && selected ? '…' : '▶'}</span></button>`;
  }).join('');
  $('trackList').querySelectorAll('[data-track]').forEach((button) => button.addEventListener('click', () => { const index = Number(button.dataset.track); if (index === state.trackIndex && state.isPlaying) pauseTrack(); else playTrack(index); }));
}

function renderSavedButton() { const key = `${state.country}-${state.decade}`; const saved = state.saved.some((item) => item.key === key); $('saveDiscovery').textContent = saved ? '♥' : '♡'; $('saveDiscovery').classList.toggle('saved', saved); $('saveDiscovery').setAttribute('aria-label', saved ? 'Remove saved discovery' : 'Save this discovery'); }
function renderAll() { buildTracks(); renderTimeline(); renderLocation(); renderHistory(); renderTracks(); renderSavedButton(); }

function initGlobe() {
  return (async () => {
    try {
      const response = await fetch('https://cdn.jsdelivr.net/npm/world-atlas@2/countries-110m.json');
      if (!response.ok) throw new Error(`Country data request failed (${response.status})`);
      const world = await response.json();
      state.countriesGeo = feature(world, world.objects.countries).features;
      const markers = Object.entries(COUNTRY_META).map(([id, meta]) => ({ id, lat: meta.lat, lon: meta.lng }));
      earth = createGlobe($('globe'), {
        texturePath: './assets/globe/textures/',
        markers,
        initialView: { lat: 24, lon: 8 },
        onReady: () => { state.globeReady = true; $('appStatus').textContent = 'earth online'; },
        onPick: ({ lat, lon }) => {
          const country = state.countriesGeo.find((candidate) => geoContains(candidate, [lon, lat]));
          if (country) selectCountry(country.properties.name, country, false, { lat, lng: lon });
        },
      });
      await earth.ready();
      $('globeWrap').classList.remove('globe-fallback');
      selectCountry(state.country, state.countriesGeo.find((item) => normalizeCountry(item.properties.name) === normalizeCountry(state.country)), true, { lat: metaFor().lat, lng: metaFor().lng });
    } catch (error) {
      $('globeWrap').classList.add('globe-fallback');
      $('globe').innerHTML = '<div class="fallback-earth"><span>earth data<br />unavailable</span></div>';
      $('appStatus').textContent = 'earth unavailable';
      console.warn('Radiooo globe unavailable:', error);
    }
  })();
}

function normalizeCountry(name = '') { return name.toLowerCase().replace(/\s+of\s+america$/, '').replace(/\s+/g, ' ').trim(); }
function matchCountry(name) { if (COUNTRY_META[name]) return name; const normalized = normalizeCountry(name); return Object.keys(COUNTRY_META).find((key) => normalizeCountry(key) === normalized) || null; }
function resetPlaybackForContext() { playback.reset(); state.trackIndex = -1; $('playerTitle').textContent = 'Select a technical preview'; $('playerArtist').textContent = 'SoundHelix demonstration'; }
function selectCountry(name, polygon, initial = false, coords = null) { const matched = matchCountry(name) || name; state.country = matched; selectedFeature = polygon || null; state.countryCoords = COUNTRY_META[matched] ? null : coords; resetPlaybackForContext(); renderAll(); if (earth && coords) earth.flyTo(coords.lat, coords.lng, { duration: reducedMotion ? 0 : 1.2, zoom: 1.08 }); if (earth && COUNTRY_META[matched]) earth.setActiveMarker(matched); if (!initial) showToast(`${displayCountry()} added to your listening map`); }
function selectDecade(decade) { state.decade = decade; resetPlaybackForContext(); renderAll(); showToast(`Now travelling through the ${decade}s`); }

function loadTrack(index) {
  const track = state.tracks[index]; if (!track) return;
  state.trackIndex = index; state.currentTime = 0; state.duration = 0; state.isPlaying = false;
  playback.load(track);
  $('playerTitle').textContent = track.title; $('playerArtist').textContent = `${track.artist} · technical preview`; $('albumArt').style.background = `radial-gradient(circle at 30% 30%, ${metaFor().palette[0]}, ${metaFor().palette[1]} 78%)`;
  renderTracks(); updatePlayerUI();
}
function playTrack(index = state.trackIndex) {
  if (index < 0 || !state.tracks[index]) return showToast('Choose a track from the archive first');
  if (index !== state.trackIndex) loadTrack(index);
  playback.play();
}
function pauseTrack() { playback.pause(); }
function updatePlayerUI() { const hasTrack = state.trackIndex >= 0; $('playButton').innerHTML = `<svg class="ui-icon"><use href="./assets/icons/sprite.svg#${state.isPlaying ? 'pause' : 'play'}"></use></svg>`; $('playButton').setAttribute('aria-label', state.isPlaying ? 'Pause' : 'Play'); $('currentTime').textContent = formatTime(state.currentTime); $('duration').textContent = formatTime(state.duration); $('progress').value = state.duration ? (state.currentTime / state.duration) * 100 : 0; $('player').classList.toggle('has-track', hasTrack); $('player').dataset.status = state.audioStatus; if (!state.globeReady && state.audioStatus === 'idle') $('appStatus').textContent = 'earth loading'; }
function nextTrack(step = 1) { if (!state.tracks.length) return; const next = state.trackIndex < 0 ? 0 : (state.trackIndex + step + state.tracks.length) % state.tracks.length; playTrack(next); }

function openTimeline(open) { const panel = $('timelinePanel'); const isOpen = open ?? panel.hidden; panel.hidden = !isOpen; $('timeToggle').setAttribute('aria-expanded', String(isOpen)); }
function setView(view) {
  state.activeView = view; document.querySelectorAll('.dock-item').forEach((item) => { const active = item.dataset.view === view; item.classList.toggle('active', active); if (active) item.setAttribute('aria-current', 'page'); else item.removeAttribute('aria-current'); });
  $('searchPanel').hidden = view !== 'search'; $('savedPanel').hidden = view !== 'saved'; $('exploreContent').hidden = view === 'saved' || view === 'search';
  if (view === 'search') { $('searchInput').focus(); renderSearch(''); } if (view === 'saved') renderSaved();
}
function renderSaved() { const content = $('savedContent'); if (!state.saved.length) { content.innerHTML = '<p class="saved-content-empty">No discoveries saved yet.<br /><span class="muted-label">When something stays with you, keep it here.</span></p>'; return; } content.innerHTML = `<div class="saved-list">${state.saved.map((item) => `<div class="saved-item"><div><strong>${item.country} · ${item.decade}s</strong><br /><small>${item.genres}</small></div><button data-open-saved="${item.key}">open discovery ↗</button></div>`).join('')}</div>`; content.querySelectorAll('[data-open-saved]').forEach((button) => button.addEventListener('click', () => { const item = state.saved.find((saved) => saved.key === button.dataset.openSaved); if (!item) return; state.country = item.country; state.decade = item.decade; resetPlaybackForContext(); renderAll(); setView('explore'); })); }
function toggleSave() { const key = `${state.country}-${state.decade}`; const index = state.saved.findIndex((item) => item.key === key); if (index >= 0) { state.saved.splice(index, 1); showToast('Discovery removed'); } else { state.saved.push({ key, country: state.country, decade: state.decade, genres: metaFor().genres.join(' · ') }); showToast('Discovery saved for later'); } saveSaved(); renderSavedButton(); }
function renderSearch(query) { const normalized = query.trim().toLowerCase(); const results = []; Object.entries(COUNTRY_META).forEach(([country, meta]) => { if (normalized && (country.toLowerCase().includes(normalized) || meta.artists.join(' ').toLowerCase().includes(normalized) || meta.genres.join(' ').toLowerCase().includes(normalized))) results.push({ type: 'country', label: meta.display || country, sub: meta.genres.join(' · '), country }); }); DECADES.forEach((decade) => { if (String(decade).includes(normalized) && normalized) results.push({ type: 'decade', label: `${decade}s`, sub: DECADE_CONTEXT[decade], decade }); }); $('searchResults').innerHTML = normalized ? (results.length ? results.slice(0, 8).map((result) => `<div class="search-result"><div><button data-search-type="${result.type}" data-search-value="${result.type === 'country' ? result.country : result.decade}">${result.label}</button><br /><span>${result.sub}</span></div><span>open ↗</span></div>`).join('') : '<p class="saved-content-empty">Nothing in this part of the archive yet.</p>') : '<p class="saved-content-empty">Search by a country, artist, genre, or decade.</p>'; $('searchResults').querySelectorAll('[data-search-type]').forEach((button) => button.addEventListener('click', () => { if (button.dataset.searchType === 'country') selectCountry(button.dataset.searchValue); else selectDecade(Number(button.dataset.searchValue)); setView('explore'); })); }

function bindEvents() {
  $('timeToggle').addEventListener('click', () => openTimeline()); $('collapseHistory').addEventListener('click', () => $('historyPanel').classList.toggle('collapsed')); $('homeButton').addEventListener('click', () => { setView('home'); window.scrollTo({ top: 0, behavior: reducedMotion ? 'auto' : 'smooth' }); });
  $('aboutButton').addEventListener('click', () => $('aboutDialog').showModal()); $('closeAbout').addEventListener('click', () => $('aboutDialog').close()); $('aboutDialog').addEventListener('click', (event) => { if (event.target === $('aboutDialog')) $('aboutDialog').close(); });
  document.querySelectorAll('.dock-item').forEach((item) => item.addEventListener('click', () => setView(item.dataset.view))); $('closeSaved').addEventListener('click', () => setView('explore')); $('closeSearch').addEventListener('click', () => setView('explore')); $('searchInput').addEventListener('input', (event) => renderSearch(event.target.value));
  $('saveDiscovery').addEventListener('click', toggleSave); $('playButton').addEventListener('click', () => state.isPlaying ? pauseTrack() : playTrack()); $('previousTrack').addEventListener('click', () => nextTrack(-1)); $('nextTrack').addEventListener('click', () => nextTrack(1)); $('progress').addEventListener('input', (event) => playback.seek(Number(event.target.value) / 100)); $('volume').addEventListener('input', (event) => { state.volume = Number(event.target.value); playback.setVolume(state.volume); });
  document.addEventListener('click', (event) => { if (!$('timelinePanel').hidden && !event.target.closest('.time-selector')) openTimeline(false); });
  document.addEventListener('keydown', (event) => { if (event.key === 'Escape') { openTimeline(false); if ($('aboutDialog').open) $('aboutDialog').close(); if (state.activeView === 'search' || state.activeView === 'saved') setView('explore'); } if (event.key === ' ' && document.activeElement?.tagName !== 'INPUT' && document.activeElement?.tagName !== 'BUTTON') { event.preventDefault(); state.isPlaying ? pauseTrack() : playTrack(); } });
}

bindEvents(); playback.setVolume(state.volume); renderAll(); updatePlayerUI(); initGlobe();
