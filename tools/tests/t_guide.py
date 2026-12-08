# v47: sample patient (Maria Clara Santos) on first launch and from How to use; the in-app guide screen.
# Usage: python3 t_guide.py <tests folder> <app folder> <out folder>
import sys, os; sys.path.insert(0, sys.argv[1])
from serve import start
from playwright.sync_api import sync_playwright
root, out = sys.argv[2], sys.argv[3]; start(root, 8834); errs=[]
def check(ok, msg):
    if not ok: errs.append(msg)
U='http://127.0.0.1:8834/index.html'
VALID = """()=>{ const s=JSON.parse(localStorage.getItem('psyCaseApp.v1')), rec=Object.values(s.cases).find(c=>c.sample), d=rec.data, bad=[];
  const fields=SCHEMAS.case.sections.flatMap(x=>x.fields), ids=new Set(fields.map(f=>f.id).concat(['genoPtName','genoPtCond']));
  Object.keys(d).forEach(k=>{ if(!ids.has(k)) bad.push('unknown field '+k); });
  fields.forEach(f=>{ const v=d[f.id]; if(v==null) return;
    if(f.t==='checks') v.forEach(x=>{ if(!f.o.includes(x)) bad.push(f.id+': '+x); });
    if(f.t==='radio' && !f.o.includes(v)) bad.push(f.id+': '+v);
    if(f.t==='radios') Object.entries(v).forEach(([k,x])=>{ const p=f.p.find(q=>q[0]===k); if(!p||!p[1].includes(x)) bad.push(f.id+': '+k+'='+x); });
    if(f.t==='parts') Object.keys(v).forEach(k=>{ if(!f.p.includes(k)) bad.push(f.id+': part '+k); });
    if(f.t==='grid') Object.keys(v).forEach(k=>{ const [r,c]=k.split('|'); if(!f.rows.includes(r)||!f.cols.includes(c)) bad.push(f.id+': '+k); });
  });
  (d.family||[]).forEach(m=>{ if(!FAMILY_RELS.some(r=>r.rel===m.rel)) bad.push('family rel '+m.rel); });
  const G=genogramLayout(d); if(!G) bad.push('no genogram'); else { if(G.left.length) bad.push('not drawn: '+G.left.join(', ')); }
  return {bad, n:Object.keys(s.cases).length, sampleAdded:s.last.sampleAdded}; }"""
