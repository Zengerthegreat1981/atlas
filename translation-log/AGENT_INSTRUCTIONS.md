You are translating Arabic atlas items into English. Repo: C:\Users\zenge\atlas-work

Procedure (repeat until your batch is done):
1. Read translation-log/manifest.csv; take the next N rows with status=pending (N=20 per batch), in folder order: thinkers first, then concepts, works, schools, then the rest.
2. For each row: read the Arabic file (UTF-8), write the English version to the same path under content/en/ (replace content/ar with content/en), creating folders if needed.
   - Keep the YAML frontmatter keys, id, slug, part, numbers, edges/related links and file structure IDENTICAL. Translate only human text values (title, specialty, crumb, gaps, headings, body). Set the language/type fields consistently with existing English files in the same folder (look at one existing content/en/<folder> file first).
   - Same story, same sections, same facts, no additions, no omissions, no summarizing. Keep Latin names/terms as already written in the Arabic text. Do not invent sources.
   - Check how existing English files in that folder format things and match them.
3. After each batch, set those rows to status=done in manifest.csv, append a line to translation-log/TRANSLATION_LOG.md (time, folder, count done, total remaining).
4. If a file can't be translated, mark it skipped with a reason in the log, move on.
Never push; never touch content/ar. Commit locally every ~100 files with git.
