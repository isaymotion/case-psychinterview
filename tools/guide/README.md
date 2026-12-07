# User guide PDF (for new users)

Rebuild after big app changes. Screenshots use the fictional test fixture only.

```
cd <work folder>; mkdir -p shots img
python3 capture.py && python3 capture2.py && python3 capture3.py   # paths inside point to /home/claude/case-psychinterview and ../dt
# shrink shots/*.png to img/*.jpg (1500 px wide), copy icon-512.png to icon.png,
# convert protocol.docx to PDF (soffice) and slides.pdf/protocol.pdf pages to img/slide-NN.jpg, img/doc-N.jpg (pdftoppm)
python3 topdf.py   # writes "PsychInterview User Guide.pdf"
```
First version: 2026-12-07, for app v45 (27 pages).
