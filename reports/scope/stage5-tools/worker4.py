import os,sys,glob,subprocess,time,re
S=os.path.dirname(os.path.abspath(__file__)); R="/Volumes/HIKVISION/AI projects/Atlas/atlas-repo"; L=R+"/reports/scope/"
C=S+'/claims'; os.makedirs(C,exist_ok=True)
fam,name=sys.argv[1],sys.argv[2]; wait=sys.argv[3] if len(sys.argv)>3 else None
def say(*a): 
    m=time.strftime('%H:%M:%S')+' '+name+' '+' '.join(map(str,a)); print(m,flush=True); open(S+'/events.log','a').write(m+'\n')
def left(m,n): return int(subprocess.run([sys.executable,S+'/left.py',m,n],capture_output=True,text=True).stdout)
def claim(k,f):
    try: os.mkdir(C+'/'+k)
    except FileExistsError: return False
    open(C+'/'+k+'/fam','w').write(f); open(C+'/'+k+'/by','w').write(name); return True
def byof(k):
    try: return open(C+'/'+k+'/by').read().strip()
    except FileNotFoundError: return None
def release(k):
    for p in glob.glob(C+'/'+k+'/*'): os.remove(p)
    os.rmdir(C+'/'+k)
def famof(k):
    try: return open(C+'/'+k+'/fam').read().strip()
    except FileNotFoundError: return None
def lists(p): return sorted(os.path.basename(f)[:-4] for f in glob.glob(L+'stage5-lists/%s_*.txt'%p) if re.search(r'_\d\d\.txt$',f))
def posted(n):
    if n=='s5f_01' or famof('post_'+n)=='done': return True
    return False
def stale_sonnet(n):
    k='w_'+n
    if famof(k)!='sonnet' or left('w',n)==0: return False
    f=L+'stage5-logs/%s.txt'%n
    t=os.path.getmtime(f) if os.path.exists(f) else os.path.getmtime(C+'/'+k)
    return time.time()-t>900
def trypost(n):
    k='post_'+n
    if famof(k) or left('w',n) or left('r',n): return
    if not claim(k,'running'): return
    try: os.mkdir(C+'/postlock')
    except FileExistsError: release(k); return
    try:
        r=subprocess.run([sys.executable,S+'/post.py',n],capture_output=True,text=True,timeout=900)
        open(S+'/%s.post.out'%n,'w').write(r.stdout+r.stderr)
        ok=r.returncode==0 and 'CLEAN 0' in r.stdout and not re.search(r'rc= [1-9]',r.stdout)
        open(C+'/'+k+'/fam','w').write('done' if ok else 'failed'); say('post',n,'OK' if ok else 'FAILED')
    finally: os.rmdir(C+'/postlock')
def tryfixpost(n):
    k='postfix_'+n
    if famof(k) or famof('f_'+n) is None or left('f',n) or left('v',n): return
    if famof('v_'+n)=='running' or not claim(k,'running'): return
    try: os.mkdir(C+'/postlock')
    except FileExistsError: release(k); return
    try:
        r=subprocess.run([sys.executable,S+'/post.py',n],capture_output=True,text=True,timeout=900)
        open(S+'/%s.postfix.out'%n,'w').write(r.stdout+r.stderr)
        ok=r.returncode==0 and 'CLEAN 0' in r.stdout and not re.search(r'rc= [1-9]',r.stdout)
        open(C+'/'+k+'/fam','w').write('done' if ok else 'failed'); say('postfix',n,'OK' if ok else 'FAILED')
    finally: os.rmdir(C+'/postlock')
def pick():
    for p in ('s5f','s5g','s5h'):
        ls=[n for n in lists(p) if not posted(n)]
        if not ls: continue
        for n in ls: trypost(n)
        for n in ls:
            if left('w',n)==0 and left('r',n)>0 and famof('w_'+n)!=fam and claim('r_'+n,fam): return 'r',n
        for n in ls:
            if left('w',n)>0:
                if stale_sonnet(n): release('w_'+n); say('reclaim stale sonnet',n)
                if claim('w_'+n,fam): return 'w',n
        for n in ls:
            if left('w',n)==0 and left('r',n)>0 and byof('w_'+n)!=name and claim('r_'+n,fam): return 'r',n
        return 'wait',p
    return None
if wait:
    while subprocess.run(['pgrep','-f',wait],capture_output=True).returncode==0: time.sleep(20)
    m,n=wait.split()[-2:]
    if left(m,n): release(m+'_'+n); say('previous job incomplete',m,n,'- stopping'); sys.exit(1)
while True:
    j=pick()
    if j is None: say('ALL DONE'); break
    m,n=j
    if m=='wait': time.sleep(45); continue
    say('start',m,n)
    r=subprocess.run([S+'/%s.sh'%fam,m,n],capture_output=True,text=True)
    l=left(m,n)
    if l:
        release(m+'_'+n); say('STOPPED on',m,n,'left',l,'|',(r.stdout+r.stderr)[-500:].replace('\n',' ')); sys.exit(1)
    say('done',m,n)
