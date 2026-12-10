#!/usr/bin/env python3
"""Gap audit prep (2026-12-09). Marks gap rows pending, adds rows for Books PDFs missing from the queue,
writes job lists /tmp/jobs_<kind>.json ([order,pages]) and /tmp/ocr_list.txt ('order pages' per line).
kinds: ar (Arabic pass, OCR text), txt (English text layer), ocr_en (English scanned)."""
import csv, os, json, unicodedata, datetime, fcntl
B = "/Volumes/internal 50/AI projects/Atlas/books/"; os.chdir(B)
R = "/Volumes/internal 50/psych books ( build on it )/"
nf = lambda s: unicodedata.normalize('NFC', s)
lk = open('/tmp/queue.lock', 'w'); fcntl.flock(lk, fcntl.LOCK_EX)
rows = list(csv.reader(open('FINAL_BOOKS_QUEUE.csv', encoding='utf-8-sig')))
hdr, body = rows[0], rows[1:]
byp = {nf(x[1]): x for x in body}
isbook = lambda p: p.startswith('Arabic/Books') or p.startswith('English/Books')
TODAY = '2026-12-09'
ONLY_NEW = os.environ.get('ONLY_NEW') == '1'; SUF = os.environ.get('SUF', '')
before = {id(x) for x in body}

import subprocess, sys
PROBE = """
import sys, fitz
d = fitz.open(sys.argv[1]); n = len(d)
chars = sum(len((d[i].get_text('text') or '').strip()) for i in range(min(5, n)))
print(n, chars)
"""
def probe(path):
    try:
        r = subprocess.run([sys.executable, '-c', PROBE, path], capture_output=True, text=True, timeout=120)
        if r.returncode != 0: return None, None
        n, chars = map(int, r.stdout.split())
        return n, ('yes' if chars > 200 else 'NO - needs OCR')
    except Exception:
        return None, None

# 1) new Books PDFs not in queue
nxt = max(int(x[0]) for x in body); nxt = max(nxt, 9000)
for lang in ('Arabic', 'English'):
    d = f'{R}{lang}/Books'
    for f in sorted(os.listdir(d)):
        if f.startswith('._') or not f.lower().endswith('.pdf'): continue
        p = nf(f'{lang}/Books/{f}')
        if p in byp: continue
        nxt += 1; pages, tl = probe(os.path.join(d, f))
        size = os.path.getsize(os.path.join(d, f)) // 1024
        x = [str(nxt), f'{lang}/Books/{f}', str(pages or ''), tl or '', str(size), '', 'pending', '', '', '', 'gap audit: new file (converted/extracted 2026-12-09)']
        body.append(x); byp[p] = x

jobs = {'ar': [], 'txt': [], 'ocr_en': []}
ocr = []
for x in body:
    p = nf(x[1])
    if not isbook(p): continue
    n = (x[10] or '').lower(); st = x[6]
    if ONLY_NEW and id(x) in before: continue
    gap = (st == 'skipped' and any(k in n for k in ('no text layer', 'arabic text; needs', 'not a pdf', 'unreadable'))) or \
          (st == 'pending' and 'gap audit' in n)
    if not gap: continue
    lang = p.split('/')[0]
    pages, tl = probe(R + x[1])
    if pages is None:
        x[6] = 'skipped'; x[10] = 'corrupt/unreadable PDF (verified 2026-12-09)'; x[9] = TODAY; continue
    x[2] = str(pages); x[3] = tl
    if pages < 30:
        x[6] = 'skipped'; x[9] = TODAY; x[10] = 'under 30 pages (leaflet/worksheet/article)'; continue
    arabic_text = lang == 'Arabic' or 'arabic text; needs' in n
    kind = 'ar' if arabic_text else ('txt' if tl == 'yes' else 'ocr_en')
    x[6] = 'pending'; x[10] = f'gap audit: {kind} pass queued {TODAY}'
    jobs[kind].append([x[0], pages])
    if kind != 'txt': ocr.append((x[0], pages))
csv.writer(open('FINAL_BOOKS_QUEUE.csv', 'w', encoding='utf-8-sig', newline=''), lineterminator='\r\n').writerows([hdr] + body)
fcntl.flock(lk, fcntl.LOCK_UN)
for k, v in jobs.items(): json.dump(v, open(f'/tmp/jobs{SUF}_{k}.json', 'w'))
open(f'/tmp/ocr{SUF}_list.txt', 'w').write('\n'.join(f'{o} {p}' for o, p in ocr))
print({k: len(v) for k, v in jobs.items()}, 'ocr needed', len(ocr), 'rows', len(body))
