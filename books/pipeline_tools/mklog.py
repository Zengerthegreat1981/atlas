#!/usr/bin/env python3
"""Regenerate BOOKS_MASTER_LOG.md from FINAL_BOOKS_QUEUE.csv. Run from books/."""
import csv,re,datetime,subprocess,collections
old=open('/tmp/oldlog.md',encoding='utf-8').read() if False else None
rows=list(csv.reader(open('FINAL_BOOKS_QUEUE.csv',encoding='utf-8-sig')))[1:]
txt=open('BOOKS_MASTER_LOG.md',encoding='utf-8').read()
i=txt.index('## Earlier phase'); earlier=txt[i:]
j=txt.index('## How to continue'); k=txt.index('## Done:')
howto=txt[j:k]
howto=howto.replace('5. Not yet scanned: scanned books (need OCR), Arabic and other non-English books, epub/other non-PDF files.','5. Arabic dictionary/encyclopedia-style books were OCR\'d with Apple Vision (`pipeline_tools/ocr_book.py ORDER`, output in `ocr_text/`, git-ignored) and scanned with `atlas_check_ar.py` / `atlas_write_ar.py` (see the Arabic section of `BOOK_SCAN_RULES.md`). Still not scanned: most other Arabic-named scanned books, epub/other non-PDF files, partly OCR\'d scanned English books.')
m=subprocess.run(['python3','merge_master.py'],capture_output=True,text=True).stdout
mm=re.search(r'files (\d+) terms (\d+)',m)
def folder(p):
    return p.split('/',1)[0] if p.startswith('..') is False else p
done=[r for r in rows if r[6]=='done']; skip=[r for r in rows if r[6]=='skipped']; pend=[r for r in rows if r[6]=='pending']
def grp(o):
    o=int(o)
    return 'final' if o<2000 else '2022/other/unrenamed/need renaming/OCTOBER' if o<6000 else 'NOV 26' if o<8000 else 'new folders Gottman/IO (2026-12-15)' if o>=9829 else 'telegram NOV 26 (2026-12-15)' if o>=9363 else 'psych encyclopedia'
c=collections.Counter(grp(r[0]) for r in done)
out=[f"# Atlas books log: every book scanned for new terms\n\nSingle master record of the book-scanning project. Source of truth for status is `FINAL_BOOKS_QUEUE.csv`; this file is the readable list (generated {datetime.date.today()}).\n\n## Totals\n\n",
f"- Books in queue: {len(rows)} (orders 1-1129 `final/`; 2001-5773 sibling folders `2022-extracted-archives`, `other`, `unrenamed`, `need renaming`, `OCTOBER`; 6001-7153 `NOV 26`; 8001-8035 `psych encyclopedia`; 9363-9828 `telegram NOV 26` batch of 2026-12-15, sorted into Arabic/English/French; 9829+ Gottman/marriage and IO folders of 2026-12-15)\n",
f"- Done (scanned, terms written): {len(done)} ("+', '.join(f'{k}: {v}' for k,v in c.items())+")\n",f"- Skipped: {len(skip)}\n- Pending: {len(pend)}\n",
"- Plus the first 20 books of the earlier phase (`NEW_TERMS_book01..20`), listed at the end.\n",
f"- Master of new terms: `MASTER_NEW_TERMS.csv` / `.md` ({int(mm.group(2)):,} terms, {int(mm.group(1)):,} files, 0 duplicates at last merge)\n\n",howto,
"## Done: books scanned, with new terms found\n\n| Order | Book | New terms | Output file |\n|---|---|---|---|\n"]
def nm(p): return p.split('/')[-1].replace('|','/')
for r in sorted(done,key=lambda r:int(r[0])):
    tag=' [Arabic]' if 'Arabic' in r[10] else ''
    out.append(f"| {r[0]} | {nm(r[1])}{tag} | {r[7]} | {r[8]} |\n")
out.append("\n## Skipped: books not scanned, by reason\n\n")
def reason(n):
    n=n.lower()
    for key,lab in [('0 kb','Empty file (0 KB), needs a fresh copy'),('empty file','Empty file (0 KB), needs a fresh copy'),('scanned','Scanned, no text layer'),('no text','Scanned, no text layer'),('arab','Arabic / non-English'),('duplicate','Duplicate copy'),('unreadable','Unreadable / junk text')]:
        if key in n: return lab
    return 'Not psychology / other (agent-judged)'
g=collections.defaultdict(list)
for r in skip: g[reason(r[10])].append(r)
for lab,lst in sorted(g.items(),key=lambda x:-len(x[1])):
    out.append(f"### {lab} ({len(lst)})\n\n| Order | Book | Note |\n|---|---|---|\n")
    for r in sorted(lst,key=lambda r:int(r[0])): out.append(f"| {r[0]} | {nm(r[1])} | {r[10].replace('|','/')} |\n")
    out.append("\n")
out.append(earlier)
open('BOOKS_MASTER_LOG.md','w',encoding='utf-8').write(''.join(out))
print(len(done),len(skip),len(pend))
