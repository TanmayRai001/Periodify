// Periodify — the opening threshold.
// Maps the scroll position through the runway (0 → 1) onto the opening scene: the headline leaves, the
// photograph pushes in until the record label sits where the globe is, and the app opens through it.
// Plain scroll, no locking: everything is a pure function of scrollY, so it reverses exactly.
// Imports nothing, so it runs before app.js and its globe dependencies arrive.

const threshold = document.getElementById('threshold');

if (threshold) {
  const intro = document.getElementById('intro');
  const runway = document.getElementById('thresholdRunway');
  const image = document.getElementById('introImage');
  const hero = threshold.querySelector('.hero');
  const globeWrap = document.getElementById('globeWrap');
  const topbar = document.getElementById('topbar');
  const player = document.getElementById('player');
  const cue = document.getElementById('introCue');
  const motionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');

  // the source photograph and the centre of its record label, as fractions of the frame
  const PHOTO = { w: 1456, h: 816, labelX: 0.216, labelY: 0.46 };

  const clamp01 = (v) => (v < 0 ? 0 : v > 1 ? 1 : v);
  const span = (p, from, to) => clamp01((p - from) / (to - from));
  const easeOut = (t) => 1 - Math.pow(1 - t, 3);
  const easeInOut = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);

  let runwayLength = 1;
  let maxRadius = 1;
  let reduced = motionQuery.matches;
  let lastP = -1;
  let ticking = false;
  let open = null;
  let globeVisible = null;
  let autoScroll = 0;

  const api = { appTop: () => runwayLength, globeVisible: true };
  window.periodifyThreshold = api;

  function measure() {
    runwayLength = Math.max(1, runway.offsetHeight);
    const media = image.parentElement;
    const boxW = media.clientWidth, boxH = media.clientHeight;
    const vw = intro.clientWidth, vh = intro.clientHeight;

    // where object-fit: cover puts the label inside the image box
    const [posX, posY] = getComputedStyle(image).objectPosition.split(' ').map((v) => parseFloat(v) / 100);
    const scale = Math.max(boxW / PHOTO.w, boxH / PHOTO.h);
    const w = PHOTO.w * scale, h = PHOTO.h * scale;
    const lx = (boxW - w) * (Number.isFinite(posX) ? posX : 0.5) + PHOTO.labelX * w;
    const ly = (boxH - h) * (Number.isFinite(posY) ? posY : 0.5) + PHOTO.labelY * h;

    // the globe's centre in the pinned frame (the hero sits at the top of the viewport for the whole runway)
    const g = globeWrap.getBoundingClientRect(), frame = hero.getBoundingClientRect();
    const gx = g.left - frame.left + g.width / 2;
    const gy = g.top - frame.top + g.height / 2;
    let dx = gx - (media.offsetLeft + lx);
    let dy = gy - (media.offsetTop + ly);

    // push in far enough that no edge of the photograph slides into view on the way to the globe.
    // Past the zoom cap (the photograph is only 1456px wide), the label stops short of the globe instead:
    // at that size the globe still opens well inside it.
    const needs = [1.7];
    if (lx > 1) needs.push((lx + dx) / lx);
    if (boxW - lx > 1) needs.push((boxW - lx - dx) / (boxW - lx));
    if (ly > 1) needs.push((ly + dy) / ly);
    if (boxH - ly > 1) needs.push((boxH - ly - dy) / (boxH - ly));
    const finalScale = Math.min(3, Math.max(...needs) * 1.03);
    const room = finalScale - 1;
    dx = Math.min(lx * room, Math.max(-(boxW - lx) * room, dx));
    dy = Math.min(ly * room, Math.max(-(boxH - ly) * room, dy));

    maxRadius = Math.hypot(Math.max(gx, vw - gx), Math.max(gy, vh - gy)) + 4;
    const s = threshold.style;
    s.setProperty('--ox', `${lx.toFixed(1)}px`);
    s.setProperty('--oy', `${ly.toFixed(1)}px`);
    s.setProperty('--dx', `${dx.toFixed(1)}px`);
    s.setProperty('--dy', `${dy.toFixed(1)}px`);
    s.setProperty('--zs', (finalScale - 1.04).toFixed(3));
    s.setProperty('--gx', `${gx.toFixed(1)}px`);
    s.setProperty('--gy', `${gy.toFixed(1)}px`);
    lastP = -1;
    render();
  }

  function render() {
    ticking = false;
    const p = clamp01(window.scrollY / runwayLength);
    if (p !== lastP) {
      lastP = p;
      const iris = easeInOut(span(p, 0.3, 1));
      const chrome = easeOut(span(p, 0.55, 1));
      const s = threshold.style;
      s.setProperty('--a', easeOut(span(p, 0, 0.42)).toFixed(4));
      s.setProperty('--c', span(p, 0, 0.16).toFixed(4));
      s.setProperty('--z', easeInOut(span(p, 0, 0.92)).toFixed(4));
      s.setProperty('--r', `${(iris * maxRadius).toFixed(1)}px`);
      s.setProperty('--ring', (span(p, 0.3, 0.38) * (1 - span(p, 0.6, 0.88))).toFixed(3));
      s.setProperty('--fade', easeOut(span(p, 0.15, 0.9)).toFixed(4));
      topbar.style.setProperty('--n', chrome.toFixed(4));
      player.style.setProperty('--n', chrome.toFixed(4));
      intro.classList.toggle('is-leaving', p > 0.12);

      const nowOpen = p >= 1;
      if (nowOpen !== open) {
        open = nowOpen;
        hero.classList.toggle('is-open', open);
        intro.classList.toggle('is-past', open);
      }
      // the globe is hidden behind the record until the aperture starts; app.js pauses its render loop meanwhile
      const visible = reduced ? p > 0.1 : p > 0.28;
      if (visible !== globeVisible) {
        globeVisible = visible;
        api.globeVisible = visible;
        document.dispatchEvent(new CustomEvent('periodify:globe-visibility', { detail: { visible } }));
      }
    }
    topbar.classList.toggle('is-solid', window.scrollY > runwayLength + 8);
  }

  function schedule() {
    if (!ticking) { ticking = true; requestAnimationFrame(render); }
  }

  // "Scroll to discover": an eased glide through the runway that any wheel, touch or key cancels
  function glideIn() {
    const target = runwayLength;
    if (reduced) { window.scrollTo({ top: target, behavior: 'instant' }); return; }
    const from = window.scrollY, distance = target - from, duration = 1500;
    if (Math.abs(distance) < 2) return;
    const start = performance.now();
    cancelAnimationFrame(autoScroll);
    const step = (now) => {
      const t = Math.min(1, (now - start) / duration);
      window.scrollTo({ top: from + distance * easeInOut(t), behavior: 'instant' });
      autoScroll = t < 1 ? requestAnimationFrame(step) : 0;
    };
    autoScroll = requestAnimationFrame(step);
  }
  const stopGlide = () => { if (autoScroll) { cancelAnimationFrame(autoScroll); autoScroll = 0; } };
  ['wheel', 'touchstart', 'keydown', 'pointerdown'].forEach((type) => window.addEventListener(type, stopGlide, { passive: true }));
  cue.addEventListener('click', (event) => { event.stopPropagation(); glideIn(); });
  cue.addEventListener('pointerdown', (event) => event.stopPropagation());

  // keyboard users who tab into the app from the opening land in it, not behind the record
  hero.addEventListener('focusin', () => { if (lastP < 1) window.scrollTo({ top: runwayLength, behavior: 'instant' }); });

  function setReduced() { reduced = motionQuery.matches; threshold.classList.toggle('is-reduced', reduced); measure(); }
  motionQuery.addEventListener?.('change', setReduced);
  threshold.classList.toggle('is-reduced', reduced);

  window.addEventListener('scroll', schedule, { passive: true });
  window.addEventListener('resize', measure);
  if ('ResizeObserver' in window) new ResizeObserver(() => measure()).observe(hero);
  document.fonts?.ready.then(measure);
  measure();
}
