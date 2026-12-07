# Handoff: OPD Case Summary → PsychInterview integration

## 1. Project and audience
- **Goal:** bring the `opd-case-summary` routine (chart photos → transcription → compact, de-identified case summary PDF) into the **PsychInterview** web app. Residents should be able to enter or import a consult plus its OPD follow-ups and export the summary PDF from inside the app.
- **Users:** Dr. Ma. Isabella P. Navarro and the psychiatry residents at Mariveles Mental Wellness and General Hospital (MMWGH).
- **Where it lives:** PsychInterview is one of her GitHub Pages apps on the **isaymotion** account. The new chat must attach and read the repo first. This chat never opened it, so nothing here describes its code.
- **Carried over from this chat:** the skill text (section 9), the `case_summary_pdf.py` builder, `sample_case.json`, and a sample PDF. No real patient data is included.

## 2. Fixed rules
- **De-identification is mandatory.** Show patients by initials, age and sex only. Leave out the full name, HRN/record number, nickname, employer, specific places, and names of relatives, friends and third parties (write "one particular friend" or "ex-partner" instead). Clinician names may appear.
- **Footer on every page:** `Confidential clinical document · Prepared by Ma. Isabella P. Navarro`, with the page number on the right.
- **Unclear handwriting:** put uncertain words in [brackets]. Never guess a drug name or dose: write `[illegible medication]` and ask. If the chart contradicts itself (age, PRN reason, wrong year), flag it in brackets and list it in the reply.
- **Quotes:** Filipino/Taglish quotes stay verbatim.
- **Length:** as compact as possible. If a page limit is given, cut margins and spacing first, then font size (down to 8.5), then merge med lists onto one line. Never drop content.
- **Her saved preference:** use subagents for simple, mechanical work. Claude keeps design, clinical content decisions and final review itself.
- **Paired skills:** apply `isaymotion-app-design` and `isaymotion-study-app` to any app change. Run `case-deidentification-check` before anything leaves the app. `clinical-document-generator` already describes PsychInterview add-ons that load an exported case file and export a clinical document, so reuse that pattern rather than inventing a new one.

## 3. Architecture and data format
The current builder is Python/reportlab. A browser app can't run it, so the integration has to either:
- **(a)** port the layout to client-side JS (jsPDF + autoTable, or a print-styled HTML page with `window.print()`), or
- **(b)** export JSON from the app and build the PDF elsewhere.

**Recommendation: (a), keeping the JSON schema below as the app's internal data model**, so the same JSON still works with the Python builder.

Case JSON schema (all strings accept `<b>`, `<i>`, `<sub>`):
```json
{
  "title": "Case Summary: OPD Follow-up Course",
  "subtitle": "Mariveles Mental Wellness and General Hospital · Out-Patient Unit",
  "header": [["Patient","X.Y., 30-year-old female"],["Working diagnosis","…"],["Visits covered","…"]],
  "initial_consult": {                      // optional (ER/new consult)
    "hpi": ["<b>1 month PTC:</b> …", "<b>1 day PTC:</b> …"],
    "checklist_title": "Substance Use Disorder Features Elicited",
    "checklist": ["(+) Craving", "(+) Attempts to cut down"],   // rendered 2 columns
    "mse_table": [["Appearance","…","Concentration","…"]],       // 4 cols: left = appearance→orientation, right = concentration→judgment
    "mse_notes": ["Denied suicidal and homicidal ideation, intent, or plan."],
    "diagnosis": "<b>…</b> (ICD-10 F15.2)",
    "plan": ["Olanzapine 10 mg 1 tab ODT now (stat dose)", "Labs: …"],
    "disposition": "…"
  },
  "visits": [{                               // OPD follow-ups, chronological
    "header": "28 Oct 2026 · came in alone · <physician>",
    "vitals": "BP · T · PR · RR · O2 sat · Wt · seen start to end",
    "subjective": ["…"],
    "mse": "one compact paragraph; abnormal findings and insight/judgment in bold",
    "objective_extra": ["<b>12-lead ECG (23 Oct 2026):</b> …"],
    "assessment": "<b>Dx</b> (ICD-10)",
    "plan": ["Meds: A; B; C", "Refer to …", "Follow-up <b>date (day)</b>"]
  }],
  "visits_on_new_page": true,
  "font_size": 8.9
}
```

