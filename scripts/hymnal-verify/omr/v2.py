"""v2: WHOLE page (all notes) aligned inside WHOLE recording; own recording ranked against 60 others from the same book.
Own page only (no tune-name linking). usage: v2.py"""
import sys,json,os,glob,random,subprocess,warnings,numpy as np; warnings.filterwarnings('ignore'); sys.path.insert(0,'.')
import librosa
from synth import SR
from multiprocessing import Pool
P='/home/dustin/Websites/church-directory/public'
J={}
for f,g in (('jobs.json','test'),('ctljobs.json','ctl'),('hogctl.json','ctl')):
    for j in json.load(open(f)): J.setdefault(j['book']+'#'+j['num'],dict(j,group=g))
fp=lambda u:'full/'+u.replace('/','_')+'.npy'
def norm(c):
    e=np.linalg.norm(c,axis=0); c=c[:,e>1e-3]; return (c/np.linalg.norm(c,axis=0)).astype(np.float32)
def af(u):
    if os.path.exists(fp(u)) or not os.path.exists(P+u): return
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-t','240','-i',P+u,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
    if len(y)<SR*5: return
    np.save(fp(u),norm(librosa.feature.chroma_cens(y=y,sr=SR,hop_length=1024,win_len_smooth=11)[:,::4]))
def mxl(img):
    n=img.split('/hymnal-media/')[-1].replace('/','__') if '/hymnal-media/' in img else 'pdfimg__'+os.path.basename(img)
    s=os.path.splitext(n)[0]
    for d in ('out/','out2/'):
        if os.path.exists(d+s+'.mxl'): return [d+s+'.mxl']
        m=sorted(glob.glob(d+glob.escape(s)+'.mvt*.mxl'))
        if m: return m
    return []
def page(j,bpm):
    import music21
    notes=[];off=0.
    for i in j['imgs']:
        for m in mxl(i):
            try: s=music21.converter.parse(m)
            except Exception: continue
            mx=0
            for e in s.flatten().notes:
                o=float(e.offset);q=float(e.quarterLength) or .5
                notes+=[(off+o,q,p.midi) for p in e.pitches]; mx=max(mx,o+q)
            off+=mx
    if len(notes)<12: return None
    spq=60/bpm;n=int((off*spq+1)*SR);n=min(n,SR*150);y=np.zeros(n,np.float32)
    for o,q,mi in notes:
        a=int(o*spq*SR);L=min(int(q*spq*SR),n-a)
        if L<=10: continue
        t=np.arange(L)/SR;f=440*2**((mi-69)/12)
        y[a:a+L]+=(sum(.6**h*np.sin(2*np.pi*f*(h+1)*t) for h in range(4))*np.clip(np.minimum(t/.02,(L/SR-t)/.03),0,1)).astype(np.float32)
    c=norm(librosa.feature.chroma_cens(y=y,sr=SR,hop_length=1024,win_len_smooth=11)[:,::4])
    return c if c.shape[1]>=20 else None
ST=np.array([[1,1],[1,2],[2,1]]);W0=np.zeros(3)
def cost(Q,A):
    b=9.
    for k in range(12):
        C=1-np.roll(Q,k,0).T@A
        if C.shape[0]>1.9*C.shape[1]: C=C[:int(1.9*C.shape[1])]
        D=librosa.sequence.dtw(C=C,subseq=True,step_sizes_sigma=ST,weights_add=W0,backtrack=False)
        v=D[-1][np.isfinite(D[-1])]
        if len(v): b=min(b,float(v.min())/C.shape[0])
    return b
def one(k):
    j=J[k]; Q=[q for q in (page(j,84),page(j,150)) if q is not None]
    if not Q: return k,{'status':'no-page'}
    if not os.path.exists(fp(j['audio'])): return k,{'status':'no-audio'}
    pool=sorted({x['audio'] for x in J.values() if x['book']==j['book'] and x['audio']!=j['audio'] and os.path.exists(fp(x['audio']))})
    oth=random.Random(k).sample(pool,min(60,len(pool)))
    c=lambda u:min(cost(q,np.load(fp(u))) for q in Q)
    own=c(j['audio']);o=np.sort([c(u) for u in oth])
    return k,{'status':'ok','group':j['group'],'own':round(own,4),'rank':int((o<own).sum()),'best':round(float(o[0]),4),'z':round(float((o.mean()-own)/o.std()),2),'zbest':round(float((o.mean()-o[0])/o.std()),2)}
if __name__=='__main__':
    with Pool(14) as p:
        p.map(af,sorted({j['audio'] for j in J.values()}),chunksize=4); print('features done',flush=True)
        R={}
        for i,(k,r) in enumerate(p.imap_unordered(one,list(J))):
            R[k]=r
            if i%100==0: print(i,len(J),flush=True); json.dump(R,open('v2.json','w'))
    json.dump(R,open('v2.json','w'),indent=0); print('done')
