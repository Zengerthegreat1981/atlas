#!/usr/bin/env python3
"""usage: atlas_check_ar.py cands.tsv   lines: english<TAB>arabic   (either may be empty; at least one required)
Checks both the English name and the Arabic name (diacritics/ال/alef variants normalised) against the Atlas log (english+arabic columns),
MASTER_NEW_TERMS and every NEW_TERMS_*.csv. Prints NEW / DUP / FUZZY per line."""
import csv,sys,glob,re,difflib,unicodedata
B="/Volumes/internal 50/AI projects/Atlas/books/"
def norm(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    s=re.sub(r'\(.*?\)','',s); s=re.sub(r"'s\b",'',s); s=re.sub(r'[^a-z0-9 ]',' ',s)
    w=[x for x in s.split() if x not in('the','of','and','a','an','model','theory','therapy','scale','test','inventory','questionnaire')]
    return ' '.join(x[:-1] if x.endswith('s') and len(x)>3 else x for x in w)
def az(t):
    t=re.sub(r'[ً-ْـ]','',t or '');t=re.sub('[إأآ]','ا',t).replace('ة','ه').replace('ى','ي')
    t=re.sub(r'\(.*?\)',' ',t);t=re.sub(r'[^ء-ي ]',' ',t)
    return ' '.join(w[2:] if w.startswith('ال') and len(w)>4 else w for w in t.split())
ke={};ka={}
def add(f):
    for r in csv.DictReader(open(f,encoding='utf-8-sig')):
        e=(r.get('english') or '').strip();a=(r.get('arabic') or '').strip();n=f.split('/')[-1]
        if e: ke.setdefault(norm(e),(e,n))
        if a and len(az(a))>=3: ka.setdefault(az(a),(a,n))
add(B+'PSYCHOLOGY_ALPHABETICAL_LOG.csv');add(B+'MASTER_NEW_TERMS.csv')
for f in glob.glob(B+'NEW_TERMS_final_*.csv')+glob.glob(B+'NEW_TERMS_book*.csv'): add(f)
keys=list(ke);akeys=list(ka)
for line in open(sys.argv[1],encoding='utf-8'):
    p=line.rstrip('\n').split('\t')
    if not any(p): continue
    e=p[0].strip();a=(p[1] if len(p)>1 else '').strip();label=e+' | '+a
    hit=None
    if e and norm(e) in ke: hit=('DUP  ',ke[norm(e)])
    elif a and az(a) in ka: hit=('DUP  ',ka[az(a)])
    if hit: print(hit[0],label,'<=',hit[1]);continue
    fz=[]
    if e:
        k=norm(e);toks=set(k.split())
        fz+=[ke[x] for x in difflib.get_close_matches(k,keys,n=2,cutoff=0.86)]
        fz+=[ke[x] for x in keys if toks and len(toks)>=2 and toks<=set(x.split()) and len(x.split())<=len(toks)+1][:2]
    if a and len(az(a))>=5: fz+=[ka[x] for x in difflib.get_close_matches(az(a),akeys,n=2,cutoff=0.88)]
    print('FUZZY' if fz else 'NEW  ',label,('~ %s'%fz[:3]) if fz else '')
