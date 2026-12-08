#!/bin/sh
# usage: ocr_auto.sh ORDER PAGES -> full OCR if PAGES<=80, else contents+index partial OCR
if [ "$2" -le 80 ]; then python3 "/Volumes/internal 50/AI projects/Atlas/books/pipeline_tools/ocr_book.py" $1; else sh "/Volumes/internal 50/AI projects/Atlas/books/pipeline_tools/ocr_partial.sh" $1 $2; fi
