"""Sacred Harp: how well do each hymn's printed lines fit the singing? forced scoring, no free transcription.
Saves recording x hymn score matrix; analysis normalises each hymn's text across recordings (removes 'easy text' bias)."""
import json,sys,os,random,subprocess,numpy as np
from faster_whisper import WhisperModel
from faster_whisper.tokenizer import Tokenizer
P='/home/dustin/Websites/church-directory/public'
part,parts=int(sys.argv[1]),int(sys.argv[2])
H={h['number']:h for h in json.load(open(P+'/hymnal-data/sacred_harp_1991.json'))['hymns']}
low=[n for n,v in json.load(open('audio/sh_rank.json')).items() if v['st']!='verified']
R1=json.load(open('audio/whis_sh.json'))
good=[n for n,v in R1.items() if v[2]>=8 and v[3]>=.45]; ctl=random.Random(3).sample(good,30)
AU={}
for f in json.load(open('/home/dustin/Websites/church-directory/data/hymnal-verify/audio-fixes-2026-12-17-sacred-harp.json')): AU[f['number']]=f['old']
recs=low+ctl; texts=recs
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=3,download_root='whisper-models')
tk=Tokenizer(m.hf_tokenizer,False)
def lines(n):
    L=[l.strip() for v in H[n]['verses'][:1] for l in v['text'].split('\n') if len(l.split())>=4]
    return L[:4]
ALL=[(n,tk.encode(' '+l)) for n in texts for l in lines(n)]
out={}
TD=json.load(open('audio/shf_todo.json'))
for i,n in enumerate(TD):
    if i%parts!=part: continue
    u=AU.get(n) or H[n]['audioUrl']
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-ss','25','-t','150','-i',P+u,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    N=len(texts); pick={n}|{texts[(i+o)%N] for o in random.Random(5).sample(range(1,N),24)}
    ix=[q for q,(t,_) in enumerate(ALL) if t in pick]; ix.sort(key=lambda q:len(ALL[q][1])); TX=[ALL[q] for q in ix]
    best=np.full(len(TX),-99.)
    for s in range(0,max(1,len(a)-16000*12),16000*25):
        w=a[s:s+16000*30]; f=m.feature_extractor(w)[:,:3000]
        if f.shape[1]<3000: f=np.pad(f,((0,0),(0,3000-f.shape[1])))
        e=m.encode(f)
        import ctranslate2
        for b in range(0,len(TX),64):
            ch=TX[b:b+64]
            enc=ctranslate2.StorageView.from_array(np.repeat(np.array(e)[:1],len(ch),0).astype(np.float32))
            for q,r in enumerate(m.model.align(enc,tk.sot_sequence,[t for _,t in ch],[3000]*len(ch))):
                best[b+q]=max(best[b+q],float(np.mean(np.log(np.maximum(r.text_token_probs,1e-8)))))
    out[n]=[[TX[q][0],float(best[q])] for q in range(len(TX))]; json.dump({'low':low,'ctl':ctl,'R':out},open(f'audio/shfb_{part}.json','w')); print(i,n,flush=True)
print('done')
