# v51: PWD certificate (kind pw) and the header picker shared with the medical certificate and clinical abstract.
# Usage: python3 t_pwd.py <tests dir> <app dir> <out dir>
import sys, os, io, zipfile, json, re
T, APP, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
sys.path.insert(0, T)
from serve import start
from playwright.sync_api import sync_playwright
PORT = 8841; start(APP, PORT); U = f'http://127.0.0.1:{PORT}/index.html'
errors = []
def check(ok, msg):
    if not ok: errors.append(msg)
def docx_text(path):
    z = zipfile.ZipFile(path); x = z.read('word/document.xml').decode()
    return z, x, re.sub(r'<[^>]+>', ' ', x)
PNG = os.path.join(APP, 'icon-192.png')
with sync_playwright() as p:
    b = p.chromium.launch(); cx = b.new_context(viewport={'width':1180,'height':820}, accept_downloads=True)
    pg = cx.new_page(); cons = []
    pg.on('pageerror', lambda e: cons.append(str(e)))
    pg.goto(U); pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_timeout(700)   # first launch: two sample patients
    check(pg.locator('#newpw').count() == 1, 'Home has no PWD certificate tile')
    # tile order: after Clinical abstract
    ids = pg.evaluate("[...document.querySelectorAll('.tiles button')].map(b=>b.id)")
    check(ids.index('newpw') == ids.index('newca') + 1, f'PWD tile not right after Clinical abstract: {ids}')
    pg.click('#newpw'); pg.wait_for_timeout(300)
    src = pg.locator('.sheet [data-src]').filter(has_text='Jose').first
    check(src.count() == 1, 'Jose Protacio Santos not offered as a source')
    src.click(); pg.wait_for_timeout(500)
    d = pg.evaluate("(()=>{const s=JSON.parse(localStorage.getItem('psyCaseApp.v1')); return Object.values(s.cases).find(c=>c.kind==='pw')})()") or {}
    data = d.get('data', {})
    check('Santos' in data.get('patientName',''), f"name not copied: {data.get('patientName')}")
    check('Psychosocial Disability' in (data.get('disType') or []), 'psychosocial not pre-ticked')
    check('chizophrenia' in data.get('diagnosis',''), f"diagnosis not copied: {data.get('diagnosis')!r}")
    check(data.get('setting') == 'Outpatient', 'setting not Outpatient from an OPD note')
    # header picker: Custom with typed lines (only MMWGH is built in since v52)
    pg.click('[data-sec="0"]') if pg.locator('[data-sec="0"]').count() else None
    pg.wait_for_timeout(200)
    check(pg.locator('button', has_text='Makati').count() == 0, 'a removed hospital is still a header choice')
    pg.locator('button', has_text='Custom').first.click(); pg.wait_for_timeout(300)
    pg.fill('[data-f="instName"]', 'Sample General Hospital'); pg.fill('[data-f="instAddress"]', '1 Sample Street'); pg.wait_for_timeout(1500)
    last = pg.evaluate("JSON.parse(localStorage.getItem('psyCaseApp.v1')).last")
    check(last.get('instName') == 'Sample General Hospital' and last.get('headPreset') == 'Custom', 'custom header not remembered on the device: %r' % {k: last.get(k) for k in ('headPreset','instName')})
    # own logo
    pg.locator('button', has_text='My own logo').first.click(); pg.wait_for_timeout(300)
    check(pg.locator('#logoPick').count() == 1, 'no Choose logo button for My own logo')
    with pg.expect_file_chooser() as fc: pg.click('#logoPick')
    fc.value.set_files(PNG); pg.wait_for_timeout(800)
    check(bool(pg.evaluate("JSON.parse(localStorage.getItem('psyCaseApp.v1')).last.ownLogo")), 'own logo not saved')
    # preview
    n = pg.locator('#rail [data-sec]').count()
    pg.click(f'[data-sec="{n-1}"]'); pg.wait_for_timeout(300)
    prev = pg.locator('article.cert').inner_text()
    check('CERTIFICATE OF DISABILITY' in prev and 'Sample General Hospital' in prev, 'preview lacks title or header')
    check(pg.locator('article.cert header img.lg').count() == 1, 'preview lacks the own logo')
    pg.screenshot(path=os.path.join(OUT, 'pwd_preview.png'), full_page=True)
    # Word export
    pg.click('#export'); pg.wait_for_timeout(500)
    btn = pg.locator('.sheet button', has_text=re.compile('Share|Save|Download')).first
    with pg.expect_download(timeout=30000) as dl:
        if pg.locator('#wshare').count(): pg.click('#wshare')
        else: btn.click()
    f = os.path.join(OUT, 'pwd.docx'); dl.value.save_as(f)
    z, x, txt = docx_text(f)
    check('CERTIFICATE OF DISABILITY' in txt and 'Sample General Hospital' in txt, 'Word file lacks title or header')
    check('word/media/logo-left.png' in z.namelist() and 'word/media/logo-right.png' not in z.namelist(), 'Word file: own logo missing or a second logo present')
    check('PTR No.' in txt and '☒' in txt, 'Word file lacks PTR line or ticked box')
    if pg.locator('.sheet [data-close]').count(): pg.click('.sheet [data-close]')
    # reopen from Word
    pg.goto(U + '#/records'); pg.reload(); pg.wait_for_timeout(500)
    before = pg.evaluate("Object.keys(JSON.parse(localStorage.getItem('psyCaseApp.v1')).cases).length")
    with pg.expect_file_chooser() as fc: pg.click('#imp')
    fc.value.set_files(f); pg.wait_for_timeout(1200)
    after = pg.evaluate("JSON.parse(localStorage.getItem('psyCaseApp.v1'))")
    pws = [c for c in after['cases'].values() if c['kind'] == 'pw']
    check(len(after['cases']) == before + 1 or len(pws) >= 1, 'Word file did not reopen')
    check(any(c['data'].get('instName') == 'Sample General Hospital' and c['data'].get('limits','') == (data.get('limits') or '') for c in pws), 'reopened PWD certificate lost the header')
    # medical certificate with MMWGH logos: new record picks up the last header (custom); switch to MMWGH
    pg.goto(U); pg.wait_for_timeout(400); pg.click('#newmc'); pg.wait_for_timeout(300); pg.click('.sheet [data-blank]'); pg.wait_for_timeout(500)
    check(pg.locator('[data-f="instName"]').input_value() == 'Sample General Hospital', 'medical certificate did not start with the last header')
    pg.locator('button', has_text='Mariveles Mental Wellness and General Hospital').first.click(); pg.wait_for_timeout(400)
    check(pg.locator('[data-f="instTop"]').input_value().startswith('Republic of the Philippines'), 'MMWGH preset did not fill the top line')
    pg.click('#export'); pg.wait_for_timeout(500)
    with pg.expect_download(timeout=30000) as dl:
        if pg.locator('#wshare').count(): pg.click('#wshare')
        else: pg.locator('.sheet button', has_text=re.compile('Share|Save|Download')).first.click()
    f2 = os.path.join(OUT, 'mc_logos.docx'); dl.value.save_as(f2)
    z2, x2, t2 = docx_text(f2)
    check('word/media/logo-right.png' in z2.namelist() and 'MEDICAL CERTIFICATE' in t2 and 'Republic of the Philippines' in t2, 'medical certificate Word file lacks the MMWGH logos or top line')
    # an old certificate without the new fields still exports without logos
    pg.goto('about:blank'); pg2 = cx.new_page(); pg2.goto(U+'#/records'); pg2.wait_for_timeout(300); pg = pg2; pg.on('pageerror', lambda e: cons.append(str(e)))
    pg.evaluate("""(()=>{const s=JSON.parse(localStorage.getItem('psyCaseApp.v1')); s.cases.old1={id:'old1',kind:'mc',created:1,updated:1,data:{instName:'Old Hospital',instDept:'Department of Psychiatry',patientName:'Old Patient',certDate:'Jan 1, 2026'}}; localStorage.setItem('psyCaseApp.v1',JSON.stringify(s));})()""")
    pg.close(); pg = cx.new_page(); pg.on('pageerror', lambda e: cons.append(str(e)))   # the app saves on pagehide: a fresh page reads the swapped storage
    pg.goto(U + '#/records'); pg.wait_for_timeout(600); pg.click('[data-open="old1"]'); pg.wait_for_timeout(400)
    pg.click('#export'); pg.wait_for_timeout(500)
    with pg.expect_download(timeout=30000) as dl:
        if pg.locator('#wshare').count(): pg.click('#wshare')
        else: pg.locator('.sheet button', has_text=re.compile('Share|Save|Download')).first.click()
    f3 = os.path.join(OUT, 'mc_old.docx'); dl.value.save_as(f3)
    z3, x3, t3 = docx_text(f3)
    check(not any(n.startswith('word/media/') for n in z3.namelist()) and 'Old Hospital' in t3 and '<w:drawing>' not in x3, 'old certificate gained a logo or lost its header')
    # v51: a picture of the whole letterhead, and headers saved by name (a colleague's own clinic header)
    from PIL import Image as _I
    wide = os.path.join(OUT, 'letterhead_test.png'); _I.new('RGB', (1200, 220), (30, 90, 160)).save(wide)
    pg.goto(U); pg.wait_for_timeout(400); pg.click('#newpw'); pg.wait_for_timeout(300); pg.click('.sheet [data-blank]'); pg.wait_for_timeout(500)
    pg.fill('[data-f="instName"]', 'Bernardo Psychiatry Clinic'); pg.wait_for_timeout(200)
    pg.locator('button', has_text='Header image').first.click(); pg.wait_for_timeout(300)
    check(pg.locator('#himgPick').count() == 1, 'no Choose header image button')
    with pg.expect_file_chooser() as fc: pg.click('#himgPick')
    fc.value.set_files(wide); pg.wait_for_timeout(900)
    hi = pg.evaluate("JSON.parse(localStorage.getItem('psyCaseApp.v1')).last.headImg")
    check(bool(hi) and hi.get('w') == 1200 and hi.get('h') == 220, f'header image not saved with its size: {hi and {k:hi[k] for k in ("w","h")}}')
    pg.click('#myHeadSave'); pg.wait_for_timeout(300); pg.fill('#myHeadName', 'Dr. Bernardo clinic'); pg.click('.sheet [data-ok]'); pg.wait_for_timeout(400)
    check(pg.locator('[data-myhead]', has_text='Dr. Bernardo clinic').count() == 1, 'saved header not listed')
    pg.locator('button', has_text='Mariveles Mental Wellness').first.click(); pg.wait_for_timeout(400)
    check(pg.locator('[data-f="instName"]').input_value().startswith('Mariveles'), 'MMWGH preset not applied after saving')
    pg.locator('[data-myhead]', has_text='Dr. Bernardo clinic').click(); pg.wait_for_timeout(400)
    check(pg.locator('[data-f="instName"]').input_value() == 'Bernardo Psychiatry Clinic', 'saved header did not restore the lines')
    n = pg.locator('#rail [data-sec]').count(); pg.click(f'[data-sec="{n-1}"]'); pg.wait_for_timeout(300)
    check(pg.locator('article.cert header.himg img').count() == 1, 'preview does not show the header image')
    pg.click('#export'); pg.wait_for_timeout(500)
    with pg.expect_download(timeout=30000) as dl:
        if pg.locator('#wshare').count(): pg.click('#wshare')
        else: pg.locator('.sheet button', has_text=re.compile('Share|Save|Download')).first.click()
    f4 = os.path.join(OUT, 'pwd_headimg.docx'); dl.value.save_as(f4)
    z4, x4, t4 = docx_text(f4)
    check('word/media/header.jpeg' in z4.namelist() and 'rIdHead' in x4 and 'CERTIFICATE OF DISABILITY' in t4 and 'Bernardo Psychiatry Clinic' not in t4.split('CERTIFICATE')[0], 'Word file: header image missing, or the text lines printed too')
    check(not cons, f'console errors: {cons[:3]}')
    b.close()
print('PWD certificate and header picker checked')
print('errors', errors)
