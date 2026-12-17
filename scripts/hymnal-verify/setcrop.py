"""setcrop.py <pre/N> <page> <top> <bottom>  (pts measured from page top). Backs up the pdf once, re-renders N.<page>.jpg at 1300 px wide."""
import sys,os,shutil,subprocess
from pypdf import PdfReader,PdfWriter
from pypdf.generic import RectangleObject
M='/home/dustin/Websites/church-directory/public/hymnal-media/'
B='/home/dustin/hymnal-verify-work/media-backup-2026-12-17b/'
f,k,top,bot=sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4])
src=M+f+'.pdf'; os.makedirs(os.path.dirname(B+f),exist_ok=True)
if not os.path.exists(B+f+'.pdf'):
    shutil.copy2(src,B+f+'.pdf')
    for j in os.listdir(os.path.dirname(src)):
        if j.startswith(os.path.basename(f)+'.') and j.endswith('.jpg'): shutil.copy2(os.path.dirname(src)+'/'+j,os.path.dirname(B+f)+'/'+j)
r=PdfReader(src); w=PdfWriter(clone_from=r)
p=w.pages[k-1]; H=float(p.mediabox.top); W=float(p.mediabox.right)
box=RectangleObject([0,H-bot,W,H-top])
p.cropbox=box; p.trimbox=box; p.artbox=box; p.bleedbox=box
w.write(src+'.tmp'); os.replace(src+'.tmp',src)
stem=M+f+f'.{k}'
subprocess.run(['pdftoppm','-f',str(k),'-l',str(k),'-cropbox','-scale-to-x','1300','-scale-to-y','-1','-jpeg','-jpegopt','quality=88','-singlefile',src,stem],check=True)
for d in ('ocr','ocr3'):
    c=f'/home/dustin/hymnal-verify-work/{d}/'+{'th-sheet':'trinity_hymnal_1961','th2-sheet':'trinity_hymnal_1990','baptist-sheet':'trinity_hymnal_baptist'}[f.split('/')[0]]+'/'+os.path.basename(f)+f'.{k}.jpg.json'
    if os.path.exists(c): os.remove(c)
print('ok',f,k,top,bot)
import json
cs=f'/home/dustin/hymnal-verify-work/cropscan/{f}.{k}.json'
if os.path.exists(cs):
    d=json.load(open(cs)); d['crop']=[0,H-bot,W,H-top]; json.dump(d,open(cs,'w'),ensure_ascii=False)
