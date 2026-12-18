import json,subprocess,sys,numpy as np,ctranslate2
from faster_whisper import WhisperModel
from faster_whisper.tokenizer import Tokenizer
P='/home/dustin/Websites/church-directory/public'
H={h['number']:h for h in json.load(open(P+'/hymnal-data/sacred_harp_1991.json'))['hymns']}
OLD={f['number']:f['old'] for f in json.load(open('/home/dustin/Websites/church-directory/data/hymnal-verify/audio-fixes-2026-12-17-sacred-harp.json'))}
N=['167','250','274b','355','426a','465'];me=sys.argv[1:]
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=3,download_root='whisper-models');tk=Tokenizer(m.hf_tokenizer,False)
import re
T=[]
for n in N:
    L=[l.strip() for v in H[n]['verses'] for l in re.split(r'\n|(?<=[.;:!?]) ',v['text']) if len(l.split())>=4]
    T+=[(n,tk.encode(' '+l)) for l in dict.fromkeys(L[:16])]
T.sort(key=lambda x:len(x[1]))
for n in me:
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-t','330','-i',P+OLD[n],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    b=np.full(len(T),-99.)
    for s in range(0,max(1,len(a)-16000*8),16000*25):
        f=m.feature_extractor(a[s:s+480000])[:,:3000]
        if f.shape[1]<3000:f=np.pad(f,((0,0),(0,3000-f.shape[1])))
        e=np.array(m.encode(f))[:1].astype(np.float32)
        for q in range(0,len(T),24):
            c=T[q:q+24]
            for i,r in enumerate(m.model.align(ctranslate2.StorageView.from_array(np.ascontiguousarray(np.repeat(e,len(c),0))),tk.sot_sequence,[t for _,t in c],[3000]*len(c))): b[q+i]=max(b[q+i],np.mean(np.log(np.maximum(r.text_token_probs,1e-8))))
    json.dump({'n':n,'secs':len(a)/16000,'L':[[t,float(x)] for (t,_),x in zip(T,b)]},open(f'audio/sh6_{n}.json','w'));print(n,round(len(a)/16000),flush=True)
