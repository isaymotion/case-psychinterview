#!/usr/bin/env bash
# Runs the PsychInterview regression tests against an app folder.
# Usage: tools/tests/run_all.sh /path/to/app-folder   (default: repo root, i.e. ../.. from here)
# Needs: python3 + playwright (Chromium), python-docx, node. Outputs go to tools/tests/out/.
set -u
T="$(cd "$(dirname "$0")" && pwd)"; APP="${1:-$(cd "$T/../.." && pwd)}"; OUT="$T/out"; FX="$T/fixtures/case_full.json"
mkdir -p "$OUT"; cd "$T"
echo "== every document type exports, reopens; every screen loads";  timeout 300 python3 t_regress.py "$T" "$APP" "$FX" "$OUT" | tail -2
echo "== case Word export, both layouts";                          timeout 180 python3 t_export.py  "$T" "$APP" "$FX" "$OUT" | tail -1
echo "== slides, 5 designs, pptx + pdf";                           timeout 300 python3 t_slides.py  "$T" "$APP" "$FX" "$OUT" | tail -2
echo "== Google Docs/Slides export (Google is simulated)";         timeout 300 python3 t_google.py  "$T" "$APP" "$FX" 2>&1 | tail -2
echo "== linked documents read new case fields";                   node t_linked.js "$APP/index.html" "$FX"
echo "== genogram layout: five test families, age order";            node t_geno.js "$APP/index.html" "$OUT" | tail -1
echo "== family editor, relationship lines, Word reopen, genogram slide"; timeout 300 python3 t_family.py "$T" "$APP" "$OUT" 2>&1 | tail -1
echo "== home screen: sizes, search, delete one + undo, What's new";  timeout 300 python3 t_home.py "$T" "$APP" "$FX" "$OUT" 2>&1 | tail -1
echo "== navigation: resume, back, find, blanks, patient documents";      timeout 300 python3 t_nav.py "$T" "$APP" "$FX" "$OUT" 2>&1 | tail -1
echo "== Word file without the name, backup reminder";                   timeout 300 python3 t_more.py "$T" "$APP" "$FX" "$OUT" 2>&1 | tail -1
echo "== OPD notes: sort chart text, Word, course summary, reopen";  timeout 300 python3 t_opd.py "$T" "$APP" "$OUT" 2>&1 | tail -1
echo "== laptop: device wording, shortcuts, wide screens, drop a file, install hint"; timeout 300 python3 t_laptop.py "$T" "$APP" "$FX" "$OUT" 2>&1 | tail -1
echo "== sample patient and How to use guide"; timeout 300 python3 t_guide.py "$T" "$APP" "$OUT" 2>&1 | tail -1
echo "== PWD certificate, header picker (custom, own logo, MMWGH logos)"; timeout 300 python3 t_pwd.py "$T" "$APP" "$OUT" 2>&1 | tail -1
echo "== prescriptions: checks, S2 copies, PDF, signature, Rx Generator file"; timeout 300 python3 t_rx.py "$T" "$APP" "$OUT" 2>&1 | tail -1
echo "== ACIU admission: pasted write-up, orders, referral messages, Word, three sizes"; timeout 300 python3 t_aciu.py "$T" "$APP" "$OUT" 2>&1 | tail -1
echo "== referrals from notes, medicine and laboratory reminders"; timeout 120 python3 t_refer.py "$T" "$APP" "$OUT" 2>&1 | tail -1
echo "Passing = every 'errors' line is [] and no Traceback."