**Two layouts:**
1. **Initial consult:** title "Case Summary: <Dx>", followed by the header table, HPI, checklist, MSE table, diagnosis, plan and disposition. Follow-ups go on a new page.
2. **Follow-up series:** title "Case Summary: OPD Follow-up Course". The header's "Working diagnosis" shows how the diagnosis evolved, with dates and ICD-10 codes. Each visit gets a teal bar block. A note that continues onto the next chart page counts as one visit.

**Visual spec:**
- A4 page; margins 14 mm left/right, 11 mm top, 12 mm bottom.
- Helvetica 8.9 pt on 1.25 leading.
- Teal `#1f4e5f` for headings and visit bars.
- Table grid `#b8c7cc`, with the label column shaded `#eef4f6`.

## 4. Per-unit recipe (one integration feature)
1. Read the PsychInterview repo: its file layout, its case data model, and any existing export/add-on code. Map its fields onto the schema above and write down the gaps.
2. Agree the feature scope with Dr. Navarro (see Next steps), using `AskUserQuestion` when the scope is genuinely open.
3. Build per `isaymotion-app-design` and `isaymotion-study-app`: shared shell, ☰ menu, theme, and their QA scripts.
4. Add a de-identification pass that runs before export: strip or flag names, record numbers and places. Use the `case-deidentification-check` rules.
5. Render the PDF and compare it against `sample_output.pdf`, and against a real case Dr. Navarro supplies, for layout parity.
6. Update this doc's status table and next steps, then commit.

## 5. Commands
```bash
pip install reportlab --break-system-packages     # if missing
python3 case_summary_pdf.py sample_case.json out.pdf
pdftoppm -r 60 -png out.pdf pg                     # preview pages, then view pg-*.png
pdfinfo out.pdf | grep Pages                       # page-count check
```
**Pass:** the PDF builds without errors, the page count is within the requested limit, and the previews show no orphaned footnote page.

