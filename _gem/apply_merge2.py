# Second merge round (27-28/11): retarget links to 11 merged pages, union their related/edges
# into the kept page, move losers to content/en/_merged/. Run once from the repo root.
import glob, json, os, re, unicodedata
N = lambda s: unicodedata.normalize('NFC', s).strip()
M = {  # loser: keep
    'con-cultural-relativism': 'con-cultural-relativism-boas', 'con-memory-history': 'con-memory',
    'hst-arrian': 'thk-arrian', 'thk-posidonius': 'hst-posidonius',
    'stu-nuer-evans-pritchard': 'stu-evans-pritchard-the-nuer', 'thk-aaron-beck': 'thk-beck',
    'thk-arjun-appadurai': 'thk-appadurai', 'thk-barney-glaser': 'thk-glaser',
    'thk-bruno-latour': 'thk-latour', 'thk-marsha-linehan': 'thk-mlinehan',
    'wrk-nicomachean-ethics-aristotle': 'wrk-nicomachean-ethics'}
files = [f for f in glob.glob('content/en/*/*.md')
         if not any(x in f for x in ('/._', '/drafts/', '/_merged/')) and not f.endswith('README.md')]
P = {N(os.path.basename(f)[:-3]): f for f in files}
assert all(s in P for s in list(M) + list(M.values()))
read = lambda f: open(f, encoding='utf-8', newline='').read()
def field(t, k):
    m = re.search(r'^%s:[ \t]*"?([^"\r\n]*?)"?[ \t]*\r?$' % k, t, re.M)
    return m[1] if m else ''
meta = {s: (field(read(f), 'title'), field(read(f), 'type'), field(read(f), 'en')) for s, f in P.items()}
keepnames = {N(v).casefold() for s, m in meta.items() if s not in M for v in (m[0], m[2]) if v}
byname = {N(v).casefold(): M[l] for l in M for v in (meta[l][0], meta[l][2]) if v and N(v).casefold() not in keepnames}
slugre = re.compile(r'(?<![\w-])(' + '|'.join(sorted(map(re.escape, M), key=len, reverse=True)) + r')(?![\w-])')
REL = re.compile(r'^(\s*)- id:\s*"?([^",\r]+?)"?\s*(,.*)?\r?$')
EDG = re.compile(r'^\s*- rel:\s*"([^"]*)"\s*,\s*target:\s*"([^"]*)"')

def blocks(head):
    out, cur = {}, None
    for l in head:
        k = re.match(r'^(\w+):', l)
        if k: cur = k[1]
        elif cur: out.setdefault(cur, []).append(l)
    return out

loserblocks = {l: blocks(read(P[l]).split('\n---', 1)[0].split('\n')) for l in M}
changed, added = 0, []
for s, f in P.items():
    if s in M: continue
    t = read(f)
    eol = '\r' if '\r\n' in t else ''
    lines = t.split('\n')
    end = [i for i, l in enumerate(lines) if l.rstrip('\r') == '---'][1]
    head, body = lines[:end], lines[end:]
    # union the losers' related/edges into the kept page
    for l, k in M.items():
        if k != s: continue
        for key in ('related', 'edges'):
            extra = [x.rstrip('\r') + eol for x in loserblocks[l].get(key, []) if x.strip().startswith('- ')]
            if not extra: continue
            at = next((i for i, x in enumerate(head) if re.match(r'^%s:' % key, x)), None)
            if at is None:
                head.append(key + ':' + eol); at = len(head) - 1
            head[at] = key + ':' + eol
            j = at + 1
            while j < len(head) and not re.match(r'^\w+:', head[j]): j += 1
            head[j:j] = extra
            added.append((s, key, len(extra)))
    seen_rel, seen_edge, out = set(), set(), []
    cur = None
    for line in head:
        k = re.match(r'^(\w+):', line)
        if k: cur = k[1]
        end_r = '\r' if line.endswith('\r') else ''
        if cur == 'related' and (m := REL.match(line)):
            old = N(m[2]); new = M.get(old, old)
            if new == s or new in seen_rel: continue
            seen_rel.add(new)
            if new != old:
                line = f'{m[1]}- id: "{new}", title: "{meta[new][0]}", type: "{meta[new][1]}"{end_r}'
        elif cur == 'edges' and (m := EDG.match(line)):
            old = N(m[2]); new = M.get(old) or byname.get(old.casefold()) or old
            if new == s or (m[1], new) in seen_edge: continue
            seen_edge.add((m[1], new))
            if new != old: line = line[:m.start(2)] + new + line[m.end(2):]
        out.append(line)
    body = [slugre.sub(lambda x: M[x[1]], l) for l in body]
    t2 = '\n'.join(out + body)
    t2 = re.sub(r'^(related|edges):[ \t]*(\r?\n)(?=(\w+:|---))', r'\1: []\2', t2, flags=re.M)
    if t2 != t:
        open(f, 'w', encoding='utf-8', newline='').write(t2); changed += 1
for f in glob.glob('scripts/scope/*_paths.json') + glob.glob('scripts/template/data_extras-en.json'):
    if '/._' in f: continue
    t = read(f); t2 = slugre.sub(lambda x: M[x[1]], t)
    if t2 != t: open(f, 'w', encoding='utf-8', newline='').write(t2); print('retargeted', f)
for l in M:
    d = os.path.join('content/en/_merged', os.path.basename(os.path.dirname(P[l])))
    os.makedirs(d, exist_ok=True)
    dst = os.path.join(d, os.path.basename(P[l])); assert not os.path.exists(dst), dst
    os.rename(P[l], dst)
old = json.load(open('reports/en-merged-pages.json', encoding='utf-8'))
old = {k: M.get(v, v) for k, v in old.items()}
old.update(M)
json.dump(old, open('reports/en-merged-pages.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('merged', len(M), 'files changed', changed, 'added', added)
