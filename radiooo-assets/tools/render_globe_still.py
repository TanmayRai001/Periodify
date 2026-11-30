#!/usr/bin/env python3
"""
Render the real three.js globe to transparent PNG stills (headless Chromium + SwiftShader).

  python3 render_globe_still.py                 -> ../globe/stills/globe_*.png  (4 angles, 2000x2000)
  python3 render_globe_still.py --size 3000 --views "europe-africa:20,10;asia:25,100"

Output has a transparent background (drop it on any page), no markers, no grid lines.
"""
import argparse, http.server, os, socketserver, threading
from playwright.sync_api import sync_playwright

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
STILL_HTML = """<!doctype html><meta charset=utf-8>
<script type=importmap>{"imports":{"three":"./vendor/three.module.js"}}</script>
<style>html,body{margin:0;background:transparent}#g{position:fixed;inset:0}</style>
<div id=g></div>
<script type=module>
import { createGlobe } from './globe.js';
const q = new URLSearchParams(location.search);
window.__g = createGlobe(document.getElementById('g'), {
  autoRotate:false, graticule:false, markers:[], maxPixelRatio:1,
  initialView:{lat:+q.get('lat'), lon:+q.get('lon')},
});
window.__g.zoomTo(1.2);
</script>"""

DEFAULT_VIEWS = "europe-africa:20,10;americas:12,-72;asia-pacific:22,115;atlantic-south:-12,-30"


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=os.path.join(ROOT, "globe"), **k)
    def log_message(self, *a): pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--size", type=int, default=2000)
    ap.add_argument("--views", default=DEFAULT_VIEWS)
    a = ap.parse_args()
    out = os.path.join(ROOT, "globe", "stills"); os.makedirs(out, exist_ok=True)
    page = os.path.join(ROOT, "globe", "_still.html")
    open(page, "w").write(STILL_HTML)
    srv = socketserver.TCPServer(("127.0.0.1", 0), H); port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--use-gl=angle"])
            for v in a.views.split(";"):
                name, ll = v.split(":"); lat, lon = ll.split(",")
                pg = b.new_page(viewport={"width": a.size, "height": a.size}, device_scale_factor=1)
                errs = []
                pg.on("pageerror", lambda e: errs.append(str(e)))
                pg.goto(f"http://127.0.0.1:{port}/_still.html?lat={lat}&lon={lon}")
                pg.wait_for_selector("#g[data-ready='true']", timeout=90000)
                pg.wait_for_timeout(2500)  # let zoom ease finish
                path = os.path.join(out, f"globe_{name}.png")
                pg.screenshot(path=path, omit_background=True)
                print("wrote", os.path.abspath(path), "errors:", errs or "none")
                pg.close()
            b.close()
    finally:
        srv.shutdown(); os.remove(page)

if __name__ == "__main__":
    main()
