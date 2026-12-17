import sys,json,re,numpy as np; sys.path.insert(0,'.')
from mel import dist
from multiprocessing import Pool
R=[r for r in json.load(open('audiocheck.json')) if 'dur' in r]
T=lambda t:re.sub(r'[^A-Z]','',re.sub(r'\[.*?\]|\(.*?\)','',(t or '').upper()))
ld=lambda u:np.load('feat/'+u.replace('/','_')+'.npy')
F=json.load(open('ccfill.json'))
def one(kv):
    n,(u,tune,src,title)=kv
    if not tune: return n,title,tune,None,[]
    t=T(tune)[:10]
    refs=sorted({r['url'] for r in R if t and T(r['tune']).startswith(t) and '/cc-audio/' not in r['url']})[:4]
    try: A=ld(u)
    except Exception: return n,title,tune,'nofeat',[]
    ds=[round(max(dist(A,ld(x)),dist(ld(x),A)),3) for x in refs]
    return n,title,tune,min(ds) if ds else None,ds
if __name__=='__main__':
    with Pool(8) as p: res=p.map(one,F.items())
    json.dump(res,open('ccfilltest.json','w'))
    import collections; c=collections.Counter()
    for n,t,tu,b,ds in res:
        if tu is None: c['no tune']+=1
        elif b is None: c['no ref']+=1
        elif b=='nofeat': c['nofeat']+=1
        elif b<=0.06: c['match<=.06']+=1
        elif b<0.09: c['unclear']+=1
        else: c['MISMATCH>=.09']+=1
    print(dict(c))
    for n,t,tu,b,ds in res:
        if isinstance(b,float) and b>=0.06: print(n,t[:30],tu,b)
