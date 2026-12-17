import sys,subprocess,json
from PIL import Image,ImageDraw
MED='/home/dustin/Websites/church-directory/public/hymnal-media/'
S='/tmp/claude-1000/s/673685118975/scratchpad/'
out=sys.argv[1]; ims=[]
for item in sys.argv[2:]:
    pre,n,k=item.split('/')
    d=json.load(open(f'cropscan/{pre}/{n}.{k}.json')); H=d['media'][3]; c=d['crop']
    subprocess.run(['pdftoppm','-f',k,'-l',k,'-r','60','-singlefile','-png',MED+pre+'/'+n+'.pdf',S+'cv'],check=True)
    im=Image.open(S+'cv.png').convert('RGB'); sc=im.size[1]/H; dr=ImageDraw.Draw(im)
    for y in (H-c[3],H-c[1]): dr.line([(0,y*sc),(im.size[0],y*sc)],fill='red',width=3)
    for i in range(0,int(H),50): dr.text((2,i*sc),str(i),fill='blue')
    dr.text((im.size[0]-80,5),f'{n}.{k}',fill='red'); ims.append(im)
W=sum(i.size[0]+8 for i in ims); Hh=max(i.size[1] for i in ims)
c=Image.new('RGB',(W,Hh),'white'); x=0
for i in ims: c.paste(i,(x,0)); x+=i.size[0]+8
c.save(out)
