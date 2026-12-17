import json,glob,os,re,sys
WEB='/home/dustin/Websites/church-directory/public'
P={'he','him','his','himself','thee','thou','thy','thine','thyself','you','your','yours','whom','whose'}
def pairs(lines,midonly):
    out=[]
    for line in lines:
        toks=re.findall(r"[A-Za-z']+|[.!?]",line)
        for i in range(len(toks)-1):
            t,n=toks[i],toks[i+1]
            if t.lower() in P and n[0].isalpha():
                start= i==0 or toks[i-1] in '.!?'
                out.append((t,n.lower(),start))
    return out
book=sys.argv[1]
for h in json.load(open(f'{WEB}/hymnal-data/{book}.json'))['hymns']:
    u=h.get('sheetMusicUrl') or ''
    if not u.endswith('.pdf'): continue
    rows=[]
    for p in sorted(glob.glob(glob.escape((WEB+u)[:-4])+'.[0-9]*.jpg')):
        f=f'ocr3/{book}/{os.path.basename(p)}.json'
        if os.path.exists(f): rows+=[re.sub(r'(\w)\s*[-·.]\s*(\w)',r'\1\2',re.sub(r'(\w)-\s+(\w)',r'\1\2',t)) for y,t in json.load(open(f))]
    if not rows: continue
    ours=pairs([l for v in h['verses'] for l in v['text'].split('\n')],True)
    page=pairs(rows[3:],False)
    pg={}
    for t,n,s in page: pg.setdefault((t.lower(),n),set()).add(t[0].isupper())
    bad=[]
    for t,n,s in ours:
        if s: continue
        k=(t.lower(),n)
        if k in pg and t[0].isupper() not in pg[k]: bad.append(f'{t} {n} -> page {"Cap" if True in pg[k] else "low"}')
    if bad: print(h['number'],'|',h['title'][:35],'|','; '.join(sorted(set(bad))))
