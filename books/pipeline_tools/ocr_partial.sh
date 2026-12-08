#!/bin/sh
# usage: ocr_partial.sh ORDER PAGES  -> OCR first 12 pages + last max(15, 20%) pages (contents + index/glossary) into ocr_text/ORDER.txt
O=$1; N=$2; cd "/Volumes/internal 50/AI projects/Atlas/books"
python3 pipeline_tools/ocr_book.py $O 1 $(( N<12 ? N : 12 ))
L=$(( N/5 )); [ $L -lt 15 ] && L=15
S=$(( N-L+1 )); [ $S -lt 13 ] && S=13
[ $S -le $N ] && python3 pipeline_tools/ocr_book.py $O $S $N
