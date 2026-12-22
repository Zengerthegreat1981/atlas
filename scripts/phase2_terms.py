"""Phase 2 for one list: python3 scripts/phase2_terms.py T0002  (checks, manifest status, roadmap line, local commit)."""
import csv, re, os, glob, sys, subprocess
name = sys.argv[1]
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
ex = {os.path.basename(p)[:-3] for p in glob.glob("content/en/*/*.md")}
rows = list(csv.DictReader(open("books/TERMS_MANIFEST.csv", encoding="utf-8-sig")))
files = []; bad = []; short = []
for r in rows:
    if r["batch"] != name: continue
    p = f"content/en/{r['folder']}/{r['slug']}.md"
    if not os.path.exists(p): bad.append("missing " + p); continue
    t = open(p, encoding="utf-8").read(); files.append(p)
    if f'id: "{r["id"]}"' not in t: bad.append("id " + p)
    if re.search(r"\bpending\b", t, re.I): bad.append("pending " + p)
    for m in re.finditer(r'^- id: "([^"]+)"', t, re.M):
        if m.group(1) not in ex: bad.append(f"related {p} {m.group(1)}")
    if len(t.split()) < 250: short.append(p)
    r["status"] = "written"
env = dict(os.environ, PYTHONUTF8="1")
b = subprocess.run(["python3", "scripts/build_atlas.py", "en", "--strict"], capture_output=True, text=True, env=env)
c = subprocess.run(["python3", "scripts/check_en_release.py", "--strict"], capture_output=True, text=True, env=env)
dup = re.search(r"duplicate-id-groups: (\d+)", c.stdout)
print("build rc", b.returncode, "check rc", c.returncode, "dup", dup and dup.group(1), "bad", bad, "short", len(short))
if bad or b.returncode or c.returncode: sys.exit("NOT committed: fix issues")
cols = list(rows[0].keys())
w = csv.DictWriter(open("books/TERMS_MANIFEST.csv", "w", encoding="utf-8-sig", newline=""), fieldnames=cols); w.writeheader(); w.writerows(rows)
open("reports/ROADMAP_EN_2026-11-26.md", "a", encoding="utf-8").write(f"\n- {name} ({len(files)} pages): written to content/en, unverified; {len(short)} under 250 words. Build and release check clean.\n")
g = lambda *a: subprocess.run(["git", *a], capture_output=True, text=True)
g("add", "books/TERMS_MANIFEST.csv", f"books/terms_logs/{name}.txt", "reports/ROADMAP_EN_2026-11-26.md", *files)
r = g("commit", "-q", "-m", f"Terms to Atlas: English pages {name}\n\nCo-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>")
print("commit rc", r.returncode, g("log", "--oneline", "-1").stdout.strip(), "short:", short)
