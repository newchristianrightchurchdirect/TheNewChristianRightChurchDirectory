import sys,json,re,numpy as np; sys.path.insert(0,'.')
from mel import dist
R=[r for r in json.load(open('audiocheck.json')) if 'dur' in r]
T=lambda t:re.sub(r'[^A-Z]','',re.sub(r'\(.*?\)|\[.*?\]','',(t or '').upper()))
ld=lambda u:np.load('feat/'+u.replace('/','_')+'.npy')
cases={'Th1_117':['BRAUN','AMERICA','ITALIANHYMN'],'Th1_350':['SOHO','BEHOLDHIM'],'Th1_351':['ABERGELE','KILMARNOCK'],'Th1_352':['ANGELUS'],
 'Th1_353':['SECONDPARISH','CONTINUALLY'],'Th1_354':['DISMISSAL'],'Th1_355':['CHRYSOSTOM','VENTURE'],'Th1_281':['SARUM','SINENOMINE'],'Th1_249':['BRAUN'],'Th1_371':['BRAUN','ITALIANHYMN']}
for f,tunes in cases.items():
    u=f'/hymnal-media/th-audio/{f}.mp3'; A=ld(u)
    for t in tunes:
        refs=sorted({r['url'] for r in R if T(r['tune']).startswith(t) and r['url']!=u and 'th-audio' not in r['url']})
        print(f,t,[(r.split('/')[-1],round(max(dist(A,ld(r)),dist(ld(r),A)),3)) for r in refs] or 'no other-book reference')
