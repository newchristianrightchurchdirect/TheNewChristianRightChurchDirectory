import json,subprocess,collections
from concurrent.futures import ThreadPoolExecutor
P='/home/dustin/Websites/church-directory/public'
R=[r for r in json.load(open('audiocheck.json')) if 'dur' in r]
urls=sorted({r['url'] for r in R})
def t(u):
    o=subprocess.run(['ffprobe','-v','quiet','-show_entries','format_tags','-of','json',P+u],capture_output=True,text=True).stdout
    try: return u,json.loads(o).get('format',{}).get('tags',{})
    except: return u,{}
with ThreadPoolExecutor(8) as ex: T=dict(ex.map(t,urls))
json.dump(T,open('tags.json','w'),indent=0)
c=collections.Counter()
for u,tg in T.items(): c[(u.split('/')[2], 'title' in {k.lower() for k in tg})]+=1
print(sorted(c.items()))
