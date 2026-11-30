/** Technical playback samples, not recordings associated with a place or era. */
export const DEMO_TRACKS = Object.freeze([1, 8, 13].map((number) => Object.freeze({
  id: `soundhelix-song-${number}`,
  title: `SoundHelix Song ${number}`,
  artist: 'SoundHelix demonstration',
  audio: `https://www.soundhelix.com/examples/mp3/SoundHelix-Song-${number}.mp3`,
  year: null,
  source: 'https://www.soundhelix.com/audio-examples',
  contextAssociation: 'none: technical playback sample, not historical catalogue',
})));

const finiteTime = (value) => Number.isFinite(value) && value >= 0 ? value : 0;

/** Owns one HTMLAudioElement. Callbacks receive a fresh, DOM-independent snapshot. */
export function createAudioController(audio, { onChange, onError, onEnded } = {}) {
  if (!audio || typeof audio.addEventListener !== 'function') throw new TypeError('An audio element is required');

  let track = null;
  let status = 'idle';
  let error = null;
  let generation = 0;
  let disposed = false;
  let wantsPlayback = false;
  const listeners = [];

  const snapshot = () => ({
    track, status, isPlaying: status === 'playing',
    currentTime: track ? finiteTime(audio.currentTime) : 0,
    duration: track ? finiteTime(audio.duration) : 0,
    volume: audio.volume,
    error,
  });
  const notify = () => { if (!disposed) onChange?.(snapshot()); };
  const setStatus = (next) => { status = next; notify(); };
  const listen = (name, handler) => {
    audio.addEventListener(name, handler);
    listeners.push([name, handler]);
  };
  const currentSource = () => !audio.currentSrc || audio.currentSrc === audio.src;
  const fail = (kind, cause) => {
    wantsPlayback = false;
    error = { kind, message: kind === 'not-allowed' ? 'Playback was blocked; press play to try again.'
      : kind === 'unsupported' ? 'This audio format or source is unsupported.'
        : 'Audio could not be loaded due to a network or media error.', cause };
    setStatus('error');
    onError?.(error, snapshot());
  };

  listen('loadstart', () => { if (track && status !== 'error') setStatus('loading'); });
  listen('loadedmetadata', notify);
  listen('durationchange', notify);
  listen('timeupdate', notify);
  listen('volumechange', notify);
  listen('seeking', notify);
  listen('seeked', notify);
  listen('waiting', () => { if (track && wantsPlayback && status !== 'error') setStatus('buffering'); });
  listen('stalled', () => { if (track && wantsPlayback && status !== 'error') setStatus('buffering'); });
  listen('playing', () => { if (track && wantsPlayback && !audio.paused && status !== 'error' && currentSource()) setStatus('playing'); });
  listen('pause', () => { if (track && status !== 'error' && !audio.ended && !wantsPlayback) {
    wantsPlayback = false;
    setStatus('paused');
  } });
  listen('ended', () => { if (track && audio.ended && currentSource() && status !== 'error') {
    wantsPlayback = false;
    setStatus('paused');
    onEnded?.(snapshot());
  } });
  listen('error', () => { if (track && currentSource()) {
    const kind = audio.error?.code === 4 ? 'unsupported' : 'network';
    fail(kind, audio.error);
  } });

  function reset() {
    if (disposed) return;
    generation++;
    wantsPlayback = false;
    track = null;
    status = 'idle';
    error = null;
    audio.pause();
    audio.removeAttribute('src');
    audio.load();
    notify();
  }

  function load(nextTrack) {
    if (disposed) return;
    if (!nextTrack || typeof nextTrack.audio !== 'string' || !nextTrack.audio.trim()) {
      reset();
      throw new TypeError('A track with an audio URL is required');
    }
    reset();
    track = nextTrack;
    status = 'loading';
    audio.src = nextTrack.audio;
    audio.load();
    notify();
  }

  async function play() {
    if (disposed || !track) return;
    const attemptGeneration = generation;
    wantsPlayback = true;
    error = null;
    setStatus(audio.readyState >= 3 ? 'paused' : 'loading');
    try {
      await audio.play();
      // The promise is not proof that sound is playing; only the playing event is.
      if (disposed || attemptGeneration !== generation || !wantsPlayback) return;
    } catch (cause) {
      if (disposed || attemptGeneration !== generation || !wantsPlayback) return;
      fail(cause?.name === 'NotAllowedError' ? 'not-allowed'
        : cause?.name === 'NotSupportedError' ? 'unsupported' : 'network', cause);
    }
  }

  function pause() {
    if (disposed) return;
    generation++;
    wantsPlayback = false;
    audio.pause();
    if (track && status !== 'error') setStatus('paused');
  }

  function seek(fraction) {
    if (disposed || !track || !Number.isFinite(fraction)) return;
    const duration = finiteTime(audio.duration);
    if (!duration) return;
    audio.currentTime = Math.min(1, Math.max(0, fraction)) * duration;
    notify();
  }

  function setVolume(value) {
    if (disposed || !Number.isFinite(value)) return;
    audio.volume = Math.min(1, Math.max(0, value));
    notify();
  }

  function dispose() {
    if (disposed) return;
    reset();
    disposed = true;
    for (const [name, handler] of listeners) audio.removeEventListener(name, handler);
  }

  return { load, play, pause, reset, seek, setVolume, dispose, get snapshot() { return snapshot(); } };
}
