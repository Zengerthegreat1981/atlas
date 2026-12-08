#!/usr/bin/env python3
"""usage: extract_other.py ORDER -> writes books/ocr_text/ORDER.txt from non-PDF files (docx doc dot rtf txt html epub pptx zip images). Prints chars written."""
import sys,os,csv,re,zipfile,subprocess,tempfile,shutil,html
B="/Volumes/internal 50/AI projects/Atlas/books/";F="/Volumes/internal 50/psych books ( build on it )/final/"
o=sys.argv[1]
q=[r for r in csv.DictReader(open(B+'FINAL_BOOKS_QUEUE.csv',encoding='utf-8-sig')) if r['order']==o][0]
path=os.path.normpath(F+q['path_in_final'])
def strip(x): return html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'</(p|div|li|tr|h\d|a:p|w:p)>','\n',x)))
def ocr_img(p):
    import Vision
    from Foundation import NSData
    d=open(p,'rb').read();data=NSData.dataWithBytes_length_(d,len(d))
    h=Vision.VNImageRequestHandler.alloc().initWithData_options_(data,None)
    r=Vision.VNRecognizeTextRequest.alloc().init();r.setRecognitionLevel_(Vision.VNRequestTextRecognitionLevelAccurate)
    r.setRecognitionLanguages_(['ar','en']);r.setUsesLanguageCorrection_(True)
    h.performRequests_error_([r],None);return '\n'.join(x.topCandidates_(1)[0].string() for x in (r.results() or []))
def one(p):
    e=p.rsplit('.',1)[-1].lower()
    try:
        if e in('txt','csv','html','htm'): return strip(open(p,encoding='utf-8',errors='ignore').read()) if e.startswith('h') else open(p,encoding='utf-8',errors='ignore').read()
        if e in('doc','dot','rtf','docx','odt'):
            return subprocess.run(['textutil','-convert','txt','-stdout',p],capture_output=True,text=True,timeout=120).stdout
        if e in('epub','pptx','xlsx'):
            z=zipfile.ZipFile(p);out=[]
            names=sorted(n for n in z.namelist() if (e=='epub' and re.search(r'\.(x?html?)$',n)) or (e=='pptx' and re.match(r'ppt/slides/slide\d+\.xml',n)))
            if e=='pptx': names.sort(key=lambda n:int(re.findall(r'\d+',n)[-1]))
            for n in names: out.append(strip(z.read(n).decode('utf-8','ignore')))
            return '\n'.join(out)
        if e in('jpg','jpeg','png','webp','bmp','tif','tiff'): return ocr_img(p)
        if e=='pdf':
            import fitz;d=fitz.open(p);return '\n'.join(pg.get_text() for pg in d)
    except Exception as ex: return ''
    return ''
e=path.rsplit('.',1)[-1].lower();parts=[]
if e=='zip':
    t=tempfile.mkdtemp()
    try:
        zipfile.ZipFile(path).extractall(t)
        for root,_,fs in os.walk(t):
            for f in sorted(fs):
                if f.startswith('._') or '__MACOSX' in root: continue
                s=one(os.path.join(root,f))
                if s.strip(): parts.append(f'=== file {f} ===\n'+s)
    except Exception as ex: pass
    shutil.rmtree(t,ignore_errors=True)
else:
    s=one(path)
    if s.strip(): parts.append('=== p 1 ===\n'+s)
import unicodedata
txt=unicodedata.normalize('NFKC','\n'.join(parts))
if txt.strip():
    os.makedirs(B+'ocr_text',exist_ok=True);open(B+f'ocr_text/{o}.txt','w',encoding='utf-8').write(txt)
print(o,len(txt))
