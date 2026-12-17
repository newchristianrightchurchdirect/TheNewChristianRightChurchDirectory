"""rowview.py <book> <out.png> num:pattern ...  -> stacks the page strip around each OCR row matching pattern"""
import json,glob,os,re,sys
from PIL import Image,ImageDraw
WEB='/home/dustin/Websites/church-directory/public'
book,out=sys.argv[1],sys.argv[2]
H={h['number']:h for h in json.load(open(f'{WEB}/hymnal-data/{book}.json'))['hymns']}
strips=[]
for a in sys.argv[3:]:
    n,pat=a.split(':',1); u=H[n]['sheetMusicUrl']; found=False
    for p in sorted(glob.glob(glob.escape((WEB+u)[:-4])+'.[0-9]*.jpg')):
        f=f'ocr3/{book}/{os.path.basename(p)}.json'; rows=[]
        if os.path.exists(f): rows=[(y,t) for y,t in json.load(open(f))]
        else:
            f=f'ocr/{book}/{os.path.basename(p)}.json'
            if os.path.exists(f): rows=[(y,t) for y,x,t in json.load(open(f))]
        for y,t in rows:
            if re.search(pat,re.sub(r'[-\s]','',t),re.I):
                im=Image.open(p).convert('RGB'); s=im.crop((0,max(0,int(y)-130),im.size[0],min(im.size[1],int(y)+60)))
                d=ImageDraw.Draw(s); d.text((5,5),f'{n} {pat}',fill='red'); strips.append(s); found=True; break
        if found: break
    if not found: print('not found',a)
W=max(s.size[0] for s in strips); c=Image.new('RGB',(W,sum(s.size[1]+6 for s in strips)),'white'); y=0
for s in strips: c.paste(s,(0,y)); y+=s.size[1]+6
c.save(out); print(c.size)
