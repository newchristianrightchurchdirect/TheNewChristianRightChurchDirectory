"""pages k>=2 whose visible (cropped) text matches a neighbouring hymn's lyrics better than its own"""
import json,glob,os,re,sys
W='/home/dustin/Websites/church-directory/public/hymnal-data/'
BK={'th-sheet':'trinity_hymnal_1961','th2-sheet':'trinity_hymnal_1990','baptist-sheet':'trinity_hymnal_baptist'}
def words(t): return set(w for w in re.findall(r'[a-z]{4,}',re.sub(r'-\s*','',t.lower())))
for pre,b in BK.items():
    hs=json.load(open(W+b+'.json'))['hymns']; T={}
    for h in hs: T.setdefault(re.sub(r'\D','',h['number']).zfill(3),set()).update(words(' '.join(v['text'] for v in h['verses'])))
    keys=sorted(T)
    for f in sorted(glob.glob(f'cropscan/{pre}/*.json')):
        n,k=os.path.basename(f).split('.')[:2]
        if k=='1': continue
        d=json.load(open(f)); H=d['media'][3]; top,bot=H-d['crop'][3],H-d['crop'][1]
        vis=words(' '.join(r[3] for r in d['rows'] if top<=(r[0]+r[1])/2<=bot))
        if len(vis)<8: continue
        i=keys.index(n) if n in keys else None
        if i is None: continue
        sc={m:len(vis&T[m])/max(1,len(vis)) for m in keys[max(0,i-1):i+2]}
        best=max(sc,key=sc.get)
        if best!=n and sc[best]>sc[n]+0.1: print(pre,n,'p'+k,{m:round(s,2) for m,s in sc.items()})
