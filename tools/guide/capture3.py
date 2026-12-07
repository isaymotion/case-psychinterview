from common import *
start('/home/claude/case-psychinterview', 8901)
with sync_playwright() as p:
    b=p.chromium.launch(); cx=b.new_context(viewport={'width':1180,'height':820}, device_scale_factor=2)
    pg=cx.new_page(); pg.goto(U); pg.wait_for_timeout(400)
    pg.evaluate(SEED, DATA); pg.goto(U); pg.wait_for_timeout(400)
    pg.click('[data-open="c1"]'); pg.wait_for_timeout(500); pg.click('[data-sec="7"]'); pg.wait_for_timeout(300)
    el=pg.locator('text=Little interest or pleasure').first
    rows=pg.evaluate("""(()=>{const lab=[...document.querySelectorAll('*')].find(e=>e.children.length==0&&/Little interest or pleasure/.test(e.textContent));
      let r=lab; while(r && r.querySelectorAll('button').length<4) r=r.parentElement; const blk=r.parentElement;
      const sc=[2,3,2,2,1,2,1,1,1]; const rs=[...blk.children].filter(c=>c.querySelectorAll('button').length==4);
      rs.forEach((c,i)=>c.querySelectorAll('button')[sc[i]??0].click()); return rs.length})()""")
    print(rows); pg.wait_for_timeout(300)
    pg.evaluate("[...document.querySelectorAll('*')].find(e=>e.children.length==0&&/Little interest or pleasure/.test(e.textContent)).scrollIntoView({block:'center'})"); pg.wait_for_timeout(300)
    pg.screenshot(path='shots/05b-phq9.png')
