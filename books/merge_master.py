#!/usr/bin/env python3
"""Re-merge all NEW_TERMS_*.csv in this folder into MASTER_NEW_TERMS.csv/.md (alphabetical).
Run from the books/ folder: python3 merge_master.py"""
import csv,glob,re,unicodedata,collections,os
def nz(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    s=re.sub(r'\(.*?\)',' ',s); return ' '.join(re.sub(r'[^a-z0-9 ]',' ',s).split())
bl={}
for r in list(csv.reader(open('BOOKS_CHECKED_LOG.csv',encoding='utf-8-sig')))[1:]: bl['book'+r[0].zfill(2)]=re.sub(r'\s*\.pdf$','',r[1]).strip()
fq={}
if os.path.exists('FINAL_BOOKS_QUEUE.csv'):
    for r in list(csv.reader(open('FINAL_BOOKS_QUEUE.csv',encoding='utf-8-sig')))[1:]: fq['final_'+r[0].zfill(4)]=re.sub(r'\s*\.pdf$','',os.path.basename(r[1])).strip()
rows=[]; files=sorted(glob.glob('NEW_TERMS_book*.csv'))+sorted(glob.glob('NEW_TERMS_final_*.csv'))
for f in files:
    key=f[len('NEW_TERMS_'):-4]; label=bl.get(key) or fq.get(key) or key
    for x in csv.DictReader(open(f,encoding='utf-8-sig')):
        x['bk']=key; x['label']=label; rows.append(x)
log={nz(r['english']) for r in csv.DictReader(open('PSYCHOLOGY_ALPHABETICAL_LOG.csv',encoding='utf-8-sig'))}
seen={};dups=[]
for x in rows:
    k=nz(x['english'])
    if k in seen or k in log: dups.append((x['bk'],x['english'],seen.get(k,'LOG')))
    else: seen[k]=x['bk']
def az(t):
    t=re.sub(r'[\u064B-\u0652\u0640]','',t or '');t=re.sub('[إأآ]','ا',t).replace('ة','ه').replace('ى','ي')
    t=re.sub(r'[^\u0621-\u064A ]',' ',t);t=' '.join(w[2:] if w.startswith('ال') and len(w)>4 else w for w in t.split());return t
logar={az(r['arabic']) for r in csv.DictReader(open('PSYCHOLOGY_ALPHABETICAL_LOG.csv',encoding='utf-8-sig')) if r['arabic']}
sa={};adups=[]
for x in rows:
    a=az(x.get('arabic',''))
    if len(a)<4: continue
    if a in logar or a in sa: adups.append((x['bk'],x['arabic'],sa.get(a,'LOG')))
    else: sa[a]=x['bk']
if adups:
    print('arabic duplicates:',len(adups))
    for d in adups[:15]: print('  adup:',d)
sl=collections.Counter(x['slug'] for x in rows)
print('files',len(files),'terms',len(rows),'| duplicate names:',len(dups),'| duplicate slugs:',sum(1 for v in sl.values() if v>1))
for d in dups[:15]: print('  dup:',d)
rows.sort(key=lambda x:(nz(x['english']),x['bk']))
with open('MASTER_NEW_TERMS.csv','w',encoding='utf-8-sig',newline='') as o:
    w=csv.writer(o); w.writerow(['number','english','arabic','slug','language','type','part','book_key','source_book','source_page','note'])
    for i,x in enumerate(rows,1): w.writerow([i,x['english'],x.get('arabic',''),x['slug'],x['language'],x['type'],x['part'],x['bk'],x['label'],x['source_page'],x['note']])
tc=collections.Counter(x['type'] for x in rows); pc=collections.Counter(x['part'] for x in rows)
L=['# MASTER_NEW_TERMS: new terms not yet in the Atlas log','',f'Merged from {len(files)} per-book files. Total: **{len(rows)}** terms, alphabetical. Arabic is empty for terms from English books (not yet translated or verified) and filled for terms from Arabic books. Slugs follow Atlas prefixes.','','Types: '+', '.join(f'{k} {v}' for k,v in tc.most_common()),'','Parts: '+', '.join(f'{k} {v}' for k,v in pc.most_common()),'','| # | English | Arabic | Slug | Type | Part | Book | Page |','|---|---|---|---|---|---|---|---|']
for i,x in enumerate(rows,1): L.append(f"| {i} | {x['english']} | {x.get('arabic','')} | {x['slug']} | {x['type']} | {x['part']} | {x['bk']} | {x['source_page']} |")
open('MASTER_NEW_TERMS.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
