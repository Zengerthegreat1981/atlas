#!/usr/bin/env python3
"""usage: ocr_book.py ORDER [first_page last_page]   (1-based pages)
OCRs a scanned queue book with Apple Vision (Arabic + English) -> books/ocr_text/<ORDER>.txt (page markers '=== p N ===').
Resumable: re-running skips pages already in the file. macOS only (needs pyobjc Vision)."""
import sys,os,csv,fitz,Vision,time
from Foundation import NSData
B="/Volumes/internal 50/AI projects/Atlas/books/";F="/Volumes/internal 50/psych books ( build on it )/final/"
o=sys.argv[1]
q=[r for r in csv.DictReader(open(B+'FINAL_BOOKS_QUEUE.csv',encoding='utf-8-sig')) if r['order']==o][0]
d=fitz.open(os.path.normpath(F+q['path_in_final']))
a=int(sys.argv[2]) if len(sys.argv)>2 else 1;z=int(sys.argv[3]) if len(sys.argv)>3 else len(d)
os.makedirs(B+'ocr_text',exist_ok=True);out=B+f'ocr_text/{o}.txt'
done=set()
if os.path.exists(out):
    for l in open(out,encoding='utf-8'):
        if l.startswith('=== p '): done.add(int(l.split()[2]))
f=open(out,'a',encoding='utf-8')
for n in range(a,z+1):
    if n in done: continue
    png=d[n-1].get_pixmap(dpi=200).tobytes('png');data=NSData.dataWithBytes_length_(png,len(png))
    h=Vision.VNImageRequestHandler.alloc().initWithData_options_(data,None)
    r=Vision.VNRecognizeTextRequest.alloc().init();r.setRecognitionLevel_(Vision.VNRequestTextRecognitionLevelAccurate)
    r.setRecognitionLanguages_(['ar','en']);r.setUsesLanguageCorrection_(True)
    try: h.performRequests_error_([r],None);lines=[x.topCandidates_(1)[0].string() for x in (r.results() or [])]
    except Exception as e: lines=['[ocr error]']
    f.write(f'=== p {n} ===\n'+'\n'.join(lines)+'\n');f.flush()
print('done',o,z)