with sync_playwright() as p:
    b=p.chromium.launch(); cx=b.new_context(viewport={'width':1180,'height':820}, has_touch=True, accept_downloads=True); pg=cx.new_page()
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type=='error' and errs.append(m.text))
    pg.goto(U); pg.wait_for_timeout(500)
    check('Santos, Maria Clara' in pg.inner_text('#main, main') and pg.locator('.tag-sample').count()>=1, 'first launch adds the sample patient, marked Sample')
    r=pg.evaluate(VALID); check(r['n']==1 and not r['bad'], 'sample data matches the form: %s'%r['bad'])
    pg.screenshot(path=os.path.join(out,'sample-home.png'))
    pg.reload(); pg.wait_for_timeout(300); check(pg.evaluate(VALID)['n']==1, 'not added twice')
    # genogram section
    pg.click('[data-open^="sample"]'); pg.wait_for_timeout(300)
    i=pg.evaluate("SCHEMAS.case.sections.findIndex(x=>x.fields.some(f=>f.t==='family'))"); pg.click('#railList [data-sec="%d"]'%i); pg.wait_for_timeout(400)
    svg=pg.locator('#geno svg'); check(svg.count()==1, 'her genogram is drawn')
    t=pg.inner_text('#geno') if svg.count() else ''
    check(all(n in pg.inner_html('#geno') for n in ['Maria Clara','Liza','Gabriel','Rodel']), 'genogram shows the family')
    pg.locator('#geno').screenshot(path=os.path.join(out,'sample-geno.png'))
    # Word export works for her
    pg.click('#export'); pg.wait_for_timeout(300)
    with pg.expect_download(timeout=20000) as dl:
        btn=pg.locator('.sheet button', has_text='Case presentation protocol')
        if btn.count()==0: btn=pg.locator('.sheet [data-layout="protocol"]')
        btn.first.click(); pg.wait_for_timeout(1200)
        sh=pg.locator('.sheet button', has_text='Download')
        if sh.count(): sh.first.click()
        else: pg.locator('.sheet button', has_text='Share').first.click()
    check(dl.value.suggested_filename.endswith('.docx'), 'sample exports as a Word file')
    pg.keyboard.press('Escape'); pg.goto(U); pg.wait_for_timeout(300)
    # guide screen
    pg.click('#guide'); pg.wait_for_timeout(500)
    check(pg.locator('.g-sec').count()==13 and 'How to use PsychInterview' in pg.inner_text('main'), 'guide shows 13 sections')
    check('Figure' not in pg.inner_text('main'), 'no figure references in the in-app guide')
    pg.screenshot(path=os.path.join(out,'guide-top.png'))
    pg.click('.g-toc [data-g="12"]'); pg.wait_for_timeout(1500)
    check(pg.evaluate("document.getElementById('g-12').getBoundingClientRect().top")<200, 'contents link jumps to the section')
    pg.reload(); pg.wait_for_timeout(500); check(pg.locator('.g-sec').count()==13, 'guide reopens after reload (#/guide)')
    pg.click('[data-sm="geno"]'); pg.wait_for_timeout(500)
    check(pg.locator('#geno svg').count()==1, 'See her genogram opens the genogram section')
    # delete her, then add her again from the guide
    pg.goto(U); pg.wait_for_timeout(300); pg.click('[data-del^="sample"]'); pg.click('[data-yes]'); pg.wait_for_selector('.toast button'); pg.evaluate("document.querySelector('.toast').remove()")
    check(pg.evaluate("Object.keys(JSON.parse(localStorage.getItem('psyCaseApp.v1')).cases).length")==0, 'sample deleted')
    check(pg.locator('#emptySample').count()==1, 'empty home offers the sample patient')
    pg.reload(); pg.wait_for_timeout(300); check(pg.evaluate("Object.keys(JSON.parse(localStorage.getItem('psyCaseApp.v1')).cases).length")==0, 'deleted sample does not come back on its own')
    pg.click('#guide'); pg.wait_for_timeout(400); check('Add the sample patient' in pg.inner_text('.g-sample'), 'guide offers to add her again')
    pg.click('[data-sm="0"]'); pg.wait_for_timeout(400); check(pg.evaluate(VALID)['n']==1 and pg.locator('#railList').count()==1, 'Add the sample patient opens her case')
    pg.goto(U+'#/guide'); pg.wait_for_timeout(400); pg.click('.g-sec [data-sm="slides"]'); pg.wait_for_timeout(500)
    check(pg.locator('.sheet').count()==1, 'Try it: slides opens the slides sheet')
    cx.close()
    # existing user (records already saved): no sample on update, even after Delete all
    cx=b.new_context(viewport={'width':1180,'height':820}); pg=cx.new_page(); pg.goto(U); pg.wait_for_timeout(200)
    pg.evaluate("()=>localStorage.setItem('psyCaseApp.v1', JSON.stringify({cases:{a1:{id:'a1',kind:'case',created:1,updated:1,data:{patient:'Old, Record'}}}, last:{}}))")
    pg.reload(); pg.wait_for_timeout(300); check(pg.locator('.tag-sample').count()==0, 'existing users do not get the sample on update')
    pg.evaluate("()=>{const s=JSON.parse(localStorage.getItem('psyCaseApp.v1')); s.cases={}; localStorage.setItem('psyCaseApp.v1',JSON.stringify(s));}")
    pg.reload(); pg.wait_for_timeout(300); check(pg.locator('.tag-sample').count()==0, 'and not after deleting everything')
    # phone width: guide fits
    pg.set_viewport_size({'width':390,'height':844}); pg.goto(U+'#/guide'); pg.wait_for_timeout(400)
    check(pg.evaluate("document.documentElement.scrollWidth<=window.innerWidth"), 'guide does not scroll sideways at 390 px')
print('guide checks done'); print('errors', errs)
