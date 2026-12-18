import json,random,os,numpy as np,collections
import v2,v3
from v2 import J,page,fp,P
from multiprocessing import Pool
PL=json.load(open('plan.json'));V3={(k,u):r for k,u,r in json.load(open('v3.json'))};V2=json.load(open('v2.json'))
passed={u for (k,u),r in V3.items() if r.get('rank')==0}|{J[k]['audio'] for k,r in V2.items() if r.get('rank')==0}
left=[k for k,v in PL.items() if v['action']=='remove' and k in J and J[k]['audio'] not in passed]
L=[]
for x in json.load(open('altjobs.json')):
    k=x['book']+'#'+x['num']
    if k in left and v3.TUNE[k]==v3.TUNE[x['via']] and len(v3.TUNE[k])>3: L.append((k,x['via'],x['audio'],x['imgs']))
c=collections.defaultdict(list)
for a in L: c[a[0]].append(a)
L=[a for v in c.values() for a in v[:5]]
def one(a):
    k,via,u,im=a; Q=[q for q in (page({'imgs':im},84),page({'imgs':im},150)) if q is not None]
    if not Q or not os.path.exists(fp(u)): return k,via,None
    b=k.split('#')[0];pool=sorted({x['audio'] for x in J.values() if x['book']==b and x['audio']!=u and v3.TUNE[k] not in v3.AT[x['audio']] and os.path.exists(fp(x['audio']))})
    M=np.array([v3.views(Q,np.load(fp(x))) for x in [u]+random.Random(k).sample(pool,min(60,len(pool)))])
    Z=((M.mean(0)-M)/M.std(0))[:,[1,3]].sum(1); return k,via,int((Z[1:]>Z[0]).sum())
if __name__=='__main__':
    print('left',len(left),'pairs',len(L),flush=True)
    with Pool(9) as p: R=p.map(one,L,chunksize=1)
    d=collections.defaultdict(list)
    for k,v,r in R:
        if r is not None: d[k].append(r)
    json.dump(d,open('alt3.json','w'))
    for k in sorted(d): print(k,d[k])
    print('no alt page:',collections.Counter(k.split('#')[0] for k in left if k not in d))
