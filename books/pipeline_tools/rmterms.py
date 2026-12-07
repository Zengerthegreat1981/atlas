import csv,sys
# usage: rmterms.py order "Name1|Name2"
o,names=sys.argv[1],set(sys.argv[2].split('|'))
f=f'NEW_TERMS_final_{o}.csv'
rows=list(csv.reader(open(f,encoding='utf-8-sig')));md=open(f[:-3]+'md',encoding='utf-8').read().split('\n');out=[rows[0]]
for t in rows[1:]:
    if t[1] in names: md=[l for l in md if t[3] not in l];continue
    out.append(t)
for i,t in enumerate(out[1:],1):t[0]=str(i)
csv.writer(open(f,'w',encoding='utf-8-sig',newline=''),lineterminator='\r\n').writerows(out);open(f[:-3]+'md','w',encoding='utf-8').write('\n'.join(md))
