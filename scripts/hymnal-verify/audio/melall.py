import sys,json,os,numpy as np; sys.path.insert(0,'.')
from multiprocessing import Pool
from mel import feat
R=json.load(open('audiocheck.json'))
urls=sorted({r['url'] for r in R if 'dur' in r})
os.makedirs('feat',exist_ok=True)
def one(u):
    f='feat/'+u.replace('/','_')+'.npy'
    if os.path.exists(f): return
    c=feat(u)
    if c is not None: np.save(f,c)
if __name__=='__main__':
    with Pool(8) as p:
        for i,_ in enumerate(p.imap_unordered(one,urls,chunksize=8)):
            if i%500==0: print(i,len(urls),flush=True)
    print('done')
