# Small helpers (run from the app clone)
- `python3 ../dt/tools/dev/dump_case_schema.py "$PWD" /tmp/schema.json` prints special case fields and writes every case section, field id, type and options to JSON (use before writing sample or test data).
- `python3 ../dt/tools/dev/dump_opd_schema.py "$PWD"` prints the OPD note form: section ids, field ids, types, options.
- `python3 ../dt/tools/dev/smoke.py "$PWD"` quick check after a release: first launch adds the 6 sample records, seeded fixture shows on #/records, a record opens, the guide has 13 sections, no console errors.
