import sys, json, re; sys.path.insert(0,'/home/claude/dt/tools/tests')
from serve import start
from playwright.sync_api import sync_playwright
T='/home/claude/dt/tools/tests/'
DATA=json.load(open(T+'fixtures/case_full.json'))
src=open(T+'t_opd.py').read()
SEED = re.search(r'SEED = """(.*?)"""', open(T+'t_home.py').read(), re.S).group(1)
SEED = SEED.replace("cases.c2={id:'c2',kind:'case',created:20,updated:20,data:{patient:'Zeta Testcase',mrn:'99-0042'}};","")
U='http://127.0.0.1:8901/index.html'
def BTNS(pg, sel='body'):
    return pg.evaluate(f"Array.from(document.querySelectorAll('{sel} button')).filter(e=>e.offsetParent).map(e=>(e.id||'')+'|'+[...e.attributes].filter(a=>a.name.startsWith('data-')).map(a=>a.name+'='+a.value).join(',')+'|'+e.innerText.replace(/\\s+/g,' ').slice(0,40)).join('\\n')")
RECS=U+'#/records'
def recs(pg):
    pg.goto(RECS); pg.reload(); pg.wait_for_timeout(450)
