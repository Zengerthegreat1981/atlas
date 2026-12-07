#!/usr/bin/env python3
"""usage: atlas_write.py ORDER terms.tsv   (tab-separated: english<TAB>slug<TAB>type<TAB>part<TAB>source_page<TAB>note) -> writes NEW_TERMS_final_<ORDER>.csv/.md in the right format (no commas problem)."""
import csv,sys,re
B="/Volumes/internal 50/AI projects/Atlas/books/"
o=int(sys.argv[1]);rows=[]
q=[r for r in csv.DictReader(open(B+'FINAL_BOOKS_QUEUE.csv',encoding='utf-8-sig')) if r['order']==str(o)][0]
src=q['path_in_final'].split('/')[-1][:-4]
for line in open(sys.argv[2],encoding='utf-8'):
    p=line.rstrip('\n').split('\t')
    if len(p)<5: continue
    p+=['']*(6-len(p))
    rows.append([p[0],p[1],p[2],p[3],p[4],p[5]])
rows.sort(key=lambda r:r[0].lower())
f=B+f'NEW_TERMS_final_{o:04d}'
w=csv.writer(open(f+'.csv','w',encoding='utf-8-sig',newline=''),lineterminator='\r\n')
w.writerow(['number','english','arabic','slug','language','type','part','source_book','source_page','note'])
for i,r in enumerate(rows,1): w.writerow([i,r[0],'',r[1],'إنجليزي فقط',r[2],r[3],src,r[4],r[5]])
with open(f+'.md','w',encoding='utf-8') as m:
    m.write(f"# New terms: {src} (order {o})\n\nTerms: {len(rows)}\n\n| # | English | Slug | Type | Part | Page |\n|---|---|---|---|---|---|\n")
    for i,r in enumerate(rows,1): m.write(f"| {i} | {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} |\n")
print('wrote',len(rows),'terms')
