"""Sacred Harp: transcribe 35s-125s of each recording, compare words with our lyrics."""
import json,subprocess,re,numpy as np,os
from faster_whisper import WhisperModel
P='/home/dustin/Websites/church-directory/public'
H=json.load(open(P+'/hymnal-data/sacred_harp_1991.json'))['hymns']
m=WhisperModel("small.en",device="cpu",compute_type="int8",cpu_threads=8,download_root="/home/dustin/hymnal-verify-work/whisper-models")
out='audio/whis_sh.json'; R=json.load(open(out)) if os.path.exists(out) else {}
W=lambda s:set(re.findall(r"[a-z]{4,}",s.lower()))
SOL=set('fasola sola lami mifa lala sofa fala solla'.split())
for i,h in enumerate(H):
    n=h['number']; u=h.get('audioUrl')
    if not u or n in R: continue
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-ss','30','-t','75','-i',P+u,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    segs=list(m.transcribe(a,beam_size=1,condition_on_previous_text=False,vad_filter=False,no_speech_threshold=0.95,log_prob_threshold=-5)[0])
    txt=' '.join(s.text for s in segs)
    ours=W(' '.join(v['text'] for v in h['verses'])); heard=W(txt)-SOL
    R[n]=[txt[:400], len(heard), len(heard&ours), round(len(heard&ours)/max(1,len(heard)),2)]
    if i%20==0: json.dump(R,open(out,'w')); print(i,flush=True)
json.dump(R,open(out,'w')); print('done')
