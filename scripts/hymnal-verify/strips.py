"""Text rows only of the page(s) of given hymns. usage: strips.py <book> <outprefix> <num>...   (max ~2500px per sheet)"""
import glob,json,os,sys
from PIL import Image,ImageDraw,ImageFont
WEB='/home/dustin/Websites/church-directory/public'; book,out,nums=sys.argv[1],sys.argv[2],sys.argv[3:]
F=ImageFont.truetype('/usr/share/fonts/liberation-sans-fonts/LiberationSans-Bold.ttf',17); W=1000
H={h['number']:h for h in json.load(open(f'{WEB}/hymnal-data/{book}.json'))['hymns']}
pans=[]
for n in nums:
    u=H[n]['sheetMusicUrl']; imgs=[WEB+u] if u.endswith(('.png','.jpg')) else sorted(glob.glob(glob.escape((WEB+u)[:-4])+'.[0-9]*.jpg'))
    st=[]
    for p in imgs:
        im=Image.open(p).convert('L'); t=json.load(open(f'ocr/{book}/{os.path.basename(p)}.json'))
        sp=[]
        for y in sorted(int(y) for y,x,s in t if len(s)>2):
            if sp and y-sp[-1][1]<=62: sp[-1][1]=y
            else: sp.append([y,y])
        for a,b in sp:
            y0,y1=max(0,a-17),min(im.size[1],b+17); st.append(im.crop((0,y0,im.size[0],y1)).resize((W,int((y1-y0)*W/im.size[0]))))
    P=Image.new('L',(W,24+sum(s.size[1]+2 for s in st)),255); ImageDraw.Draw(P).text((4,2),f'#### {n} {H[n]["title"]}',font=F,fill=0); y=24
    for s in st: P.paste(s,(0,y)); y+=s.size[1]+2
    pans.append(P)
sh=[[]]
for p in pans:
    if sh[-1] and sum(q.size[1] for q in sh[-1])+p.size[1]>2500: sh.append([])
    sh[-1].append(p)
for i,s in enumerate(sh):
    im=Image.new('L',(W,sum(p.size[1] for p in s)),255); y=0
    for p in s: im.paste(p,(0,y)); y+=p.size[1]
    im.save(f'{out}_{i:02d}.png')
print(len(sh),'sheets')
