# Builds guide.js (the in-app "How to use" guide) from guide.html, the source of the PDF guide.
# Usage: python3 make_inapp.py <guide.html> <app folder>     -> writes <app folder>/guide.js
# Pictures are left out (the PDF has them); "Figure N" references are removed.
import re, sys, json
src = open(sys.argv[1], encoding='utf-8').read()
body = src.split('<section class="toc">',1)[1].split('</section>',1)[1]
# a picture whose caption has its own title ("Figure 11. Find in this record. ...") keeps the caption as a paragraph; other pictures are dropped
body = re.sub(r'<figure[^>]*>(?:(?!</figure>).)*?<figcaption><b>Figure \d+\. (.*?)</b>(.*?)</figcaption></figure>', lambda m: '<p><b>%s</b>%s</p>' % (m.group(1), m.group(2)), body, flags=re.S)
body = re.sub(r'<figure.*?</figure>', '', body, flags=re.S)
body = re.sub(r'<div class="pair">\s*((?:<p>.*?</p>\s*)+)</div>', r'\1', body, flags=re.S)
body = re.sub(r'<div class="pair">\s*</div>', '', body)
body = re.sub(r'<p class="small"[^>]*>.*?</p>', '', body, flags=re.S)
body = re.sub(r'<!--.*?-->', '', body, flags=re.S)
body = re.sub(r'\s*\((?:see )?Figures? [0-9][^)]*\)', '', body)
body = re.sub(r'\s*\((?:see )?Fig\. [0-9][^)]*\)', '', body)
body = body.replace('class="btn"', 'class="kbtn"').replace(' style="margin-top:0"', '').replace(' style="width:30%"','').replace(' style="width:38%"','')
parts = re.split(r'<h2><span class="n">(\d+)</span>(.*?)</h2>', body)
out = []
for i in range(1, len(parts), 3):
    html = parts[i+2]
    html = re.sub(r'</?section>', '', html)
    html = re.sub(r'\n\s*\n+', '\n', html).strip()
    out.append({'n': parts[i], 'title': re.sub('<[^>]+>','',parts[i+1]).replace('&amp;','&'), 'html': html})
left = [s['n'] for s in out if re.search(r'Figure \d', s['html'])]
assert not left, 'Figure references left in sections %s' % left
js = '/* In-app guide, generated from tools/guide/guide.html on the dev-tools branch by make_inapp.py. Do not edit by hand. */\nwindow.PI_GUIDE = ' + json.dumps(out, ensure_ascii=False, indent=0) + ';\n'
open(sys.argv[2].rstrip('/') + '/guide.js', 'w', encoding='utf-8').write(js)
print(len(out), 'sections,', len(js)//1024, 'KB')
