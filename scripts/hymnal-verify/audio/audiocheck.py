"""every audioUrl: file exists, size, ffprobe duration/codec, full ffmpeg decode error count -> audiocheck.json"""
import json,glob,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
P='/home/dustin/Websites/church-directory/public'
jobs=[]
for f in sorted(glob.glob(P+'/hymnal-data/*.json')):
    d=json.load(open(f))
    if 'hymns' not in d: continue
    b=os.path.basename(f)[:-5]
    for h in d['hymns']:
        u=h.get('audioUrl')
        if u: jobs.append((b,h['number'],h.get('title',''),h.get('tune',''),u))
def one(j):
    b,n,t,tune,u=j; r={'book':b,'num':n,'title':t,'tune':tune,'url':u}
    if not u.startswith('/hymnal-media/'): r['err']='remote'; return r
    p=P+u
    if not os.path.exists(p): r['err']='missing'; return r
    r['size']=os.path.getsize(p)
    if p.endswith(('.mid','.midi')): r['kind']='midi'; return r
    pr=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration:stream=codec_name,channels,sample_rate','-of','json',p],capture_output=True,text=True)
    try: m=json.loads(pr.stdout); r['dur']=float(m['format']['duration']); r['codec']=m['streams'][0]['codec_name']
    except Exception: r['err']='probe:'+pr.stderr[:100]; return r
    de=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','null','-'],capture_output=True,text=True)
    e=[l for l in de.stderr.splitlines() if l.strip()]
    if e: r['decode_errors']=len(e); r['first_err']=e[0][:120]
    return r
with ThreadPoolExecutor(8) as ex: out=list(ex.map(one,jobs))
json.dump(out,open('audiocheck.json','w'),indent=0)
print('done',len(out))
