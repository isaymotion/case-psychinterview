# Laptop screenshots for section 12 (v46)
from common import *
start('/home/claude/case-psychinterview', 8901)
FIX = """()=>{const s=JSON.parse(localStorage.getItem('psyCaseApp.v1')); const now=Date.now(); let i=0;
  for(const r of Object.values(s.cases)){ r.created=now-864e5*(3+i); r.updated=now-36e5*(2+i*5); i++; }
  s.last.newsSeen=31; s.last.backupAt=now; localStorage.setItem('psyCaseApp.v1',JSON.stringify(s)); }"""
with sync_playwright() as p:
    b=p.chromium.launch()
    cx=b.new_context(viewport={'width':1440,'height':900}, device_scale_factor=1.5); pg=cx.new_page()
    pg.goto(U); pg.wait_for_timeout(400); pg.evaluate(SEED, DATA); pg.evaluate(FIX); pg.goto(U); pg.wait_for_timeout(500)
    pg.locator('#instCard').scroll_into_view_if_needed(); pg.wait_for_timeout(200); pg.locator('#instCard').screenshot(path='shots/40-install-card.png')
    pg.evaluate("window.scrollTo(0,0)"); pg.keyboard.press('?'); pg.wait_for_timeout(300); pg.locator('.sheet').screenshot(path='shots/42-keys.png')
    pg.keyboard.press('Escape'); pg.click('[data-open="c1"]'); pg.wait_for_timeout(500); pg.click('[data-sec="0"]'); pg.wait_for_timeout(300)
    pg.screenshot(path='shots/43-laptop-pairs.png'); cx.close()
    cx=b.new_context(viewport={'width':1920,'height':1080}, device_scale_factor=1.25); pg=cx.new_page()
    pg.goto(U); pg.wait_for_timeout(400); pg.evaluate(SEED, DATA); pg.evaluate(FIX); pg.goto(U); pg.wait_for_timeout(500)
    pg.click('[data-open="c1"]'); pg.wait_for_timeout(500); pg.click('[data-sec="2"]'); pg.wait_for_timeout(500)
    pg.screenshot(path='shots/41-laptop-wide.png')
print('ok')
