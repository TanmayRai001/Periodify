#!/usr/bin/env python3
"""Headless-Chromium smoke test for globe/index.html. Saves screenshots into ../preview/.

  python3 test_globe.py [--w 1440 --h 900]
Fails (exit 1) on any console error / page error / texture failure.
"""
import argparse, http.server, os, socketserver, sys, threading, time
from playwright.sync_api import sync_playwright

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PREVIEW = os.path.join(ROOT, "preview")
os.makedirs(PREVIEW, exist_ok=True)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=os.path.join(ROOT, "globe"), **k)
    def log_message(self, *a): pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--w", type=int, default=1440)
    ap.add_argument("--h", type=int, default=900)
    ap.add_argument("--tag", default="")
    a = ap.parse_args()

    srv = socketserver.TCPServer(("127.0.0.1", 0), Quiet)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()

    errors = []
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--use-gl=angle"])
        pg = b.new_page(viewport={"width": a.w, "height": a.h}, device_scale_factor=1)
        pg.on("console", lambda m: errors.append(f"console.{m.type}: {m.text}") if m.type in ("error", "warning") else None)
        pg.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))
        pg.goto(f"http://127.0.0.1:{port}/index.html")
        try:
            pg.wait_for_selector("#globe[data-ready='true']", timeout=60000)
        except Exception:
            err = pg.get_attribute("#globe", "data-error")
            errors.append(f"never became ready; data-error={err}")
        time.sleep(1.5)
        pg.screenshot(path=os.path.join(PREVIEW, f"globe_default{a.tag}.png"))
        if not errors:
            pg.evaluate("window.__globe.flyTo(35.7, 139.7, {duration:0.05})"); time.sleep(0.8)
            pg.screenshot(path=os.path.join(PREVIEW, f"globe_tokyo{a.tag}.png"))
            pg.evaluate("window.__globe.flyTo(51.5, -0.1, {duration:0.05})"); time.sleep(0.8)
            pg.screenshot(path=os.path.join(PREVIEW, f"globe_london{a.tag}.png"))
            view = pg.evaluate("window.__globe.getView()")
            print("facing after flyTo London:", view)
        b.close()
    srv.shutdown()
    if errors:
        print("\n".join(errors)); sys.exit(1)
    print("OK — no console errors. Screenshots in", os.path.abspath(PREVIEW))


if __name__ == "__main__":
    main()
