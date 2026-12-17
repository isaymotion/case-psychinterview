# PsychInterview — handoff (updated 2026-12-17: live is v51 — PWD certificate + header picker; suite 13 of 13; store at v51)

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
- Records: `localStorage['psyCaseApp.v1'] = {cases:{id:{id,kind,created,updated,data,at,exported}}, last:{settings}}`. Kinds: `case`, `pn`, `dc`, `mc`, `ca`, `ho`, `sp`, `op` (OPD note, v44), `pw` (PWD certificate, v51). Forms: `SCHEMAS[kind] = {sections,…}`; a section is `{id, num, title, fields:[…]}`; a field e.g. `{t:'radio', id:'progRating', label:'Prognosis', o:['Good','Fair','Guarded','Poor']}`.
- Word: `DocxGen.build(d, kind, {layout, geno})` (case layouts `protocol` and `form`); data is embedded as JSON so files reopen exactly. Import: `DocxImport.fileToData(file)`.
- Screens (since v49): one shell for home-level screens: `renderHub` (`#/` Home: latest record to continue + every new document), `renderRecords` (`#/records`: saved records, backup, passcode lock), `renderNews` (`#/news`), `renderGuide` (`#/guide`); `renderHome()` now dispatches to Hub or Records. Phone: bottom tab bar Home / Records / More; More (☰) sheet lists every screen; Search sheet (magnifier or `/`); Aa = Display sheet (text size + theme). Editor: `renderEditor` → `renderRail` + `renderSection`, address `#/r/<id>/<section>`; all section moves go through `goSec(i, fieldId)`.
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
**Baseline 2026-12-17 on main `26f1975` (v51): 13 of 13** (the twelve + `t_pwd.py`): thirteen `errors []` lines, no Traceback, "screens visited: 85 across 7 records". Tests open saved records via `U+'#/records'` then `reload()` (since v49). A blank line under a `==` heading means that test crashed. Genogram side (from a genogram clone with its dev-tools at `../gdt`): `python3 -I ../gdt/tools/tests/t_psych.py ../case-psychinterview` (9 of 9), `t_couples.py "$PWD" ../case-psychinterview` (14 of 14), `python3 tools/sync_engine.py ../case-psychinterview --check` ("In step"). More in REFERENCE.md §3.
Helpers: `tools/dev/` (schema dumps for writing sample or test data, `smoke.py` quick check); see its README.
OPD extras (not in run_all): `node ../dt/tools/tests/t_opd_json.js "$PWD/index.html" ../dt/tools/tests/out` then `python3 -I ../dt/tools/opd/case_summary_pdf.py ../dt/tools/tests/out/app_case.json /tmp/x.pdf` (her builder must accept the app's JSON; 2 pages). App Store branch (worktree `../store`, `git worktree add ../store origin/store && (cd ../store && git checkout -B store)`): `bash ../dt/tools/tests/run_all.sh ../store` (12 of 12 since v47: t_home and t_family now start without the sample patient) and `python3 ../dt/tools/tests/t_gate_store.py ../dt/tools/tests ../store` (paywall: True/True, errors []). Store at v51: 13 of 13.

## 6. Status
| Area | State |
|---|---|
| Case form (29 sections + MSE), Word export (protocol + form), 6 other document kinds, slides (5 designs), Google export, home/records, backup, passcode lock, navigation helpers, PHQ-9/GAD-7 (v30–v43) | Live since 2026-11-13. v37/38/40/42 are the Genogram chat's (shared genogram engine). History: REFERENCE.md. |
| **v44–v45 OPD notes** (kind `op`): consult/follow-up, Scan Text + Sort into note, Claude JSON import, case summary PDF/Word/text, initials + privacy scan | Live 2026-12-07 (`176e636`, `57f5c01`), on store. Detail: REFERENCE.md §1, `tools/opd/HANDOFF-opd.md` |
| **v46 laptop use**: shortcuts, wide-screen pairs and side panel, drag and drop, laptop scan steps, install hint, "this device" wording. Test `t_laptop.py`. Detail: REFERENCE.md §6. | Live 2026-12-07, main `e6f0bc8`, store `37e63b5` (patch applied cleanly). Test `t_laptop.py`. |
| **v47 How to use + Maria Clara Santos sample (case with genogram)**: in-app guide `#/guide` from generated `guide.js` (never edit by hand; `tools/guide/make_inapp.py`), PDF on main at `guide/`. Test `t_guide.py`. Detail: REFERENCE.md §6. | Live 2026-12-08, main `055d08b`, store `19369ba` (store's own v43 sample replaced). |
| **v48 Jose Protacio Santos sample (schizophrenia, 5 OPD visits)**: `addSample(which)` adds both on first launch only, either on request from How to use. Detail: REFERENCE.md §6. | Live 2026-12-08, main `7aaf6e3`, store `ccd16be`. |
| **v49 Easier navigation** (another chat, 2026-12-15, main `a246368`): new top bar (back/forward, How to use, Open Word file, Search, Aa=Display), home = Hub, saved records on `#/records`, phone tab bar Home/Records/More, More sheet, record search sheet, separate theme button removed. | Live. Tests updated 2026-12-17 (`f22228b`); store `e830123`; guide covers it since v51. |
| **v50 Offline copy panel** (another chat, main `8beee9d`): `js/offline.js` + `offline-files.json` (written by that chat's `make_offline_list.py`, not in this repo: on each release refresh `cache` to `case-mse-vNN` and the file sizes; v51 did it with a short Python snippet). Website-only: **not ported to store** on purpose. | Live. v51 added null guards in offline.js (it threw when the page redrew mid-check). |
| **v51 PWD certificate + header picker** (2026-12-17, main `7966857` + wording fix `26f1975`): kind `pw` (tile after Clinical abstract; sources case/pn/dc/op/ca; PRWPD disability categories, psychosocial pre-ticked; cause, duration, functional limitations, PRC+PTR; Word letter fits one page). Section A **Header** on `mc`/`ca`/`pw` (`headFields()`, `HEADS` presets: MMWGH with `PROTOCOL_HEAD` logos, Makati Medical Center (Dept. of Neurological Sciences, Section of Psychiatry, 2 Amorsolo St.), Custom; Logo: MMWGH logos / My own logo (`store.last.ownLogo`) / Header image (`store.last.headImg` {b64 JPEG,w,h}, prints full width ≤1 in tall instead of the lines) / No logo; **My headers** = named headers in `store.last.myHeads`, device only, not in backups). Also: top bar fixed size at every text size + 44px buttons, Back from a record opened by address → Records, PTR remembered per doctor (`store.last.ptr`). Guide PDF (32 pp) + guide.js rebuilt for v49–v51. Test `t_pwd.py`. | Live on main and store (`3688c19`). Requested by the owner for a Makati Medical Center colleague (Dr. Carmina Bernardo), who will send her own letterhead later: she can use Header image + My headers herself. |
| **`store` branch** (App Store version, owned by the App Store chat for builds/listing) | Capacitor 8 wrapper (`native/`), subscription with 2 free patients (`patientAllowed()`/`patientCounted()`; sample patients never count), Face ID, daily backups, own templates; `index.html` +250 lines vs main. **Owner rule (2026-12-07): every feature goes to both.** Port each main release by patch (`git diff` of the release, `git apply -3`; never merge main), run the suite + `t_gate_store.py` there, push, note it in `native/README.md` (read that first). At v51 (`3688c19`): 13 of 13, gate True/True. v50 deliberately not ported. |
| User guide PDF (32 pages, for v51) | Sources and rebuild steps in `tools/guide/` (README). Same file on main at `guide/PsychInterview-User-Guide.pdf`, and `make_inapp.py` turns `guide.html` into the app's `guide.js`: rebuild all three in one release. Up to date for v51 (new §3 Home, Records and the menu; PWD certificate + header in §8; figures 02b-more, 02c-search, 17c-pwd). Capture scripts use `recs(pg)` in common.py for the Records page. |
| Genogram app | Owned by the Genogram chat (repo `isaymotion/genogram`, its own HANDOFF.md). |
| Waiting on the owner | Real-device checks (iPad for v30–v44 features, laptop and Mac for v46); Filipino safety-plan wording review; OPD offers below. |

## 7. Next steps
1. Done 2026-12-17: tests fixed for v49 (13 of 13 with t_pwd), v49 and v51 ported to store, guide updated for v51.
2. **Waiting on the owner:** Dr. Bernardo's letterhead (when it arrives, she can add it herself via Header image; or add a preset to `HEADS` if she wants it built in — only with her permission, and never another hospital's logo built in). Feedback on the PWD certificate wording/title from her department.
3. Possible: header picker on the other letters (safety plan, handover), PDF export of the PWD certificate, include `store.last` headers in backup files.
- Then ask the owner what she wants next. Open offers not yet answered: an "OPD summary" button on a patient's card; choosing which visits go into a case summary; OPD export remembering the name choice. Gap found 2026-12-08: the OPD privacy check does not scan the Companion field (a relative's name there reaches an initials-only export) — offered to fix.
- Ideas not yet offered: more free scales (AUDIT-C; C-SSRS needs a licence check), a chart of scale scores across notes, Filipino scale labels, encrypting records with the passcode (large).
- Next release number: **never trust a number here** (live is cache `v51`, What's new id 34); `bump.py` reads the live ones after fetching.

## 8. Pitfalls learned
- `bump.py` used to replace every `ID` in the entry text ("PWD ID" became "PWD 34" in v51); fixed 2026-12-17 to replace only `{id:ID` and `v:'VER'`.
- Radio buttons don't go through `setVal`: their handler is the `b.dataset.rad` branch of the section click handler (header presets hook there).
- `release.sh` defaults to `/home/claude/work/...`: run it as `APP=$PWD DT=../dt SESSION=... bash ../dt/tools/release.sh ...` from the clone. Its co-author line is in `TAIL`: match the attribution the session gives you. A push 403 means write access is not attached yet: `add_repo` with `access: push`, then push again (the amended commit is already made).
- `page.goto(U+'#/x')` from a page already on `U` only changes the hash (no reload), so seeded `localStorage` is not read: call `page.reload()` after seeding.
- Other chats release to main often (Genogram chat, App Store chat, and a navigation chat that released v49 without touching dev-tools or store). Fetch before planning and right before pushing; rebasing always conflicts in `CHANGELOG` (and sometimes `sw.js`): keep both entries, yours gets the next id and cache number.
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
