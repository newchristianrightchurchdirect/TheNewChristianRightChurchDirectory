"""apply.py plan.json : plan = {key: {"action":"replace","to":url,"why":...} | {"action":"remove","why":...}}"""
import json,sys,os,shutil,time,collections
P='/home/dustin/Websites/church-directory/public/hymnal-data/'
plan=json.load(open(sys.argv[1])); ts=time.strftime('%Y%m%d%H%M%S')
by=collections.defaultdict(dict)
for k,v in plan.items(): b,n=k.split('#',1); by[b][n]=v
log=[]
for b,items in by.items():
    f=P+b+'.json'; shutil.copy(f,f+'.bak-audio-'+ts)
    raw=open(f).read(); d=json.loads(raw)
    for h in d['hymns']:
        v=items.get(h['number'])
        if not v: continue
        old=h.get('audioUrl')
        if v['action']=='replace': h['audioUrl']=v['to']
        else: h.pop('audioUrl',None)
        log.append({'book':b,'number':h['number'],'title':h.get('title'),'tune':h.get('tune'),'old':old,'new':h.get('audioUrl'),'why':v['why']})
        items[h['number']]=None
    miss=[n for n,v in items.items() if v]; 
    if miss: print('NOT FOUND',b,miss)
    out=json.dumps(d,ensure_ascii=False,indent=2) if raw.startswith('{\n') else json.dumps(d,ensure_ascii=False,separators=(',',':'))
    open(f,'w').write(out)
json.dump(log,open('/home/dustin/Websites/church-directory/data/hymnal-verify/audio-fixes-2026-12-17b.json','w'),indent=1,ensure_ascii=False)
print(len(log),'changes; backups .bak-audio-'+ts)