## 6. Status (updated 2026-12-07, end of day)
| Item | Status |
|---|---|
| `opd-case-summary` skill | Saved to her skills (section 9). Proposed edit: offer the case JSON for pasting into PsychInterview |
| Python builder + JSON schema | Done. 2026-12-07: `sample_case.json` builds 2 pages, pixel-identical to `sample_output.pdf`. Copies kept in PsychInterview's `dev-tools` branch, `tools/opd/` |
| Real cases done in the old chat | 2 (one ER consult + OPD follow-up; one 6-visit OPD series). PDFs exist on her side only and are **not** to be copied into the repo |
| PsychInterview repo reviewed | **Done.** Mapping in section 6b |
| Scoping answers (2026-12-07) | Input: typed + iPad Scan Text/paste + Claude case JSON. Storage: one record per visit. Output: PDF + Word + copy-paste text. Privacy: initials by default + scan |
| OPD note record (kind `op`), initial consult / follow-up | **Live, website v44 + v45 fix** (main `57f5c01`) and **App Store branch** (`fb25083`) |
| Chart text into the app | **Live:** iPad Scan Text (on-device) or paste → "Sort into note"; scanned medicines marked `[check]`; Undo |
| Claude case JSON import | **Live:** pasted in "Import from Claude", pasted into the scan box, a .json file, or (App Store app) "Open in PsychInterview" |
| Case JSON as the app's model | **Live:** `opdCaseJSON(list, {deid, preparedBy})` builds this schema; the app's JSON also builds with `case_summary_pdf.py` (checked) |
| In-app PDF export | **Live:** `OpdPDF.make(J)`, built-in Helvetica, no download. The sample case renders within 0.25% of pixels of `sample_output.pdf` at 60 dpi |
| Word and copy-paste text | **Live:** same layout from the same JSON; a course Word file reopens as separate OPD notes |
| De-identification pass in app | **Live:** initials by default (full name a deliberate choice each time); `OPD_PRIVACY_RULES` scan (phones, emails, ID and record numbers, birth dates, barangay/street, relatives' names, workplaces/schools, handles, age > 89) lists flags before export, with "Export anyway" |
| Footer | "Confidential clinical document · Prepared by <resident>" (the resident's name from "Seen by"), page number right |
| Not yet seen by her on a real iPad | Scan Text into the box, the share sheet for PDF, clipboard copy |

## 6b. PsychInterview → case JSON mapping (2026-12-07)
New record kind `op` (OPD note), one record per visit; a patient's visits are grouped by MRN/name (`samePt`).
| Schema | PsychInterview (`op` record) | Gap |
|---|---|---|
| `header` Patient | `patient` (→ initials via `CaseSlides.deidentify`), `agesex` | — |
| `header` Working diagnosis | `primaryDx` of each visit, changes listed with dates | — |
| `header` Visits covered | first/last `datetime`, count, last `nextFu` | — |
| `initial_consult.hpi` | `hpi` (one paragraph per line; "1 month PTC:" prefixes bolded); `cc` | — |
| `initial_consult.checklist` | `features` (one per line) + `featuresTitle` | — (added in v44) |
| `initial_consult.mse_table` | `mseParts` (Appearance … General knowledge) + `insight`/`judgment` | — (added in v44); `mseNarr` prints as `mse_notes` |
| `initial_consult.diagnosis` / `plan` / `disposition` | `primaryDx` + `otherDx` / `meds` table + `plan` / `dispo` + detail | — |
| `visits[].header` | `datetime` · `visit` · `location` · `companion` · `author` | — |
| `visits[].vitals` | `vitals` {BP, Temp, PR, RR, O₂ sat, Wt} + `seenTime` | — |
| `visits[].subjective` | `interval`, `quote`, `sleepEtc`, `adherence`, `sideEffects` | — |
| `visits[].mse` | `mseNarr` + insight/judgment in bold | — |
| `visits[].objective_extra` | `objExtra` (one per line, label bolded) | — (added in v44) |
| `visits[].assessment` / `plan` | `primaryDx`, `assessment`, `suicideRisk` / `meds`, `plan`, `dispo`, `nextFu` | — |
| footer "Prepared by …" | `prepared_by` = the resident (store.last.interviewer, else "Seen by") | — |

## 7. Next steps
1. Her check on a real iPad: Scan Text on a real chart page, Sort into note, PDF share, copy text.
2. Try one real old case: ask Claude (opd-case-summary) for the case JSON, paste it into PsychInterview, export the PDF, and compare it with the PDF made in the old chat.
3. Possible next: a "Copy case JSON" export (for Claude edits), more sorter labels as real charts show them, and the hospital's abbreviations list in the sorter (HIMU, GMS, TRC, MC, MAP, TCB).

## 8. Pitfalls learned
- **Page overflow:** a lone footnote spilling onto an extra page is the usual problem. Shorten the footnote and merge med lists before shrinking the font.
- **Year typos:** handwritten notes have written "2024" or "2026" for the current or next year. Follow-up dates in the past should be flagged and corrected to the plausible year (for example, Jan 27 → 2027).
- **Misattributed PRN reasons:** these happen (biperiden "for poor sleep"). Flag them; don't silently correct.
- **Unknown abbreviations:** HIMU (medical certificate requests), GMS (general medicine referral), TRC (treatment and rehabilitation center), MC (medical clearance or certificate), PTC (prior to consult), MAP (methamphetamine), and TCB/To come back. Keep the hospital's own abbreviations.
- **Lost scripts:** the workspace can be reset mid-project and scratchpad scripts are lost. Keep the builder in the repo (a `dev-tools/` branch or folder), not in /tmp.

## 9. Files to re-attach
- `HANDOFF.md`, `case_summary_pdf.py`, `sample_case.json`, `sample_output.pdf` (from this handoff): attach at the start.
- PsychInterview repo: attach via GitHub (isaymotion) at the start.
- A real de-identified case PDF, only if a layout-parity check is wanted.

### `opd-case-summary` SKILL.md (as saved)
Transcribe photographed OPD/ER chart pages into a compact, de-identified case summary PDF. Pages may arrive in batches: keep one build script per case and extend it with each batch, re-sending the PDF each time.
1. **Transcribe:** every line, including margin notes (vitals, start/end times, side notes). Unsure words go in [brackets]. Never guess a drug or dose. Keep Filipino quotes verbatim. Flag contradictions. Treat crossed-out text as deleted unless the correction matters.
2. **De-identify:** as in section 2. Mention once what was omitted and offer to restore it.
3. **Structure:** the two layouts in section 3.
4. **Build:** reportlab per the visual spec. Save as `Case_Summary_<INITIALS>.pdf`. Preview at 60 dpi before sending. Deliver with a 1–3 line reply plus a list of items to verify.
5. **Corrections:** edit, rebuild, re-send, confirm in one line. Add requested lines exactly as worded in the matching section.
