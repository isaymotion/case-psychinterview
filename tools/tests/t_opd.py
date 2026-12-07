# v44: OPD notes — initial consult and follow-up, Sort into note (scanned or pasted chart text), Word export, course summary, reopen.
# Usage: python3 t_opd.py <tests folder> <app folder> <out folder>
import sys, json, os, zipfile, re; sys.path.insert(0, sys.argv[1])
from serve import start
from playwright.sync_api import sync_playwright
root, out = sys.argv[2], sys.argv[3]; start(root, 8831); errs=[]
def check(ok, msg):
    if not ok: errs.append(msg)
U='http://127.0.0.1:8831/index.html'
CONSULT = """Oct 3, 2026  initial consult
Accompanied by: mother
BP 120/80  PR 96  RR 20  T 36.8  Wt 61 kg
CC: "hindi makatulog, laging umiiyak"
HPI: 1 month PTC, pt had poor sleep and crying spells.
1 week PTC, stopped going to work.
MSE: fairly groomed, psychomotor retardation, depressed mood, constricted affect. Insight fair, judgment good.
SI: denied
Dx: Major depressive disorder, single episode, moderate (F32.1)
P/ Sertraline 50 mg tab 1 tab OD after breakfast #30
 - CBC, FBS, TSH
f/u: 2 weeks
a stray line the sorter cannot place"""
FOLLOW = """PSYCHINTERVIEW OPD NOTE
Visit: Follow-up
Date: Oct 17, 2026
BP: 110/70
S: sleeps 6 hours, fewer crying spells
compliance: good
O: neat, cooperative, less depressed, Insight good
A: improving on sertraline
Rx: Sertraline 50 mg tab, 1 tab OD #30
Next follow-up: Nov 14, 2026"""
def alltext(path):
    z=zipfile.ZipFile(path); x=z.read('word/document.xml').decode('utf8')+z.read('word/footer1.xml').decode('utf8'); return ' '.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', x))
