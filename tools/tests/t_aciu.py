# v56: ACIU admission sections, draft orders and reminders, referral messages, pasted write-up, Word round trip, slides left alone.
# Usage: python3 t_aciu.py <tests folder> <app folder> <out folder> [phone|ipad|desktop]      Fictional patients only.
import sys, json, os, zipfile; sys.path.insert(0, sys.argv[1])
from serve import start
from playwright.sync_api import sync_playwright
root, out = sys.argv[2], sys.argv[3]; only=sys.argv[4] if len(sys.argv)>4 else ''; PORT={'phone':8861,'ipad':8862,'desktop':8863}.get(only,8861); start(root, PORT); errs=[]
U=f'http://127.0.0.1:{PORT}/index.html'
def check(ok, msg):
    if not ok: errs.append(msg)
W='''Identifying data
Full name: Ana Halimbawa
Hospital number: 00-1234
Age: 27
Sex: Female
Address: Balanga, Bataan
Educational attainment: College level
Religion: Roman Catholic
Brought by: her sister, Bea Halimbawa
Chief complaint
"Hindi na siya natutulog"
History of present illness
Two weeks PTC, slept two hours a night.

One day PTC, shouted at neighbors.
Past psychiatric history: Bipolar I disorder, one admission in 2024
Past medical history: No known illness
Allergies: Penicillin
Family medical and psychiatric history: Mother with diabetes
Substance use: Denied by the sister
Vital signs and physical examination
BP 130/80, HR 98, RR 20, Temp 36.9, O2 sat 98%
Mental status examination
Irritable, pressured speech.
Assessment: Patient was assessed as a case of Bipolar I disorder, current episode manic
Goals of management
Restore sleep
Part 3. Draft admitting orders
Diet: DAT
'''
CASE="Object.values(JSON.parse(localStorage.getItem('psyCaseApp.v1')).cases).find(c=>c.data.patient==='Ana Halimbawa')"
def overflow(pg,tag):
    w=pg.evaluate("[document.documentElement.scrollWidth, innerWidth, ...[...document.querySelectorAll('.sheet')].map(x=>x.scrollWidth-x.clientWidth)]")
    check(w[0]<=w[1]+1 and all(x<=1 for x in w[2:]), f'{tag}: wider than the screen {w}')
def small(pg,tag):
    r=pg.evaluate("[...document.querySelectorAll('.sheet button,.sheet select')].filter(e=>e.offsetParent && !e.classList.contains('linkbtn') && e.getBoundingClientRect().height<43).map(e=>e.textContent.slice(0,25)+' '+e.getBoundingClientRect().height)")
    check(not r, f'{tag}: small buttons {r}')
