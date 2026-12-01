import sys,os,re,subprocess,glob
os.chdir("/Volumes/HIKVISION/AI projects/Atlas/atlas-repo")
def git(*a): return subprocess.run(['git','-c','core.quotepath=false']+list(a),capture_output=True).stdout
def fm(t):
    t=t.replace('\r\n','\n'); m=re.match(r'^﻿?---\n(.*?)\n---\n',t,re.S)
    if not m: return None
    d={};k=None
    for l in m.group(1).split('\n'):
        mm=re.match(r'^([A-Za-z_]+):',l)
        if mm: k=mm.group(1); d[k]=l
        elif k: d[k]+='\n'+l
    return d
def items(n): return [l.strip() for l in open('reports/scope/stage5-lists/%s.txt'%n,encoding='utf-8') if l.strip()]
bad=[]
mod=[l for l in git('diff','--name-only').decode().split('\n') if l]
unt=[l for l in git('ls-files','--others','--exclude-standard').decode().split('\n') if l and not l.startswith('_gem') and '._' not in l]
allitems=set()
for f in glob.glob('reports/scope/stage5-lists/s5[fgh]_*.txt')+glob.glob('reports/scope/stage5-lists/m3_*.txt'):
    allitems|=set(items(os.path.basename(f)[:-4]))
for f in mod+unt:
    if f.startswith('content/') and f not in allitems: bad.append('outside lists: '+f)
    if not f.startswith(('content/','reports/')): bad.append('unexpected path: '+f)
for n in sys.argv[1:]:
    q=ch=fx=0; logp='reports/scope/stage5-logs/%s.txt'%n
    log=open(logp,encoding='utf-8').read().split('\n')
    slugs=[l.split(':')[0].strip() for l in log if l.strip()]
    for f in items(n):
        s=f.split('/')[-1][:-3]
        if slugs.count(s)!=1: bad.append('%s log lines=%d'%(s,slugs.count(s)))
        old=git('show','HEAD:'+f); new=open(f,'rb').read()
        try: o=old.decode('utf-8'); t=new.decode('utf-8')
        except Exception as e: bad.append(s+' utf8'); continue
        a,b=fm(o),fm(t)
        if b is None: bad.append(s+' frontmatter broken'); continue
        for k in set(a)|set(b):
            if k!='quality' and a.get(k)!=b.get(k) and (s,k) not in {('wrk-capital','title'),('thk-barbara-rosenwein','dates'),('thk-carlo-ginzburg','dates'),('thk-eric-hobsbawm','birth_country'),('thk-william-labov','dates'),('thk-william-labov','active_end')}: bad.append('%s frontmatter changed: %s%s'%(s,k,'' if k in('slug','id','type','part','level','related','edges') else ' (unprotected)'))
        if 'quality' in a and not all(w in b.get('quality','') for w in re.findall(r'[a-z]+',a['quality'].split(':',1)[1]) if w!='unverified'): bad.append(s+' quality word lost')
        oc,ol=old.count(b'\r\n'),old.count(b'\n'); nc,nl=new.count(b'\r\n'),new.count(b'\n')
        if (oc==0)!=(nc==0) or (oc==ol and nc!=nl): bad.append('%s line endings %d/%d -> %d/%d'%(s,oc,ol,nc,nl))
        if old.endswith(b'\n') and not new.endswith(b'\n'): bad.append(s+' lost final newline')
        if len(re.findall(r'pending',t,re.I))>len(re.findall(r'pending',o,re.I)): bad.append(s+' pending added')
        if len(t)<len(o)*0.9: bad.append(s+' shrank >10%')
        q+='unverified' in b.get('quality',''); ch+=o!=t
        ll=[l for l in log if l.startswith(s+':')]
        fp='reports/scope/stage5-logs/%s.fix.txt'%n
        freed=os.path.exists(fp) and any(x.startswith(s+':') and re.search(r'badge:\s*removed',x) for x in open(fp,encoding='utf-8'))
        if not freed and ll and re.search(r'badged(?!\s*:?\s*(none|nothing|no\b))',ll[0]) and 'unverified' not in b.get('quality',''): bad.append(s+' log says badged but no badge')
    fx=sum(bool(re.search(r'\|\s*fixed(?!\s*(none|nothing))',l)) for l in log)
    nourl=sum(1 for l in log if l.strip() and 'http' not in l); print(n,'lines without URL',nourl)
    print(n,'pages',len(items(n)),'logged',len(slugs),'changed',ch,'unverified',q,'log-fixed',fx)
if git('diff','--name-only','--','content/ar').strip(): bad.append('content/ar touched')
print('PROBLEMS:' if bad else 'CHECK OK'); print('\n'.join(bad[:60]))
