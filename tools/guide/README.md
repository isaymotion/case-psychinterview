# User guide PDF (for new users)

Rebuild after big app changes. Screenshots use the fictional test fixture only.

```
cd <work folder>; mkdir -p shots img
python3 capture.py && python3 capture2.py && python3 capture3.py && python3 capture4.py   # capture4: laptop shots (v46)   # paths inside point to /home/claude/case-psychinterview and ../dt
# shrink shots/*.png to img/*.jpg (1500 px wide), copy icon-512.png to icon.png,
# convert protocol.docx to PDF (soffice) and slides.pdf/protocol.pdf pages to img/slide-NN.jpg, img/doc-N.jpg (pdftoppm)
python3 topdf.py   # writes "PsychInterview User Guide.pdf"
```
First version: 2026-12-07, for app v45 (27 pages). Updated for v47 on 2026-12-08 (30 pages; images resized to 1300 px, quality 72). Also feeds the in-app guide: run make_inapp.py after any change. Earlier: v46 (29 pages): "this device" wording, laptop install steps, laptop scanning, new section 12 "Using it on a laptop or Mac" (figures 38-39).
