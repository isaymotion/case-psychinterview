# Laptop use (v46): device wording, keyboard shortcuts, wide-screen pairs and side panel, drag-and-drop, install hint, laptop scan steps.
# Usage: python3 t_laptop.py <tests folder> <app folder> <fixture json> <out folder>   (run after t_export.py, which writes out/case_form.docx)
import sys, json, os, base64; sys.path.insert(0, sys.argv[1])
from serve import start
from playwright.sync_api import sync_playwright
root, fx, out = sys.argv[2], sys.argv[3], sys.argv[4]; start(root, 8833)
data=json.load(open(fx)); errs=[]
def check(ok, msg):
    if not ok: errs.append(msg)
SEED = open(os.path.join(sys.argv[1],'t_nav.py')).read().split('SEED = """')[1].split('"""')[0]
U='http://127.0.0.1:8833/index.html'
docx=os.path.join(out,'case_form.docx')
cur_sec = "document.querySelector('#railList button.cur').dataset.sec"
DROP = """async ([b64,name])=>{ const bin=Uint8Array.from(atob(b64),c=>c.charCodeAt(0)); const dt=new DataTransfer(); dt.items.add(new File([bin],name));
  for(const t of ['dragenter','dragover','drop']) document.body.dispatchEvent(new DragEvent(t,{dataTransfer:dt,bubbles:true,cancelable:true})); }"""