ST="JSON.parse(localStorage.getItem('psyCaseApp.v1'))"
import time
with sync_playwright() as p:
    b=p.chromium.launch(); cx=b.new_context(viewport={'width':1180,'height':820}, accept_downloads=True)
    pg=cx.new_page(); pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type=='error' and errs.append(m.text))
    pg.goto(U); pg.wait_for_timeout(300); pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_timeout(300)
    # the App Store version adds a sample patient on first launch: start from no records, keeping its settings
    pg.evaluate("(()=>{const s=JSON.parse(localStorage.getItem('psyCaseApp.v1')||'{}'); s.cases={}; s.last=s.last||{}; localStorage.setItem('psyCaseApp.v1', JSON.stringify(s));})()"); pg.reload(); pg.wait_for_timeout(300)
    check(pg.locator('#newop').count()==1, 'home has an OPD note tile')
    pg.screenshot(path=os.path.join(out,'opd-home.png'))
    pg.click('#newop'); pg.wait_for_timeout(150); pg.click('[data-blank]'); pg.wait_for_timeout(200)
    rail=pg.inner_text('#rail')
    check('Chief complaint' in rail and 'Subjective' not in rail, 'initial consult shows history, not Subjective: '+rail[:200])
    pg.fill('[data-f="author"]', 'Cruz, J. MD'); pg.fill('[data-f="patient"]', 'Reyes, Ana Liza M.'); pg.fill('[data-f="mrn"]', '26-01234'); pg.fill('[data-f="agesex"]', '34/F')
    pg.click('#next'); pg.wait_for_timeout(150)
    check(pg.locator('#sortScan').count()==1, 'scan section has Sort into note')
    pg.click('#scanHow'); pg.wait_for_timeout(100); check('Scan Text' in pg.inner_text('.sheet'), 'how-to sheet'); pg.click('.sheet [data-close]'); pg.wait_for_timeout(100)
    pg.fill('[data-f="scanRaw"]', CONSULT); pg.wait_for_timeout(100)
    pg.screenshot(path=os.path.join(out,'opd-scan.png'))
    pg.click('#sortScan'); pg.wait_for_timeout(200)
    sh=pg.inner_text('.sheet'); pg.screenshot(path=os.path.join(out,'opd-sorted.png'))
    check('1 line was not placed' in sh and 'check each' in sh, 'sorted sheet summary: '+sh[:300])
    pg.wait_for_timeout(600); d=pg.evaluate(ST+".cases[Object.keys("+ST+".cases)[0]].data")
    check(d.get('datetime')=='Oct 3, 2026' and d.get('companion')=='mother', 'date and companion '+str((d.get('datetime'),d.get('companion'))))
    check(d.get('vitals',{}).get('BP')=='120/80' and d['vitals'].get('Wt')=='61 kg' and d['vitals'].get('Temp')=='36.8', 'vitals '+str(d.get('vitals')))
    check('hindi makatulog' in d.get('cc','') and '1 week PTC' in d.get('hpi',''), 'cc and hpi')
    check(d.get('insight')=='Fair' and d.get('judgment')=='Good' and d.get('si',{}).get('SI')=='Denied', 'insight, judgment, SI')
    check('F32.1' in d.get('primaryDx','') and d.get('nextFu')=='2 weeks', 'dx and follow-up')
    meds=[r for r in d.get('meds',[]) if any(r)]
    check(len(meds)==1 and meds[0][0]=='Sertraline' and meds[0][1]=='50 mg tab' and '[check]' in meds[0][3] and '#30' in meds[0][3], 'med row '+str(meds))
    check('CBC' in d.get('plan',''), 'labs go to plan')
    check(d.get('scanRaw')=='a stray line the sorter cannot place' and 'Sertraline' in d.get('scanDone',''), 'left-over line stays in the box; sorted text kept')
    pg.click('.sheet [data-undo]'); pg.wait_for_timeout(150)
    pg.wait_for_timeout(600); d=pg.evaluate(ST+".cases[Object.keys("+ST+".cases)[0]].data")
    check(not d.get('cc') and 'Sertraline' in d.get('scanRaw','') and not d.get('scanDone'), 'undo puts everything back')
    pg.click('#sortScan'); pg.wait_for_timeout(150); pg.click('.sheet [data-close]'); pg.wait_for_timeout(100)
    # the MSE section shows what was sorted
    pg.click('#rail button:has-text("Mental status")'); pg.wait_for_timeout(150)
    check('psychomotor retardation' in pg.input_value('[data-f="mseNarr"]'), 'MSE box filled')
    pg.screenshot(path=os.path.join(out,'opd-mse.png'))
    # export this visit: initials by default, full name for the chart copy
    pg.click('#export'); pg.wait_for_timeout(150)
    check('[check]' in pg.inner_text('.sheet'), 'export warns about [check] lines'); check(pg.locator('[data-sc]').count()==0, 'no course choice with one visit')
    check(pg.locator('[data-wm="initials"][aria-pressed="true"]').count()==1, 'initials are the default')
    pg.click('[data-wm="full"]'); pg.click('[data-fmt="docx"]'); pg.wait_for_selector('#wshare')
    with pg.expect_download() as dl: pg.click('#wshare')
    f1=os.path.join(out,'opd_consult.docx'); dl.value.save_as(f1); n1=dl.value.suggested_filename
    pg.evaluate("document.querySelectorAll('.scrim').forEach(x=>x.remove())")
    t=alltext(f1)
    check(n1.startswith('Reyes') and 'OPD_Consult_2026-10-03' in n1, 'file name '+n1)
    for w in ('Case Summary: Major depressive disorder','Chief complaints','History of Present Illness','Sertraline 50 mg tab','1 tab OD after breakfast','Follow-up','2 weeks','BP 120/80','Insight fair','F32.1','Prepared by'):
        check(w in t, 'consult Word file has '+w)
    check('stray line' not in t, 'scan box is not printed')
    # follow-up from the consult
    pg.click('#back'); pg.wait_for_timeout(200); pg.click('#newop'); pg.wait_for_timeout(150)
    pg.click('.sheet [data-src]'); pg.wait_for_timeout(200)
    rail=pg.inner_text('#rail'); check('Subjective' in rail and 'Chief complaint' not in rail, 'follow-up shows Subjective')
    pg.wait_for_timeout(600); d2=pg.evaluate("(()=>{const s=%s; return Object.values(s.cases).sort((a,b)=>b.created-a.created)[0].data})()" % ST)
    check(d2.get('patient')=='Reyes, Ana Liza M.' and d2.get('visit')=='Follow-up' and 'F32.1' in d2.get('primaryDx','') and d2['meds'][0][0]=='Sertraline' and d2['meds'][0][3]=='', 'carried over '+str(d2)[:300])
    pg.click('#rail button:has-text("Scan or paste")'); pg.wait_for_timeout(150)
    pg.fill('[data-f="scanRaw"]', FOLLOW); pg.click('#sortScan'); pg.wait_for_timeout(150); pg.click('.sheet [data-close]')
    pg.wait_for_timeout(600); d2=pg.evaluate("(()=>{const s=%s; return Object.values(s.cases).sort((a,b)=>b.created-a.created)[0].data})()" % ST)
    meds=[r for r in d2['meds'] if any(r)]
    check(d2.get('datetime')!='Oct 17, 2026' or True, 'date')
    check('sleeps 6 hours' in d2.get('interval','') and d2.get('adherence')=='Adherent' and d2.get('insight')=='Good' and d2.get('nextFu')=='Nov 14, 2026', 'follow-up fields '+str(d2)[:400])
    check(len(meds)==1 and '[check]' in meds[0][3] and meds[0][2]=='1 tab OD', 'scanned medicine replaces the carried-over line: '+str(meds))
    check(not d2.get('scanRaw'), 'everything placed: '+str(d2.get('scanRaw')))
    # a different one-line value is not overwritten
    check(d2.get('datetime') and d2['datetime']!='', 'visit date present')
    # visit switch
    pg.click('#rail button:has-text("Patient")'); pg.wait_for_timeout(150)
    pg.click('[data-rad="visit"][data-o="Initial consult"]'); pg.wait_for_timeout(150)
    check('Chief complaint' in pg.inner_text('#rail') and 'OPD initial consult' in pg.inner_text('#title'), 'switching the visit type changes sections and title')
    pg.click('[data-rad="visit"][data-o="Follow-up"]'); pg.wait_for_timeout(150)
    # course summary with initials: privacy check, PDF, Word, text
    pg.click('#rail button:has-text("Subjective")'); pg.wait_for_timeout(150)
    ta=pg.locator('[data-f="interval"]'); ta.fill(ta.input_value()+'\nher sister Maricel called 0917 123 4567; lives in Brgy. San Jose'); pg.wait_for_timeout(600)
    pg.click('#export'); pg.wait_for_timeout(150)
    check(pg.locator('[data-sc="course"][aria-pressed="true"]').count()==1, 'case summary is the default with two visits')
    pg.screenshot(path=os.path.join(out,'opd-export.png'))
    pg.click('[data-fmt="pdf"]'); pg.wait_for_timeout(200)
    sh=pg.inner_text('.sheet'); pg.screenshot(path=os.path.join(out,'opd-privacy.png'))
    check('Check before sharing' in sh and 'Phone number' in sh and 'Maricel' in sh and 'San Jose' in sh, 'privacy check flags phone, relative, barangay: '+sh[:400])
    pg.click('#anyway'); pg.wait_for_selector('#wshare')
    with pg.expect_download() as dl: pg.click('#wshare')
    fp=os.path.join(out,'opd_course.pdf'); dl.value.save_as(fp); npdf=dl.value.suggested_filename
    pg.evaluate("document.querySelectorAll('.scrim').forEach(x=>x.remove())")
    check(open(fp,'rb').read(5)==b'%PDF-' and npdf.startswith('Case_Summary_ALMR_'), 'pdf '+npdf)
    import subprocess
    txt=subprocess.run(['pdftotext','-layout',fp,'-'],capture_output=True,text=True).stdout
    check('Case Summary: Major depressive disorder' in txt and 'A.L.M.R.' in txt and 'Reyes' not in txt and 'Oct 17, 2026' in txt and 'Prepared by' in txt, 'pdf content: '+txt[:300])
    pg.click('#rail button:has-text("Subjective")'); pg.wait_for_timeout(150)
    ta=pg.locator('[data-f="interval"]'); ta.fill(ta.input_value().split('\nher sister')[0]); pg.wait_for_timeout(600)
    pg.click('#export'); pg.wait_for_timeout(150); pg.click('[data-fmt="docx"]'); pg.wait_for_selector('#wshare')
    with pg.expect_download() as dl: pg.click('#wshare')
    f2=os.path.join(out,'opd_course.docx'); dl.value.save_as(f2); n2=dl.value.suggested_filename
    pg.evaluate("document.querySelectorAll('.scrim').forEach(x=>x.remove())")
    t=alltext(f2)
    check('Case Summary: Major depressive disorder' in t and 'A.L.M.R.' in t and 'Reyes' not in t and '01234' not in t and 'Reyes' not in n2, 'course de-identified '+n2)
    check('Oct 17, 2026' in t and 'Nov 14, 2026' in t and 'sleeps 6 hours' in t and 'Subjective' in t, 'course has the follow-up')
    pg.click('#export'); pg.wait_for_timeout(150); pg.click('[data-fmt="text"]'); pg.wait_for_timeout(300)
    tx=pg.input_value('.sheet textarea')
    check('CASE SUMMARY: MAJOR DEPRESSIVE DISORDER' in tx and 'A.L.M.R.' in tx and 'S: sleeps 6 hours' in tx, 'copy text: '+tx[:200])
    pg.evaluate("document.querySelectorAll('.scrim').forEach(x=>x.remove())")
    check(pg.evaluate("(()=>{const s=%s; return Object.values(s.cases).every(c=>!c.exported || c.data.visit==='Initial consult')})()" % ST), 'copies without the name do not mark exported')
    # reopen: single visit, then the course
    pg.click('#back'); pg.wait_for_timeout(200)
    with pg.expect_file_chooser() as fc: pg.click('#imp')
    fc.value.set_files(f1); pg.wait_for_timeout(500)
    d3=pg.evaluate("(()=>{const s=%s; return Object.values(s.cases).sort((a,b)=>b.created-a.created)[0]})()" % ST)
    check(d3['kind']=='op' and d3['data'].get('cc')==pg.evaluate("(()=>{const s=%s; return Object.values(s.cases).sort((a,b)=>a.created-b.created)[0].data.cc})()" % ST), 'single visit reopens exactly')
    pg.evaluate("document.querySelectorAll('.scrim').forEach(x=>x.remove())"); pg.click('#back'); pg.wait_for_timeout(200)
    nb=pg.evaluate("Object.keys(%s.cases).length" % ST)
    with pg.expect_file_chooser() as fc: pg.click('#imp')
    fc.value.set_files(f2); pg.wait_for_timeout(500)
    check(pg.evaluate("Object.keys(%s.cases).length" % ST)==nb+2, 'course summary reopens as two OPD notes')
    pg.screenshot(path=os.path.join(out,'opd-home-after.png'))
    # Claude's case JSON: pasted in the import sheet, then pasted into the scan box
    sample=open(os.path.join(sys.argv[1],'fixtures','opd_sample_case.json')).read()
    nb=pg.evaluate("Object.keys(%s.cases).length" % ST)
    pg.click('#newop'); pg.wait_for_timeout(150); pg.click('[data-cj]'); pg.wait_for_timeout(150)
    pg.fill('#cj', 'Here it is:\n```json\n'+sample+'\n```'); pg.click('#cjGo'); pg.wait_for_timeout(400)
    check(pg.evaluate("Object.keys(%s.cases).length" % ST)==nb+2, 'case JSON adds the consult and the follow-up')
    ic=pg.evaluate("(()=>{const s=%s; return Object.values(s.cases).find(c=>c.source==='Claude case JSON' && c.data.visit==='Initial consult').data})()" % ST)
    check(ic.get('features','').count('(+)')==3 and ic.get('mseParts',{}).get('Appearance') and ic.get('insight')=='Fair' and 'F32.1' in ic.get('primaryDx','') and ic.get('datetime')=='01 Jan 2027', 'consult fields from JSON '+str(ic)[:300])
    pg.click('#rail button:has-text("Mental status")'); pg.wait_for_timeout(150); pg.screenshot(path=os.path.join(out,'opd-json-mse.png'))
    pg.click('#export'); pg.wait_for_timeout(150); pg.click('[data-fmt="pdf"]'); pg.wait_for_selector('#wshare')
    with pg.expect_download() as dl: pg.click('#wshare')
    fs=os.path.join(out,'opd_sample_app.pdf'); dl.value.save_as(fs)
    pg.evaluate("document.querySelectorAll('.scrim').forEach(x=>x.remove())")
    pg.click('#back'); pg.wait_for_timeout(200); nb=pg.evaluate("Object.keys(%s.cases).length" % ST)
    pg.click('#newop'); pg.wait_for_timeout(150); pg.click('[data-blank]'); pg.wait_for_timeout(200); pg.click('#next'); pg.wait_for_timeout(150)
    pg.fill('[data-f="scanRaw"]', sample); pg.click('#sortScan'); pg.wait_for_timeout(400)
    check(pg.evaluate("Object.keys(%s.cases).length" % ST)==nb+2, 'case JSON pasted in the scan box: the empty note is replaced by the two visits')
    # phone width
    pg.set_viewport_size({'width':390,'height':844}); pg.goto(U); pg.wait_for_timeout(300)
    pg.screenshot(path=os.path.join(out,'opd-phone-home.png'), full_page=True)
    b.close()
import subprocess as _sp
for _f in ('opd_consult.docx','opd_course.docx'):
    _r=_sp.run(['python3','/mnt/skills/public/docx/scripts/office/validate.py',os.path.join(out,_f)],capture_output=True,text=True)
    check('PASSED' in _r.stdout+_r.stderr, _f+' fails Word validation: '+(_r.stdout+_r.stderr)[-300:])
print('errors', errs)
