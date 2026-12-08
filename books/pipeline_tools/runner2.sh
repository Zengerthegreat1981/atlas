#!/bin/zsh
# usage: runner2.sh VENDOR : repeatedly claim the next unclaimed batch, wait for its OCR, run the vendor agent on it.
V=$1; B="/Volumes/internal 50/AI projects/Atlas/books"; cd "$B"
CODEX=/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex
while true; do
  K=$(python3 pipeline_tools/nextbatch.py); [ "$K" = NONE ] && break
  until python3 pipeline_tools/mkbatch.py $K 2>&1 | grep -qE "READY|EMPTY"; do sleep 30; done
  [ -f /tmp/arbatch$K.txt ] || continue
  echo "$(date +%H:%M) $V start batch $K" >> /tmp/runner_$V.log
  if [ $V = grok ]; then
    ~/.local/bin/grok -m grok-4.7 --effort low --permission-mode auto --prompt-file /tmp/arbatch$K.txt > /tmp/run_${V}_$K.out 2>&1 < /dev/null
  else
    $CODEX exec --skip-git-repo-check --dangerously-bypass-approvals-and-sandbox -C "$B" "Read the file /tmp/arbatch$K.txt and follow it exactly (it is your full task brief)." > /tmp/run_${V}_$K.out 2>&1 < /dev/null
  fi
  echo "$(date +%H:%M) $V end batch $K rc=$?" >> /tmp/runner_$V.log
done
