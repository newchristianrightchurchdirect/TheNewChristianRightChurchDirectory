"""word-order check: each page OCR row is aligned to its best window in our text; report 1:1 substitutions of real words."""
import json,glob,os,re,sys,difflib
from wordfreq import zipf_frequency as zf
WEB='/home/dustin/Websites/church-directory/public'
book=sys.argv[1]; only=set(sys.argv[2].split(',')) if len(sys.argv)>2 else None
norm=lambda w:w.lower().replace("’","'").strip("'")
def toks(t):
    t=re.sub(r'(\w)\s*[-–·]\s+(\w)',r'\1\2',t); t=re.sub(r'(\w)\s*[-–·]\s*(\w)',r'\1\2',t)
    return [norm(w) for w in re.findall(r"[A-Za-z’']+",t)]
OK={('o','oh'),('oh','o')}
res={}
for h in json.load(open(f'{WEB}/hymnal-data/{book}.json'))['hymns']:
    if only and h['number'] not in only: continue
    u=h.get('sheetMusicUrl') or ''
    if not u.endswith('.pdf'): continue
    rows=[]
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
    T=toks(' '.join(v['text'] for v in h['verses']))
    if not rows or not T: continue
    Tj=set(T); pairs=set(T[i]+T[i+1] for i in range(len(T)-1))
    out=[]
    for r in rows:
        R=toks(r)
        if len(R)<4: continue
        sm=difflib.SequenceMatcher(None,T,R,autojunk=False)
        mb=[m for m in sm.get_matching_blocks() if m.size]
        if sum(m.size for m in mb)<max(3,len(R)*0.5): continue
        for op,a1,a2,b1,b2 in sm.get_opcodes():
            if op!='replace' or a2-a1!=b2-b1 or a2-a1>2: continue
            if a1<mb[0].a or a1>mb[-1].a+mb[-1].size: continue
            for k in range(a2-a1):
                o,p=T[a1+k],R[b1+k]
                if o==p or (o,p) in OK or p in pairs or len(p)<2: continue
                if zf(p,'en')<3.0 or zf(o,'en')<2.0: continue
                ctx=' '.join(R[max(0,b1-3):b1+4])
                out.append((o,p,ctx))
    if out: res[h['number']]=out; print(h['number'],'|',h['title'][:30],'|','; '.join(f'{o}->{p} [{c}]' for o,p,c in out[:6]))
json.dump(res,open(f'seq_{book}.json','w'),indent=0)
