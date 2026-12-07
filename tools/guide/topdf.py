from playwright.sync_api import sync_playwright
import pathlib
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    pg.goto('file://'+str(pathlib.Path('guide.html').resolve())); pg.wait_for_timeout(800)
    pg.pdf(path='PsychInterview User Guide.pdf', format='A4', print_background=True, prefer_css_page_size=True,
           display_header_footer=True, header_template='<span></span>',
           footer_template='<div style="font-size:7.5pt;color:#8a94a3;width:100%;text-align:center;font-family:Inter">PsychInterview user guide · page <span class="pageNumber"></span> of <span class="totalPages"></span></div>')
