import sys, json; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tests'))
from serve import start
from playwright.sync_api import sync_playwright
start(sys.argv[1], 8930); errs=[]
SEED=open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tests', 't_nav.py')).read().split('SEED = """')[1].split('"""')[0]
data=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tests', 'fixtures/case_full.json')))
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1180,'height':820})
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type=='error' and errs.append(m.text))
    U='http://127.0.0.1:8930/index.html'
    pg.goto(U); pg.wait_for_timeout(500); print('first launch samples:', pg.evaluate("Object.keys(JSON.parse(localStorage.getItem('psyCaseApp.v1')).cases).length"))
    pg.evaluate(SEED, data); pg.goto(U+'#/records'); pg.reload(); pg.wait_for_timeout(500)
    print('records list items:', pg.locator('[data-open]').count())
    pg.click('[data-open="c1"]'); pg.wait_for_timeout(400); print('editor open:', pg.locator('#railList').count())
    pg.goto(U+'#/guide'); pg.wait_for_timeout(500); print('guide sections:', pg.locator('.g-sec').count())
    print('errors', errs)