with sync_playwright() as p:
    b=p.chromium.launch()
    def page(w,h, **kw):
        cx=b.new_context(viewport={'width':w,'height':h}, **kw); pg=cx.new_page()
        pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: m.type=='error' and errs.append(m.text))
        pg.goto(U+'#/records'); pg.wait_for_timeout(250); pg.evaluate(SEED, data); pg.reload(); pg.wait_for_timeout(350); return cx, pg   # v49: the record list is on Records
    cx, pg = page(1440, 900)
    body=pg.inner_text('body')
    check('this iPad' not in body and 'on this device' in body, 'Records says "this device", not "this iPad"')
    check(pg.locator('#instCard').count()==1, 'install hint shows in a desktop browser')
    check(pg.locator('#keysLink').is_visible(), 'Keyboard shortcuts link in the footer with a mouse')
    pg.keyboard.press('Control+f'); check(pg.evaluate("document.activeElement.id")=='q', 'Ctrl+F on home focuses the record search')
    pg.keyboard.type('zeta'); pg.wait_for_timeout(100); pg.keyboard.press('Escape'); pg.wait_for_timeout(100)
    check(pg.input_value('#q')=='', 'Esc clears the search box')
    pg.locator('body').click(position={'x':5,'y':300}); pg.keyboard.press('?'); pg.wait_for_timeout(150)
    check(pg.locator('table.keys').count()==1, '? opens the shortcut list'); pg.screenshot(path=os.path.join(out,'laptop-keys.png'))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(100); check(pg.locator('.scrim').count()==0, 'Esc closes a window')
    pg.click('#instOff'); pg.wait_for_timeout(100); pg.reload(); pg.wait_for_timeout(300)
    check(pg.locator('#instCard').count()==0, 'Hide this keeps the install hint away')
    pg.screenshot(path=os.path.join(out,'laptop-home-1440.png'))
    # v49 Home: / opens record search
    pg.click('.navlinks a[data-go="home"]'); pg.wait_for_timeout(200); pg.locator('body').click(position={'x':5,'y':400}); pg.keyboard.press('/'); pg.wait_for_timeout(150)
    check(pg.locator('#srch').count()==1 and pg.evaluate("document.activeElement.id")=='sq', '/ opens Search on Home'); pg.keyboard.press('Escape') if pg.locator('#srch').count() else None
    pg.goto(U+'#/records'); pg.wait_for_timeout(250)
    # editor
    pg.click('[data-open="c1"]'); pg.wait_for_timeout(250)
    check('Saved on this device' in pg.inner_text('#status'), 'status says Saved on this device')
    a=pg.locator('#main input[data-f="patient"]').bounding_box(); m=pg.locator('#main input[data-f="mrn"]').bounding_box()
    check(abs(a['y']-m['y'])<4 and m['x']>a['x']+200, 'short boxes sit two to a row at 1440 px: %s %s'%(a,m))
    check(not pg.locator('#side').is_visible(), 'no side panel at 1440 px')
    pg.locator('#main input[data-f="patient"]').click(); pg.keyboard.press('Alt+ArrowDown'); pg.wait_for_timeout(200)
    check(pg.evaluate(cur_sec)=='1', 'Alt+Down goes to the next section'); pg.keyboard.press('Alt+ArrowUp'); pg.wait_for_timeout(200)
    check(pg.evaluate(cur_sec)=='0', 'Alt+Up goes back')
    pg.keyboard.press('Control+f'); check(pg.evaluate("document.activeElement.id")=='find', 'Ctrl+F in a record focuses Find in this record')
    pg.keyboard.press('Escape'); pg.locator('#main input[data-f="patient"]').click()
    pg.keyboard.press('Control+s'); pg.wait_for_timeout(100); check('saved' in pg.inner_text('.toast').lower(), 'Ctrl+S says it is saved')
    pg.keyboard.press('Control+e'); pg.wait_for_timeout(250); check(pg.locator('.scrim').count()==1, 'Ctrl+E opens Export')
    pg.keyboard.press('Escape'); pg.wait_for_timeout(100)
    pg.screenshot(path=os.path.join(out,'laptop-case-1440.png'))
    # drop a Word file in the editor: opens it as a new record
    n0=pg.evaluate("Object.keys(JSON.parse(localStorage.getItem('psyCaseApp.v1')).cases).length")
    pg.evaluate(DROP, [base64.b64encode(open(docx,'rb').read()).decode(), 'case_form.docx']); pg.wait_for_timeout(1500)
    n1=pg.evaluate("Object.keys(JSON.parse(localStorage.getItem('psyCaseApp.v1')).cases).length")
    check(n1==n0+1 and 'opened from Word file' in pg.inner_text('body'), 'dropping a Word file opens it as a record (%d -> %d)'%(n0,n1))
    pg.keyboard.press('Escape')
    pg.evaluate(DROP, [base64.b64encode(b'hello').decode(), 'notes.txt']); pg.wait_for_timeout(200)
    check('opens Word files' in pg.inner_text('.toast'), 'other files get a plain message')
    cx.close()
    # wide monitor: side panel
    cx, pg = page(1920, 1080); pg.click('[data-open="c1"]'); pg.wait_for_timeout(300)
    sd=pg.locator('#side'); check(sd.is_visible() and 'this record' in sd.inner_text().lower(), 'side panel at 1920 px')
    check("other documents" in sd.inner_text().lower(), 'side panel lists the patient\'s other documents')
    btn=sd.locator('[data-sb]').first
    if btn.count():
        want=btn.get_attribute('data-sb'); btn.click(); pg.wait_for_timeout(250); check(pg.evaluate(cur_sec)==want, 'a Still blank link goes to that section')
    else: errs.append('no Still blank links in the side panel')
    pg.screenshot(path=os.path.join(out,'laptop-case-1920.png'))
    # backup drop restores (on the home screen)
    pg.goto(U); pg.wait_for_timeout(300)
    bk=json.dumps({'app':'psychinterview','kind':'backup','format':1,'made':1,'cases':{'zz1':{'id':'zz1','kind':'case','created':1,'updated':1,'data':{'patient':'Drop Test'}}}})
    pg.evaluate(DROP, [base64.b64encode(bk.encode()).decode(), 'backup.json']); pg.wait_for_timeout(400)
    check('Restore from backup' in pg.inner_text('body'), 'dropping a backup file opens Restore')
    cx.close()
    # OPD scan steps include the laptop way
    cx, pg = page(1280, 800); pg.evaluate("()=>{ const s=JSON.parse(localStorage.getItem('psyCaseApp.v1')); s.cases.o1={id:'o1',kind:'op',created:1,updated:1,data:{}}; localStorage.setItem('psyCaseApp.v1',JSON.stringify(s)); }")
    pg.reload(); pg.wait_for_timeout(300); pg.click('[data-open="o1"]'); pg.wait_for_timeout(250)
    i=pg.evaluate("SCHEMAS.op.sections.findIndex(s=>s.id==='opScan')"); pg.click('#railList [data-sec="%d"]'%i); pg.wait_for_timeout(200)
    pg.click('#scanHow'); pg.wait_for_timeout(150); t=pg.inner_text('.sheet')
    check('On a laptop' in t and 'Snipping Tool' in t and 'Preview' in t, 'How to scan has laptop steps'); cx.close()
    # iPad: no install hint, no side panel at 1180
    cx, pg = page(1180, 820, has_touch=True, user_agent='Mozilla/5.0 (iPad; CPU OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1')
    check(pg.locator('#instCard').count()==0, 'no install hint on an iPad'); cx.close()
print('laptop checks done'); print('errors', errs)
