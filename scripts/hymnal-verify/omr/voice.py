import json,glob,os,random,subprocess,sys,re,numpy as np,librosa,warnings; warnings.filterwarnings('ignore')
from v2 import J,mxl,P
from multiprocessing import Pool
PL=json.load(open('plan.json'));SIG=json.load(open('th1sig.json'))
LOW=sorted(u for u,s in SIG.items() if s.endswith(',40000') or s.endswith(',56000'))
KEYS=[(k,j['audio']) for k,j in J.items() if j['audio'] in LOW]
def mel(k):
    import music21
    out=[]
    for i in J[k]['imgs']:
        for m in mxl(i):
            try:s=music21.converter.parse(m)
            except Exception: continue
            top={}
            for n in s.parts[0].flatten().notes:
                o=float(n.offset);p=max(x.midi for x in n.pitches)
                if o not in top or p>top[o][0]: top[o]=(p,float(n.quarterLength) or .5)
            for o in sorted(top): out+= [top[o][0]]*max(1,int(round(min(top[o][1],4)*3)))
    return k,np.array(out[:220],float)
def f0(u):
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-t','75','-i',P+u,'-ac','1','-ar','11025','-f','f32le','-'],capture_output=True).stdout,np.float32)
    f,v,_=librosa.pyin(y,fmin=80,fmax=800,sr=11025,frame_length=1024,hop_length=512)
    x=librosa.hz_to_midi(f);w=5
    z=[np.nanmedian(x[i:i+w]) for i in range(0,len(x)-w,w) if np.isfinite(x[i:i+w]).sum()>=2]
    return u,np.array(z)
def c(q,a):
    b=9
    for t in np.arange(0,12,.5):
        d=np.abs((q[:,None]+t-a[None]+6)%12-6); C=np.minimum(d,3)
        if C.shape[0]>1.9*C.shape[1]: C=C[:int(1.9*C.shape[1])]
        D=librosa.sequence.dtw(C=C,subseq=True,step_sizes_sigma=np.array([[1,1],[1,2],[2,1]]),weights_add=np.zeros(3),backtrack=False)
        v=D[-1][np.isfinite(D[-1])]
        if len(v): b=min(b,v.min()/C.shape[0])
    return b
def rank(a):
    k,q,A,O=a
    if len(q)<30: return k,None
    own=c(q,A);o=sorted(c(x,A) for x in O); return k,int(sum(x<own for x in o)),round(own,2),round(o[0],2),round(o[len(o)//2],2)
if __name__=='__main__':
    rnd=random.Random(2);pool=[k for k,j in J.items() if k.startswith('trinity_hymnal_') and j['audio'] not in LOW];oth=rnd.sample(pool,45)
    with Pool(9) as p:
        M=dict(p.map(mel,[k for k,_ in KEYS]+oth,chunksize=2));F=dict(p.imap_unordered(f0,LOW)); print('ready',flush=True)
        O=[M[k] for k in oth if len(M[k])>=60][:40]
        R=p.map(rank,[(k,M[k],F[u],O) for k,u in KEYS],chunksize=1)
    U=dict(KEYS)
    for r in sorted(R,key=lambda r:U[r[0]]): print(U[r[0]].split('/')[-1],*r)
    json.dump(R,open('voice.json','w'))
