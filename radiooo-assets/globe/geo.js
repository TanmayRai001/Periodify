// Pure geometry helpers (no three.js dependency, so they can be unit-tested in node).
// Convention: +Y is north, lon 0 / lat 0 faces +Z, east is +X.

export function latLonToXYZ(latDeg, lonDeg, r = 1) {
  const la = (latDeg * Math.PI) / 180, lo = (lonDeg * Math.PI) / 180;
  return [r * Math.cos(la) * Math.sin(lo), r * Math.sin(la), r * Math.cos(la) * Math.cos(lo)];
}

export function xyzToLatLon(x, y, z) {
  const r = Math.hypot(x, y, z) || 1;
  return { lat: (Math.asin(y / r) * 180) / Math.PI, lon: (Math.atan2(x, z) * 180) / Math.PI };
}

// Roughly even points on a sphere (Fibonacci lattice).
export function fibonacciSphere(n) {
  const pts = [], golden = Math.PI * (3 - Math.sqrt(5));
  for (let i = 0; i < n; i++) {
    const y = 1 - (2 * (i + 0.5)) / n, rad = Math.sqrt(1 - y * y), th = golden * i;
    pts.push([Math.cos(th) * rad, y, Math.sin(th) * rad]);
  }
  return pts;
}

// Sample an equirectangular mask (Uint8 luminance, width w, height h) at lat/lon -> 0..1
export function sampleMask(data, w, h, latDeg, lonDeg) {
  const x = Math.min(w - 1, Math.max(0, Math.floor(((lonDeg + 180) / 360) * w)));
  const y = Math.min(h - 1, Math.max(0, Math.floor(((90 - latDeg) / 180) * h)));
  return data[y * w + x] / 255;
}

// Shortest-path interpolation of longitude (for flyTo).
export function lerpAngleDeg(a, b, t) {
  let d = ((b - a + 540) % 360) - 180;
  return a + d * t;
}

export const easeInOutCubic = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
