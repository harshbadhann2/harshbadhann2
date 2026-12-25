#!/usr/bin/env python3
"""Films the panels in headless Chrome and packs them as looping WebP.
  film.py <out folder> [panel ...]            every panel, or only the named ones
  film.py <out folder> panel@1.5,3 ...        just those seconds, as PNG, to look at
Needs: pip install playwright pillow, and Google Chrome."""
import base64, http.server, io, json, os, pathlib, sys, threading
from PIL import Image
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent/'data'
USES = {'payledger': 'payledger', 'reviews': 'reviews', 'screening': 'screening'}
ALL = ['hero', 'links-1', 'links-2', 'links-3', 'links-4', 'payledger', 'codf', 'reviews', 'screening', 'contact']
SCALE = {'wide': 1.0, 'tall': 1.7}; QUALITY = {'hero': 44}

def data(name):
    return json.loads((DATA/f'{USES.get(name, "profile")}.json').read_text())
def main():
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); want = sys.argv[2:] or ALL
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a): super().__init__(*a, directory=str(HERE))
        def log_message(s, *a): pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Quiet); threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        exe = os.environ.get('CHROME') or next((c for c in ('/usr/bin/google-chrome', '/usr/bin/google-chrome-stable') if os.path.exists(c)), None)
        b = p.chromium.launch(executable_path=exe, args=['--no-sandbox', '--force-color-profile=srgb'])
        for w in want:
            name, _, at = w.partition('@')
            for form, k in SCALE.items():
                pg = b.new_page(); err = []; pg.on('pageerror', lambda e: err.append(str(e))); pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html')
                if err: raise SystemExit(f'{name}: {err}')
                m = pg.evaluate('([n, f, d, k]) => open_(n, f, d, k)', [name, form, data(name), k])
                frame = lambda i: Image.open(io.BytesIO(base64.b64decode(pg.evaluate('i => shot(i)', i).split(',')[1]))).convert('RGB')
                if at:
                    for s in at.split(','): frame(round(float(s)*m['fps'])).save(out/f'{name}-{form}@{s}.png')
                else:
                    F = [frame(i) for i in range(m['n'])]; f = out/f'{name}-{form}.webp'
                    best = None                                                    # flat art often stores smaller lossless than lossy, so try both
                    for how in ({'quality': QUALITY.get(name, 56)}, {'lossless': True, 'quality': 60}):
                        z = io.BytesIO(); F[0].save(z, 'WEBP', save_all=True, append_images=F[1:], duration=round(1000/m['fps']), loop=0, method=4, **how)
                        if os.environ.get('VERBOSE'): print('   ', name, form, how, round(z.tell()/1e6, 2))
                        if best is None or z.tell() < best.tell()*(1.15 if 'lossless' in how else 1): best = z
                    f.write_bytes(best.getvalue())
                    F[0].save(out/f'{name}-{form}-still.webp', quality=90, method=6); print(f.name, m['n'], 'frames', round(f.stat().st_size/1e6, 2), 'MB', flush=True)
                pg.close()
        b.close()
if __name__ == '__main__': main()
