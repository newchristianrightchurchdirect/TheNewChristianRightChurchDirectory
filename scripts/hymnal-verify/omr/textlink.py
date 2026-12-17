import json,glob,os,re,sys,numpy as np; sys.path.insert(0,'../audio')
from mel import dist
from multiprocessing import Pool
P='/home/dustin/Websites/church-directory/public'
V=json.load(open('verdict.json')); W=json.load(open('../audio/whis_verify.json')); C=json.load(open('../audio/melclass.json'))
nt=lambda s:re.sub(r'[^a-z]','',re.sub(r"\(.*?\)|\bo\b|\bthe\b",'',(s or '').lower()))[:28]
H={};idx={}
for f in glob.glob(P+'/hymnal-data/*.json'):
    b=os.path.basename(f)[:-5]
    for h in json.load(open(f)).get('hymns',[]):
        k=b+'#'+h['number']; vs=h.get('verses') or []
        fl=nt(vs[0]['text'].split('\n')[0]) if vs else ''
        H[k]=(h.get('audioUrl'),nt(h.get('title')),fl,h.get('tune'))
        for key in {nt(h.get('title')),fl}:
            if len(key)>=10: idx.setdefault(key,set()).add(k)
todo=set(k for k,v in V.items() if v['status'] not in('verified','replace?'))|set(W)
ld=lambda u:np.load('../audio/feat/'+u.replace('/','_')+'.npy')
def one(k):
    u,t,fl,_=H[k]
    if not u or not os.path.exists('../audio/feat/'+u.replace('/','_')+'.npy'): return k,[]
    A=ld(u); res=[]
    others={o for key in (t,fl) if len(key)>=10 for o in idx.get(key,())}-{k}
    seen=set()
    for o in others:
        ou=H[o][0]
        if not ou or ou==u or ou in seen or not os.path.exists('../audio/feat/'+ou.replace('/','_')+'.npy'): continue
        seen.add(ou); B=ld(ou)
        if B.shape[1]<200: continue
        res.append((round(float(min(dist(A,B),dist(B,A))),3),o,ou,C.get(ou,['?'])[0]))
    return k,sorted(res)
if __name__=='__main__':
    with Pool(14) as p: R=dict(p.map(one,sorted(todo)))
    json.dump(R,open('textlink.json','w'),indent=0)
    import collections; c=collections.Counter()
    for k,r in R.items():
        c[(k.split('#')[0][:14], 'match<=0.06' if r and r[0][0]<=0.06 else 'near0.06-0.08' if r and r[0][0]<=0.08 else 'nomatch' if r else 'no-linked-recording')]+=1
    for x in sorted(c): print(x,c[x])
