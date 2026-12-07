# App Store branch only: with no free patients left, a new OPD patient shows the paywall and a follow-up does not (PINative is stubbed).
# Usage: python3 t_gate_store.py <tests folder> <store app folder>
import sys; sys.path.insert(0, sys.argv[1])
from serve import start
from playwright.sync_api import sync_playwright
start(sys.argv[2], 8841); errs=[]
STUB="""window.PINative={FREE_LIMIT:2, sub:{active:false, price:'USD 1.99'}, canAddPatient:()=>false, countPatient(){ window.__counted=(window.__counted||0)+1; }, price(){}, freeLeft:()=>0, incoming:async()=>[], biometry:async()=>({available:false})};"""
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1180,'height':820}); pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.add_init_script(STUB); pg.goto('http://127.0.0.1:8841/index.html'); pg.wait_for_timeout(600)
    pg.evaluate("(()=>{const s=JSON.parse(localStorage.getItem('psyCaseApp.v1')||'{}'); s.cases={a1:{id:'a1',kind:'op',created:1,updated:1,data:{visit:'Initial consult',patient:'Test, A.',datetime:'Oct 3, 2026'}}}; localStorage.setItem('psyCaseApp.v1',JSON.stringify(s));})()"); pg.reload(); pg.wait_for_timeout(500)
    pg.click('#newop'); pg.wait_for_timeout(150); pg.click('[data-blank]'); pg.wait_for_timeout(200)
    t=pg.inner_text('.sheet') if pg.locator('.sheet').count() else ''
    print('paywall on new OPD patient:', 'Subscribe to add more patients' in t)
    pg.evaluate("document.querySelectorAll('.scrim').forEach(x=>x.remove())")
    pg.click('#newop'); pg.wait_for_timeout(150); pg.click('.sheet [data-src]'); pg.wait_for_timeout(300)
    print('follow-up opens without paywall:', 'OPD follow-up' in pg.inner_text('#title'))
    b.close()
print('errors', errs)
