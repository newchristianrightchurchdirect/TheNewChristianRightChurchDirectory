"""find PDFs whose consecutive pages are adjacent crops of the SAME scanned image."""
import sys,glob,os,hashlib
from pypdf import PdfReader
M='/home/dustin/Websites/church-directory/public/hymnal-media/'
def imghash(p):
    h=hashlib.md5()
    try:
        xo=p['/Resources']['/XObject']
        for k in sorted(xo): 
            o=xo[k].get_object(); h.update(o.get_data()[:200000] if hasattr(o,'get_data') else b'')
    except Exception as e: return None
    return h.hexdigest()
out=[]
for pre in sys.argv[1:]:
    for f in sorted(glob.glob(M+pre+'/*.pdf')):
        r=PdfReader(f)
        if len(r.pages)<2: continue
        P=r.pages; H=[imghash(p) for p in P]
        for k in range(len(P)-1):
            a,b=P[k],P[k+1]; Ha=float(a.mediabox.top)
            if H[k] and H[k]==H[k+1]:
                at,ab=Ha-float(a.cropbox.top),Ha-float(a.cropbox.bottom)
                bt,bb=Ha-float(b.cropbox.top),Ha-float(b.cropbox.bottom)
                print(pre,os.path.basename(f),f'p{k+1}({at:.0f}-{ab:.0f}) p{k+2}({bt:.0f}-{bb:.0f})', 'ADJ' if abs(ab-bt)<2 else 'nonadj')
