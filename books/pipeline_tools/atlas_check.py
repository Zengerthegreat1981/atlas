#!/usr/bin/env python3
"""usage: atlas_check.py candidates.txt  (one candidate English term per line)
Prints for each candidate: NEW (absent) or DUP/FUZZY with the matching entry. Checks the Atlas log, MASTER_NEW_TERMS and every NEW_TERMS_final_*.csv."""
import csv,sys,glob,re,difflib,unicodedata
B="/Volumes/internal 50/AI projects/Atlas/books/"
def norm(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    s=re.sub(r'\(.*?\)','',s); s=re.sub(r"'s\b",'',s); s=re.sub(r'[^a-z0-9 ]',' ',s)
    w=[x for x in s.split() if x not in('the','of','and','a','an','model','theory','therapy','scale','test','inventory','questionnaire')]
    w=[x[:-1] if x.endswith('s') and len(x)>3 else x for x in w]
    return ' '.join(w)
known={}
def add(f,col):
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        e=(r.get(col) or '').strip()
        if e: known.setdefault(norm(e),(e,f.split('/')[-1]))
add(B+'PSYCHOLOGY_ALPHABETICAL_LOG.csv','english'); add(B+'MASTER_NEW_TERMS.csv','english')
for f in glob.glob(B+'NEW_TERMS_final_*.csv')+glob.glob(B+'NEW_TERMS_book*.csv'): add(f,'english')
keys=list(known)
for line in open(sys.argv[1],encoding='utf-8'):
    c=line.strip()
    if not c: continue
    k=norm(c)
    if k in known: print('DUP  ',c,'<=',known[k]); continue
    toks=set(k.split())
    m=[x for x in difflib.get_close_matches(k,keys,n=2,cutoff=0.86)]
    sub=[x for x in keys if toks and (set(x.split())==toks or (len(toks)>=2 and toks<=set(x.split()) and len(x.split())<=len(toks)+1))][:2]
    hits=m+[x for x in sub if x not in m]
    if hits: print('FUZZY',c,'~',[known[h] for h in hits])
    else: print('NEW  ',c)
