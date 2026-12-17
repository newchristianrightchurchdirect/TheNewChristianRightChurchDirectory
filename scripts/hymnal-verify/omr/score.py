"""For each job: chroma of the OMR'd pages vs own audio and vs 25 random same-book audios -> rank/margin."""
import sys,json,os,random,numpy as np; sys.path.insert(0,'.')
from sheetchroma import score_chroma, sd
from multiprocessing import Pool
JF=os.environ.get('JOBS','jobs.json'); OUT=os.environ.get('OUT','scores.json')
J=json.load(open(JF))
P='/home/dustin/Websites/church-directory/public'
allaud={}
for f in os.listdir(P+'/hymnal-data'):
    if not f.endswith('.json'): continue
    d=json.load(open(P+'/hymnal-data/'+f))
    if 'hymns' in d: allaud[f[:-5]]=sorted({h['audioUrl'] for h in d['hymns'] if (h.get('audioUrl') or '').startswith('/hymnal-media/') and os.path.exists('../audio/feat/'+h['audioUrl'].replace('/','_')+'.npy')})
ld=lambda u:np.load('../audio/feat/'+u.replace('/','_')+'.npy')
def outname(img):
    n=img.split('/hymnal-media/')[-1].replace('/','__') if '/hymnal-media/' in img else 'pdfimg__'+os.path.basename(img)
    return os.environ.get('MXDIR','out')+'/'+os.path.splitext(n)[0]+'.mxl'
def d2(S,A):
    q=110
    return min(sd(S[:,:q],A), sd(A[:,:q],np.concatenate([S,S],1)))
def one(j):
    import glob as _g
    mx=[]
    for i in j['imgs']:
        m=outname(i)
        if os.path.exists(m): mx.append(m); continue
        mv=sorted(_g.glob(_g.escape(m[:-4])+'.mvt*.mxl'))
        if not mv: mv=sorted(_g.glob(_g.escape(m[:-4].replace('out/','out2/',1))+'.mvt*.mxl'))
        mx+=mv
    parts=[]
    for m in mx:
        if os.path.exists(m):
            try:
                c=score_chroma(m)
                if c is not None and c.shape[1]>=20: parts.append(c)
            except Exception: pass
    key=j['book']+'#'+j['num']
    if not parts: return key,{'status':'omr-failed'}
    S=np.concatenate(parts,1)
    if not os.path.exists('../audio/feat/'+j['audio'].replace('/','_')+'.npy'): return key,{'status':'no-audio-feat'}
    own=d2(S,ld(j['audio']))
    rnd=random.Random(key); pool=[u for u in allaud[j['book']] if u!=j['audio']]; oth=[d2(S,ld(u)) for u in rnd.sample(pool,min(25,len(pool)))]
    oth=sorted(oth); rank=sum(o<own for o in oth)
    return key,{'status':'scored','own':round(float(own),3),'best_other':round(float(oth[0]),3),'median_other':round(float(np.median(oth)),3),'rank':int(rank),'audio':j['audio']}
if __name__=='__main__':
    R=json.load(open(OUT)) if os.path.exists(OUT) else {}
    todo=[j for j in J if j['book']+'#'+j['num'] not in R]
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 4) as p:
        for r in p.imap_unordered(one,todo):
            if r: R[r[0]]=r[1]
    json.dump(R,open(OUT,'w'),indent=0)
    import collections; print(collections.Counter(v['status'] for v in R.values()), len(R),'of',len(J))
