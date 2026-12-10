#!/usr/bin/env python3
"""Apply /tmp/tr/out_*.tsv (slug<TAB>arabic) to NEW_TERMS_*.csv rows with empty arabic; set language 'عربي + إنجليزي', note += 'Arabic translated'; rewrite .md tables with Arabic+Language columns."""
import csv, glob, os, re
os.chdir("/Volumes/internal 50/AI projects/Atlas/books")
tr = {}
for f in glob.glob('/tmp/tr/out_*.tsv'):
    for l in open(f, encoding='utf-8').read().splitlines():
        if '\t' in l:
            s, a = l.split('\t', 1)
            if re.search(r'[؀-ۿ]', a): tr[s.strip()] = a.strip()
files = changed = 0
for f in sorted(glob.glob('NEW_TERMS_*.csv')):
    rows = list(csv.reader(open(f, encoding='utf-8-sig')))
    if len(rows) < 2: continue
    h = rows[0]; ia, isl, il, inote = h.index('arabic'), h.index('slug'), h.index('language'), h.index('note')
    mod = 0
    for x in rows[1:]:
        if not x[ia].strip() and x[isl] in tr:
            x[ia] = tr[x[isl]]; x[il] = 'عربي + إنجليزي'
            x[inote] = (x[inote] + '; ' if x[inote] else '') + 'Arabic translated'; mod += 1
    if not mod: continue
    csv.writer(open(f, 'w', encoding='utf-8-sig', newline='')).writerows(rows); files += 1; changed += mod
    md = f[:-4] + '.md'
    if os.path.exists(md):
        head = open(md, encoding='utf-8').read().split('| #')[0]
        L = [head.rstrip('\n'), '', '| # | English | Arabic | Slug | Type | Part | Language | Page |', '|---|---|---|---|---|---|---|---|']
        d = [dict(zip(h, x)) for x in rows[1:]]
        for i, r in enumerate(d, 1):
            L.append(f"| {i} | {r['english']} | {r['arabic']} | {r['slug']} | {r['type']} | {r['part']} | {r['language']} | {r['source_page']} |")
        open(md, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('translations loaded', len(tr), 'files changed', files, 'rows filled', changed)
