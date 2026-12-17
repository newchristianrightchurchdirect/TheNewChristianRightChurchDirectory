import json,glob,os,re,sys,difflib,time
WEB='/home/dustin/Websites/church-directory/public'
P={'he','him','his','himself','thee','thou','thy','thine','thyself','whose','who','whom'}
book=sys.argv[1]; nums=sys.argv[2].split(','); apply='--apply' in sys.argv
Pth=f'{WEB}/hymnal-data/{book}.json'; raw=open(Pth,encoding='utf-8').read(); d=json.loads(raw)
H={h['number']:h for h in d['hymns']}; log=[]
for num in nums:
    h=H[num]; u=h['sheetMusicUrl']; rows=[]
    for p in sorted(glob.glob(glob.escape((WEB+u)[:-4])+'.[0-9]*.jpg')):
        f=f'ocr3/{book}/{os.path.basename(p)}.json'
        if os.path.exists(f): rows+=[t for y,t in json.load(open(f))]
    ptoks=[]
    for t in rows:
        t=re.sub(r'(\w)\s*[-–·]\s*(\w)',r'\1\2',t)
        ptoks+=re.findall(r"[A-Za-z']+",t)
    # our tokens with location
    otoks=[]
    for vi,v in enumerate(h['verses']):
        for li,l in enumerate(v['text'].split('\n')):
            for m in re.finditer(r"[A-Za-z']+",l): otoks.append((vi,li,m.start(),m.group(),m.start()==len(l)-len(l.lstrip())))
    sm=difflib.SequenceMatcher(None,[x[3].lower() for x in otoks],[x.lower() for x in ptoks],autojunk=False)
    ch=[]
    for a,b,n in sm.get_matching_blocks():
        if n<3: continue
        for i in range(n):
            vi,li,pos,w,first=otoks[a+i]; pw=ptoks[b+i]
            if w.lower() in P and not first and w!=pw and w.lower()==pw.lower(): ch.append((vi,li,pos,w,pw))
    for vi,li,pos,w,pw in ch:
        v=h['verses'][vi]; L=v['text'].split('\n'); L[li]=L[li][:pos]+pw+L[li][pos+len(w):]; v['text']='\n'.join(L)
        log.append([num,w,pw,L[li]])
for x in log: print(' ',x)
print(len(log),'changes')
if apply and log:
    open(f'{Pth}.bak-case-{int(time.time())}','w',encoding='utf-8').write(raw)
    json.dump(d,open(Pth+'.tmp','w',encoding='utf-8',newline='\n'),ensure_ascii=False,**({'indent':2} if raw.startswith('{\n') else {'separators':(',',':')}))
    json.load(open(Pth+'.tmp')); os.replace(Pth+'.tmp',Pth)
    json.dump(log,open(f'/home/dustin/Websites/church-directory/data/hymnal-verify/case-align-{book}-2026-12-17.json','w'),ensure_ascii=False,indent=1)
