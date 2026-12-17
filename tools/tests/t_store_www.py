# App Store copy (native/www, made by native/build-web.js): the wording rule (no other apps, stores, platforms or the
# website), How to use loads (guide.js is bundled), and the renamed buttons work. Store branch only.
# Usage: python3 t_store_www.py <tests folder> <store folder>
import sys, os, re, subprocess; sys.path.insert(0, sys.argv[1])
from serve import start
from playwright.sync_api import sync_playwright
store = os.path.abspath(sys.argv[2]); errs = []
def check(ok, msg):
    if not ok: errs.append(msg)
r = subprocess.run(['node', 'build-web.js'], cwd=os.path.join(store, 'native'), capture_output=True, text=True)
print(r.stdout.strip()); check(r.returncode == 0, 'build-web.js failed: ' + r.stderr.strip()[:600])
www = os.path.join(store, 'native', 'www')
check(os.path.exists(os.path.join(www, 'guide.js')), 'guide.js not in www')
BAD = re.compile(r'Google|Play Store|Android|\bWindows\b|Chrome|\bEdge\b|Claude|Genogram app|Study Companion|DSM app|github\.io|Start menu|Microsoft|MMWGH|Mariveles|Makati|Department of Health')
start(www, 8851); U = 'http://127.0.0.1:8851/index.html'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1024, 'height': 1366}); pe = []
    pg.on('pageerror', lambda e: pe.append(str(e)))
    # the App Store app runs with PINative; a light stand-in hides the website-only parts the same way
    pg.add_init_script("window.PINative = window.PINative || { stub:true, sub:{ active:()=>true, allowed:()=>true } };")
    pg.goto(U); pg.wait_for_timeout(1200)
    for route in ['#/news', '#/guide']:
        pg.goto(U + route); pg.wait_for_timeout(700)
        if route == '#/guide':
            for a in pg.query_selector_all('.g-toc a'):
                a.click(); pg.wait_for_timeout(120)
                t = pg.inner_text('body'); m = BAD.search(t)
                check(not m, 'guide chapter shows "%s"' % (m and m.group(0)))
            check('Installing the app' in pg.inner_text('body'), 'guide: install chapter title')
            check(pg.query_selector('.g-pdf') is None, 'guide: online PDF link still shown')
        t = pg.inner_text('body'); m = BAD.search(t)
        check(not m, route + ' shows "%s"' % (m and m.group(0)))
    pg.goto(U + '#/news'); pg.wait_for_timeout(500)
    check('Genogram files' in pg.inner_text('body'), "What's new: renamed genogram entry not shown")
    pg.goto(U); pg.wait_for_timeout(600)
    pg.click('#newop'); pg.wait_for_timeout(200)
    check(pg.inner_text('[data-cj]') == 'Import case JSON', 'OPD: import button label')
    pg.click('[data-cj]'); pg.wait_for_timeout(200)
    t = pg.inner_text('.sheet'); check('Import a case JSON' in t and not BAD.search(t), 'OPD: import sheet wording')
    # no hospital's name, logos or letterhead built in (owner's choice 2026-12-17)
    pg.goto(U); pg.wait_for_timeout(500); pg.click('#newmc'); pg.wait_for_timeout(300); pg.click('.sheet [data-blank]'); pg.wait_for_timeout(500)
    t = pg.inner_text('body'); m = BAD.search(t); check(not m, 'medical certificate shows "%s"' % (m and m.group(0)))
    check('My own logo' in t and 'Header image' in t, 'medical certificate: logo choices missing')
    pg.goto(U + '#/records'); pg.reload(); pg.wait_for_timeout(700)
    if pg.query_selector('#lhEdit'):
        pg.click('#lhEdit'); pg.wait_for_timeout(300)
        check(pg.query_selector('#lhMM') is None, 'letterhead: hospital letterhead button still there')
        t = pg.inner_text('.sheet'); check(not BAD.search(t), 'letterhead sheet wording')
    else: check(False, 'records: letterhead button not found')
    check(not pe, 'page errors: ' + '; '.join(pe[:3]))
    b.close()
print('errors', errs)
