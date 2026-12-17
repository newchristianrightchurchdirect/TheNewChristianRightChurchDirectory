import numpy as np, librosa, subprocess
def full(path, start=0, dur=None):
    cmd=['ffmpeg','-v','error','-ss',str(start)]+(['-t',str(dur)] if dur else [])+['-i',path,'-ac','1','-ar','11025','-f','f32le','-']
    y=np.frombuffer(subprocess.run(cmd,capture_output=True).stdout,np.float32)
    c=librosa.feature.chroma_cens(y=y,sr=11025,hop_length=1024)[:, ::2]
    return c[:, np.linalg.norm(c,axis=0)>1e-6]
