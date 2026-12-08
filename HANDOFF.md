# PsychInterview — handoff (updated 2026-12-08, v48 second sample patient with OPD visits)

Detail lives in `REFERENCE.md` on this branch (architecture of every form, field type, export, genogram, lock, navigation and scales; full release history; test details). Read this file first, then the part of REFERENCE.md you need.

## 1. Project and audience
- **What:** PsychInterview, an offline iPad web app for psychiatry residents at Mariveles Mental Wellness and General Hospital (MMWGH). Residents enter interview data and export Word files, slides and other clinical documents. Owner: Ma. Isabella P. Navarro, MD (GitHub `isaymotion`). She does not code: explain plainly.
- **Repo:** `isaymotion/case-psychinterview` (public). `main` = live site on GitHub Pages: https://isaymotion.github.io/case-psychinterview/
- **Branches:** `main` (the site); `dev-tools` (tools, this file, REFERENCE.md; never merge into main); `store` (the App Store version, another chat's work, see §6); old feature branches are merged and can be ignored.
- **Files on main:** `index.html` (whole app, ~5,000 lines: config, forms, Word writer/reader, UI, CSS), `slides.js` (`CaseSlides`), `pdf.js` (`CasePDF`), `sw.js` (offline cache), `privacy.html` (for the store listing), `manifest.webmanifest`, `templates/`, `fonts/`, icons, `tools/`.
- **Sister repo:** `isaymotion/genogram` (Genogram app). Its own handoff is `HANDOFF.md` on its `dev-tools` branch. The genogram drawing code is shared (see §3).

## 2. Fixed rules
- Name **PsychInterview** everywhere. Never change internal ids: cache prefix `case-mse-`, storage key `psyCaseApp.v1`, any form field id, any rating-scale item label (they are storage keys).
- Home-screen attribution: "Web app developed in 2026 by Isabella Navarro, MD. Latest version <date>. isaymotion@gmail.com" (`const VERSION=` in index.html, updated each release). Formal documents: "Ma. Isabella P. Navarro". Residents are "first/second/third years", never "PGY".
- Never break old data: renamed labels go in `alias:[...]`, retired fields get `legacy:true`; old Word files must still import.
- No patient data in the repo (public). Tests use the fictional fixture only.
- Rating scales: only free-to-use instruments, item labels as short paraphrases in the app's own words (never questionnaire text; never MMSE/MoCA forms).
- Every release: `CACHE` in sw.js +1, VERSION date, a `CHANGELOG` entry at the top of index.html (next `id`, `v:'vNN'`), tests pass, then push.
- **Publishing (her standing instruction):** push straight to `main`, no PR, no asking; then tell her what went live. If the push is blocked, `add_repo` with `access: push`; if still blocked, say so plainly.
- Her preference: use subagents for simpler tasks; Claude keeps design, clinical content and final review.

## 3. Architecture (short; full version in REFERENCE.md §1)
- Records: `localStorage['psyCaseApp.v1'] = {cases:{id:{id,kind,created,updated,data,at,exported}}, last:{settings}}`. Kinds: `case`, `pn`, `dc`, `mc`, `ca`, `ho`, `sp`, `op` (OPD note, v44). Forms: `SCHEMAS[kind] = {sections,…}`; a section is `{id, num, title, fields:[…]}`; a field e.g. `{t:'radio', id:'progRating', label:'Prognosis', o:['Good','Fair','Guarded','Poor']}`.
- Word: `DocxGen.build(d, kind, {layout, geno})` (case layouts `protocol` and `form`); data is embedded as JSON so files reopen exactly. Import: `DocxImport.fileToData(file)`.
- Screens: `renderHome`, `renderNews`, `renderEditor` → `renderRail` + `renderSection`. Address `#/r/<id>/<section>` / `#/news`; all section moves go through `goSec(i, fieldId)`.
- Genogram: shared block between `BEGIN shared block` / `END shared block` in index.html. **Edit it only in the Genogram repo** (`js/genogram-engine.js`) and copy with `python3 tools/sync_engine.py ../case-psychinterview` from a genogram clone (`--check` compares).

## 4. Per-unit recipe
1. In the clone: `git status`, `git fetch origin && git log --oneline -3 origin/main`, read What's new (`CHANGELOG`) for other chats' releases, `git pull`.
2. Edit with small exact replacements (Python `str.replace` with an assert). A new field type touches `isFilled`, `fieldHTML`, handlers, Word export, import, `extText`, slides `sectionBlocks`.
3. Add or extend a test in `../dt/tools/tests/` and add it to `run_all.sh`. Look at screenshots for visual changes.
4. Commit as `wip`; `git fetch` + rebase on `origin/main`; then number the release: `python3 ../dt/tools/bump.py "$PWD" entry.txt` (entry text uses `ID` and `VER` placeholders; the script reads the live cache number and top What's new id).
5. Run the full suite, count `errors []` lines, then in a separate command: `SESSION=<session url> bash ../dt/tools/release.sh "<subject>" "<body>" "<dev-tools subject>"` (amends the wip commit, refuses to push if main moved, pushes main and dev-tools).
6. Update §6 and §7 here (and the project doc `claude/handoff.md`).

## 5. Commands
```
git clone https://github.com/isaymotion/case-psychinterview && cd case-psychinterview
git config remote.origin.fetch '+refs/heads/*:refs/remotes/origin/*' && git fetch origin
git worktree add ../dt origin/dev-tools && (cd ../dt && git checkout -B dev-tools)
pip install python-docx --break-system-packages     # playwright + Chromium preinstalled
bash ../dt/tools/tests/run_all.sh "$PWD"
```
Passing (v48, 2026-12-08 on main `7aaf6e3`): **twelve `errors []` lines** (t_guide.py added in v47, t_laptop.py in v46; t_opd.py from v44 also validates its Word files), no Traceback, "screens visited: 85 across 7 records". A blank line under a `==` heading means that test crashed. Genogram side (from a genogram clone with its dev-tools at `../gdt`): `python3 -I ../gdt/tools/tests/t_psych.py ../case-psychinterview` (9 of 9), `t_couples.py "$PWD" ../case-psychinterview` (14 of 14), `python3 tools/sync_engine.py ../case-psychinterview --check` ("In step"). More in REFERENCE.md §3.
OPD extras (not in run_all): `node ../dt/tools/tests/t_opd_json.js "$PWD/index.html" ../dt/tools/tests/out` then `python3 -I ../dt/tools/opd/case_summary_pdf.py ../dt/tools/tests/out/app_case.json /tmp/x.pdf` (her builder must accept the app's JSON; 2 pages). App Store branch (worktree `../store`, `git worktree add ../store origin/store && (cd ../store && git checkout -B store)`): `bash ../dt/tools/tests/run_all.sh ../store` (12 of 12 since v47: t_home and t_family now start without the sample patient) and `python3 ../dt/tools/tests/t_gate_store.py ../dt/tools/tests ../store` (paywall: True/True, errors []).

## 6. Status
| Area | State |
|---|---|
| Case form (29 sections + MSE), protocol and form Word export, 6 other document kinds, slides (5 designs, pptx/pdf/Google), Google Docs export | Live |
| v30–v36: home screen, What's new, delete + undo, theme/text size, records by patient, backup/restore, Export all, passcode lock | Live 2026-11-12 |
| v39 navigation (resume, Continue card, find, what's still blank, 3-state dots, patient's documents, back swipe/reload) | Live 2026-11-13 |
| v41 Word file with initials / "Patient A", backup reminder | Live 2026-11-13 |
| v43 PHQ-9 and GAD-7 with automatic totals (case §6 ROS, progress note Objective; Word, slides, "Last documented") | Live 2026-11-13, commit 26bcc8a |
| v37, v38, v40, v42 | Genogram chat's releases (shared genogram, in step with Genogram 1.7.0) |
| **v44 OPD notes** (kind `op`): initial consult / follow-up, Scan Text + "Sort into note", Claude case JSON import, case summary PDF (on-device, `OpdPDF`) / Word / text from one case JSON (`opdCaseJSON`), initials by default + privacy scan | Live 2026-12-07, main `176e636` + v45 fix `57f5c01` (Word schema order); ported to `store` `29476f2` + `fb25083`. Detail: REFERENCE.md §1 "OPD notes" and `tools/opd/HANDOFF-opd.md` |
| **v46 laptop use** (asked 2026-12-07; she wants it on the App Store copy too, for MacBook Air / Mac Pro): "this device" wording (What's new history and iPadOS messages left as they were); shortcuts `shortcutsSheet()` + one keydown listener (⌘/Ctrl+F find, ⌥/Alt+↓/↑ sections, ⌘/Ctrl+E export, ⌘/Ctrl+S saved toast, Esc closes the top `.scrim` / clears find / closes rail, ? list), links in home footer (`.kbd-only`, mouse only), Aa sheet and side panel; ≥1300 px `.fields` grid pairs `text` fields (`.field.short`); ≥1500 px `#side` panel (`renderSide`, debounced from `updateRailDots`); drop a .docx (importFile) or .json (backupOpen, home first); laptop steps in How to scan; install hint card on desktop browsers (`installHint()`, `beforeinstallprompt`, hidden with `window.PINative`, `store.last.installHintOff`) | Live 2026-12-07, main `e6f0bc8`, store `37e63b5` (patch applied cleanly). Test `t_laptop.py`. |
| **v47 How to use + sample patient** (asked 2026-12-08): in-app guide `renderGuide()` at `#/guide` (home top bar "How to use", footer, empty state), text from `guide.js`, **generated** from `tools/guide/guide.html` by `python3 tools/guide/make_inapp.py tools/guide/guide.html <app>` (titled figure captions kept as paragraphs, pictures and "Figure N" dropped; never edit guide.js by hand); `GUIDE_TRY` buttons open the sample at a section / Export / Slides; PDF at `guide/PsychInterview-User-Guide.pdf` on main (4 MB, not precached; store links to the website copy). Sample patient `SAMPLE_FAMILY` + `sampleData()` + `addSample(force)`: added on first launch only (empty store, no `last.sampleAdded`); an existing store gets `sampleAdded=-1` so she never appears on her own later; `rec.sample` shows a "Sample" tag; her data is validated against the form in t_guide.py. Clinical content: MDD single episode moderate, outpatient, PHQ-9 14 (item 9 = 1), GAD-7 6, 8-person genogram. | Live 2026-12-08, main `055d08b`, store `19369ba` (store's own v43 sample replaced). |
| **v48 second sample patient** (asked 2026-12-08): Jose Protacio Santos, 32 M, schizophrenia, `sampleOpdVisits(now)`: 5 OPD notes (initial consult 136 days before he is added, follow-ups at 122, 94, 52 (2 weeks late after missed doses), 24; last next-follow-up 4 days ahead), MRN SAMPLE-0002, risperidone → akathisia + propranolol → relapse off meds → bedtime dosing, LAI being arranged. `addSample(which)`: no argument = first launch, adds both; `'case'` / `'opd'` = that one on request (opens Maria Clara's case / Jose's latest visit). How to use has a card for each; Try it in §9 exports his case summary. Companion field has no relatives' names (the privacy check does not scan it); "his mother" + "Less …" once tripped the check as a name, so wording matters. | Live 2026-12-08, main `7aaf6e3`, store (port commit after `19369ba`). |
| `privacy.html` on main | Added 2026-11-26 by the App Store chat (commit 101ffc3); no app change, cache still v43 |
| **`store` branch** (App Store version) | Built by another chat 2026-11-26, branched from v43: Capacitor 8 wrapper (`native/`, app ID `com.isaymotion.psychinterview`), monthly subscription with 2 free patients, sample patient, Face ID unlock, daily automatic backups, own slide templates and letterhead, listing text and screenshots, cloud build workflow `.github/workflows/ios.yml`. Its `index.html` differs from main (+250 lines). Read `native/README.md` on that branch before touching it. **Owner decision 2026-12-07: features go to both the website and the App Store copy**; port by patch (`git diff` of the main release, `git apply -3` on store; never merge main). Since v47 the whole suite passes on `store` too (12 of 12). |
| Genogram app | main 1.8.1 + landing page (web app replaced by a landing page 2026-11; phone version on its `store` branch; Apple developer membership active 2026-11-24). Owned by the Genogram chat. |
| Not yet seen by her on a real iPad | v46 on a real laptop and on her Mac in the App Store copy (Designed for iPad: file drop into the window, share sheet, Touch ID, shortcuts in WKWebView); v30–v44 (back swipe, `zoom` text sizes in Safari, share sheet for several files, lock keypad, Scan Text into the chart box, PDF share, clipboard copy), Google export with her Gmail |
| Filipino safety-plan wording | Awaiting review by a Filipino-speaking clinician |
| **User guide PDF** (new users, 27 pages, 37 screenshots, sample protocol and slides) | Made 2026-12-07 for v45; updated for v46, then for v47 and **v48 on 2026-12-08** (30 pages; v48 box describes both sample patients; sample patient box in §2, "Where is this guide in the app?" in Quick answers, screenshots retaken with the How to use button; images at 1300 px q72, 4 MB). The same file is on main as `guide/PsychInterview-User-Guide.pdf`: after rebuilding the PDF, copy it there and rerun `make_inapp.py` in the same release. Sources and rebuild steps: `tools/guide/` on this branch (fictional fixture only). Rebuild after big UI changes. |

## 7. Next steps
- Nothing is in progress (v48 second sample patient done on main and store, 2026-12-08). Possible app gap noticed: the OPD privacy check does not look at the Companion field, so a relative's name typed there goes into an initials-only export. Possible follow-ups: her checks on a laptop and her Mac. Offered to her on 2026-12-07, not yet answered: (1) an "OPD summary" button on the home screen's patient card (beside "Export all", for patients with OPD notes) that opens the same export sheet with scope = case summary; (2) choosing which visits go into a case summary (tick boxes or a date range). The compilation itself already exists: Export in any OPD note > "Case summary (N visits)" > PDF / Word / text (`opdExportSheet`, `opdMake`). Any OPD change goes to main and then to `store` by patch.
- OPD next steps are also in `tools/opd/HANDOFF-opd.md` §7 (her real-iPad checks, one real case via Import from Claude). Ask her what she wants next, and how v39–v43 feel on her iPad (especially the back swipe and the rating-scale item wording, which cannot be reworded later without a migration).
- Next release number: **do not trust a number here.** Live is cache `v48`, What's new id 31; use `bump.py` after fetching.
- **Website vs App Store version:** she wants features in both (2026-12-07). Port each main release to `store` by patch, keep the subscription rule (new patients go through `patientAllowed()`/`patientCounted()`), run the suite on the store folder, push `store`. The App Store chat still owns builds/listing; note ports in `native/README.md`.
- 2026-12-07 she asked whether the full name can stay in exports for the chart: yes (case Word file defaults to Full name; OPD export and slides have a Full name choice; other documents always use it). Offered, not yet answered: OPD export sheet remembering the last name choice like the slides do, or a "chart copy" shortcut. No code changed.
- Ideas not yet offered: more free-to-use scales (AUDIT-C, C-SSRS screener need a licence check), a chart of scale scores across progress notes, name choice for progress-note and discharge Word files, Back closing an open sheet first, Filipino scale labels, a custom lock keypad, encrypting stored records with the passcode (large change).
- Older follow-ups (Google Slides fonts check, slide text floor, genogram limits) are in REFERENCE.md §4.

## 8. Pitfalls learned
- `release.sh` defaults to `/home/claude/work/...`: run it as `APP=$PWD DT=../dt SESSION=... bash ../dt/tools/release.sh ...` from the clone. Its co-author line is in `TAIL`: match the attribution the session gives you. A push 403 means write access is not attached yet: `add_repo` with `access: push`, then push again (the amended commit is already made).
- Other chats release to main often (Genogram chat, App Store chat). Fetch before planning and right before pushing; rebasing always conflicts in `CHANGELOG` (and sometimes `sw.js`): keep both entries, yours gets the next id and cache number.
- While the Genogram chat is mid-release, `sync_engine.py --check` can say DIFFERENT for a few minutes: fetch again, never copy the block yourself.
- Write access must be attached to the session (`add_repo`, `access: push`); `register_repo_root` wants the path it names (`/home/claude/<repo>`), or omit `directory`. `gh pr create` fails (GraphQL blocked); use `gh api` REST if a PR is ever needed. Pages build status API is blocked: tell her to wait 1–2 min and reopen.
- Shallow single-branch clone: set the fetch refspec (§5) once.
- At the start of every turn run `git status` and `git log -3`: context has been cut mid-task before.
- Tests: start the server inside the test (`serve.py`); hidden rail needs `textContent`; file pickers need `expect_file_chooser`; idle lock uses `page.clock.install()`; the app saves on `pagehide`, so open a fresh page after swapping `localStorage`; an address with a place reopens that place, so `goto` the bare URL for the home screen; count `errors []` lines before releasing, not in the same command.
- docx: `<w:jc>` after other pPr items, then `<w:rPr>`; use complex fields, not `w:fldSimple` (Google Docs drops its formatting); validate with `/mnt/skills/public/docx/scripts/office/validate.py`.
- Slides: judge text size from `sz=` in the pptx XML, not thumbnails.
- The Stanley-Brown safety plan wording is copyrighted: keep the app's own six-step wording with the credit line.

## 9. Files to re-attach
- None for app work. The hospital's `Case_Presentation_Protocol_Format.docx` only if the protocol layout must be re-matched (logos are already embedded).