def run(p,b,name,w,h,scheme):
    cx=b.new_context(viewport={'width':w,'height':h}, color_scheme=scheme, accept_downloads=True, permissions=['clipboard-read','clipboard-write'])
    pg=cx.new_page(); pg.set_default_timeout(4000); pg.on('pageerror', lambda e: errs.append(name+': '+str(e))); pg.on('console', lambda m: m.type=='error' and errs.append(name+': '+m.text)); pg.on('dialog', lambda d: d.accept())
    pg.add_init_script("addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='.hw-offer{display:none!important}';document.head.appendChild(s)})")   # the first-visit tour offer has its own test
    pg.goto(U); pg.wait_for_timeout(300); pg.screenshot(path=f'{out}/aciu-{name}-home.png', full_page=True); overflow(pg,name+' home')
    pg.click('#newac'); pg.click('[data-paste]'); pg.fill('#acPaste', W); pg.click('#acGo'); pg.wait_for_timeout(500)
    d=pg.evaluate(CASE+'.data')
    for k,v in dict(patient='Ana Halimbawa',mrn='00-1234',acAddress='Balanga, Bataan',cc='Hindi na siya natutulog',allergies='Penicillin',mseNarr='Irritable, pressured speech.',admitImp='Bipolar I disorder, current episode manic').items(): check(d.get(k)==v, f'{name} paste {k}: {d.get(k)!r}')
    check(d.get('vitals',{}).get('BP')=='130/80','paste vitals '+str(d.get('vitals'))); check(not d.get('acLeft'), 'left over: '+str(d.get('acLeft')))
    check('ACIU admission' in pg.locator('#main').inner_text(), name+': opens on the ACIU section')
    pg.wait_for_timeout(5200) if name=='phone' else None
    pg.screenshot(path=f'{out}/aciu-{name}-sec.png', full_page=True); overflow(pg,name+' section')
    pg.get_by_role('button',name='ACIU 2',exact=True).click(); pg.wait_for_timeout(200); 
    # orders
    i=pg.evaluate("[...document.querySelectorAll('#rail [data-sec]')].map(x=>[x.dataset.sec,x.textContent]).find(x=>/Admitting orders/.test(x[1]))[0]")
    pg.evaluate(f"document.querySelector('#rail [data-sec=\"{i}\"]').click()"); pg.wait_for_timeout(200)
    check('pregnancy' in pg.locator('#acChecks').inner_text().lower(), name+': pregnancy reminder'); pg.screenshot(path=f'{out}/aciu-{name}-orders.png', full_page=True); overflow(pg,name+' orders')
    pg.locator('#acChecks [data-oadd]').first.click(); pg.wait_for_timeout(700); check('Pregnancy test' in pg.evaluate(CASE+'.data.ordDx'), name+': one-tap add'); check('includes a pregnancy test' not in (pg.locator('#acChecks').inner_text()), name+': reminder goes away')
    pg.click('#ordCopy'); t=pg.input_value('#csText'); check('ACIU 2' in t and 'Pregnancy test' in t and 'Ana Halimbawa' in t, 'orders text '+t); pg.click('#csCopy'); pg.wait_for_timeout(100); check(pg.evaluate('navigator.clipboard.readText()')==t, name+': orders copied'); overflow(pg,name+' copy sheet'); pg.click('.sheet [data-close]')
    # referral
    pg.evaluate("[...document.querySelectorAll('#rail [data-sec]')].find(x=>/ACIU admission/.test(x.textContent)).click()"); pg.wait_for_timeout(200); pg.click('#main [data-refer]'); pg.wait_for_timeout(200)
    m=pg.input_value('#rfMsg'); check('Ana Halimbawa' in m and 'ACIU 2' in m and 'Bea Halimbawa' in m, 'senior msg: '+m)
    miss=pg.locator('#rfMiss').inner_text(); check('SI' in miss and 'HI' in miss, 'missing: '+miss)
    pg.screenshot(path=f'{out}/aciu-{name}-refer.png'); overflow(pg,name+' refer'); small(pg,name+' refer')
    for t in pg.evaluate("[...document.querySelectorAll('#rfTo option')].map(o=>o.value)"):
        pg.select_option('#rfTo', t); pg.wait_for_timeout(40); m=pg.input_value('#rfMsg'); check('Ana Halimbawa' in m and 'undefined' not in m and 'null' not in m, t+': '+m); overflow(pg,name+' refer '+t); small(pg,name+' '+t)
    pg.select_option('#rfTo','msw'); pg.locator('[data-why]').first.click(); pg.wait_for_timeout(80); why=pg.locator('[data-why]').first.inner_text(); check(why in pg.input_value('#rfMsg'), 'reason chip in message')
    pg.select_option('#rfTo','gms'); pg.wait_for_timeout(60)
    pg.fill('[data-rx="findings"]','No jaundice'); check('No jaundice' in pg.input_value('#rfMsg'),'findings in message')
    pg.screenshot(path=f'{out}/aciu-{name}-gms.png')
    pg.click('#rfCopy'); pg.wait_for_timeout(100); check(pg.evaluate('navigator.clipboard.readText()')==pg.input_value('#rfMsg'),'message copied')
    pg.fill('#rfMsg','My own wording'); pg.wait_for_timeout(700); pg.fill('[data-rx="findings"]','Changed'); check(pg.input_value('#rfMsg')=='My own wording','edited wording kept'); check('changed after' in pg.locator('#rfState').inner_text(),'stale notice')
    pg.click('#rfReset'); pg.wait_for_timeout(100); check('Changed' in pg.input_value('#rfMsg'),'start over')
    pg.select_option('#rfTo','senior'); pg.wait_for_timeout(50); pg.click('[data-miss="si"]'); pg.wait_for_timeout(400); check(pg.locator('.sheet').count()==0 and pg.evaluate("!!document.querySelector('#main [data-f=\"si\"],#main #f-si,#main [data-radios=\"si\"]') || /Suicid/i.test(document.querySelector('#main').textContent)"), 'jump to SI')
    # Word: full and de-identified, reopened
    for mode in ('full','initials'):
        r=pg.evaluate("""async (mode)=>{ const c="""+CASE+"""; const d=mode==='full'?c.data:CaseSlides.deidentify(c.data,mode).d; const s=JSON.stringify(d); return s; }""",mode)
        if mode=='initials':
            for bad in ('Balanga','Bea Halimbawa','Ana Halimbawa'): check(bad not in r, 'deidentified data still has '+bad)
    if name=='desktop':
        fs={}; before=pg.evaluate(CASE+'.data')
        for lay in ('protocol','form'):
            pg.click('#export'); pg.wait_for_timeout(200); pg.click(f'[data-lay="{lay}"]'); pg.wait_for_selector('#wshare')
            with pg.expect_download() as dl: pg.click('#wshare')
            f=fs[lay]=f'{out}/aciu_{lay}.docx'; dl.value.save_as(f); x=zipfile.ZipFile(f).read('word/document.xml').decode()
            has='ACIU admission' in x and 'Admitting orders' in x and 'Pregnancy test' in x; check(has==(lay=='form'), f'{lay} layout: ACIU sections {has}')
            pg.evaluate("document.querySelectorAll('.scrim').forEach(x=>x.remove())")
        s=pg.evaluate("CaseSlides.availableSections("+CASE+".data, SECTIONS).map(x=>x.id||x)"); check('cc' in s, 'slides list '+str(s))
        check('aciu' not in s and 'aciuOrd' not in s, 'slides offer ACIU sections')
        json.dump(before,open(f'{out}/aciu_before.json','w'))
        # plain case is unchanged
        pg.evaluate("localStorage.clear()"); pg.goto(U); pg.reload(); pg.wait_for_timeout(300); pg.click('#new'); pg.wait_for_timeout(300)
        n=pg.evaluate("[...document.querySelectorAll('#rail [data-sec]')].map(x=>x.textContent)"); check(not any('ACIU' in q or 'Admitting orders' in q for q in n), 'ordinary case has no ACIU sections')
        for lay,f in fs.items():
            for strip in ((False,True) if lay=='form' else (False,)):      # strip: only the visible text is left, as after an edit in another program
                g=f
                if strip:
                    g=f.replace('.docx','_plain.docx'); zi=zipfile.ZipFile(f); zo=zipfile.ZipFile(g,'w',zipfile.ZIP_DEFLATED)
                    for n in zi.namelist():
                        if n!='docProps/custom.xml': zo.writestr(n, zi.read(n))
                    zo.close()
                pg.evaluate("localStorage.clear()"); pg.goto('about:blank'); pg.goto(U+'#/records'); pg.wait_for_timeout(300); pg.evaluate("localStorage.clear()"); pg.goto('about:blank'); pg.goto(U+'#/records'); pg.wait_for_timeout(300)
                pg.click('#imp'); pg.set_input_files('#impFile', g); pg.wait_for_selector('[data-close]'); pg.wait_for_timeout(700); pg.screenshot(path=f'{out}/aciu-reopen-{lay}-{strip}.png')
                a=pg.evaluate("Object.values(JSON.parse(localStorage.getItem('psyCaseApp.v1')).cases).filter(c=>c.data.patient==='Ana Halimbawa').map(c=>c.data)")
                if not a: errs.append(f'{lay} {strip}: Word file did not reopen'); continue
                norm=lambda v: [r for r in v if any(r)] if isinstance(v,list) and v and isinstance(v[0],list) else (v or None)
                for k,v in before.items():
                    if norm(a[-1].get(k))!=norm(v) and not (strip and k=='aciu'): errs.append(f'reopen {lay} plain={strip} {k}: {v!r} -> {a[-1].get(k)!r}'[:220])
    cx.close()
with sync_playwright() as p:
    b=p.chromium.launch()
    for a in (('phone',390,844,'light'),('ipad',820,1180,'dark'),('desktop',1440,900,'light')):
        if only and a[0]!=only: continue
        try: run(p,b,*a)
        except Exception as e: errs.append(a[0]+' stopped: '+str(e)[:400])
print('errors', errs)
