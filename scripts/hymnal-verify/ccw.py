import json,subprocess,re,sys,collections,numpy as np
from faster_whisper import WhisperModel
i,n=int(sys.argv[1]),int(sys.argv[2])
R='/home/dustin/Websites/church-directory/';P=R+'public';OLD={f['book']+'#'+f['number']:f for f in json.load(open(R+'data/hymnal-verify/audio-fixes-2026-12-17b.json'))}
H={h['number']:h for h in json.load(open(P+'/hymnal-data/cantus_christi.json'))['hymns']}
rest=json.load(open('omr/rest.json'));K=[k for k in OLD if k.startswith('cantus') and (k in rest or OLD[k]['new'])]
W=lambda s:set(re.findall(r'[a-z]{4,}',s.lower()));LY={q:W((h.get('title') or '')+' '+' '.join(v['text'] for v in h.get('verses') or [])) for q,h in H.items()}
df=collections.Counter(w for x in LY.values() for w in x);idf=lambda w:np.log(len(LY)/df[w])
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=4,download_root='whisper-models');out={}
for k in K[i::n]:
    t=''
    for s in (10,50):
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-ss',str(s),'-t','28','-i',P+OLD[k]['old'],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
        if len(a)>32000: t+=' '+' '.join(x.text for x in m.transcribe(a,beam_size=1,vad_filter=False,no_speech_threshold=.95,log_prob_threshold=-5,condition_on_previous_text=False)[0])
    h=W(t);q=k.split('#')[1];sc={x:sum(idf(w) for w in h&y)/(len(y)**.5+1) for x,y in LY.items()}
    out[k]=dict(rank=int(sum(v>sc[q] for v in sc.values())),hits=len(h&LY[q]),heard=len(h),s=round(float(sc[q]),2),next=round(float(max(v for x,v in sc.items() if x!=q)),2),top=max(sc,key=sc.get),text=t[:300],file=OLD[k]['old'].split('/')[-1],title=OLD[k]['title'])
    json.dump(out,open(f'audio/ccw_{i}.json','w'))
