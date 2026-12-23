# v53: prescriptions (kind rx): carry-over with confirmation, checks, S2 sheets in three copies, PDF, prescribers, signature, Rx Generator file.
# Usage: python3 t_rx.py <tests dir> <app dir> <out dir>      (needs pdftotext/pdftoppm)
import sys, os, json, re, subprocess
T, APP, OUT = sys.argv[1], sys.argv[2], sys.argv[3]; sys.path.insert(0, T)
from serve import start
from playwright.sync_api import sync_playwright
PORT = 8843; start(APP, PORT); U = f'http://127.0.0.1:{PORT}/index.html'; errors = []
def check(ok, msg):
    if not ok: errors.append(msg)
def text(f, *a): return subprocess.run(['pdftotext', '-layout', *a, f, '-'], capture_output=True, text=True).stdout
with sync_playwright() as p:
    b = p.chromium.launch(); cx = b.new_context(viewport={'width':1180,'height':820}, accept_downloads=True, timezone_id='Asia/Manila'); pg = cx.new_page(); cons = []
    pg.on('pageerror', lambda e: cons.append(str(e))); pg.on('dialog', lambda x: x.accept())
    pg.goto(U); pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_timeout(700)
    # --- rules, on the app's own functions
    r = pg.evaluate("""()=>{ const M=(o)=>({gen:'X',form:'tablet',route:'Oral',freq:'once daily',amt:'1',dose:'5 mg',dur:'30 days',qty:'30',...o});
      const base={patientName:'A',rxDate:'Dec 23, 2026',allergies:'None known',rxName:'D, MD',rxPrc:'1',rxPtr:'2'}, C=(m,o)=>rxCheck({...base,...o,rxMeds:[].concat(m)});
      const full={rxS2:'9',rxS2Exp:'Jul 1, 2027',rxContact:'0900',instAddress:'x',age:'40',address:'y'}, T=c=>c.map(x=>x.t).join('|');
      const row=(a,k)=>rxFromRow(a,k);
      return { ok:C(M()), sig:rxSig(M({freq:'twice daily (BID)',dur:'2 weeks',note:'After meals'})), prn:rxSig(M({freq:'as needed (PRN)',ind:'Severe anxiety',max:'2 tablets',dur:'5'})),
        need:[rxNeed(M({amt:'2',freq:'twice daily (BID)'})), rxNeed(M({amt:'½',dur:'15'})), rxNeed(M({freq:'every 4 weeks',form:'ampule',dur:'3 months'})), rxNeed(M({amt:'5 mL'})), rxNeed(M({freq:'as needed (PRN)'}))],
        qty:[rxQty(M()), rxQty(M({qty:'1'})), rxQty(M({qty:'145'}))], words:[21,100,999,1250].map(rxWords),
        s2:['Clonazepam','rivotril','Methylphenidate','Zolpidem','Apomorphine','Tramadol','Sertraline','Ketamine'].map(g=>{const x=rxS2(M({gen:g})); return x?(x.s4?'4':'o'):'-'}).join(''),
        s2stop:T(C(M({gen:'Clonazepam'})).stop), s2ok:C(M({gen:'Clonazepam'}),full), s2long:T(C(M({gen:'Clonazepam',dur:'60 days',qty:'60'}),full).look), s2epi:T(C(M({gen:'Clonazepam',dur:'60 days',qty:'60',ind:'Epilepsy'}),full).look),
        s2exp:T(C(M({gen:'Clonazepam'}),{...full,rxS2Exp:'Jan 1, 2026'}).stop), mph:T(C(M({gen:'Methylphenidate'}),full).look), mph27:T(C(M({gen:'Methylphenidate'}),{...full,rxDate:'Jul 1, 2027'}).look), s2prn:T(C(M({gen:'Alprazolam',freq:'as needed (PRN)'}),full).stop),
        zero:T(C(M({dose:'1.0 mg'})).look), naked:T(C(M({dose:'.5 mg'})).look), fine:T(C(M({dose:'0.5 mg'})).look), ten:T(C(M({dose:'10.05 mg'})).look),
        allerg:T(C(M({gen:'Amoxicillin'}),{allergies:'Penicillin (rash)'}).look), allerg2:T(C(M({gen:'Risperidone'}),{allergies:'risperidone'}).look), nkda:T(C(M({gen:'Amoxicillin'}),{allergies:'No known drug allergies'}).look), odd:T(C(M({note:'\\u4f60'})).stop), mu:T(C(M({dose:'50 \\u03bcg'})).stop),
        qtyoff:T(C(M({qty:'20'})).look), carried:T(C(M({check:true})).stop),
        rows:[row(['Risperidone 2 mg tablet','2 mg','1 tablet twice a day','#60'],'op'), row(['Sertraline','25 mg daily for 1 week, then 50 mg daily','',''],'pn'), row(['Haloperidol decanoate 50 mg/mL','1 ampule IM every 4 weeks',''],'pn'), row(['Risperidone 2 mg tablet','2 mg','1 tablet at 8 PM and 1 tablet at 10 PM','#60'],'op')] }; }""")
    json.dump(r, open(os.path.join(OUT,'rx_rules.json'),'w'), indent=1, ensure_ascii=False)
    check(r['ok']=={'stop':[],'look':[]}, f"clean prescription flagged: {r['ok']}")
    check(r['sig']=='Take 1 tablet by mouth twice a day for 2 weeks. After meals.', r['sig'])
    check(r['prn']=='Take 1 tablet by mouth as needed for severe anxiety, no more than 2 tablets a day, for up to 5 days.', r['prn'])
    check(r['need']==[120,8,4,None,None], f"need {r['need']}"); check(r['qty']==['#30 (thirty) tablets','#1 (one) tablet','#145 (one hundred forty-five) tablets'], str(r['qty']))
    check(r['words']==['twenty-one','one hundred','nine hundred ninety-nine','one thousand two hundred fifty'], str(r['words'])); check(r['s2']=='44o4---o', 'S2 detection '+r['s2'])
    for w in ('S2 license','valid','phone','business address','age','complete address'): check(w in r['s2stop'], 'S2 without '+w+' not stopped')
    check(not r['s2ok']['stop'] and not r['s2ok']['look'], f"complete S2 flagged: {r['s2ok']}"); check('30 days' in r['s2long'] and not r['s2epi'], 'S2 30/60 day rule')
    check('expired' in r['s2exp'], 'expired S2 not stopped'); check('June 30, 2027' in r['mph'] and 'yellow form unless' in r['mph27'], 'ordinary-form date rule'); check('as needed' in r['s2prn'], 'S2 PRN')
    check('1.0 mg' in r['zero'] and '.5 mg' in r['naked'] and not r['fine'] and not r['ten'], f"decimal rule {r['zero']!r} {r['naked']!r} {r['fine']!r} {r['ten']!r}")
    check('penicillin' in r['allerg'] and 'risperidone' in r['allerg2'] and not r['nkda'], 'allergy check'); check('cannot print' in r['odd'], 'unprintable'); check('add up to 30' in r['qtyoff'] and 'not yet confirmed' in r['carried'], 'quantity / carried')
    check('cannot print' in r['mu'], 'Greek mu would print as ?')
    a,s_,hd,odd = r['rows']
    check((a['gen'],a['dose'],a['amt'],a['freq'],a['qty'])==('Risperidone','2 mg','1','twice daily (BID)','60'), f'row {a}')
    check(s_['freq']=='Written out' and s_['freqTxt'].startswith('25 mg daily for 1 week, then') and s_['dose']=='', f'row {s_}'); check(hd['route']=='IM' and hd['dose']=='50 mg/mL', f'row {hd}'); check(odd['freqTxt']=='1 tablet at 8 PM and 1 tablet at 10 PM', f'row {odd}')
    # --- from an OPD note
    check(pg.locator('#newrx').count()==1, 'no Prescription tile'); pg.click('#newrx'); pg.wait_for_timeout(300)
    pg.locator('.sheet [data-src]').filter(has_text='Jose').first.click(); pg.wait_for_timeout(500)
    D = lambda: pg.evaluate("Object.values(JSON.parse(localStorage.getItem('psyCaseApp.v1')).cases).filter(c=>c.kind==='rx').pop().data")
    sec = lambda i: (pg.evaluate("n=>document.querySelector('#rail [data-sec=\"'+n+'\"]').click()", i), pg.wait_for_timeout(250))
    if pg.locator('button', has_text='Custom').count(): pg.locator('button', has_text='Custom').first.click(); pg.wait_for_timeout(200)
    pg.fill('[data-f="instName"]','Sample General Hospital'); pg.fill('[data-f="instAddress"]','1 Sample Street, Sample City')
    sec(1); check('Santos' in pg.input_value('[data-f="patientName"]'), 'name not carried'); today = pg.evaluate("new Date().toLocaleDateString('en-US',{month:'short',day:'numeric',year:'numeric'})"); check(pg.input_value('[data-f="rxDate"]')==today, 'date is not the local date')
    pg.fill('[data-f="address"]','Brgy. Poblacion, Sample City'); pg.fill('[data-f="allergies"]','None known')
    sec(2); n=pg.locator('.rxcard').count(); check(n>=1 and pg.locator('[data-rxok]').count()==n, 'carried medicines are not marked for checking')
    pg.click('#export'); pg.wait_for_timeout(300); check('Not ready' in pg.locator('.sheet').inner_text() and pg.locator('#wshare').count()==0, 'unconfirmed prescription can be exported'); pg.click('.sheet [data-close]')
    while pg.locator('[data-rxok]').count(): pg.locator('[data-rxok]').first.click(); pg.wait_for_timeout(150)
    pg.click('[data-rxadd]'); pg.wait_for_timeout(200); k=n
    for f,v in (('gen','Clonazepam'),('dose','2 mg'),('amt','½'),('dur','30 days')): pg.fill(f'[data-rxi="{k}"][data-rxk="{f}"]', v)
    pg.select_option(f'[data-rxi="{k}"][data-rxk="freq"]','at bedtime'); pg.wait_for_timeout(200)
    check('Dangerous drug' in pg.locator(f'#rxi-{k}').inner_text(), 'S2 notice missing'); pg.click(f'[data-rxuse="{k}"]'); pg.wait_for_timeout(200); check(D and pg.input_value(f'[data-rxi="{k}"][data-rxk="qty"]')=='15', 'Use quantity button')
    pg.screenshot(path=os.path.join(OUT,'rx_meds.png'), full_page=True)
    pg.locator('[data-rxsave]').last.click(); pg.wait_for_timeout(200); check(pg.locator('[data-rxtpl]').count()==1, 'my medicines')
    sec(4)
    for f,v in (('rxName','Juan S. Santos, MD'),('rxPrc','0123456'),('rxPtr','7654321'),('rxContact','0900 000 0000'),('rxS2','S2-0001'),('rxS2Exp','Jul 1, 2027')): pg.fill(f'[data-f="{f}"]', v)
    pg.click('#rxSigDraw'); pg.wait_for_timeout(300); bx=pg.locator('#rxPad').bounding_box(); pg.mouse.move(bx['x']+60,bx['y']+90); pg.mouse.down()
    for i in range(30): pg.mouse.move(bx['x']+60+i*10, bx['y']+90+(35 if i%2 else -35))
    pg.mouse.up(); pg.click('#rxPadOk'); pg.wait_for_timeout(500); check(pg.locator('img.rxsig').count()==1 and D()['sigUse'].startswith('Print'), 'signature not saved')
    check('data:image' not in json.dumps(D()), 'signature image went into the record'); pg.screenshot(path=os.path.join(OUT,'rx_doc.png'), full_page=True)
    sec(5); pg.wait_for_timeout(300); check(pg.locator('article.cert.rx').count()==2, 'preview should show an ordinary and an S2 sheet'); pg.screenshot(path=os.path.join(OUT,'rx_preview.png'), full_page=True)
    # every remaining stop would be listed here
    pg.click('#export'); pg.wait_for_timeout(700); sh=pg.locator('.sheet').inner_text(); check(pg.locator('#wshare').count()==1, 'not ready: '+sh[:400])
    if pg.locator('#wshare').count():
        with pg.expect_download() as dl: pg.click('#wshare')
        f=os.path.join(OUT,'rx.pdf'); dl.value.save_as(f); check(dl.value.suggested_filename.endswith('.pdf') and '_Prescription_' in dl.value.suggested_filename, 'file name'); t=text(f)
        pages=t.split('\f')[:-1]; check(len(pages)==4, f'{len(pages)} pages, expected 1 + 3 copies')
        check('S2-0001' not in pages[0] and 'Clonazepam' not in pages[0], 'S2 drug or number on the ordinary sheet')
        for pgx,c in zip(pages[1:],('ORIGINAL','DUPLICATE','TRIPLICATE')): check(c in pgx and 'NO REFILL' in pgx and '#15 (fifteen) tablets' in pgx and 'S2-0001' in pgx and 'Risperidone' not in pgx, c+' copy incomplete')
        im=subprocess.run(['pdfimages','-list',f],capture_output=True,text=True).stdout; check(len(im.splitlines())>2, 'signature not in PDF')
        subprocess.run(['pdftoppm','-r','80','-png',f,os.path.join(OUT,'rx_page')]); check('Syntax' not in subprocess.run(['pdfinfo',f],capture_output=True,text=True).stderr, 'PDF damaged')
        s2ops=pg.evaluate("(()=>{const d=Object.values(JSON.parse(localStorage.getItem('psyCaseApp.v1')).cases).filter(c=>c.kind==='rx').pop().data; const t=String.fromCharCode(...RxPDF.make(d,{sig:{jpg:'x',w:10,h:5}})); return (t.match(/\\/Isig Do/g)||[]).length})()"); check(s2ops==1, f'signature drawn on {s2ops} pages, expected the ordinary one only')
    if pg.locator('.sheet [data-close]').count(): pg.click('.sheet [data-close]')
    # long list flows over pages, every page signed
    n=pg.evaluate("""(()=>{const m={gen:'Paracetamol',dose:'500 mg',form:'tablet',amt:'1',route:'Oral',freq:'every 6 hours',dur:'5 days',qty:'20',ind:'Fever'}; const d={patientName:'Test, A.',rxDate:'Dec 23, 2026',rxName:'D MD',rxPrc:'1',rxPtr:'2',rxMeds:Array.from({length:14},()=>({...m})),followup:'x '.repeat(600)};
      const u=RxPDF.make(d,{}); let s=''; u.forEach(c=>s+=String.fromCharCode(c)); return btoa(s)})()"""); import base64; g=os.path.join(OUT,'rx_long.pdf'); open(g,'wb').write(base64.b64decode(n)); ps=text(g).split('\f')[:-1]
    check(len(ps)>=3 and all('PRC Lic. No. 1' in x and 'Test, A.' in x for x in ps) and '14. Paracetamol' in ''.join(ps), 'long prescription'); subprocess.run(['pdftoppm','-r','60','-png',g,os.path.join(OUT,'rx_long')])
    # repeat it: everything must be confirmed again
    pg.goto(U); pg.reload(); pg.wait_for_timeout(500); pg.click('#newrx'); pg.wait_for_timeout(300); pg.locator('.sheet [data-src]').filter(has_text='Prescription').first.click(); pg.wait_for_timeout(500)
    d=D(); check(all(m.get('check') for m in d['rxMeds']) and d['rxPrc']=='0123456', 'repeat prescription'); 
    # Rx Generator file, and the round trip
    j={'app':'rx-generator','version':1,'profiles':{'list':[{'id':'a','name':'Ana Cruz, MD','prc':'11','ptr':'22','s2':'','clinic':'Cruz Clinic','addr':'2 Sample St','contact':'09','hours':'Mon','sig':'javascript:alert(1)'}],'active':'a'},'templates':[{'id':'t','label':'Sertraline 50','med':{'gen':'Sertraline','brand':'','dose':'50 mg','qty':'30','unit':'tablet(s)','route':'Oral','freq':'once daily','dur':'30 days','ind':'','note':'<img src=x onerror=alert(1)>'}}]}
    jf=os.path.join(OUT,'rxgen.json'); json.dump(j,open(jf,'w')); sec(4)
    with pg.expect_file_chooser() as fc: pg.click('#rxGenOpen')
    fc.value.set_files(jf); pg.wait_for_timeout(500); L=pg.evaluate("JSON.parse(localStorage.getItem('psyCaseApp.v1')).last")
    check(any(x['name']=='Ana Cruz, MD' and x['sig']=='' for x in L['rxDocs']) and any(t['label']=='Sertraline 50' and t['m']['form']=='tablet' for t in L['rxTpl']) and any(m['name']=='Cruz Clinic' for m in L.get('myHeads',[])), 'Rx Generator file import')
    rt=pg.evaluate("(()=>{const L=JSON.parse(localStorage.getItem('psyCaseApp.v1')).last, g=rxGenRead(rxGenWrite(L,new Date())); return [g.docs.length===L.rxDocs.length, g.tpl.length===L.rxTpl.length, !!g.docs[0].sig]})()"); check(rt==[True,True,True], f'round trip {rt}')
    # phone width: nothing runs off the side; other records offer a prescription
    pg.set_viewport_size({'width':390,'height':844}); 
    for i in (2,4,5):
        sec(i); w=pg.evaluate("document.documentElement.scrollWidth"); check(w<=392, f'section {i} is {w}px wide on a phone')
    pg.evaluate("document.querySelector('#rail').classList.remove('open')"); sec(2); pg.screenshot(path=os.path.join(OUT,'rx_phone.png'))
    pg.set_viewport_size({'width':1180,'height':820}); pg.goto(U+'#/records'); pg.reload(); pg.wait_for_timeout(500); check('Prescriptions' in pg.locator('.fchips').inner_text(), 'no Prescriptions filter')
    check(not cons, f'console errors: {cons[:3]}'); b.close()
print('prescriptions checked'); print('errors', errors)
