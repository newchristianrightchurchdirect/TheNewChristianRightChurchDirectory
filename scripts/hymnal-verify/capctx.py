import json,glob,os,re,sys
WEB='/home/dustin/Websites/church-directory/public'
book=sys.argv[1]
H={h['number']:h for h in json.load(open(f'{WEB}/hymnal-data/{book}.json'))['hymns']}
for line in open(f'caps_{book}.txt'):
    num,_,fl=line.strip().split(' | ')
    h=H[num]; u=h['sheetMusicUrl']; rows=[]
    for p in sorted(glob.glob(glob.escape((WEB+u)[:-4])+'.[0-9]*.jpg')):
        f=f'ocr3/{book}/{os.path.basename(p)}.json'
        if os.path.exists(f): rows+=[t for y,t in json.load(open(f))]
    for f in fl.split('; '):
        w,n=f.split(' -> ')[0].split()
        ours=[l for v in h['verses'] for l in v['text'].split('\n') if re.search(r'\b'+w+r'\W+'+n,l,re.I)]
        pg=[t for t in rows if re.search(w+r'\W*'+n[:4],re.sub(r'[-·\s]','',t),re.I)] or [t for t in rows if re.search(w,t,re.I) and n[:4] in t.lower()]
        print(f'{num} [{w} {n}] OURS: {ours[:2]}  PAGE: {[p[:90] for p in pg[:2]]}')
