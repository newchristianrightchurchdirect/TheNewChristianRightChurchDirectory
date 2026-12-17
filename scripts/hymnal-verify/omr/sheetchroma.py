import numpy as np, music21, librosa
def score_chroma(mxl, fpq=2.7):
    """pitch-class roll from all notes (all parts), fpq frames per quarter; CENS-like smoothing"""
    s=music21.converter.parse(mxl)
    notes=[]
    for el in s.flatten().notes:
        off=float(el.getOffsetInHierarchy(s)) if hasattr(el,'getOffsetInHierarchy') else float(el.offset)
        ql=float(el.quarterLength) or 0.5
        for p in (el.pitches if hasattr(el,'pitches') else [el.pitch]):
            notes.append((off,ql,p.pitchClass))
    if not notes: return None
    end=max(o+q for o,q,_ in notes); n=int(end*fpq)+1
    C=np.zeros((12,n),np.float32)
    for o,q,pc in notes: C[pc,int(o*fpq):max(int(o*fpq)+1,int((o+q)*fpq))]+=1
    C=C/np.maximum(C.sum(0,keepdims=True),1e-6)
    # CENS-ish: quantize + smooth + normalize
    Q=np.zeros_like(C)
    for t,w in ((0.4,4),(0.2,3),(0.1,2),(0.05,1)): Q+=(C>t)*1.0
    from scipy.ndimage import uniform_filter1d
    Q=uniform_filter1d(Q,size=5,axis=1)
    nz=np.linalg.norm(Q,axis=0)>1e-6
    Q=Q[:,nz]
    Q=Q/np.linalg.norm(Q,axis=0,keepdims=True)
    return Q
def sd(q,B):
    best=9
    for k in range(12):
        D,_=librosa.sequence.dtw(X=np.roll(q,k,axis=0),Y=B,metric='cosine',subseq=True,step_sizes_sigma=np.array([[1,1],[1,2],[2,1]]),weights_add=np.array([0,0,0]))
        best=min(best,D[-1].min()/q.shape[1])
    return best
def score_vs_audio(S,A,qlen=110):
    """S's opening (first ~qlen frames) found inside audio A, and A's opening inside S"""
    a=sd(S[:,:qlen],A); b=sd(A[:,:qlen],np.concatenate([S,S],1))
    return min(a,b)
