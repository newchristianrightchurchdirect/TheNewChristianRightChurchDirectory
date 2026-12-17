import json,subprocess,hashlib,collections
from concurrent.futures import ThreadPoolExecutor
P='/home/dustin/Websites/church-directory/public'
R=[r for r in json.load(open('audiocheck.json')) if 'dur' in r]
def h(r):
    a=subprocess.run(['ffmpeg','-v','quiet','-ss','3','-t','15','-i',P+r['url'],'-ac','1','-ar','4000','-f','s16le','-'],capture_output=True).stdout
    return hashlib.md5(a).hexdigest()
with ThreadPoolExecutor(8) as ex: hs=list(ex.map(h,R))
g=collections.defaultdict(list)
for r,x in zip(R,hs): g[x].append(r)
json.dump({k:[(r['book'],r['num'],r['title'],r['tune'],r['url']) for r in v] for k,v in g.items() if len(v)>1},open('dups.json','w'),indent=0)
for k,v in g.items():
    urls={r['url'] for r in v}
    if len(urls)>1 or len({r['tune'] for r in v})>1:
        print('---'); [print('  ',r['book'][:14],r['num'],r['title'][:35],'|',r['tune'],'|',r['url'].split('/')[-1]) for r in v]
