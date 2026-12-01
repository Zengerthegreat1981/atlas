import sys,os
R="/Volumes/HIKVISION/AI projects/Atlas/atlas-repo/reports/scope/"
mode,n=sys.argv[1],sys.argv[2]
def slugs(p): return {l.split(':')[0].strip().strip('`- ') for l in open(p,encoding='utf-8')} if os.path.exists(p) else set()
items=[l.strip().split('/')[-1][:-3] for l in open(R+'stage5-lists/%s.txt'%n,encoding='utf-8') if l.strip()]
import re,glob
def badged(i):
    p=glob.glob(R[:-len('reports/scope/')]+'content/en/*/'+i+'.md')[0]
    return bool(re.search(r'^quality:.*unverified',open(p,encoding='utf-8').read(),re.M))
if n=='s5f_02' and mode in('r','f','v'): items=[i for i in items if i in 'br-sociology-of-law br-sociology-of-literature br-sociology-of-religion br-sociology-of-science-knowledge br-sociology-of-work br-sports-sociology br-sustainability-sociology'.split()]
if mode=='f':
    done=slugs(R+'stage5-logs/%s.fix.txt'%n); todo=[i for i in items if i not in done and badged(i)]
elif mode=='v':
    p=R+'stage5-logs/%s.fix.txt'%n; done=slugs(R+'stage5-logs/%s.verify.txt'%n)
    rem={l.split(':')[0].strip() for l in open(p,encoding='utf-8') if re.search(r'badge:\s*removed',l)} if os.path.exists(p) else set()
    todo=[i for i in items if i in rem and i not in done]
elif mode=='w': todo=[i for i in items if i not in slugs(R+'stage5-logs/%s.txt'%n)]
else:
    done=slugs(R+'stage5-logs/%s.review.txt'%n)
    w=slugs(R+'stage5-logs/%s.txt'%n); todo=[i for i in items if i in w and i not in done]
    if len(sys.argv)>3: todo=[i for i in todo if i in sys.argv[3].split()]
print(len(todo))
