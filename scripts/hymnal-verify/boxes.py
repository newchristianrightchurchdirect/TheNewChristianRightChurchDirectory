import sys
from pypdf import PdfReader
M='/home/dustin/Websites/church-directory/public/hymnal-media/'
for f in sys.argv[1:]:
    r=PdfReader(M+f+'.pdf')
    for k,p in enumerate(r.pages,1):
        H=float(p.mediabox.top); c=p.cropbox
        print(f'{f} p{k} media H={H:.0f} crop top-measured {H-float(c.top):.0f}-{H-float(c.bottom):.0f}')
