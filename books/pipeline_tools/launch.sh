#!/bin/zsh
S=$1; B="/Volumes/internal 50/AI projects/Atlas/books"; F="/Volumes/internal 50/psych books ( build on it )/final"; C=/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex
cd "$B"
for g in grokC grokD grokE grokF; do
 L=$(python3 -c "import json;print(', '.join(map(str,json.load(open('$S/common/plan.json'))['$g'])))")
 mkdir -p $S/$g; sed -E "s/orders [0-9, ]+ in FINAL/orders $L in FINAL/" $S/grokA/prompt.md > $S/$g/prompt.md; : > $S/$g/report.txt
done
for g in grokC grokD grokE grokF; do nohup ~/.local/bin/grok -m grok-4.7 --effort low --permission-mode auto --prompt-file $S/$g/prompt.md > $S/$g/report.txt 2> $S/$g/err.txt < /dev/null & done
wait
