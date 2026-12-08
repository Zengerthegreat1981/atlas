#!/bin/zsh
# usage: launch.sh SCRATCH_DIR   (plan.json must be in SCRATCH_DIR/common/plan.json with keys grokC..grokF)
S=$1; B="/Volumes/internal 50/AI projects/Atlas/books"; T="$B/pipeline_tools"
cd "$B"
for g in grokC grokD grokE grokF; do
 L=$(python3 -c "import json;print(', '.join(map(str,json.load(open('$S/common/plan.json'))['$g'])))")
 mkdir -p $S/$g; sed -e "s|__ORDERS__|$L|" -e "s|__SCRATCH__|$S/$g|g" -e "s|__TOOLS__|$T|g" $T/prompt_template.md > $S/$g/prompt.md; : > $S/$g/report.txt
done
for g in grokC grokD grokE grokF; do nohup ~/.local/bin/grok -m grok-4.7 --effort low --permission-mode auto --prompt-file $S/$g/prompt.md > $S/$g/report.txt 2> $S/$g/err.txt < /dev/null & done
wait
