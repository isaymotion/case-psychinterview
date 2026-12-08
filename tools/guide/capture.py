from common import *
CONSULT = re.search(r'CONSULT = """(.*?)"""', src, re.S).group(1)
start('/home/claude/case-psychinterview', 8901)
FIX = """()=>{const s=JSON.parse(localStorage.getItem('psyCaseApp.v1')); const now=Date.now(); let i=0;
  for(const r of Object.values(s.cases)){ r.created=now-864e5*(3+i); r.updated=now-36e5*(2+i*5); i++; }
  s.last.newsSeen=31; s.last.backupAt=now; s.last.installHintOff=1; localStorage.setItem('psyCaseApp.v1',JSON.stringify(s)); }"""
def shot(pg,name,full=False,el=None):
    pg.wait_for_timeout(350)
    try:
        (pg.locator(el).first.screenshot(path=f'shots/{name}.png') if el else pg.screenshot(path=f'shots/{name}.png', full_page=full)); print('ok',name)
    except Exception as e: print('FAIL',name,e)
def step(name,fn):
    try: fn()
    except Exception as e: print('FAIL step',name,str(e)[:200])
with sync_playwright() as p:
    b=p.chromium.launch(); cx=b.new_context(viewport={'width':1180,'height':820}, device_scale_factor=2)
    pg=cx.new_page(); pg.goto(U); pg.wait_for_timeout(400); pg.evaluate("localStorage.setItem('psyCaseApp.v1',JSON.stringify({cases:{},last:{newsSeen:31,installHintOff:1}}))"); pg.reload()
    shot(pg,'01-home-empty')
    pg.evaluate(SEED, DATA); pg.evaluate(FIX); pg.goto(U); pg.wait_for_timeout(400)
    shot(pg,'02-home-records')
    pg.evaluate("window.scrollTo(0,99999)"); shot(pg,'02b-home-bottom'); pg.evaluate("window.scrollTo(0,0)")
    pg.click('[data-open="c1"]'); pg.wait_for_timeout(500); pg.click('[data-sec="0"]'); shot(pg,'03-case-A')
    step('title', lambda: pg.click('#title')); shot(pg,'04-patient-docs'); pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    if pg.locator('.sheet [data-close]').count(): pg.click('.sheet [data-close]')
    pg.click('[data-sec="7"]'); pg.wait_for_timeout(300); shot(pg,'05-ros')
    step('phq', lambda: pg.locator('text=PHQ-9').first.scroll_into_view_if_needed()); shot(pg,'05b-phq9')
    pg.click('[data-sec="19"]'); shot(pg,'06-mse-appearance')
    pg.click('[data-sec="14"]'); shot(pg,'07-genogram')
    step('geno-pic', lambda: pg.locator('svg').filter(has=pg.locator('text')).last.scroll_into_view_if_needed()); shot(pg,'07b-genogram-picture')
    pg.click('[data-sec="32"]'); shot(pg,'08-formulation')
    pg.click('[data-sec="0"]')
    step('find', lambda: pg.fill('input[placeholder="Find in this record"]','sleep')); shot(pg,'09-find')
    pg.fill('input[placeholder="Find in this record"]','')
    pg.click('#blanks'); shot(pg,'10-blanks'); pg.click('.sheet [data-close]') if pg.locator('.sheet [data-close]').count() else None
    pg.wait_for_timeout(200); pg.click('#export'); shot(pg,'11-export-word'); pg.click('.sheet [data-close]')
    pg.wait_for_timeout(200); pg.click('#pres'); shot(pg,'12-slides'); 
    step('slides-scroll', lambda: pg.evaluate("document.querySelector('.sheet').scrollTop=99999")); shot(pg,'12b-slides-bottom'); pg.click('.sheet [data-close]')
    pg.wait_for_timeout(200); pg.click('#rem'); shot(pg,'13-reminders'); 
    if pg.locator('.sheet [data-close]').count(): pg.click('.sheet [data-close]')
    pg.goto(U); pg.wait_for_timeout(400); pg.click('#newpn'); shot(pg,'14-new-pn'); pg.click('.sheet [data-close]')
    pg.click('[data-open="r2"]'); pg.wait_for_timeout(400); shot(pg,'15-pn')
    pg.goto(U); pg.wait_for_timeout(300); pg.click('[data-open="r7"]'); pg.wait_for_timeout(400); shot(pg,'16-safety')
    pg.goto(U); pg.wait_for_timeout(300); pg.click('[data-open="r6"]'); pg.wait_for_timeout(400); shot(pg,'17-handover')
    pg.goto(U); pg.wait_for_timeout(300); pg.click('[data-open="r4"]'); pg.wait_for_timeout(400); shot(pg,'17b-medcert')
    # OPD
    pg.goto(U); pg.wait_for_timeout(300); pg.click('#newop'); shot(pg,'18-new-op'); pg.click('[data-blank]'); pg.wait_for_timeout(300)
    pg.fill('[data-f="author"]','Santos, J. MD'); pg.fill('[data-f="patient"]','Reyes, Ana Liza M.'); pg.fill('[data-f="mrn"]','26-01234'); pg.fill('[data-f="agesex"]','34/F')
    shot(pg,'19-op-first'); pg.click('#next'); pg.wait_for_timeout(200)
    pg.fill('[data-f="scanRaw"]', CONSULT); shot(pg,'20-op-scan')
    pg.click('#scanHow'); shot(pg,'20b-scan-how'); pg.click('.sheet [data-close]')
    pg.click('#sortScan'); shot(pg,'21-op-sorted'); pg.click('.sheet [data-close]')
    pg.click('#rail button:has-text("Mental status")'); shot(pg,'22-op-mse')
    pg.click('#export'); shot(pg,'23-op-export'); pg.click('.sheet [data-close]')
    # home sheets
    pg.goto(U); pg.wait_for_timeout(300); step('bk',lambda: pg.click('#bkSave')); shot(pg,'24-backup'); 
    if pg.locator('.sheet [data-close]').count(): pg.click('.sheet [data-close]')
    pg.click('#lockSet'); shot(pg,'25-lock'); pg.click('.sheet [data-close]')
    pg.click('#aa'); shot(pg,'26-aa'); pg.click('.sheet [data-close]') if pg.locator('.sheet [data-close]').count() else pg.click('text=Done')
    pg.click('#news'); shot(pg,'27-news')
    # portrait
    pg.set_viewport_size({'width':820,'height':1180}); pg.goto(U); pg.wait_for_timeout(400); shot(pg,'28-portrait-home')
