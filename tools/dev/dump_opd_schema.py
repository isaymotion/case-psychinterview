import sys, json; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tests'))
from serve import start
from playwright.sync_api import sync_playwright
start(sys.argv[1], 8912)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.goto('http://127.0.0.1:8912/index.html'); pg.wait_for_timeout(400)
    out=pg.evaluate("""()=>SCHEMAS.op.sections.map(s=>({id:s.id,num:s.num,title:s.title,f:s.fields.filter(f=>!f.legacy).map(f=>({id:f.id,t:f.t,o:f.o,p:f.p,cols:f.cols,label:f.label,show:f.show?String(f.show):undefined}))}))""")
    for s in out:
        print('##',s['num'],s['id'],s['title'])
        for f in s['f']: print('  ',f['id'],f['t'],json.dumps(f.get('o') or f.get('p') or f.get('cols') or '',ensure_ascii=False)[:250], (f.get('show') or '')[:80])
