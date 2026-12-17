# App Store screenshots from the App Store copy (native/www, so the store wording applies), with the sample patient.
# Usage (from the store folder, after `node build-web.js` in native/): python3 -I ../dt/tools/store_screens.py "$PWD"
# Writes native/store/screenshots/ipad-13 (2064x2752) and iphone-6.9 (1320x2868): 1-home, 2-case, 3-formulation, 4-slides, 5-dark.
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tests'))
from serve import start
from playwright.sync_api import sync_playwright
store = os.path.abspath(sys.argv[1]); www = os.path.join(store, 'native', 'www')
start(www, 8861); U = 'http://127.0.0.1:8861/index.html'
DEV = {'ipad-13': dict(viewport={'width': 1032, 'height': 1376}, device_scale_factor=2, is_mobile=True, has_touch=True),
       'iphone-6.9': dict(viewport={'width': 440, 'height': 956}, device_scale_factor=3, is_mobile=True, has_touch=True)}
STUB = "window.PINative = window.PINative || { stub:true };"
def shots(b, name, opts):
    out = os.path.join(store, 'native', 'store', 'screenshots', name); os.makedirs(out, exist_ok=True)
    for scheme in ('light', 'dark'):
        ctx = b.new_context(color_scheme=scheme, **opts); pg = ctx.new_page(); pg.add_init_script(STUB)
        pg.goto(U); pg.wait_for_timeout(1500)
        cid = pg.evaluate("()=>{ const s=JSON.parse(localStorage.getItem('psyCaseApp.v1')); return Object.values(s.cases).find(c=>c.sample&&c.kind==='case').id }")
        if scheme == 'dark':
            pg.goto(U + '#/r/%s/mse' % cid); pg.reload(); pg.wait_for_timeout(1200); pg.screenshot(path=os.path.join(out, '5-dark.png')); ctx.close(); continue
        pg.goto(U); pg.wait_for_timeout(800); pg.screenshot(path=os.path.join(out, '1-home.png'))
        pg.goto(U + '#/r/%s/hpi' % cid); pg.reload(); pg.wait_for_timeout(1200); pg.screenshot(path=os.path.join(out, '2-case.png'))
        pg.goto(U + '#/r/%s/form' % cid); pg.reload(); pg.wait_for_timeout(1200); pg.screenshot(path=os.path.join(out, '3-formulation.png'))
        pg.click('#pres'); pg.wait_for_timeout(800); pg.screenshot(path=os.path.join(out, '4-slides.png'))
        ctx.close()
with sync_playwright() as p:
    b = p.chromium.launch()
    for name, opts in DEV.items(): shots(b, name, opts)
    b.close()
print('screenshots written')
