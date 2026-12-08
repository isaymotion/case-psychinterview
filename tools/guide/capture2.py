from common import *
start('/home/claude/case-psychinterview', 8901)
FIX = """()=>{const s=JSON.parse(localStorage.getItem('psyCaseApp.v1')); const now=Date.now(); let i=0;
  for(const r of Object.values(s.cases)){ r.created=now-864e5*(3+i); r.updated=now-36e5*(2+i*5); i++; }
  s.last.newsSeen=31; s.last.backupAt=now; s.last.installHintOff=1; localStorage.setItem('psyCaseApp.v1',JSON.stringify(s)); }"""
with sync_playwright() as p:
    b=p.chromium.launch(); cx=b.new_context(viewport={'width':1180,'height':820}, device_scale_factor=2, accept_downloads=True)
    pg=cx.new_page(); pg.goto(U); pg.wait_for_timeout(400)
    pg.evaluate(SEED, DATA); pg.evaluate(FIX); pg.goto(U); pg.wait_for_timeout(400)
    pg.click('[data-open="c1"]'); pg.wait_for_timeout(500)
    pg.click('[data-sec="7"]'); pg.wait_for_timeout(300)
    pg.evaluate("[...document.querySelectorAll('*')].find(e=>e.children.length==0&&/^PHQ-9/.test(e.textContent)).scrollIntoView({block:'start'})"); pg.wait_for_timeout(300)
    pg.screenshot(path='shots/05b-phq9.png')
    pg.click('[data-sec="14"]'); pg.wait_for_timeout(300)
    pg.evaluate("(()=>{const s=[...document.querySelectorAll('svg')].sort((a,b)=>b.getBoundingClientRect().height-a.getBoundingClientRect().height)[0]; s.scrollIntoView({block:'start'})})()"); pg.wait_for_timeout(300)
    pg.screenshot(path='shots/07b-genogram-picture.png')
    # slides as PDF and Word protocol
    pg.click('#pres'); pg.wait_for_timeout(300); pg.click('.sheet button:has-text("PDF")'); pg.wait_for_timeout(200)
    btn=pg.locator('.sheet button:has-text("Create")').last; print(btn.inner_text())
    btn.click(); pg.wait_for_timeout(6000); pg.screenshot(path='shots/12c-slides-ready.png')

    with pg.expect_download(timeout=60000) as dl: pg.click('#pshare')
    dl.value.save_as('slides.pdf'); pg.wait_for_timeout(500)
    if pg.locator('.sheet [data-close]').count(): pg.click('.sheet [data-close]')
    pg.click('#export'); pg.wait_for_timeout(300)
    pg.click('[data-lay="protocol"]'); pg.wait_for_selector('#wshare', timeout=15000); pg.screenshot(path='shots/11b-word-ready.png')
    with pg.expect_download(timeout=60000) as dl: pg.click('#wshare')
    dl.value.save_as('protocol.docx')
