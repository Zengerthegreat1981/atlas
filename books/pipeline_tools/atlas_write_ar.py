#!/usr/bin/env python3
"""usage: atlas_write_ar.py ORDER terms.tsv
tsv (tab-separated): english<TAB>arabic<TAB>slug<TAB>type<TAB>part<TAB>source_page<TAB>note<TAB>language(optional)
language: 'عربي + إنجليزي' when the book prints both the Arabic term and its English equivalent, else 'عربي فقط' (default).
Writes NEW_TERMS_final_<ORDER>.csv/.md (same columns as the English files, with the arabic column filled)."""
import csv,sys
B="/Volumes/internal 50/AI projects/Atlas/books/"
o=int(sys.argv[1]);rows=[]
q=[r for r in csv.DictReader(open(B+'FINAL_BOOKS_QUEUE.csv',encoding='utf-8-sig')) if r['order']==str(o)][0]
src=q['path_in_final'].split('/')[-1]
src=src[:-4] if src.lower().endswith('.pdf') else src
for line in open(sys.argv[2],encoding='utf-8'):
    p=line.rstrip('\n').split('\t')
    if len(p)<6 or not p[0].strip(): continue
    p+=['']*(8-len(p))
    rows.append([p[0].strip(),p[1].strip(),p[2].strip(),p[3].strip(),p[4].strip(),p[5].strip(),p[6].strip(),p[7].strip() or 'عربي فقط'])
rows.sort(key=lambda r:r[0].lower())
f=B+f'NEW_TERMS_final_{o:04d}'
w=csv.writer(open(f+'.csv','w',encoding='utf-8-sig',newline=''),lineterminator='\r\n')
w.writerow(['number','english','arabic','slug','language','type','part','source_book','source_page','note'])
for i,r in enumerate(rows,1): w.writerow([i,r[0],r[1],r[2],r[7],r[3],r[4],src,r[5],r[6]])
with open(f+'.md','w',encoding='utf-8') as m:
    m.write(f"# New terms (Arabic book): {src} (order {o})\n\nTerms: {len(rows)}\n\n| # | English | Arabic | Slug | Type | Part | Language | Page |\n|---|---|---|---|---|---|---|---|\n")
    for i,r in enumerate(rows,1): m.write(f"| {i} | {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[7]} | {r[5]} |\n")
print('wrote',len(rows),'terms')
