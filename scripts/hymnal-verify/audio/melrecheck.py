import sys,json,numpy as np,librosa; sys.path.insert(0,'.')
from multiprocessing import Pool
M=json.load(open('melgroups.json')); G=M['groups']; C=json.load(open('melclass.json'))
from mel import feat
def full(u):
    import subprocess
    P='/home/dustin/Websites/church-directory/public'
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-t','150','-i',P+u,'-ac','1','-ar','11025','-f','f32le','-'],capture_output=True).stdout,np.float32)
    c=librosa.feature.chroma_cens(y=a,sr=11025,hop_length=1024,win_len_smooth=11)[:,::2]
    e=c.sum(0); return c[:,e>1e-3]
def sd(q,B):
    best=9
    for k in range(12):
        D,_=librosa.sequence.dtw(X=np.roll(q,k,axis=0),Y=B,metric='cosine',subseq=True,step_sizes_sigma=np.array([[1,1],[1,2],[2,1]]),weights_add=np.array([0,0,0]))
        best=min(best,D[-1].min()/q.shape[1])
    return best
def multi(a,b):
    A,B=full(a),full(b); fps=5.4; out=9
    for X,Y in ((A,B),(B,A)):
        for off in (0,15,30,45):
            q=X[:,int(off*fps):int((off+20)*fps)]
            if q.shape[1]>=60: out=min(out,sd(q,Y))
    return out
GEN=lambda k:k in('T:GENEVAN','T:SONG','T:OLD')
pairs=[]
for u,(s,x,rs) in C.items():
    if s!='SUSPECT': continue
    for k,md,kind in x:
        if GEN(k): continue
        for m in G[k]:
            if m!=u: pairs.append((u,m,k))
def run(p): return p,round(multi(p[0],p[1]),3)
if __name__=='__main__':
    with Pool(8) as pool: res=pool.map(run,pairs)
    best={}
    for (u,m,k),v in res:
        best.setdefault((u,k),[]).append((v,m.split('/')[-1]))
    out=[]
    for (u,k),l in sorted(best.items(),key=lambda kv:min(kv[1])[0]):
        out.append([u,k,min(l)[0],sorted(l)[:3]])
        print(f"{min(l)[0]:.3f} {u.split('/')[-1][:30]:30} {k[:20]:20} {sorted(l)[:3]}")
    json.dump(out,open('melrecheck.json','w'))
