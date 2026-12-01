# Probes Codex; when it has credits runs 3 writers until they stop, reports, exits.
import os,sys,time,subprocess
S=os.path.dirname(os.path.abspath(__file__))
END=time.mktime(time.strptime('2026-12-03 00:00','%Y-%m-%d %H:%M'))
C='/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex'
def up():
    try:
        r=subprocess.run([C,'exec','--skip-git-repo-check','-s','read-only','-m','gpt-6.1-terra','-c','model_reasoning_effort="low"','-c','service_tier="default"','-c','notify=[]','--disable','apps','Reply with the single word OK.'],capture_output=True,text=True,timeout=120,stdin=subprocess.DEVNULL,cwd=S)
        return r.returncode==0
    except subprocess.TimeoutExpired: return False
while time.time()<END and not up(): time.sleep(900)
if time.time()>=END: print('END of 3 windows, GPT not available'); sys.exit(0)
print('GPT available',time.strftime('%H:%M'),flush=True)
env=dict(os.environ,END=str(END))
ps=[]
for n in ('codexA','codexB'):
    ps.append(subprocess.Popen([sys.executable,S+'/writer_m3b.py',n],env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)); time.sleep(5)
rc=[p.wait() for p in ps]
print('GPT writers stopped',time.strftime('%H:%M'),rc)
