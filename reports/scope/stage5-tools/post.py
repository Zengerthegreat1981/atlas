import sys,os,subprocess,re
R="/Volumes/HIKVISION/AI projects/Atlas/atlas-repo"; os.chdir(R); S=os.path.dirname(os.path.abspath(__file__))
n=sys.argv[1]
c=subprocess.run([sys.executable,S+'/check.py',n],capture_output=True,text=True).stdout; print(c)
if 'CHECK OK' not in c: sys.exit('check failed; nothing appended')
p='reports/scope/stage5-review-log.txt'; raw=open(p,'rb').read(); nl=b'\r\n' if b'\r\n' in raw else b'\n'; t=raw.decode('utf-8').replace('\r\n','\n')
def lines(f): return [l.rstrip() for l in open(f,encoding='utf-8') if l.strip()] if os.path.exists(f) else []
for tag,f in ((n,'reports/scope/stage5-logs/%s.txt'%n),(n+' review','reports/scope/stage5-logs/%s.review.txt'%n),(n+' fix','reports/scope/stage5-logs/%s.fix.txt'%n),(n+' verify','reports/scope/stage5-logs/%s.verify.txt'%n)):
    have=set(t.split('\n')); new=[l for l in lines(f) if l not in have]
    if new:
        if not t.endswith('\n'): t+='\n'
        t+='== %s ==\n'%tag+'\n'.join(new)+'\n'; print('appended',tag,len(new))
open(p,'wb').write(t.replace('\n',nl.decode()).encode('utf-8'))
env=dict(os.environ,PYTHONUTF8='1')
for cmd in (['scripts/build_atlas.py','en','--strict'],['scripts/check_en_release.py','--strict']):
    r=subprocess.run([sys.executable]+cmd,capture_output=True,text=True,env=env)
    print(cmd[0],'rc=',r.returncode); print('\n'.join((r.stdout+r.stderr).strip().split('\n')[-4:]))
