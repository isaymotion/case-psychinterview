# v47: sample patient (Maria Clara Santos) on first launch and from How to use; the in-app guide screen.
# Usage: python3 t_guide.py <tests folder> <app folder> <out folder>
import sys, os; sys.path.insert(0, sys.argv[1])
from serve import start
from playwright.sync_api import sync_playwright
root, out = sys.argv[2], sys.argv[3]; start(root, 8834); errs=[]
def check(ok, msg):
    if not ok: errs.append(msg)
U='http://127.0.0.1:8834/index.html'
VALID = """()=>{ const s=JSON.parse(localStorage.getItem('psyCaseApp.v1')), rec=Object.values(s.cases).find(c=>c.sample && c.kind==='case'), d=rec.data, bad=[];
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
  const opf=SCHEMAS.op.sections.flatMap(x=>x.fields), opids=new Set(opf.map(f=>f.id));
  const vs=Object.values(s.cases).filter(c=>c.sample && c.kind==='op');
  vs.forEach(v=>{ const e=v.data; Object.keys(e).forEach(k=>{ if(!opids.has(k)) bad.push('OPD unknown field '+k); });
    opf.forEach(f=>{ const x=e[f.id]; if(x==null) return;
      if(f.t==='radio' && !f.o.includes(x)) bad.push('OPD '+f.id+': '+x);
      if(f.t==='radios') Object.entries(x).forEach(([k,y])=>{ const q=f.p.find(r=>r[0]===k); if(!q||!q[1].includes(y)) bad.push('OPD '+f.id+': '+k+'='+y); });
      if(f.t==='parts') Object.keys(x).forEach(k=>{ if(!f.p.includes(k)) bad.push('OPD '+f.id+': part '+k); });
      if(f.t==='table' && x.some(r=>r.length!==f.c.length)) bad.push('OPD '+f.id+': columns'); }); });
  if(vs.length && new Set(vs.map(v=>opdTime(v.data))).size!==vs.length) bad.push('OPD visit dates repeat');
  return {bad, n:Object.keys(s.cases).length, nop:vs.length, sampleAdded:s.last.sampleAdded}; }"""
with sync_playwright() as p:
    b=p.chromium.launch(); cx=b.new_context(viewport={'width':1180,'height':820}, has_touch=True, accept_downloads=True); pg=cx.new_page()
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type=='error' and errs.append(m.text))
    pg.goto(U+'#/records'); pg.wait_for_timeout(500)   # v49: saved records are on Records
    check('Santos, Maria Clara' in pg.inner_text('#main, main') and pg.locator('.tag-sample').count()>=1, 'first launch adds the sample patient, marked Sample')
    r=pg.evaluate(VALID); check(r['n']==6 and r['nop']==5 and not r['bad'], 'both sample patients match their forms: %s %s'%(r['n'], r['bad']))
    pg.screenshot(path=os.path.join(out,'sample-home.png'))
    pg.reload(); pg.wait_for_timeout(300); check(pg.evaluate(VALID)['n']==6, 'not added twice')
    check('Santos, Jose Protacio' in pg.inner_text('main'), 'Jose is on the home screen')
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
    pg.keyboard.press('Escape'); pg.goto(U+'#/guide'); pg.wait_for_timeout(500)
    pg.click('[data-sm="opdexport"]'); pg.wait_for_timeout(500)
    check('Case summary (5 visits)' in pg.inner_text('.sheet'), 'Jose: export offers a case summary of 5 visits')
    cd=pg.evaluate("(()=>{ const id=location.hash.split('/')[2]; return JSON.parse(localStorage.getItem('psyCaseApp.v1')).cases[id].data; })()")
    check(cd.get('visit')=='Follow-up' and 'Santos, Jose' in cd.get('patient','') and cd.get('adherence')=='Adherent' and 'partial remission' in cd.get('primaryDx',''), 'his latest visit opens')
    pg.click('.sheet [data-fmt="pdf"]'); pg.wait_for_timeout(400)
    if pg.locator('#anyway').count():
        errs.append('privacy check stops the sample summary: '+pg.inner_text('.sheet')[:300]); pg.click('#anyway')
    pg.wait_for_selector('#wshare', timeout=30000)
    with pg.expect_download(timeout=30000) as dl: pg.click('#wshare')
    check(dl.value.suggested_filename.endswith('.pdf'), 'his case summary exports as a PDF')
    dl.value.save_as(os.path.join(out,'sample-opd-summary.pdf'))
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
    pg.goto(U+'#/records'); pg.wait_for_timeout(300)
    pg.evaluate("()=>{const s=JSON.parse(localStorage.getItem('psyCaseApp.v1')); s.cases={}; localStorage.setItem('psyCaseApp.v1',JSON.stringify(s));}")
    pg.reload(); pg.wait_for_timeout(300)
    check(pg.locator('#emptySample').count()==1, 'empty home offers the sample case')
    pg.reload(); pg.wait_for_timeout(300); check(pg.evaluate("Object.keys(JSON.parse(localStorage.getItem('psyCaseApp.v1')).cases).length")==0, 'deleted samples do not come back on their own')
    pg.click('#guide'); pg.wait_for_timeout(400); t=pg.inner_text('main')
    check('Add Maria Clara' in t and 'Add Jose' in t, 'guide offers to add both again')
    pg.click('[data-sm="opd"]'); pg.wait_for_timeout(400); check(pg.evaluate(VALID)['nop']==5 if False else pg.evaluate("Object.values(JSON.parse(localStorage.getItem('psyCaseApp.v1')).cases).filter(c=>c.kind==='op').length")==5, 'Add Jose adds his 5 visits')
    pg.goto(U+'#/guide'); pg.wait_for_timeout(400)
    pg.click('[data-sm="0"]'); pg.wait_for_timeout(400); check(pg.evaluate(VALID)['n']==6 and pg.locator('#railList').count()==1, 'Add Maria Clara opens her case')
    pg.goto(U+'#/guide'); pg.wait_for_timeout(400); pg.click('.g-sec [data-sm="slides"]'); pg.wait_for_timeout(500)
    check(pg.locator('.sheet').count()==1, 'Try it: slides opens the slides sheet')
    cx.close()
    # existing user (records already saved): no sample on update, even after Delete all
    cx=b.new_context(viewport={'width':1180,'height':820}); pg=cx.new_page(); pg.goto(U+'#/records'); pg.wait_for_timeout(200)
    pg.evaluate("()=>localStorage.setItem('psyCaseApp.v1', JSON.stringify({cases:{a1:{id:'a1',kind:'case',created:1,updated:1,data:{patient:'Old, Record'}}}, last:{}}))")
    pg.reload(); pg.wait_for_timeout(300); check(pg.locator('.tag-sample').count()==0, 'existing users do not get the sample on update')
    pg.evaluate("()=>{const s=JSON.parse(localStorage.getItem('psyCaseApp.v1')); s.cases={}; localStorage.setItem('psyCaseApp.v1',JSON.stringify(s));}")
    pg.reload(); pg.wait_for_timeout(300); check(pg.locator('.tag-sample').count()==0, 'and not after deleting everything')
    # phone width: guide fits
    pg.set_viewport_size({'width':390,'height':844}); pg.goto(U+'#/guide'); pg.wait_for_timeout(400)
    check(pg.evaluate("document.documentElement.scrollWidth<=window.innerWidth"), 'guide does not scroll sideways at 390 px')
print('guide checks done'); print('errors', errs)
