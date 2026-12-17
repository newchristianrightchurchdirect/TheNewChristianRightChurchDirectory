import numpy as np, librosa, subprocess
P='/home/dustin/Websites/church-directory/public'
def feat(url, secs=60):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-t',str(secs),'-i',P+url,'-ac','1','-ar','11025','-f','f32le','-'],capture_output=True).stdout,np.float32)
    if len(a)<11025: return None
    c=librosa.feature.chroma_cens(y=a,sr=11025,hop_length=1024,win_len_smooth=11)   # ~10.8 fps
    c=c[:,::2]                                                     # ~5.4 fps
    e=c.sum(0); c=c[:, e>1e-3] if (e>1e-3).sum()>20 else c
    return c.astype(np.float32)
def dist(A,B,qsec=22):
    """min over 12 transpositions of subsequence-DTW cost of A's first qsec inside B, per step"""
    q=A[:, :int(qsec*5.4)]
    best=9
    for k in range(12):
        D,wp=librosa.sequence.dtw(X=np.roll(q,k,axis=0),Y=B,metric='cosine',subseq=True,step_sizes_sigma=np.array([[1,1],[1,2],[2,1]]),weights_add=np.array([0,0,0]))
        best=min(best,D[-1].min()/q.shape[1])
    return best
