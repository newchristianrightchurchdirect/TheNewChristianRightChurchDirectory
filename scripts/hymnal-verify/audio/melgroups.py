import sys,json,re,collections,itertools,numpy as np; sys.path.insert(0,'.')
from mel import dist
from multiprocessing import Pool
R=[r for r in json.load(open('audiocheck.json')) if 'dur' in r]
W='/home/dustin/Websites/church-directory/public/hymnal-data/'
FL={}
for r in R:
    pass
H={}
import glob
for f in glob.glob(W+'*.json'):
    d=json.load(open(f))
    if 'hymns' in d:
        b=f.split('/')[-1][:-5]
        for h in d['hymns']: H[(b,h['number'])]=h
def tkey(t):
    if not t or t.strip().startswith('['): return None
    t=t.upper(); t=re.sub(r'\(.*?\)|COPYRIGHT.*','',t); t=re.split(r'\s\d|\b(?:C\.?M\.?D?|L\.?M\.?D?|S\.?M\.?D?|P\.?M\.?)\b',t)[0]
    t=re.sub(r'[^A-Z]','',t); return t or None
def fkey(h):
    fl=h.get('firstLine') or (h['verses'][0]['text'].split('\n')[0] if h.get('verses') else '')
    fl=re.sub(r'^\d+\.\s*','',fl); k=re.sub(r'[^a-z]','',fl.lower().replace('thee','you').replace('thy','your').replace('thou','you'))[:22]
    return k if len(k)>=12 else None
G=collections.defaultdict(set)
for r in R:
    h=H.get((r['book'],r['num']),{})
    if r['book']=='hymns_of_grace' and re.match(r'^(\d )?[A-Z][a-z]+ \d+:\d',h.get('title','')): continue
    t=tkey(r['tune']); 
    if r['book']=='sacred_harp_1991': t=None
    if t: G['T:'+t].add(r['url'])
    k=fkey(h) if h else None
    if k: G['F:'+k].add(r['url'])
G={k:sorted(v) for k,v in G.items() if len(v)>1}
F={}
def ld(u):
    if u not in F: F[u]=np.load('feat/'+u.replace('/','_')+'.npy')
    return F[u]
pairs=sorted({tuple(sorted(p)) for v in G.values() for p in itertools.combinations(v,2)})
print('groups',len(G),'pairs',len(pairs),flush=True)
def pd(p):
    a,b=p
    try: return p,min(dist(ld(a),ld(b)),dist(ld(b),ld(a)))
    except Exception as e: return p,None
if __name__=='__main__':
    with Pool(8) as pool: D=dict(pool.map(pd,pairs,chunksize=20))
    json.dump({'groups':G,'d':{a+'|'+b:v for (a,b),v in D.items()}},open('melgroups.json','w'))
    print('done')
