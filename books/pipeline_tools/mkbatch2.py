#!/usr/bin/env python3
"""usage: KIND=ar|txt|ocr_en JOBS=/tmp/jobs_KIND.json PFX=G python3 mkbatch2.py K [size=10]
Makes /tmp/arbatch{PFX}{K}.txt for jobs K*size.. if their OCR (kinds ar/ocr_en) is complete. Prints READY/WAIT/EMPTY."""
import sys, json, os
K = int(sys.argv[1]); S = int(sys.argv[2]) if len(sys.argv) > 2 else 10
KIND = os.environ['KIND']; PX = os.environ.get('PFX', '')
B = "/Volumes/internal 50/AI projects/Atlas/books/"; os.chdir(B)
jobs = json.load(open(os.environ.get('JOBS', f'/tmp/jobs_{KIND}.json')))[K*S:(K+1)*S]
if not jobs: print('EMPTY'); sys.exit()
def need(N): return N if N <= 80 else 12 + max(15, N // 5)
if KIND != 'txt':
    for o, N in jobs:
        f = f'ocr_text/{o}.txt'
        c = sum(1 for l in open(f, encoding='utf-8') if l.startswith('=== p')) if os.path.exists(f) else 0
        if c < need(N) - 1: print('WAIT', o, c, need(N)); sys.exit()
orders = [o for o, N in jobs]
tpl = {'ar': 'prompt_template_ar.md', 'txt': 'prompt_template.md', 'ocr_en': 'prompt_template_ocr_en.md'}[KIND]
t = open('pipeline_tools/' + tpl).read()
scratch = f'/tmp/arscrb{PX}{K}'; os.makedirs(scratch, exist_ok=True)
t = t.replace('__ORDERS__', ', '.join(orders)).replace('__SCRATCH__', scratch).replace('__TOOLS__', B + 'pipeline_tools')
extra = """
Skip rule for this audit: write NO files and report 'skipped' with the reason if a book is not psychology/psychiatry/counselling/psychotherapy/psychometrics, or if it duplicates another book in your list. Zero or few terms is fine. Do NOT edit FINAL_BOOKS_QUEUE.csv (the main session updates it from your report). Report briefly: one line per order: order | done/skipped | new term count | reason, then doubts (under 250 words)."""
if KIND == 'ar':
    extra = "\nThese books are Arabic (manuals, textbooks, popular psychology, counselling). Only the first 12 pages and last ~20% are OCR'd (page markers absent = not OCR'd); work from those; you may OCR extra pages with python3 pipeline_tools/ocr_book.py ORDER FIRST LAST (limit 100 pages per book). Take terms from contents/headings, glossaries/indexes and named tests, scales, techniques, programs, theories." + extra
open(f'/tmp/arbatch{PX}{K}.txt', 'w').write(t + extra)
print('READY', orders)
