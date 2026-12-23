from common import *
CONSULT = re.search(r'CONSULT = """(.*?)"""', src, re.S).group(1)
start('/home/claude/case-psychinterview', 8901)
FIX = """()=>{const s=JSON.parse(localStorage.getItem('psyCaseApp.v1')); const now=Date.now(); let i=0;
  for(const r of Object.values(s.cases)){ r.created=now-864e5*(3+i); r.updated=now-36e5*(2+i*5); i++; }
  s.last.newsSeen=33; s.last.backupAt=now; s.last.installHintOff=1; localStorage.setItem('psyCaseApp.v1',JSON.stringify(s)); }"""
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
    pg=cx.new_page(); pg.goto(U); pg.wait_for_timeout(400); pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_timeout(600)   # first launch: the two sample patients
    pg.evaluate("(()=>{const s=JSON.parse(localStorage.getItem('psyCaseApp.v1')); s.last.newsSeen=33; s.last.installHintOff=1; localStorage.setItem('psyCaseApp.v1',JSON.stringify(s));})()"); pg.reload(); pg.wait_for_timeout(500)
    shot(pg,'01-home-empty')
    pg.evaluate(SEED, DATA); pg.evaluate(FIX); recs(pg)
    shot(pg,'02-home-records')
    pg.click('#menu-btn'); shot(pg,'02b-more'); pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    pg.click('#search-btn'); pg.keyboard.type('dela'); shot(pg,'02c-search'); pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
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
    recs(pg); pg.click('[data-open="r2"]'); pg.wait_for_timeout(400); shot(pg,'15-pn')
    recs(pg); pg.click('[data-open="r7"]'); pg.wait_for_timeout(400); shot(pg,'16-safety')
    recs(pg); pg.click('[data-open="r6"]'); pg.wait_for_timeout(400); shot(pg,'17-handover')
    recs(pg); pg.click('[data-open="r4"]'); pg.wait_for_timeout(400); shot(pg,'17b-medcert')
    def pwd():
        pg.goto(U); pg.wait_for_timeout(400); pg.click('#newpw'); pg.wait_for_timeout(300); pg.locator('.sheet [data-src]').first.click(); pg.wait_for_timeout(500)
        pg.locator('button', has_text='Custom').first.click(); pg.wait_for_timeout(300)
        pg.fill('[data-f="instTop"]',''); pg.fill('[data-f="instName"]','Sample General Hospital'); pg.fill('[data-f="instDept"]','Department of Psychiatry'); pg.fill('[data-f="instAddress"]','1 Sample Street, Sample City'); pg.wait_for_timeout(300)
        pg.click('[data-sec="1"]'); pg.wait_for_timeout(300)
        pg.fill('[data-f="dob"]','May 2, 1981'); pg.fill('[data-f="address"]','Brgy. Poblacion, Makati City')
        n=pg.locator('#rail [data-sec]').count(); pg.click(f'[data-sec="{n-4}"]'); pg.wait_for_timeout(300)
        pg.fill('[data-f="limits"]','Needs reminders and supervision to take medicines; cannot keep regular work because of persistent low mood and poor concentration.')
        pg.click(f'[data-sec="{n-1}"]'); pg.wait_for_timeout(400); pg.wait_for_timeout(4500); pg.evaluate("(()=>{const a=document.querySelector('article.cert'); window.scrollTo(0, a.getBoundingClientRect().top+window.scrollY-80);})()"); pg.wait_for_timeout(300)
        shot(pg,'17c-pwd')
        # leave the next certificates on the MMWGH header
        pg.click('[data-sec="0"]'); pg.wait_for_timeout(300); pg.locator('button', has_text='Mariveles Mental Wellness').first.click(); pg.wait_for_timeout(300)
    step('pwd', pwd)
    def rx():
        pg.goto(U); pg.wait_for_timeout(400); pg.click('#newrx'); pg.wait_for_timeout(300); pg.click('.sheet [data-blank]'); pg.wait_for_timeout(500)
        if pg.locator('button', has_text='Custom').count(): pg.locator('button', has_text='Custom').first.click(); pg.wait_for_timeout(300)
        pg.fill('[data-f="instTop"]',''); pg.fill('[data-f="instName"]','Sample General Hospital'); pg.fill('[data-f="instAddress"]','1 Sample Street, Sample City'); pg.locator('button', has_text='No logo').first.click(); pg.wait_for_timeout(200)
        pg.click('[data-sec="1"]'); pg.wait_for_timeout(200)
        for k,v in (('patientName','Reyes, Ana Liza M.'),('age','34'),('address','Brgy. Poblacion, Sample City'),('allergies','None known')): pg.fill(f'[data-f="{k}"]',v)
        pg.click('[data-sec="2"]'); pg.wait_for_timeout(200)
        for i,(g,d,a,fr,q) in enumerate((('Sertraline','50 mg','1','every morning','30'),('Clonazepam','2 mg','½','at bedtime','15'))):
            if i: pg.click('[data-rxadd]'); pg.wait_for_timeout(200)
            for k,v in (('gen',g),('dose',d),('amt',a),('dur','30 days'),('qty',q)): pg.fill(f'[data-rxi="{i}"][data-rxk="{k}"]',v)
            pg.select_option(f'[data-rxi="{i}"][data-rxk="freq"]',fr)
        pg.click('[data-sec="4"]'); pg.wait_for_timeout(200)
        for k,v in (('rxName','Juan S. Santos, MD'),('rxPrc','0000000'),('rxPtr','0000000'),('rxContact','0900 000 0000'),('rxS2','S2-0000'),('rxS2Exp','Jul 1, 2027')): pg.fill(f'[data-f="{k}"]',v)
        pg.click('[data-sec="5"]'); pg.wait_for_timeout(4500); pg.evaluate("window.scrollTo(0, document.querySelector('article.cert').getBoundingClientRect().top+window.scrollY-80)"); pg.wait_for_timeout(300)
        shot(pg,'17d-rx')
        pg.click('[data-sec="0"]'); pg.wait_for_timeout(300); pg.locator('button', has_text='Mariveles Mental Wellness').first.click(); pg.wait_for_timeout(300)
    step('rx', rx)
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
    recs(pg); step('bk',lambda: pg.click('#bkSave')); shot(pg,'24-backup'); 
    if pg.locator('.sheet [data-close]').count(): pg.click('.sheet [data-close]')
    pg.click('#lockSet'); shot(pg,'25-lock'); pg.click('.sheet [data-close]')
    pg.click('#aa'); shot(pg,'26-aa'); pg.click('.sheet [data-close]') if pg.locator('.sheet [data-close]').count() else pg.click('text=Done')
    pg.keyboard.press('Escape'); pg.goto(U+'#/news'); pg.reload(); pg.wait_for_timeout(400); shot(pg,'27-news')
    # portrait
    pg.set_viewport_size({'width':820,'height':1180}); pg.goto(U); pg.wait_for_timeout(400); shot(pg,'28-portrait-home')
