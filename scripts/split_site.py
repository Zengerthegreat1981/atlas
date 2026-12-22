"""The website build of the atlas: the same page, cut into parts that load when they are needed.

    python3 scripts/build_atlas.py ar --split=<folder>      (and the same with en, into the same folder)

<folder>/index.html (or index-en.html)   small page: header, styles and a loader
<folder>/ar-<hash>/index.json            every entry's title, type, place, dates of activity and links
<folder>/ar-<hash>/app.js                the page's own code (shell_suffix.html) + template/split_parts.js
<folder>/ar-<hash>/c/<n>.json            the text of PER entries, plus the introductions their "read next" cards show
<folder>/ar-<hash>/text.json             all introductions and dates, for search
<folder>/ar-<hash>/gaps.json             how many gaps each entry records, for the "what is missing" page

Each file has a .gz next to it for nginx `gzip_static`. The folder name changes with the content, so its files can be cached
for ever and a page that is already open keeps matching its own parts. It needs a web server: opened from disk it cannot load
its parts. The single-file index.html is a separate build and is not affected."""
import gzip, hashlib, json, os, re

PER = 14  # entries in one part
# what lists, search by title, links between entries, the timeline and the home page read from entries that are not open
LIGHT = ("title", "en", "en_name", "name", "type", "part", "country", "language", "related", "edges", "active_start",
         "active_end", "person_subtype", "redirect_to", "table")

LOADER = """<script>
(function(){var V='__DIR__/',en=__EN__,app=document.getElementById('app');
function say(t,again){app.innerHTML='<div class="node"><p class="lede" role="status">'+t+'</p>'+(again?'<p><button class="tbtn" type="button" onclick="location.reload()">'+(en?'Try again':'أعد المحاولة')+'</button></p>':'')+'</div>';}
function fail(){say(en?'The atlas could not be loaded. Check the connection and try again.':'تعذّر تحميلُ الأطلس. تأكّد من الاتصال ثم أعد المحاولة.',1);}
say(en?'Loading the atlas…':'يُحمَّل الأطلس…');
fetch(V+'index.json').then(function(r){if(!r.ok)throw new Error(r.status);return r.json();}).then(function(d){window.__ATLAS=d;
var s=document.createElement('script');s.src=V+'app.js';s.onerror=fail;document.body.appendChild(s);}).catch(fail);})();
</script>"""

# `related` rows that repeat the target's own title and type are kept as the target's number
DATA_JS = """const __BASE=document.currentScript.src.replace(/[^\\/]*$/,'');
const DATA=(()=>{const d=window.__ATLAS;delete window.__ATLAS;const k=Object.keys(d.nodes),t=k.map(x=>[x,d.nodes[x].title,d.nodes[x].type]);
for(const x of k){const r=d.nodes[x].related;if(Array.isArray(r))d.nodes[x].related=r.map(v=>typeof v==='number'?t[v].slice():v);}return d;})()"""


