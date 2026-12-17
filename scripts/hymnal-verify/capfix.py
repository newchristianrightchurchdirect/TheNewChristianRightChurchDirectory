import json,re,sys,os,time
WEB='/home/dustin/Websites/church-directory/public'
book,listf=sys.argv[1],sys.argv[2]; apply='--apply' in sys.argv
P=f'{WEB}/hymnal-data/{book}.json'; raw=open(P,encoding='utf-8').read(); d=json.loads(raw)
H={h['number']:h for h in d['hymns']}; log=[]
for line in open(listf):
    num,_,fl=line.strip().split(' | ')
    for f in fl.split('; '):
        m=re.match(r"(\S+) (\S+) -> page low",f)
        if not m: continue
        w,n=m.groups()
        for v in H[num]['verses']:
            def rep(mm):
                pre=mm.group(1)
                if pre=='' or re.search(r'[.!?]["\'”’]?\s*$',pre): return mm.group(0)
                log.append([num,mm.group(2)+mm.group(3),w.lower()+mm.group(3)]); return pre+w.lower()+mm.group(3)
            v['text']='\n'.join(re.sub(r'^(|.*?\S\s+)('+re.escape(w)+r')(\W+(?i:'+re.escape(n)+r')\b)',rep,l,flags=re.I if False else 0) if True else l for l in v['text'].split('\n'))
for x in log: print(' ',x)
print(len(log),'changes')
if apply:
    open(f'{P}.bak-case-{int(time.time())}','w',encoding='utf-8').write(raw)
    json.dump(d,open(P+'.tmp','w',encoding='utf-8',newline='\n'),ensure_ascii=False,**({'indent':2} if raw.startswith('{\n') else {'separators':(',',':')}))
    json.load(open(P+'.tmp')); os.replace(P+'.tmp',P)
    json.dump(log,open(f'/home/dustin/Websites/church-directory/data/hymnal-verify/case-fixes-{book}-2026-12-17.json','w'),ensure_ascii=False,indent=1)
