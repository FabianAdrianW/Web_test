#!/usr/bin/env python3
"""Zrzuty viewportu w kolejnych pozycjach scrolla (strona z arkuszami sticky): python3 tools/scrollshots.py out_dir [page] [w] [h] [step]"""
import sys, threading, http.server, functools, socketserver
from pathlib import Path
from playwright.sync_api import sync_playwright
R = Path(__file__).resolve().parent.parent
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
page = sys.argv[2] if len(sys.argv) > 2 else ''
W = int(sys.argv[3]) if len(sys.argv) > 3 else 1440; H = int(sys.argv[4]) if len(sys.argv) > 4 else 900
step = int(sys.argv[5]) if len(sys.argv) > 5 else 600
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), functools.partial(Q, directory=str(R / 'site'))); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': W, 'height': H})
    pg.goto(f'http://127.0.0.1:{port}/{page}', wait_until='networkidle'); pg.wait_for_timeout(800)
    total = pg.evaluate('document.documentElement.scrollHeight'); i = 0
    for y in range(0, total, step):
        pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(250)
        pg.screenshot(path=str(out / f'{W}-{i:02d}.png')); i += 1
    b.close()
srv.shutdown(); print(i, 'shots', total)
