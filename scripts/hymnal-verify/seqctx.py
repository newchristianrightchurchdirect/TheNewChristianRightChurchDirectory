import json,glob,os,re,sys,difflib
from wordfreq import zipf_frequency as zf
WEB='/home/dustin/Websites/church-directory/public'
def toks(t):
    t=re.sub(r'(\w)\s*[-–·]\s+(\w)',r'\1\2',t); t=re.sub(r'(\w)\s*[-–·]\s*(\w)',r'\1\2',t)
    return [w.lower().replace("’","'").strip("'") for w in re.findall(r"[A-Za-z’']+",t)]
def rows_for(book,h):
    u=h.get('sheetMusicUrl') or ''; rows=[]
    for p in sorted(glob.glob(glob.escape((WEB+u)[:-4])+'.[0-9]*.jpg')):
        f=f'ocr3/{book}/{os.path.basename(p)}.json'
        if os.path.exists(f): rows+=[t for y,t in json.load(open(f))]; continue
        f=f'ocr/{book}/{os.path.basename(p)}.json'
        if os.path.exists(f):
            segs=sorted(json.load(open(f))); g=[]
            for y,x,t in segs:
                if g and abs(y-g[-1][0])<=12: g[-1][1].append((x,t))
                else: g.append([y,[(x,t)]])
            rows+=[' '.join(t for x,t in sorted(q)) for y,q in g]
    return rows
norm=lambda w:w.lower().replace("’","'").strip("'")
for book in sys.argv[1:]:
    H={h['number']:h for h in json.load(open(f'{WEB}/hymnal-data/{book}.json'))['hymns']}
    d=json.load(open(f'seq_{book}.json'))
    for n,l in d.items():
        rows=rows_for(book,H[n])
        lines=[x for v in H[n]['verses'] for x in v['text'].split('\n')]
        for o,p,c in l:
            if p in o and p!=o: continue
            if o.replace("'","")==p.replace("'","") or o.replace("'s","")==p: continue
            if o=='amen' or len(p)<=2 and p not in ('ye','to','is','be','he','me','my','we','us','so','in','on','of','or','an','as','at','by','do','no','oh'): continue
            src=[r for r in rows if p in ' '.join(toks(r)) and all(w in ' '.join(toks(r)) for w in c.split()[:2])]
            if any(re.search(r'\d+\s*:\s*\d+|Ps\.|Psalm|Matt|John|Isa',r) for r in src[:1]): continue
            ol=[x for x in lines if re.search(r"\b"+re.escape(o)+r"\b",x.lower().replace("’","'"))]
            print(f'{book[:4]}{book[-4:]} {n}: {o}->{p} | OURS: {ol[:1]} | PAGE: {src[:1]}')
