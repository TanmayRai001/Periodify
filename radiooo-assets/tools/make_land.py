#!/usr/bin/env python3
"""
Rasterise land outlines into equirectangular masks (white = land).

  python3 make_land.py                      # uses the built-in simplified outlines
  python3 make_land.py --geojson land.geojson   # uses real data (e.g. Natural Earth 110m land)

Outputs (default ../globe/textures/):
  land_mask_4096.png  4096x2048  8-bit, white = land
  land_mask_2048.png  2048x1024
"""
import argparse, json, os, sys
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from land_data import LAND, WATER

SS = 2  # supersample factor for anti-aliased edges


def to_px(poly, W, H):
    return [((lon + 180.0) / 360.0 * W, (90.0 - lat) / 180.0 * H) for lon, lat in poly]


def polys_from_geojson(path):
    gj = json.load(open(path))
    feats = gj["features"] if gj.get("type") == "FeatureCollection" else [gj]
    out = []
    for f in feats:
        g = f.get("geometry", f)
        if g["type"] == "Polygon":
            out.append(g["coordinates"][0])
        elif g["type"] == "MultiPolygon":
            out.extend(p[0] for p in g["coordinates"])
    return out


def build_mask(W=4096, H=2048, geojson=None):
    w, h = W * SS, H * SS
    img = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(img)
    polys = polys_from_geojson(geojson) if geojson else list(LAND.values())
    for p in polys:
        d.polygon(to_px(p, w, h), fill=255)
    if not geojson:
        for p in WATER.values():
            d.polygon(to_px(p, w, h), fill=0)
    img = img.resize((W, H), Image.LANCZOS)
    return img


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--geojson")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "globe", "textures"))
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    big = build_mask(4096, 2048, a.geojson)
    big.save(os.path.join(a.out, "land_mask_4096.png"), optimize=True)
    big.resize((2048, 1024), Image.LANCZOS).save(os.path.join(a.out, "land_mask_2048.png"), optimize=True)
    print(f"wrote masks to {os.path.abspath(a.out)}")
