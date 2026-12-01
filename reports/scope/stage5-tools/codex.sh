#!/bin/bash
# usage: codex.sh w|r LIST
cd "/Volumes/HIKVISION/AI projects/Atlas/atlas-repo" || exit 1
python3 /private/tmp/claude-501/-Users-minamoheb--claude-spares-spare-Cg5mhP/5b31e878-211f-4722-ab43-511710945f70/scratchpad/run/mk.py "$1" "$2" ${3:+"$3"} > /private/tmp/claude-501/-Users-minamoheb--claude-spares-spare-Cg5mhP/5b31e878-211f-4722-ab43-511710945f70/scratchpad/run/$2.$1.prompt
echo "
Keep going page after page until every page in scope has its log line; do not end your turn early unless a usage limit or a hard error stops you." >> /private/tmp/claude-501/-Users-minamoheb--claude-spares-spare-Cg5mhP/5b31e878-211f-4722-ab43-511710945f70/scratchpad/run/$2.$1.prompt
prev=999
while :; do
  left=$(python3 /private/tmp/claude-501/-Users-minamoheb--claude-spares-spare-Cg5mhP/5b31e878-211f-4722-ab43-511710945f70/scratchpad/run/left.py "$1" "$2" ${3:+"$3"}); [ "$left" = 0 ] && break
  [ "$left" -ge "$prev" ] && { echo "NO PROGRESS, left=$left"; break; }
  prev=$left
  /Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex exec --skip-git-repo-check -s workspace-write -m gpt-6.1-terra -c 'model_reasoning_effort="low"' -c 'service_tier="default"' -c 'web_search="live"' -c 'notify=[]' --disable apps - < /private/tmp/claude-501/-Users-minamoheb--claude-spares-spare-Cg5mhP/5b31e878-211f-4722-ab43-511710945f70/scratchpad/run/$2.$1.prompt > /private/tmp/claude-501/-Users-minamoheb--claude-spares-spare-Cg5mhP/5b31e878-211f-4722-ab43-511710945f70/scratchpad/run/$2.$1.codex.out 2> /private/tmp/claude-501/-Users-minamoheb--claude-spares-spare-Cg5mhP/5b31e878-211f-4722-ab43-511710945f70/scratchpad/run/$2.$1.codex.err
  rc=$?; [ $rc != 0 ] && { echo "codex rc=$rc"; break; }
done
echo "codex $1 $2 left=$(python3 /private/tmp/claude-501/-Users-minamoheb--claude-spares-spare-Cg5mhP/5b31e878-211f-4722-ab43-511710945f70/scratchpad/run/left.py "$1" "$2" ${3:+"$3"})"; tail -c 700 /private/tmp/claude-501/-Users-minamoheb--claude-spares-spare-Cg5mhP/5b31e878-211f-4722-ab43-511710945f70/scratchpad/run/$2.$1.codex.out; grep -E '^ERROR|usage limit|rate limit reached' /private/tmp/claude-501/-Users-minamoheb--claude-spares-spare-Cg5mhP/5b31e878-211f-4722-ab43-511710945f70/scratchpad/run/$2.$1.codex.err | tail -3
