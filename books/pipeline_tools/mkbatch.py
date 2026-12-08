#!/usr/bin/env python3
"""usage: mkbatch.py K [size=12]  -> reads /tmp/arjobs.json, makes /tmp/arbatch{PX}{K}.txt prompt for jobs K*size..(K+1)*size if their OCR is complete; marks rows pending. Prints READY/WAIT."""
import sys,json,csv,os
PX=os.environ.get('PFX','')
K=int(sys.argv[1]); S=int(sys.argv[2]) if len(sys.argv)>2 else 12
jobs=json.load(open(os.environ.get('JOBS','/tmp/arjobs.json')))[K*S:(K+1)*S]
if not jobs: print('EMPTY'); sys.exit()
def need(N): return N if N<=80 else 12+max(15,N//5)
for o,N in jobs:
    f=f'ocr_text/{o}.txt'
    c=sum(1 for l in open(f,encoding='utf-8') if l.startswith('=== p')) if os.path.exists(f) else 0
    if c<need(N)-1: print('WAIT',o,c,need(N)); sys.exit()
orders=[o for o,N in jobs]
import fcntl
lk=open('/tmp/queue.lock','w'); fcntl.flock(lk,fcntl.LOCK_EX)
rows=list(csv.reader(open('FINAL_BOOKS_QUEUE.csv',encoding='utf-8-sig')))
for x in rows[1:]:
    if x[0] in orders: x[6]='pending'; x[10]='Arabic pass (partial OCR); re-queued 2026-12-08'
csv.writer(open('FINAL_BOOKS_QUEUE.csv','w',encoding='utf-8-sig',newline=''),lineterminator='\r\n').writerows(rows)
fcntl.flock(lk,fcntl.LOCK_UN)
t=open('pipeline_tools/prompt_template_ar.md').read()
extra="""
These are mostly Arabic books of unknown type (manuals, textbooks, popular psychology, counselling, education). For books over 80 pages only the first 12 pages (contents) and the last ~20% (index/glossary/appendix/references) are OCR'd (page markers absent = not OCR'd); work from those. You may OCR extra pages with python3 pipeline_tools/ocr_book.py ORDER FIRST LAST (limit 100 extra pages per book) if there is no contents/index. Take terms from contents/section headings, glossaries/indexes and named tests, scales, techniques, programs, theories. FIRST triage: if a book is not psychology/psychiatry/counselling/psychotherapy/education-psychology (religion, literature, medicine without psychology, first aid, management, language, politics), write NO files and mark it skipped with the reason. If it duplicates another book in your list (same title), process one and skip the other as duplicate. Zero or few terms is fine. Update ONLY your own queue rows yourself with one csv read-modify-write (utf-8-sig, CRLF): status, new_terms_found, output_file, term_source, date_checked 2026-12-08, notes starting 'Arabic pass'. Report briefly: table one line per order, then doubts (keep the report under 250 words)."""
os.makedirs(f'/tmp/arscrb{PX}{K}',exist_ok=True)
open(f'/tmp/arbatch{PX}{K}.txt','w').write(t.replace('__ORDERS__',', '.join(orders)).replace('__SCRATCH__',f'/tmp/arscrb{PX}{K}')+extra)
print('READY',orders)
