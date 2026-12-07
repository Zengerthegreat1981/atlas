#!/usr/bin/env python3
"""usage: atlas_dump.py ORDER [out.txt]  -> writes index/glossary/contents candidate pages text of that queue book (printed to stdout if no out)."""
import csv,sys,re,fitz
B="/Volumes/internal 50/AI projects/Atlas/books/"; F="/Volumes/internal 50/psych books ( build on it )/final/"
o=sys.argv[1]
row=[r for r in csv.DictReader(open(B+'FINAL_BOOKS_QUEUE.csv',encoding='utf-8-sig')) if r['order']==o][0]
d=fitz.open(F+row['path_in_final']);n=len(d)
hit=[]
for i in range(n):
    t=d[i].get_text()
    head=t[:300].lower()
    if re.search(r'\b(subject index|general index|index of (names|subjects|terms)|name index|^index|glossary|table of contents|contents)\b',head,re.M) : hit.append(i)
start=None
# index normally sits in last 15% of the book
tail=[i for i in hit if i>n*0.7 and re.search(r'\b(subject index|general index|name index|index of|glossary)\b|^\s*index\s*$',d[i].get_text()[:300].lower(),re.M)]
if tail: start=tail[0]
out=[]
out.append(f"# {row['path_in_final']} pages={n}")
if start is not None:
    for i in range(start,n): out.append(f"\n=== PDF page {i+1} ===\n"+d[i].get_text())
else:
    out.append("(no index found in last 20%; showing contents pages)")
    for i in [x for x in hit if x<40][:8]: out.append(f"\n=== PDF page {i+1} ===\n"+d[i].get_text())
txt='\n'.join(out)
if len(sys.argv)>2:
    base=sys.argv[2][:-4] if sys.argv[2].endswith('.txt') else sys.argv[2]
    parts=[];cur=''
    for ln in txt.split('\n'):
        if len(cur)+len(ln)>9000 and cur: parts.append(cur);cur=''
        cur+=ln+'\n'
    if cur: parts.append(cur)
    for i,pt in enumerate(parts,1): open(f'{base}_part{i:02d}.txt','w').write(pt)
    print(f'wrote {len(parts)} part files {base}_partNN.txt (each <=9000 chars); index starts at PDF page',(start+1) if start is not None else None)
else: print(txt)
