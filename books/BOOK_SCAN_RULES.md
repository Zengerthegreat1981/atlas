# Book scan rules (agents must follow) — updated 2026-12-02

## Queues (take the lowest `order` whose status is `pending`; never re-scan `done` / `skipped`)
1. `BOOKS_CHECKED_LOG.csv` — the 20 books in `books/psych/`. Finish this first (book 14 = scanned Study Guide, needs OCR copy).
2. `FINAL_BOOKS_QUEUE.csv` — the PDFs under `/Volumes/internal 50/psych books ( build on it )/final/` (path in column `path_in_final`, relative to that folder). Start it only when queue 1 has no `pending` rows.

Only ONE agent works at a time. Set the row to `in_progress` before starting, then `done` or `skipped` (with the reason in `notes`) when finished. Edit the log with Python's `csv` module (read, change only your row, write back) so quoting stays valid: every row must keep the same number of fields as the header, one row per line, UTF-8 BOM kept.

## What to do with one book
1. Skip (status `skipped`, reason in notes) if the book is clearly NOT psychology / psychiatry / counselling / psychotherapy / psychometrics (e.g. HR, recruitment, general business, tests prep), has no text layer and no OCR copy ("needs OCR"), or is a tiny leaflet / worksheet / journal article under ~30 pages with no index or headings worth scanning.
2. Term source, in order of preference: (a) Index / Glossary pages; (b) the "List of Entries" for encyclopedias; (c) table of contents + chapter/section headings or bold key terms (record `headings` in `term_source`). NEVER read the whole book. Use Python `fitz` (PyMuPDF); `pdftotext` is not installed.
3. Compare every candidate, one by one, against ALL of: `PSYCHOLOGY_ALPHABETICAL_LOG.csv` (column `english`), `MASTER_NEW_TERMS.csv` (column `english` and `slug`) and any `NEW_TERMS_*.csv` newer than the master. Normalize (case, accents, punctuation, parentheticals, plural/singular, "Surname, Firstname" = "Firstname Surname", acronym vs expansion) AND run a fuzzy pass over ALL candidates; check fuzzy hits by hand (false positives are common: e.g. Cluster A vs Cluster B). "X", "X Model", "X Theory", "X Therapy" of the same concept = same term.
4. A term is new only if it is a real psychology / psychiatry item (person, treatment/therapy, disorder, drug or class, theory, concept, test/scale, study, organization, legal case...) absent from all of the above. Drop generic words (Assessment, Treatment, Brain, Stress...), fragments, places, celebrities, single-mention cited authors, brand names (use "Generic (Brand)" for drugs).
5. Output `NEW_TERMS_book<NN>.csv` + `.md` for queue 1 (NN = order), or `NEW_TERMS_final_<NNNN>.csv` + `.md` for queue 2 (NNNN = order, zero-padded). Columns: `number,english,arabic,slug,language,type,part,source_book,source_page,note`.
   - `english`: Atlas **Title Case** (not sentence case); people "Firstname Surname"; NO inverted titles ("Memory, Neural Basis" -> "Memory: Neural Basis"; "X, Models of" -> "Models of X"); straight quotes.
   - `arabic`: empty. `language`: `إنجليزي فقط`.
   - `slug`: Atlas prefix + kebab-case: `thk-` thinker, `con-` concept, `tec-` technique/treatment/drug, `dis-` disorder, `syn-` syndrome, `sch-` school, `wrk-` work, `ins-` instrument/test/scale, `stu-` study, `trm-` term/legal case, `org-` organization, `evt-` event, `proc-` procedure. Unique and not colliding with the log, the master or other files. No numeric suffixes like `-2` or `-b13`.
   - `type`: the prefix word. `part`: `psychology` or `psychiatry` (psychiatry for medical / disorder / drug / diagnosis).
   - `source_page`: printed page (say in the .md header if you use PDF pages).
   - .md: alphabetical readable table + header with counts and term source. If zero new terms survive, still write both files and say so.
6. Update your row: term_source, new_terms_found, output_file, date_checked, notes (single line).

## Don't
- Do not edit `PSYCHOLOGY_ALPHABETICAL_LOG.*`, `MASTER_NEW_TERMS.*`, or any PDF. The main session re-merges the master.
- Keep scratch files in your own subfolder of `/private/tmp/claude-501/-Users-mina--claude-spares-spare-JwICBV/7dc00f32-6c09-43c0-90c9-c14c2fd12284/scratchpad/`, not in `books/`.

## Files in books/
`PSYCHOLOGY_ALPHABETICAL_LOG.*` (what Atlas already has) · `MASTER_NEW_TERMS.*` (merged new terms) · `NEW_TERMS_book*.csv/.md` (per book) · `BOOKS_CHECKED_LOG.csv`, `FINAL_BOOKS_QUEUE.csv` (queues) · `DEDUPE_REMOVED_2026-12-02.csv`, `TITLE_FIXES_2026-12-02.csv` (clean-up records).

## Recovery (added 2026-12-02)
- If a session starts and any row in `FINAL_BOOKS_QUEUE.csv` is `in_progress`, a previous run hit the usage limit mid-book: set that row back to `pending`, delete its partial `NEW_TERMS_final_<order>.csv/.md` if present, and redo it.
- Terms from I-O psychology / statistics-heavy textbooks (orders 92, 93) are KEPT as findings and tagged in `note`; the user decided not to drop them.

## Arabic books pass (added 2026-12-08)
Applies to Arabic books of the dictionary / encyclopedia / glossary / reference style (title words معجم، موسوعة، قاموس، مصطلحات، مفاهيم، مرجع…). Same queue file; Arabic rows are re-queued as `pending` with a note.
- Term source: the headwords (entry titles) or the glossary / index. Text comes from the PDF text layer; for scanned books use `books/ocr_text/<ORDER>.txt` (made with `pipeline_tools/ocr_book.py ORDER`, Apple Vision, Arabic + English, page markers `=== p N ===`). OCR text can have small errors: fix obvious ones, drop a term if the reading is doubtful.
- Same quality rules as above (real psychology / psychiatry / psychotherapy / psychometrics items; no generic words, no one-mention minor figures, people need full names as printed).
- Columns are the same, but the `arabic` column is FILLED: `english` = the standard English term in Atlas Title Case (use the English printed in the book if it prints one, otherwise the standard English equivalent); `arabic` = the Arabic term as printed (no tashkeel unless the book prints it, no leading «ال» needed to match).
- `language`: `عربي + إنجليزي` when the book prints both the Arabic term and its English equivalent; `عربي فقط` when only Arabic is printed (the English is then your translation, so say so in `note`).
- Dedupe against the log's `english` AND `arabic` columns, the master and all new files: `python3 pipeline_tools/atlas_check_ar.py cands.tsv` (lines: `english<TAB>arabic`). Keep only NEW; decide FUZZY by hand. Write files with `python3 pipeline_tools/atlas_write_ar.py ORDER terms.tsv` (tsv: english, arabic, slug, type, part, source_page, note, language).
- `merge_master.py` reports duplicate English names, slugs and (new) duplicate Arabic names; remove duplicates with `pipeline_tools/rmterms.py`.
