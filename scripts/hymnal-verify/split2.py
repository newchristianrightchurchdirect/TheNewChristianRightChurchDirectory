import json,glob,os,re,sys
WEB='/home/dustin/Websites/church-directory/public'
book=sys.argv[1]
H=json.load(open(f'{WEB}/hymnal-data/{book}.json'))['hymns']
base=lambda n: re.sub(r'\D+$','',n)
seen=set()
for h in H:
    u=h.get('sheetMusicUrl') or ''
    if not u.endswith('.pdf') or u in seen: continue
    seen.add(u)
    imgs=sorted(glob.glob(glob.escape((WEB+u)[:-4])+'.[0-9]*.jpg'))
    for p in imgs[1:]:
        f=f'ocr3/{book}/{os.path.basename(p)}.json'
        if not os.path.exists(f): f=f'ocr/{book}/{os.path.basename(p)}.json'
        if not os.path.exists(f): continue
        rows=json.load(open(f))
        head=' '.join(str(x[-1]) for x in rows[:3])
        nb=str(int(base(h['number']))+1)
        if re.search(r'(^|\D)'+nb+r'(\D|$)',head) or re.search(r'FIRST TUNE|SECOND TUNE',head.upper()):
            print(h['number'],os.path.basename(p),'|',head[:90])
