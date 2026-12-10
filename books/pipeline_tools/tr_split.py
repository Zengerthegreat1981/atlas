#!/usr/bin/env python3
"""Collect new-term rows with empty arabic from NEW_TERMS_*.csv into /tmp/tr/in_K.tsv (slug<TAB>english<TAB>type), CHUNK rows each."""
import csv, glob, os, sys
CH = int(sys.argv[1]) if len(sys.argv) > 1 else 400
os.chdir("/Volumes/internal 50/AI projects/Atlas/books")
seen = {}; 
for f in sorted(glob.glob('NEW_TERMS_*.csv')):
    for r in csv.DictReader(open(f, encoding='utf-8-sig')):
        if not (r.get('arabic') or '').strip() and r['slug'] not in seen:
            seen[r['slug']] = (r['english'], r['type'])
items = sorted(seen.items(), key=lambda kv: kv[1][0].lower())
n = 0
for k in range(0, len(items), CH):
    open(f'/tmp/tr/in_{n}.tsv', 'w', encoding='utf-8').write('\n'.join(f'{s}\t{e}\t{t}' for s, (e, t) in items[k:k+CH]) + '\n'); n += 1
print(len(items), 'terms', n, 'chunks')
