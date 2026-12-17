import sys,json,os,glob,numpy as np; sys.path.insert(0,'.')
from sheetchroma import score_chroma, sd
from multiprocessing import Pool
P='/home/dustin/Websites/church-directory/public'
urls=set()
for f in glob.glob(P+'/hymnal-data/*.json'):
    for h in json.load(open(f)).get('hymns',[]):
        u=h.get('audioUrl') or ''
        if u.startswith('/hymnal-media/') and os.path.exists('../audio/feat/'+u.replace('/','_')+'.npy'): urls.add(u)
F={u:np.load('../audio/feat/'+u.replace('/','_')+'.npy') for u in sorted(urls)}
F={u:a for u,a in F.items() if a.shape[1]>=200}
def outname(img):
    n=img.split('/hymnal-media/')[-1].replace('/','__') if '/hymnal-media/' in img else 'pdfimg__'+os.path.basename(img)
    return 'out/'+os.path.splitext(n)[0]+'.mxl'
def one(a):
    k,imgs=a
    mx=[m for m in map(outname,imgs) if os.path.exists(m)]
    parts=[c for c in (score_chroma(m) for m in mx) if c is not None and c.shape[1]>=20]
    S=np.concatenate(parts,1); S2=np.concatenate([S,S],1)
    r=sorted((float(min(sd(S[:,:110],A), sd(A[:,:110],S2))),u) for u,A in F.items())
    return k,[[round(d,3),u] for d,u in r[:12]]
if __name__=='__main__':
    J={j['book']+'#'+j['num']:j for j in json.load(open('jobs.json'))+json.load(open('ctljobs.json'))}
    R=json.load(open('scores.json')); R.update(json.load(open('ctlscores.json')))
    O=json.load(open('ident.json')) if os.path.exists('ident.json') else {}
    keys=[k for k,v in R.items() if v['status']=='scored' and v['rank']>0 and k not in O]
    print(len(keys),'to identify',flush=True)
    with Pool(15) as p:
        for i,(k,r) in enumerate(p.imap_unordered(one,[(k,J[k]['imgs']) for k in keys])):
            O[k]=r
            if i%20==0: json.dump(O,open('ident.json','w')); print(i,flush=True)
    json.dump(O,open('ident.json','w')); print('done')
