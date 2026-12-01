# Builds M3 lists: m3_01.. = weak-evidence pages first, then s5a batches 3-10, then s5e 01-03.
import os,re,glob
R="/Volumes/HIKVISION/AI projects/Atlas/atlas-repo/"; os.chdir(R)
paths={os.path.basename(p)[:-3]:p for p in glob.glob('content/en/*/*.md') if not os.path.basename(p).startswith('._')}
slugs=[l.split('\t')[1].strip()[len('content/en/'):].split('/')[-1][:-3] for l in open('reports/scope/stage5-weak-evidence.txt',encoding='utf-8') if l.strip()]
sec=None
for l in open('reports/scope/stage5-review-log.txt',encoding='utf-8'):
    l=l.strip()
    if l.startswith('==') or l.startswith('## '): sec=l.strip('=# '); continue
    if sec and re.match(r'^(s5a_(0[3-9]|10)|s5e_0[1-3])\b',sec) and ':' in l:
        s=l.split(':')[0].strip('`- ')
        if s in paths: slugs.append(s)
out=[]; [out.append(s) for s in slugs if s not in out and s in paths]
for i in range(0,len(out),20):
    open('reports/scope/stage5-lists/m3_%02d.txt'%(i//20+1),'w',encoding='utf-8').write('\n'.join(paths[s] for s in out[i:i+20])+'\n')
print(len(out),'pages',(len(out)+19)//20,'lists')
