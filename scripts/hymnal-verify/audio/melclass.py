import json,collections,re
M=json.load(open('melgroups.json')); G=M['groups']; D={tuple(k.split('|')):v for k,v in M['d'].items()}
def d(a,b):
    v=D.get((a,b) if a<b else (b,a)); return 9 if v is None else v
R=[r for r in json.load(open('audiocheck.json')) if 'dur' in r]
byurl=collections.defaultdict(list)
for r in R: byurl[r['url']].append(r)
mem=collections.defaultdict(list)
for k,v in G.items():
    for u in v: mem[u].append(k)
status={}
for u in byurl:
    ks=mem.get(u,[])
    if not ks: status[u]=('nogroup',None); continue
    conf=False; sus=[]
    for k in ks:
        mates=[x for x in G[k] if x!=u]
        md=min(d(u,x) for x in mates)
        thr=0.065 if k[0]=='T' else 0.055
        if md<=thr: conf=True
        elif k[0]=='T' and md>0.08:
            agree=any(d(a,b)<=0.06 for i,a in enumerate(mates) for b in mates[i+1:])
            sus.append((k,round(md,3),'odd-one-out' if agree else ('pair' if len(mates)==1 else 'group-split')))
    status[u]=('ok',None) if conf else (('SUSPECT',sus) if sus else ('weak',[(k,round(min(d(u,x) for x in G[k] if x!=u),3)) for k in ks]))
json.dump({u:[s,x,[(r['book'],r['num'],r['title'],r['tune']) for r in byurl[u]]] for u,(s,x) in status.items()},open('melclass.json','w'),indent=0)
c=collections.Counter(); cb=collections.defaultdict(collections.Counter)
for u,(s,x) in status.items():
    c[s]+=1
    for r in byurl[u]: cb[r['book']][s]+=1
print(dict(c))
for b,v in sorted(cb.items()): print(f'  {b:28}',dict(v))
