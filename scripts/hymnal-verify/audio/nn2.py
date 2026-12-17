import sys,json,glob,numpy as np; sys.path.insert(0,'.')
from mel import dist
from multiprocessing import Pool
C=json.load(open('audiocheck.json')); dur={r['url']:r['dur'] for r in C if 'dur' in r}
Q=sorted({u for u,k,b,l in json.load(open('melrecheck.json')) if b>=0.07 and u.split('/')[-1][:4] in('Th1_','Th2_','tph_','bpw_')})
key=lambda u:'feat/'+u.replace('/','_')+'.npy'
REF=[u for u in dur if u.split('/')[-1][:4] in('Th1_','Th2_','tph_') and dur[u]>=40]
F={u:np.load(key(u)) for u in set(REF)|set(Q)}
def one(q):
    A=F[q]; res=[]
    for u in REF:
        if u==q: continue
        res.append((round(max(dist(A,F[u]),dist(F[u],A)),3),u))
    return q,sorted(res)[:4]
if __name__=='__main__':
    print(len(Q),'queries',len(REF),'refs',flush=True)
    with Pool(8) as p: out=p.map(one,Q)
    json.dump(out,open('nn2.json','w')); print('done')
