#!/usr/bin/env python3
"""Zrzuty Playwright: python3 tools/shoot.py <out_dir> [page] — serwer http na site/, stany: top, scrolled, hover kafelka, drawer, menu mobilne."""
import sys, threading, http.server, functools, socketserver
from pathlib import Path
from playwright.sync_api import sync_playwright

R = Path(__file__).resolve().parent.parent
out = Path(sys.argv[1] if len(sys.argv) > 1 else R / 'design/screens'); out.mkdir(parents=True, exist_ok=True)
page_path = sys.argv[2] if len(sys.argv) > 2 else ''
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = socketserver.ThreadingTCPServer(('127.0.0.1', 0), functools.partial(Q, directory=str(R / 'site'))); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{port}/{page_path}'
errors = []
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h, tag in [(1440, 900, 'd'), (375, 812, 'm')]:
        ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1)
        pg = ctx.new_page(); pg.on('console', lambda m: m.type == 'error' and errors.append(m.text)); pg.on('pageerror', lambda e: errors.append(str(e)))
        pg.on('response', lambda r: r.status >= 400 and errors.append(f'{r.status} {r.url}'))
        pg.goto(URL, wait_until='networkidle'); pg.wait_for_timeout(1600)
        pg.screenshot(path=str(out / f'{tag}-01-top.png'))
        if 'zamow' in page_path:
            pg.screenshot(path=str(out / f'{tag}-full.png'), full_page=True); ctx.close(); continue
        pg.wait_for_timeout(1800); pg.mouse.wheel(0, 700); pg.wait_for_timeout(700)
        pg.mouse.wheel(0, -200); pg.wait_for_timeout(700)
        pg.screenshot(path=str(out / f'{tag}-02-scrolled.png'))
        pg.evaluate("document.getElementById('oferta').scrollIntoView()"); pg.wait_for_timeout(1400)
        if tag == 'd':
            pg.wait_for_timeout(300)
        pg.screenshot(path=str(out / f'{tag}-03-offer.png'))
        pg.locator('[data-offer]').first.click(); pg.wait_for_timeout(900)
        pg.screenshot(path=str(out / f'{tag}-04-drawer.png'))
        pg.keyboard.press('Escape'); pg.wait_for_timeout(600)
        if tag == 'm':
            pg.evaluate('scrollTo(0,0)'); pg.wait_for_timeout(500)
            pg.locator('.burger').click(); pg.wait_for_timeout(700)
            pg.screenshot(path=str(out / f'{tag}-05-menu.png'))
            pg.keyboard.press('Escape'); pg.wait_for_timeout(500)
        # pełna strona po przewinięciu (reveal)
        hgt = pg.evaluate('document.body.scrollHeight')
        for y in range(0, hgt, 500): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(120)
        pg.wait_for_timeout(1200)
        pg.screenshot(path=str(out / f'{tag}-full.png'), full_page=True)
        ctx.close()
    b.close()
srv.shutdown()
print('errors:', errors[:20])
