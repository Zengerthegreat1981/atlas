# Stage 5 helper scripts (snapshot of 2 Dec 2026)

Copied from a temporary scratch folder so the work can continue on another machine. Paths inside the
scripts point to the original machine (`/Volumes/HIKVISION/AI projects/Atlas/atlas-repo` and a temp `run` folder);
edit them before use. `claims/`, prompts and events.log are not included.

- `mk.py MODE LIST`: prints the writer (w) or second-review (r) brief.
- `left.py MODE LIST`: pages still without a log line.
- `check.py LIST...`: protected fields, badges, line endings, logs.
- `post.py LIST`: check, append logs to `reports/scope/stage5-review-log.txt`, build, gate.
- `codex.sh`, `writer_m3*.py`, `supervisor_m3b.py`: run GPT (Codex CLI) as writer.
- Lists: `reports/scope/stage5-lists/m3_16..m3_50.txt`; logs in `reports/scope/stage5-logs/`.