def dump(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def gap_list(value):
    """Same rule as normalizeNodes() in shell_suffix.html."""
    if isinstance(value, list):
        return value
    if isinstance(value, str) and value.strip():
        try:
            parsed = json.loads(value)
        except ValueError:
            return [value]
        if not isinstance(parsed, list):
            return [value]
        if not all(isinstance(x, str) for x in parsed):
            raise SystemExit("gaps written as text must be a list of sentences: " + value[:80])
        return parsed
    return []


def has_sources(sections, heading, boilerplate):
    """Same rule as sourceState() in shell_suffix.html."""
    text = next((s[1] or "" for s in sections if s[0] == heading), "")
    return len(text.strip()) >= 40 and not any(b in text for b in boilerplate)


def once(text, old, new):
    if text.count(old) != 1:
        raise SystemExit(f"split: expected once in the template, found {text.count(old)}: {old[:60]!r}")
    return text.replace(old, new)


def write_split(out, lang, data, head_html, suffix, template_dir):
    nodes = data["nodes"]
    keys = list(nodes)
    number = {k: i for i, k in enumerate(keys)}
    block = re.search(r"const NO_SOURCE_BOILERPLATE=\[\n(.*?)\n\];", suffix, re.S)
    boilerplate = re.findall(r"^ '(.*?)',?$", block.group(1), re.M) if block else []
    # read from the page's code, which is already in the page's language ("المصادر" / "Sources")
    heading = re.search(r"function sourceState\(n\)\{\s*const sec=\(n\.sections\|\|\[\]\)\.filter\(s=>s\[0\]==='(.*?)'\);", suffix)
    if not boilerplate or not heading:
        raise SystemExit("split: sourceState() or NO_SOURCE_BOILERPLATE changed in the template; update split_site.py")

    def row(r):
        same = isinstance(r, list) and len(r) == 3 and r[0] in number and r[1] is not None and r[2] is not None \
            and r[1] == nodes[r[0]].get("title") and r[2] == nodes[r[0]].get("type")
        return number[r[0]] if same else r

    light, heavy, gaps = {}, {}, []
    for k, n in nodes.items():
        keep = {f: n[f] for f in LIGHT if f in n}
        if not n.get("part") and "crumb" in n and lang == "en":
            keep["crumb"] = n["crumb"]  # the English subject lists fall back to it
        rel = n.get("related")
        if isinstance(rel, list):
            if any(isinstance(r, int) for r in rel):
                raise SystemExit("split: a related row is a number in " + k)
            keep["related"] = [row(r) for r in rel]
        light[k] = keep
        rest = {f: v for f, v in n.items() if f not in keep}
        rest["sections"] = n["sections"] if isinstance(n.get("sections"), list) else []
        rest["gaps"] = gap_list(n.get("gaps"))
        heavy[k] = rest
        gaps.append([len(rest["gaps"]), int(has_sources(rest["sections"], heading.group(1), boilerplate))] + [str(g)[:110] for g in rest["gaps"][:1]])

    files = {}
    for start in range(0, len(keys), PER):
        mine = keys[start:start + PER]
        nxt = {r[0] for k in mine for r in (nodes[k].get("related") if isinstance(nodes[k].get("related"), list) else [])[:5]
               if isinstance(r, list) and r and r[0] in nodes}
        files[f"c/{start // PER}.json"] = dump({"e": {k: heavy[k] for k in mine},
                                               "l": {k: nodes[k]["lede"] for k in sorted(nxt - set(mine)) if "lede" in nodes[k]}})
    files["index.json"] = dump({**{k: v for k, v in data.items() if k != "nodes"}, "nodes": light})
    files["text.json"] = dump({"lede": [n.get("lede") for n in nodes.values()],
                               "dates": {number[k]: n["dates"] for k, n in nodes.items() if "dates" in n}})
    files["gaps.json"] = dump(gaps)
    code, tail = suffix.rsplit("</script>", 1)
    parts_js = open(os.path.join(template_dir, "split_parts.js"), encoding="utf-8").read().replace("__PER__", str(PER))
    files["app.js"] = (DATA_JS + once(code, "\ninitV2();\nroute();\n", "\n" + parts_js + "\ninitV2();\nroute();\n")).encode("utf-8")

    digest = hashlib.sha256()
    for name in sorted(files):
        digest.update(name.encode() + b"\0" + files[name])
    folder = f"{lang}-{digest.hexdigest()[:10]}"
    links = "".join(f'<link rel="preload" href="{folder}/{f}" as="{kind}"{extra}>\n'
                    for f, kind, extra in (("index.json", "fetch", " crossorigin"), ("app.js", "script", "")))
    page = once(head_html, "</head>", links + "</head>") + LOADER.replace("__DIR__", folder).replace("__EN__", "true" if lang == "en" else "false") + tail
    files = {f"{folder}/{name}": body for name, body in files.items()}
    files["index-en.html" if lang == "en" else "index.html"] = page.encode("utf-8")  # last: its parts are already in place

    sizes = {}
    for name, body in files.items():
        path = os.path.join(out, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        packed = gzip.compress(body, 9, mtime=0)
        for target, content in ((path, body), (path + ".gz", packed)):
            with open(target, "wb") as f:
                f.write(content)
        sizes[name.split("/", 1)[-1]] = (len(body), len(packed))
    chunks = sorted(v[1] for k, v in sizes.items() if k.startswith("c/"))
    first = sum(v[1] for k, v in sizes.items() if not k.startswith("c/") and k not in ("text.json", "gaps.json"))
    print(f"✅ [{lang}] {folder}: {len(keys)} entries, {len(chunks)} parts. First visit {first:,} bytes compressed; "
          f"one part {chunks[len(chunks) // 2]:,} (largest {chunks[-1]:,}); search {sizes['text.json'][1]:,}; "
          f"all files {sum(a + b for a, b in sizes.values()):,}")
    return folder
