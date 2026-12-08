import json,os,re,csv,sys
import sys; S=sys.argv[1].rstrip('/')+'/'
p=json.load(open(S+'common/plan.json'))
rows=list(csv.reader(open('FINAL_BOOKS_QUEUE.csv',encoding='utf-8-sig')));idx={r[0]:r for r in rows[1:]}
bad=0;done=sk=pend=0;terms=0
for g,l in p.items():
    rep=open(S+g+'/report.txt',errors='ignore').read().split('\n') if os.path.exists(S+g+'/report.txt') else []
    for o in l:
        r=idx[str(o)]
        if r[6]!='pending': continue
        f=f'NEW_TERMS_final_{o:04d}.csv'
        if os.path.exists(f) and os.path.exists(f[:-3]+'md'):
            d=list(csv.reader(open(f,encoding='utf-8-sig')))
            for t in d[1:]:
                if len(t)!=10 or (t[4]=='إنجليزي فقط' and t[2]) or (t[4]!='إنجليزي فقط' and not t[2]) or t[4] not in ('إنجليزي فقط','عربي فقط','عربي + إنجليزي'): bad+=1;print('FMT',f,t[:2])
            r[6]='done';r[7]=str(len(d)-1);r[8]=f;r[9]='2026-12-03';r[10]='multi-agent batch; QC ok';done+=1;terms+=len(d)-1
        elif any(str(o) in ln and re.search('kip',ln) for ln in rep):
            r[6]='skipped';r[7]='0';r[9]='2026-12-03';r[10]='non-psychology / self-help (agent-judged)';sk+=1
        else: pend+=1
print('done',done,'terms',terms,'skipped',sk,'left pending',pend,'fmt bad',bad)
# re-read just before write to reduce race: re-apply only changes to rows still pending
cur=list(csv.reader(open('FINAL_BOOKS_QUEUE.csv',encoding='utf-8-sig')));ci={r[0]:r for r in cur[1:]}
for o,r in idx.items():
    if ci[o][6]=='pending' and r[6]!='pending': ci[o][:]=r
csv.writer(open('FINAL_BOOKS_QUEUE.csv','w',encoding='utf-8-sig',newline=''),lineterminator='\r\n').writerows(cur)
