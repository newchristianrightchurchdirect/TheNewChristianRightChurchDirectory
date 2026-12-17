import json,glob,os,sys,re,difflib
WEB='/home/dustin/Websites/church-directory/public'
book=sys.argv[1]; S={r[0]:r for r in json.load(open(f'strict_{book}.json'))}
H={h['number']:h for h in json.load(open(f'{WEB}/hymnal-data/{book}.json'))['hymns']}
for n in sys.argv[2:]:
    h=H[n]; r=S[n]; u=h['sheetMusicUrl']
    imgs=[WEB+u] if u.endswith(('.png','.jpg')) else sorted(glob.glob(glob.escape((WEB+u)[:-4])+'.[0-9]*.jpg'))
    rows=[]
    for p in imgs:
        f=f'ocr3/{book}/{os.path.basename(p)}.json'
        if os.path.exists(f): rows+=[t for y,t in json.load(open(f))]
    print(f'=== {n} {h["title"]}  ours:{r[3]} page:{r[4]}')
    lines=[l for v in h['verses'] for l in v['text'].split('\n')]
    for w in r[3]:
        for l in lines:
            if re.search(r'\b'+w+r'\b',l.lower()): print('  OURS:',l.strip())
    for w in r[4]:
        for t in rows:
            if re.search(r'\b'+w,t.lower()): print('  PAGE:',t.strip()[:150])
