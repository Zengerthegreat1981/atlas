# GPT writer-only worker: never reviews, never posts (Sonnet does both).
import os,sys,re,time,subprocess
S=os.path.dirname(os.path.abspath(__file__))
src=open(S+'/worker4.py',encoding='utf-8').read().split('def trypost')[0]   # helpers only
name=sys.argv[1]; sys.argv=[sys.argv[0],'codex',name]; exec(src)
END=float(os.environ.get('END','0'))
while True:
    if END and time.time()>END: say('writer end time reached'); break
    todo=[n for p in ('m3',) for n in lists(p) if left('w',n)>0]
    if not todo: say('nothing left to write'); sys.exit(0)
    n=next((n for n in todo if claim('w_'+n,'codex')),None)
    if n is None: time.sleep(60); continue
    say('start w',n)
    r=subprocess.run([S+'/codex.sh','w',n],capture_output=True,text=True); l=left('w',n)
    if l: release('w_'+n); say('STOPPED on w',n,'left',l,'|',(r.stdout+r.stderr)[-300:].replace('\n',' ')); sys.exit(1)
    say('done w',n)
