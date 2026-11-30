#!/usr/bin/env python3
"""
Procedurally paint the realistic-Earth texture set used by globe.js.

  python3 make_textures.py            -> ../globe/textures/
      earth_day_4096.jpg     albedo: depth-shaded ocean, biome-coloured land, ice caps, baked hillshade
      earth_clouds_2048.png  white cloud cover in the alpha channel
      earth_night_2048.jpg   city lights (black elsewhere)
      earth_spec_2048.png    ocean glint mask (white = water)

No photos or network needed. Land shape comes from land_data.py (coarse), then
coastlines are domain-warped with noise so they read as natural, not polygonal.
If you have a real land GeoJSON, run make_land.py --geojson first and this
script will pick up the better mask automatically.
"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "globe", "textures")
os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, HERE)
from land_data import CITIES

W, H = 4096, 2048
rng = np.random.default_rng(7)


def smooth(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def noise(cells_x, seed, w=W, h=H):
    """Smooth value noise, tileable in longitude. cells_x = feature count around the equator."""
    r = np.random.default_rng(seed)
    cy = max(2, cells_x // 2)
    small = r.standard_normal((cy, cells_x)).astype(np.float32)
    tiled = np.concatenate([small, small, small], axis=1)
    im = Image.fromarray(tiled, mode="F").resize((w * 3, h), Image.BICUBIC)
    return np.asarray(im)[:, w:2 * w]


def fbm(base, octaves, seed, gain=0.5, w=W, h=H):
    total = np.zeros((h, w), np.float32)
    amp, norm = 1.0, 0.0
    for o in range(octaves):
        total += amp * noise(base * 2 ** o, seed + o * 31, w, h)
        norm += amp
        amp *= gain
    return total / norm


lat = np.linspace(90, -90, H, dtype=np.float32)[:, None] * np.ones((1, W), np.float32)
lon = np.linspace(-180, 180, W, dtype=np.float32)[None, :] * np.ones((H, 1), np.float32)

# ---- land mask with natural coastlines ---------------------------------------
mask = np.asarray(Image.open(os.path.join(OUT, "land_mask_4096.png")).convert("L"), np.float32) / 255
mask = ndi.gaussian_filter(mask, 2.2, mode=("nearest", "wrap"))
wx = fbm(40, 4, 101) * 26
wy = fbm(40, 4, 202) * 26
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
warped = ndi.map_coordinates(mask, [np.clip(yy + wy, 0, H - 1), (xx + wx) % W], order=1, mode="wrap")
# extra fine coast roughness
warped = warped + fbm(260, 2, 303) * 0.10
land = smooth(0.47, 0.53, warped)

# ---- terrain fields ------------------------------------------------------------
elev_noise = fbm(14, 6, 11)
ridge = 1 - np.abs(fbm(22, 4, 17))
dist_in = ndi.distance_transform_edt(land > 0.5).astype(np.float32)       # px inland
dist_out = ndi.distance_transform_edt(land < 0.5).astype(np.float32)      # px offshore
inland = np.clip(dist_in / 120.0, 0, 1)
elev = np.clip(0.35 * smooth(0, 1, inland) + 0.45 * (elev_noise * 0.5 + 0.5) * inland + 0.35 * ridge ** 3 * inland, 0, 1) * land

# ---- ocean -----------------------------------------------------------------------
deep = np.array([0x05, 0x14, 0x26], np.float32) / 255
mid = np.array([0x0b, 0x2f, 0x4d], np.float32) / 255
shallow = np.array([0x1f, 0x6d, 0x86], np.float32) / 255
ocean_var = fbm(10, 4, 55) * 0.5 + 0.5
shelf = (np.exp(-dist_out / 22.0) * 0.55)[..., None]
ocean = deep + (mid - deep) * (0.35 + 0.65 * ocean_var)[..., None]
ocean = ocean + (shallow - ocean) * shelf

# ---- land biomes ---------------------------------------------------------------------
alat = np.abs(lat)
moist = fbm(9, 5, 77) * 0.5 + 0.5
# dry belts near 15-35 deg, wet near equator and temperate zone
dry = smooth(10, 20, alat) * (1 - smooth(32, 42, alat))
desert_amt = np.clip(dry * (1.25 - moist * 1.1) + 0.0, 0, 1)
forest_amt = np.clip((1 - smooth(8, 24, alat) * 0.5) * (moist * 1.2) * (1 - desert_amt), 0, 1)
tundra_amt = smooth(52, 66, alat)

c_base = np.array([0x5a, 0x4d, 0x35], np.float32) / 255
c_desert = np.array([0xa6, 0x8a, 0x58], np.float32) / 255
c_forest = np.array([0x2c, 0x45, 0x2e], np.float32) / 255
c_grass = np.array([0x56, 0x62, 0x3a], np.float32) / 255
c_tundra = np.array([0x6e, 0x69, 0x5c], np.float32) / 255
c_rock = np.array([0x7a, 0x6a, 0x55], np.float32) / 255
c_ice = np.array([0xea, 0xf1, 0xf5], np.float32) / 255

lc = c_base + (c_grass - c_base) * (0.5 * moist)[..., None]
lc = lc + (c_forest - lc) * forest_amt[..., None]
lc = lc + (c_desert - lc) * desert_amt[..., None]
lc = lc + (c_tundra - lc) * tundra_amt[..., None]
lc = lc + (c_rock - lc) * (smooth(0.55, 0.9, elev) * 0.8)[..., None]
# mottled variation so land is never flat
lc *= (0.82 + 0.36 * (fbm(60, 4, 91) * 0.5 + 0.5))[..., None]
lc *= (0.93 + 0.14 * (fbm(380, 3, 123) * 0.5 + 0.5))[..., None]

# hillshade baked in (light from north-west)
relief = elev * 14.0 + elev_noise * 1.2 * land + fbm(150, 4, 140) * 1.4 * land * (0.4 + inland)
gy, gx = np.gradient(ndi.gaussian_filter(relief, 0.9))
shade = np.clip(0.5 + (-gx * 0.7 + gy * 0.7) * 1.6, 0, 1)
lc *= (0.72 + 0.56 * shade)[..., None]

# ice: polar caps, Greenland, Antarctica, high peaks
ice = smooth(66, 73, alat + fbm(30, 3, 5) * 6) * land
ice = np.maximum(ice, ((lat < -66) * land).astype(np.float32))
lc = lc + (c_ice - lc) * ice[..., None]

# polar sea ice
sea_ice = smooth(72, 80, alat + fbm(24, 3, 9) * 6) * (1 - land)
ocean = ocean + (np.array([0.72, 0.80, 0.85], np.float32) - ocean) * (sea_ice * 0.55)[..., None]

# coast blend with a thin lighter surf line
coast = np.exp(-(dist_out) / 3.0) * (1 - land)
albedo = ocean * (1 - land[..., None]) + lc * land[..., None]
albedo += (coast * 0.05)[..., None] * np.array([0.5, 0.8, 0.85], np.float32)
albedo = np.clip(albedo, 0, 1)

Image.fromarray((albedo * 255).astype(np.uint8)).save(os.path.join(OUT, "earth_day_4096.jpg"), quality=90, subsampling=0)

# ---- specular mask ------------------------------------------------------------------------
spec = (1 - land) * (1 - sea_ice)
Image.fromarray((np.clip(spec, 0, 1) * 255).astype(np.uint8)).resize((2048, 1024), Image.LANCZOS).save(os.path.join(OUT, "earth_spec_2048.png"), optimize=True)

# ---- clouds --------------------------------------------------------------------------------------
cw, ch = 2048, 1024
base = fbm(11, 7, 1234, gain=0.58, w=cw, h=ch)
swirl = fbm(34, 4, 4321, gain=0.5, w=cw, h=ch)
lat_s = np.linspace(90, -90, ch, dtype=np.float32)[:, None]
# more cloud in the ITCZ and mid-latitude storm tracks, clear subtropics
band = 0.55 * np.exp(-((lat_s - 3) / 12) ** 2) + 0.5 * np.exp(-((np.abs(lat_s) - 52) / 14) ** 2) - 0.2 * np.exp(-((np.abs(lat_s) - 24) / 8) ** 2)
c = base * 0.9 + swirl * 0.35 + band * 1.0
cloud = smooth(0.38, 0.82, c)
cloud = np.clip(cloud * 1.05, 0, 1) ** 1.25
cloud *= (1 - smooth(62, 80, np.abs(lat_s)))
print(f'cloud coverage ~{(cloud > 0.3).mean() * 100:.0f}% (Earth is ~67%, kept sparser so land stays readable)')
rgba = np.zeros((ch, cw, 4), np.uint8)
rgba[..., :3] = 255
rgba[..., 3] = (cloud * 220).astype(np.uint8)
Image.fromarray(rgba, "RGBA").save(os.path.join(OUT, "earth_clouds_2048.png"), optimize=True)

# ---- night lights -------------------------------------------------------------------------------------
BIG = [  # (lat, lon, weight) extra population centres beyond the demo markers
    (40.7, -74, 1.6), (34, -118, 1.2), (41.9, -87.6, 1.0), (19.4, -99.1, 1.3), (-23.5, -46.6, 1.5), (-34.6, -58.4, 1.1),
    (51.5, -0.1, 1.4), (48.9, 2.3, 1.2), (52.5, 13.4, 1.0), (41.9, 12.5, 0.9), (40.4, -3.7, 0.9), (55.7, 37.6, 1.2),
    (30, 31.2, 1.2), (6.5, 3.4, 1.0), (-26.2, 28, 0.9), (35.7, 139.7, 1.8), (37.6, 127, 1.3), (31.2, 121.5, 1.6),
    (39.9, 116.4, 1.4), (23.1, 113.3, 1.4), (22.3, 114.2, 0.9), (19.1, 72.9, 1.4), (28.6, 77.2, 1.5), (22.6, 88.4, 1.1),
    (13.1, 80.3, 0.9), (13.7, 100.5, 1.0), (-6.2, 106.8, 1.3), (14.6, 121, 1.0), (-33.9, 151.2, 0.8), (35.7, 51.4, 1.0),
    (41, 29, 1.1), (24.7, 46.7, 0.8), (33.3, 44.4, 0.7), (-1.3, 36.8, 0.6), (9, 38.7, 0.5),
]
pts = BIG + [(a, b, 0.8) for _, a, b in CITIES]
dens = np.zeros((ch, cw), np.float32)
la2 = np.linspace(90, -90, ch, dtype=np.float32)[:, None]
lo2 = np.linspace(-180, 180, cw, dtype=np.float32)[None, :]
for la, lo, wt in pts:
    dlon = ((lo2 - lo + 180) % 360) - 180
    d2 = ((la2 - la) ** 2 + (dlon * np.cos(np.radians(la))) ** 2)
    dens += wt * np.exp(-d2 / (2 * 3.4 ** 2))
land_s = np.asarray(Image.fromarray((land * 255).astype(np.uint8)).resize((cw, ch), Image.LANCZOS), np.float32) / 255
dens = (dens * 0.9 + 0.06 * fbm(25, 3, 600, w=cw, h=ch).clip(-1, 1) ** 2 + 0.03) * land_s * (1 - smooth(62, 72, np.abs(la2)))
spark = np.random.default_rng(99).random((ch, cw)).astype(np.float32)
lights = smooth(0.35, 0.95, dens) * (spark > (1.0 - np.clip(dens, 0, 1) * 0.55)) + smooth(0.7, 1.6, dens) * 0.55
lights = ndi.gaussian_filter(np.clip(lights, 0, 1), 0.7) * 1.6
warm = np.array([1.0, 0.78, 0.45], np.float32)
night = np.clip(lights, 0, 1)[..., None] * warm
Image.fromarray((np.clip(night, 0, 1) * 255).astype(np.uint8)).save(os.path.join(OUT, "earth_night_2048.jpg"), quality=92, subsampling=0)

print("wrote textures to", os.path.abspath(OUT))
for f in sorted(os.listdir(OUT)):
    print(f"  {f:28s} {os.path.getsize(os.path.join(OUT, f)) / 1024:8.0f} KB")
