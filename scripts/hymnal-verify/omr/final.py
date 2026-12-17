import json,collections,statistics as stt
J=json.load(open('jobs.json')); R=json.load(open('scores.json')); A=json.load(open('altscores.json'))
REP=json.load(open('replacements.json')); T=json.load(open('textlink.json')); W=json.load(open('../audio/whis_verify.json'))
C=json.load(open('../audio/melclass.json'))
reads=collections.defaultdict(list)
for k,v in R.items():
    if 'rank' in v: reads[k].append(v['rank'])
for k,v in A.items():
    if 'rank' in v: reads[k.split('@')[0]].append(v['rank'])
ver={J0['audio'] for J0 in J if reads.get(J0['book']+'#'+J0['num']) and min(reads[J0['book']+'#'+J0['num']])==0}
keys={j['book']+'#'+j['num']:j['audio'] for j in J}
for k,v in W.items(): keys.setdefault(k,v[0])
F={};c=collections.Counter()
goodaud=lambda u: C.get(u,['?'])[0]=='ok' or u in ver
for k,u in keys.items():
    r=reads.get(k,[]); b=k.split('#')[0]
    tl=[x for x in T.get(k,[]) if x[0]<=0.06 and goodaud(x[2])]
    w=W.get(k); wm=bool(w) and w[2]>=6 and w[4]>=0.4
    if k in REP: s='REPLACE'
    elif r and min(r)==0 and stt.median(r)<=3: s='verified-page'
    elif tl: s='verified-other-recording'
    elif wm: s='verified-words'
    elif b!='hymns_of_grace' and r and min(r)>=3 and max(r)>=10: s='WRONG-page'
    else: s='UNVERIFIABLE'
    F[k]={'s':s,'audio':u,'ranks':r,'tl':tl[:1]}; c[(b[:22],s)]+=1
json.dump(F,open('final.json','w'),indent=0)
sts=['verified-page','verified-other-recording','verified-words','REPLACE','WRONG-page','UNVERIFIABLE']
print('%-23s'%'',' '.join('%9s'%s[:9] for s in sts))
bs=sorted({b for b,_ in c})
for b in bs: print('%-23s'%b,' '.join('%9d'%c[(b,s)] for s in sts))
print('%-23s'%'TOTAL',' '.join('%9d'%sum(c[(b,s)] for b in bs) for s in sts))
