# Retarget links to merged pages and move the losers to content/en/_merged/. Run from repo root.
import re, json, glob, os, sys, unicodedata
N = lambda s: unicodedata.normalize('NFC', s)
def pages():
    return [f for f in glob.glob('content/en/*/*.md')
            if '/._' not in f and '/drafts/' not in f and '/_merged/' not in f]
P = {N(os.path.basename(f)[:-3]): f for f in pages()}
logs = ''.join(open(f, encoding='utf-8', errors='replace').read() + '\n'
               for f in glob.glob('_gem/logs/merge_*.txt') if '/._' not in f)
groups = json.load(open('_gem/lists/merge_groups.json'))
logged, different, M = set(), set(), {}
for line in logs.split('\n'):
    m = re.match(r'\W*([a-z]{2,5}-[^\s`<]+)`?\s*<-\s*(.*)', line)
    if m:
        logged.add(N(m[1]))
        if 'DIFFERENT' in m[2]: different.add(N(m[1]))
for g in groups:
    k = g['keep']
    if k not in logged: print('NOT LOGGED, skipped:', k); continue
    if k in different: print('DIFFERENT, skipped:', k); continue
    for s in g['slugs']:
        if s != k and s in P: M[s] = k
def field(t, k):
    m = re.search(r'^%s:[ \t]*"?(.*?)"?[ \t]*\r?$' % k, t, re.M)
    return m[1] if m else ''
meta = {s: (field(t, 'title'), field(t, 'type')) for s, f in P.items() for t in [open(f, encoding='utf-8').read()]}
titles = {}
for s, (ti, _) in meta.items(): titles.setdefault(ti, []).append(s)
bytitle = {meta[l][0]: meta[k][0] for l, k in M.items() if all(M.get(s) for s in titles[meta[l][0]])}
slugre = re.compile(r'(?<![\w-])(' + '|'.join(sorted(map(re.escape, M), key=len, reverse=True)) + r')(?![\w-])')
changed = 0
for s, f in P.items():
    if s in M: continue
    t = open(f, encoding='utf-8', newline='').read()
    out, seen = [], set()
    parts = t.split('\n')
    fm_end = [i for i, l in enumerate(parts) if l.rstrip('\r') == '---'][1]
    ids = {N(m[1]) for l in parts[:fm_end] for m in [re.match(r'\s*- id:\s*"([^"]+)"', l)] if m}
    for i, l in enumerate(parts):
        eol = '\r' if l.endswith('\r') else ''
        m = re.match(r'(\s*)- id:\s*"([^"]+)"', l) if i < fm_end else None
        if m:
            old = N(m[2]); new = M.get(old, old)
            if old != new and (new == s or new in ids or new in seen): continue
            seen.add(new)
            if old != new:
                ti, ty = meta[new]
                l = f'{m[1]}- id: "{new}", title: "{ti}", type: "{ty}"{eol}'
        elif i < fm_end:
            if re.match(r'(slug|id|title|en|crumb):', l): pass
            else:
                l = re.sub(r'(target:\s*")([^"]*)(")', lambda x: x[1] + (meta[M[N(x[2])]][0] if N(x[2]) in M else bytitle.get(x[2], x[2])) + x[3], l)
        else:
            l = slugre.sub(lambda x: M[x[1]], l)
        out.append(l)
    t2 = '\n'.join(out)
    # an emptied related: block must stay a valid empty list
    t2 = re.sub(r'^(related:)(\r?\n)(?=\S)', r'\1 []\2', t2, flags=re.M)
    if t2 != t: open(f, 'w', encoding='utf-8', newline='').write(t2); changed += 1
for f in glob.glob('scripts/scope/*_paths.json') + glob.glob('scripts/template/data_extras-en.json'):
    if '/._' in f: continue
    t = open(f, encoding='utf-8', newline='').read()
    t2 = slugre.sub(lambda x: M[x[1]], t)
    if t2 != t: open(f, 'w', encoding='utf-8', newline='').write(t2); print('retargeted', f)
for s in M:
    f = P[s]; d = os.path.join('content/en/_merged', os.path.basename(os.path.dirname(f)))
    os.makedirs(d, exist_ok=True); os.rename(f, os.path.join(d, os.path.basename(f)))
json.dump(M, open('reports/en-merged-pages.json', 'w'), ensure_ascii=False, indent=1)
# duplicate ids that survive the merge
for slug, new in (('thk-arjun-appadurai', 'ANT-13352'), ('thk-bruno-latour', 'ANT-13353')):
    ids = {}
    for f in pages(): ids.setdefault(field(open(f, encoding='utf-8').read(), 'id'), []).append(f)
    for old, fs in ids.items():
        for f in fs:
            if len(fs) > 1 and N(os.path.basename(f)[:-3]) == slug and new not in ids:
                t = open(f, encoding='utf-8', newline='').read()
                open(f, 'w', encoding='utf-8', newline='').write(t.replace(f'id: "{old}"', f'id: "{new}"', 1)); print('new id', slug, new)
print('merged', len(M), 'files retargeted', changed)
