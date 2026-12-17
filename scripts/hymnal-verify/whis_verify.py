"""generic: for [key,audioUrl] list, transcribe 15-105s, compare with that hymn's lyrics (+title)."""
import json,subprocess,re,numpy as np,os,glob,sys
from faster_whisper import WhisperModel
P='/home/dustin/Websites/church-directory/public'
LY={}
for f in glob.glob(P+'/hymnal-data/*.json'):
    b=os.path.basename(f)[:-5]
    for h in json.load(open(f)).get('hymns',[]):
        LY[b+'#'+h['number']]=(h.get('title') or '')+' '+' '.join(v.get('text','') for v in h.get('verses') or [])
m=WhisperModel("small.en",device="cpu",compute_type="int8",cpu_threads=int(sys.argv[1]),download_root="/home/dustin/hymnal-verify-work/whisper-models")
L=json.load(open('audio/wv_list.json'))
out='audio/whis_verify.json'; R=json.load(open(out)) if os.path.exists(out) else {}
W=lambda s:set(re.findall(r"[a-z]{4,}",s.lower()))
for i,(k,u) in enumerate(L):
    if k in R: continue
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-ss','15','-t','90','-i',P+u,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    if len(a)<16000*10:
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-t','90','-i',P+u,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    segs=list(m.transcribe(a,beam_size=1,condition_on_previous_text=False,vad_filter=True)[0])
    txt=' '.join(s.text for s in segs); heard=W(txt); ours=W(LY.get(k,''))
    R[k]=[u,txt[:400],len(heard),len(heard&ours),round(len(heard&ours)/max(1,len(heard)),2),len(ours)]
    if i%20==0: json.dump(R,open(out,'w')); print(i,len(L),flush=True)
json.dump(R,open(out,'w')); print('done')
