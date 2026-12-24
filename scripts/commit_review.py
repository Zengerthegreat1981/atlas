"""python3 scripts/commit_review.py START END  -> commit review-list lines START..END (1-based) + REVIEW_LOG, after pending/id checks."""
import sys, os, re, subprocess
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
a, b = int(sys.argv[1]), int(sys.argv[2])
lines = [l.strip() for l in open("books/review_generic.txt", encoding="utf-8") if l.strip()][a-1:b]
files = [f"content/en/{l.split('|')[1]}/{l.split('|')[0]}.md" for l in lines]
bad = [f for f in files if re.search(r"\bpending\b", open(f, encoding="utf-8").read(), re.I) or "\r" in open(f, "rb").read().decode("utf-8")]
if bad: sys.exit(f"issues: {bad}")
g = lambda *x: subprocess.run(["git", *x], capture_output=True, text=True)
g("add", "books/REVIEW_LOG.txt", *files)
r = g("commit", "-q", "-m", f"Review generic pages {a}-{b}: fact-check and corrections\n\nCo-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>")
print(r.returncode, g("log", "--oneline", "-1").stdout.strip(), len(files), "files")
