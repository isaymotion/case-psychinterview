import sys, json; import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tests'))
from serve import start
from playwright.sync_api import sync_playwright
start(sys.argv[1], 8911)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.goto('http://127.0.0.1:8911/index.html'); pg.wait_for_timeout(400)
    out0=pg.evaluate("""()=>{const g=id=>SCHEMAS.case.sections.flatMap(s=>s.fields).find(f=>f.id===id); return ["phq9","gad7","si","hi","orient","attention","memory","exec","riskForm","assoc","vitals","obGP","bps"].map(id=>{const f=g(id); return [id, JSON.stringify(f).slice(0,700)]})}"""); print("\n".join(a+" "+b for a,b in out0)); out=pg.evaluate("""()=>SCHEMAS.case.sections.map(s=>({id:s.id,num:s.num,title:s.title,f:s.fields.filter(f=>!f.legacy).map(f=>({id:f.id,t:f.t,o:f.o,rows:f.rows,cols:f.cols,label:f.label,items:f.items?f.items.length:undefined, scale:f.scale}))}))""")
    json.dump(out, open(sys.argv[2],'w'), ensure_ascii=False)
