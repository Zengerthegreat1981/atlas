"""Build books/TERMS_MANIFEST.csv from books/MASTER_NEW_TERMS.csv (Phase 0 of PROMPT_TERMS_TO_ATLAS.md)."""
import csv, re, glob, os, collections, unicodedata, sys
csv.field_size_limit(10**9)
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)
PFX = {
 "con": ("concepts", "مفهوم", "CON"), "tec": ("techniques", "تقنية/تدخل علاجي", "TEC"),
 "ins": ("instruments", "أداة قياس", "INS"), "thk": ("thinkers", "مفكر", "THK"),
 "dis": ("disorders", "اضطراب/حالة إكلينيكية", "DIS"), "syn": ("syndromes", "متلازمة", "SYN"),
 "wrk": ("works", "عمل / كتاب", "WRK"), "sch": ("schools", "مدرسة", "SCH"),
 "stu": ("studies", "دراسة وبحث", "STU"), "evt": ("events", "حدث تاريخي", "EVT"),
 "org": ("organizations", "منظمة", "ORG"), "proc": ("procedures", "إجراء", "PRC"),
}
PART = {"psychology": "psychology", "psychiatry": "psychiatry", "psychotherapy": "psychology", "psychoanalysis": "psychology"}
PARTNAME = {"psychology": "Psychology", "psychiatry": "Psychiatry"}
FOLDERNAME = {k: v[0].capitalize() for k, v in PFX.items()}
WIDTH = {"CON": 5, "THK": 5, "WRK": 5, "SCH": 5, "STU": 4, "TEC": 4, "DIS": 4, "SYN": 4, "EVT": 4, "INS": 4, "ORG": 4, "PRC": 4}

def norm(s):
    s = unicodedata.normalize("NFKD", s or "").lower()
    s = re.sub(r"[ً-ْـ]", "", s)
    s = s.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ى", "ي").replace("ة", "ه")
    s = re.sub(r"[^\w]+", " ", s, flags=re.U)
    return re.sub(r"\s+", " ", s).strip()

# scan existing
slugs = {}; names = {}; mx = collections.defaultdict(int); widths = {}
for lang in ("en", "ar"):
    for p in glob.glob(f"content/{lang}/*/*.md"):
        if os.path.basename(p).startswith("._"): continue
        head = open(p, encoding="utf-8", errors="replace").read(2500)
        slugs.setdefault(os.path.basename(p)[:-3], p)
        m = re.search(r'^id: *"?([A-Z]+)-(\d+)', head, re.M)
        if m:
            mx[m.group(1)] = max(mx[m.group(1)], int(m.group(2))); widths.setdefault(m.group(1), len(m.group(2)))
        for k in ("title", "en", "name", "en_name"):
            m = re.search(rf'^{k}: *"?(.*?)"?\s*$', head, re.M)
            if m and norm(m.group(1)):
                names.setdefault(norm(m.group(1)), p)
print("existing slugs", len(slugs), "names", len(names), "max ids", dict(mx))

rows = list(csv.DictReader(open("books/MASTER_NEW_TERMS.csv", encoding="utf-8-sig")))
out = []; seen_slug = set(); seen_name = set(); log = []
cnt = collections.Counter()
for r in rows:
    slug = r["slug"].strip(); pre = slug.split("-")[0]; old = ""
    if pre == "trm":
        old = slug; slug = "con-" + slug[4:]; pre = "con"
    if pre not in PFX:
        log.append(f"unknown prefix {slug}"); continue
    folder, label, idp = PFX[pre]
    part = PART.get(r["part"].strip(), "psychology")
    en = r["english"].strip(); ar = r["arabic"].strip()
    status = "todo"; note = ""
    if slug in slugs: status = "skip-exists"; note = slugs[slug]
    elif slug in seen_slug: status = "skip-dup-slug"
    else:
        for nm in (norm(en), norm(ar)):
            if nm and (nm in names or nm in seen_name):
                status = "skip-name-match"; note = names.get(nm, "in-master"); break
    if status == "todo":
        seen_slug.add(slug)
        for nm in (norm(en), norm(ar)):
            if nm: seen_name.add(nm)
    lang = r["language"].strip()
    prio = 1 if lang == "عربي + إنجليزي" else 2 if pre in ("dis", "syn", "tec", "ins") else 3 if pre == "con" else 4 if pre in ("thk", "wrk", "sch") else 5
    crumb = f"{PARTNAME[part]} ← {FOLDERNAME[pre]} ← {en}" if en else ""
    out.append(dict(slug=slug, old_slug=old, folder=folder, id="", type_label=label, part=part, title_en=en, title_ar=ar,
                    crumb=crumb, priority=prio, batch="", status=status, source_book=r["source_book"], source_page=r["source_page"],
                    _idp=idp, _lang=lang, note=note))
    if r["type"] and r["type"] != pre and not (r["type"] in ("concept","technique","instrument","thinker","disorder","syndrome","work","school","study","event","organization","procedure","term","treatment","theory","process") ):
        pass
# csv type disagreement log
for r, o in zip([x for x in rows if x["slug"].split("-")[0] in PFX or x["slug"].startswith("trm")], out):
    pass
# ids and batches
todo = [o for o in out if o["status"] == "todo"]
for o in sorted(todo, key=lambda o: (o["priority"], o["slug"])):
    idp = o["_idp"]; mx[idp] += 1
    w = max(WIDTH.get(idp, 4), widths.get(idp, 0)) if idp in ("INS",) else WIDTH.get(idp, 4)
    o["id"] = f"{idp}-{mx[idp]:0{w}d}"
todo.sort(key=lambda o: (o["priority"], o["slug"]))
os.makedirs("books/terms_lists", exist_ok=True); os.makedirs("books/terms_logs", exist_ok=True)
for i in range(0, len(todo), 50):
    name = f"T{i//50+1:04d}"
    for o in todo[i:i+50]: o["batch"] = name
    open(f"books/terms_lists/{name}.txt", "w", encoding="utf-8", newline="\n").write("\n".join(o["slug"] for o in todo[i:i+50]) + "\n")
cols = ["slug","folder","id","type_label","part","title_en","title_ar","crumb","priority","batch","status","source_book","source_page","old_slug","note"]
with open("books/TERMS_MANIFEST.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader()
    for o in out: w.writerow(o)
assert len({o["id"] for o in todo}) == len(todo)
print("rows", len(out), "todo", len(todo), "lists", (len(todo)+49)//50)
print("status", collections.Counter(o["status"] for o in out))
print("per folder (todo)", collections.Counter(o["folder"] for o in todo))
print("per priority (todo)", sorted(collections.Counter(o["priority"] for o in todo).items()))
print("\n".join(log[:10]))
