#!/bin/bash
# usage: post1.sh DONE_LIST [NEXT_LIST]
S=$(dirname "$0"); cd "/Volumes/HIKVISION/AI projects/Atlas/atlas-repo" || exit 1
python3 $S/post.py $1 > $S/post_$1.out 2>&1
grep -E 'CHECK|PROBLEM|CLEAN|appended|outside|unexpected|frontmatter|failed' $S/post_$1.out
if grep -q 'CHECK OK' $S/post_$1.out && grep -q 'CLEAN 0' $S/post_$1.out; then mkdir -p $S/claims/post_$1; echo -n done > $S/claims/post_$1/fam; fi
if [ -n "$2" ]; then mkdir -p $S/claims/r_$2; echo -n sonnet > $S/claims/r_$2/fam; echo "next $2 $(python3 $S/left.py r $2)"; fi
