import json,glob,os,re,sys
WEB='/home/dustin/Websites/church-directory/public'
book=sys.argv[1]; pre=sys.argv[2]
H=json.load(open(f'{WEB}/hymnal-data/{book}.json'))['hymns']
nums=[h['number'] for h in H]; idx={n:i for i,n in enumerate(nums)}
out=[]
for h in H:
    u=h.get('sheetMusicUrl') or ''
    if not u.endswith('.pdf'): continue
    imgs=sorted(glob.glob(glob.escape((WEB+u)[:-4])+'.[0-9]*.jpg'))
    for p in imgs[1:]:
        head=''
        for d in ('ocr3','ocr'):
            f=f'{d}/{book}/{os.path.basename(p)}.json'
            if os.path.exists(f): head+=' '+' '.join(str(x[-1]) for x in json.load(open(f))[:6])
        i=idx[h['number']]
        if i+1<len(nums):
            nx=nums[i+1]
            if re.search(r'(^|\D)'+re.escape(nx)+r'(\D|$)',head): out.append((h['number'],os.path.basename(p),nx,head[:60]))
for o in out: print(o)
print(len(out))
