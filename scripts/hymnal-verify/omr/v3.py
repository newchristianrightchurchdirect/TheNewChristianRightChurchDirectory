"""v3: 4 views (whole page / best windows of page) x (printed key only / any key). Each view standardised over own+distractors,
own ranked against 99 other-tune recordings on the combined statistic, so chance of a wrong recording ranking first ~1%."""
import sys,json,os,glob,re,random,numpy as np
import v2
from v2 import J,fp,page,ST,W0,librosa,P,af
from multiprocessing import Pool
nt=lambda t:re.sub(r'[^A-Z0-9]','',re.sub(r'\(.*?\)','',(t or '').upper()))
TUNE={}
for f in glob.glob(P+'/hymnal-data/*.json'):
    for h in json.load(open(f)).get('hymns',[]): TUNE[os.path.basename(f)[:-5]+'#'+h['number']]=nt(h.get('tune'))
PL=json.load(open('plan.json'))
AT={}
for k,j in J.items(): AT.setdefault(j['audio'],set()).add(TUNE.get(k,''))
def sub(C):
    if C.shape[0]>1.9*C.shape[1]: C=C[:int(1.9*C.shape[1])]
    D=librosa.sequence.dtw(C=C,subseq=True,step_sizes_sigma=ST,weights_add=W0,backtrack=False)
    v=D[-1][np.isfinite(D[-1])]; return float(v.min())/C.shape[0] if len(v) else 1.
def views(Qs,A):
    out=[1.]*4
    for Q in Qs:
        n=Q.shape[1];L=60;W=[(s,min(s+L,n)) for s in range(0,max(1,n-L//2),L//2)]
        f=[];w=[]
        for k in range(12):
            C=1-np.roll(Q,k,0).T@A; f.append(sub(C))
            x=sorted(sub(C[a:b]) for a,b in W); w.append(np.mean(x[:max(1,(len(x)+1)//2)]))
        out=[min(a,b) for a,b in zip(out,(f[0],min(f),w[0],min(w)))]
    return out
def one(a):
    k,u=a; j=J[k]; Q=[q for q in (page(j,84),page(j,150)) if q is not None]
    if not Q or not os.path.exists(fp(u)): return k,u,{'status':'no-page'}
    t=TUNE.get(k,'')
    pool=sorted({x['audio'] for x in J.values() if x['book']==j['book'] and x['audio'] not in(u,j['audio']) and not(t and t in AT[x['audio']]) and os.path.exists(fp(x['audio']))})
    oth=random.Random(k).sample(pool,min(99,len(pool)))
    M=np.array([views(Q,np.load(fp(x))) for x in [u]+oth]); Z=(M.mean(0)-M)/M.std(0)
    s=Z.max(1)+Z.mean(1)
    return k,u,{'status':'ok','group':j['group'],'rank':int((s[1:]>s[0]).sum()),'n':len(oth),'s':round(float(s[0]),2),'sbest':round(float(s[1:].max()),2),'key0':bool(M[0,0]-M[0,1]<1e-6),'cost':[round(float(x),3) for x in M[0]]}
if __name__=='__main__':
    L=[(k,j['audio']) for k,j in J.items() if j['group']=='ctl' or k in PL]+[(k,v['to']) for k,v in PL.items() if v['action']=='replace' and k in J]
    L=sorted(set(L)); random.Random(0).shuffle(L)
    with Pool(9) as p:
        p.map(af,sorted({u for _,u in L}))
        R=[]
        for i,r in enumerate(p.imap_unordered(one,L)):
            R.append(r)
            if i%50==0: print(i,len(L),flush=True); json.dump(R,open('v3.json','w'))
    json.dump(R,open('v3.json','w')); print('done')
