import numpy as np, music21, librosa
SR=11025
def synth_feat(mxls, bpm=84):
    notes=[];off0=0.0
    for m in mxls:
        s=music21.converter.parse(m); mx=0
        for el in s.flatten().notes:
            o=float(el.offset); q=float(el.quarterLength) or 0.5
            for p in el.pitches: notes.append((off0+o,q,p.midi))
            mx=max(mx,o+q)
        off0+=mx
    if not notes: return None
    spq=60/bpm; n=int((off0*spq+1)*SR); y=np.zeros(n,np.float32)
    for o,q,midi in notes:
        f=440*2**((midi-69)/12); a=int(o*spq*SR); L=int(q*spq*SR)
        if L<=0: continue
        t=np.arange(L)/SR
        w=sum((0.6**h)*np.sin(2*np.pi*f*(h+1)*t) for h in range(4))
        env=np.minimum(1,np.minimum(t/0.02,(L/SR-t)/0.03+0.0)); y[a:a+L]+=(w*np.clip(env,0,1)).astype(np.float32)[:max(0,min(L,n-a))]
    c=librosa.feature.chroma_cens(y=y,sr=SR,hop_length=1024,win_len_smooth=11)[:, ::2]
    e=c.sum(0); c=c[:, e>1e-3]
    return c[:, :int(60*5.4)].astype(np.float32)
