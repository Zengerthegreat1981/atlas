#!/usr/bin/env python3
"""usage: ocr_sample.py ORDER -> prints JSON {order, ar, la, en, words}: OCRs 2 middle pages to detect language of a scanned book."""
import sys,os,csv,fitz,Vision,json,re
from Foundation import NSData
B="/Volumes/internal 50/AI projects/Atlas/books/";F="/Volumes/internal 50/psych books ( build on it )/final/"
o=sys.argv[1]
q=[r for r in csv.DictReader(open(B+'FINAL_BOOKS_QUEUE.csv',encoding='utf-8-sig')) if r['order']==o][0]
try:
    d=fitz.open(os.path.normpath(F+q['path_in_final']));n=len(d);txt=''
    for pg in (int(n*.3),int(n*.6)):
        png=d[min(pg,n-1)].get_pixmap(dpi=150).tobytes('png');data=NSData.dataWithBytes_length_(png,len(png))
        h=Vision.VNImageRequestHandler.alloc().initWithData_options_(data,None)
        r=Vision.VNRecognizeTextRequest.alloc().init();r.setRecognitionLevel_(Vision.VNRequestTextRecognitionLevelFast);r.setRecognitionLanguages_(['en','ar'])
        h.performRequests_error_([r],None);txt+='\n'.join(x.topCandidates_(1)[0].string() for x in (r.results() or []))+'\n'
    ar=len(re.findall(r'[؀-ۿ]',txt));la=len(re.findall(r'[A-Za-z]',txt));en=len(re.findall(r'\b(the|and|of|to|in|is|that|for|with)\b',txt.lower()))
    print(json.dumps({'o':o,'ar':ar,'la':la,'en':en,'pages':n}))
except Exception as e: print(json.dumps({'o':o,'err':str(e)[:80]}))
