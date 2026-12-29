# v57: referral messages from the home tile, a progress note and an OPD note; medicine and laboratory reminders; ACIU sections added to a saved case.
# Usage: python3 t_refer.py <tests folder> <app folder> <out folder>      Fictional patients only.
import sys; sys.path.insert(0, sys.argv[1])
from serve import start
from playwright.sync_api import sync_playwright
root, out = sys.argv[2], sys.argv[3]; start(root, 8864); errs=[]; U='http://127.0.0.1:8864/index.html'
def check(ok,m):
    if not ok: errs.append(m)
SEED="""()=>{const n=Date.now(), S={cases:{
 c:{id:'c',kind:'case',created:n,updated:n,data:{patient:'Halimbawa, Ana',agesex:'27/F',mrn:'00-1',hosp:'2024',meds:[['Lithium carbonate','450 mg','','',''],['Valproic acid','500 mg','','','']],labPanels:{renal:[['Creatinine','200','62-133']],lft:[['SGPT','120','0-40']],lytes:[['Potassium','3.0','3.5-5.5']]}}},
 p:{id:'p',kind:'pn',created:n,updated:n-1,data:{patient:'Halimbawa, Ben <b>',agesex:'40/M',primaryDx:'Schizophrenia',si:{SI:'Denied'},hi:{HI:'Denied'},admitDate:'Dec 20, 2026',meds:[['Risperidone','4 mg','','','']],changes:'Slept 6 hours\\nIncreased risperidone to 4 mg\\nReferred to GMS'}},
 o:{id:'o',kind:'op',created:n,updated:n-2,data:{patient:'Halimbawa, Caloy',agesex:'30/M'}}},last:{}}; localStorage.setItem('psyCaseApp.v1',JSON.stringify(S))}"""
with sync_playwright() as p:
    b=p.chromium.launch(); cx=b.new_context(viewport={'width':1180,'height':820}); pg=cx.new_page(); pg.set_default_timeout(5000)
    pg.on('pageerror',lambda e:errs.append(str(e))); pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    pg.goto(U); pg.wait_for_timeout(300); pg.evaluate(SEED); pg.reload(); pg.wait_for_timeout(300)
    for i,name in (('p','Halimbawa, Ben <b>'),('o','Halimbawa, Caloy')):
        pg.goto(U); pg.wait_for_timeout(200); pg.click('#newrf'); pg.click(f'[data-src="{i}"]'); pg.wait_for_timeout(200)
        v=pg.evaluate("[...document.querySelectorAll('#rfTo option')].map(o=>o.value)"); check('senior' not in v and 'gms' in v, i+' targets '+str(v))
        for t in v:
            pg.select_option('#rfTo',t); m=pg.input_value('#rfMsg'); check(name in m and 'undefined' not in m, i+t+m)
            if i=='p' and t=='reassess': check('Increased risperidone to 4 mg' in m and 'Slept' not in m and 'GMS' not in m, 'reassess changes '+m)
        pg.click('.sheet [data-close]')
    pg.goto(U+'#/r/c'); pg.wait_for_timeout(300); pg.click('#railList [data-sec="0"]'); pg.click('#aciuAdd'); pg.wait_for_timeout(300); check('ACIU admission' in pg.locator('.sec-head h2').inner_text(),'sections added')
    pg.evaluate("[...document.querySelectorAll('#railList [data-sec]')].find(x=>/Admitting orders/.test(x.textContent)).click()"); pg.wait_for_timeout(200)
    t=pg.locator('#acChecks').inner_text(); print(t.replace('Add\n',''))
    for w in ('lithium assay','hydration','Previously admitted'): check(w in t,'reminder '+w)
    print(pg.evaluate("labsDone(JSON.parse(localStorage.getItem('psyCaseApp.v1')).cases.c.data).flatMap(p=>p.rows)"))
    pg.click('#refer'); pg.select_option('#rfTo','gms'); pg.click('[data-use]'); m=pg.input_value('#rfMsg'); print(m); check('transaminitis' in m and '120' in m,'lab hint used'); pg.click('.sheet [data-close]')
    pg.goto(U+'#/guide'); pg.wait_for_timeout(500); check('Admit to the ACIU and refer' in pg.inner_text('main'),'tour topic listed')
    n=pg.evaluate("HOWTO.topics.find(t=>t.id==='aciu').tour.length"); pg.locator('.hw-topic',has_text='Admit to the ACIU').get_by_text('Show me').first.evaluate('e=>e.click()'); pg.wait_for_timeout(1200); pg.screenshot(path=out+'/refer-tour.png'); check('Admit to the ACIU' in pg.inner_text('body'),'tour runs')
print('errors',errs)
