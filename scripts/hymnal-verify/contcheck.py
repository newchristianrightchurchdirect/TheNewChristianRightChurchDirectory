import json,glob,os,re,sys
WEB='/home/dustin/Websites/church-directory/public'
book=sys.argv[1]
H=json.load(open(f'{WEB}/hymnal-data/{book}.json'))['hymns']
def rows(p):
    for d in ('ocr3','ocr'):
        f=f'{d}/{book}/{os.path.basename(p)}.json'
        if os.path.exists(f): return [str(x[-1]) for x in json.load(open(f))]
    return []
for i,h in enumerate(H[1:],1):
    u=h.get('sheetMusicUrl') or ''
    if not u.endswith('.pdf'): continue
    imgs=sorted(glob.glob(glob.escape((WEB+u)[:-4])+'.[0-9]*.jpg'))
    if not imgs: continue
    R=rows(imgs[0]); t=re.sub(r'\W','',h['title'].lower())[:12]
    k=next((j for j,r in enumerate(R) if t and t in re.sub(r'\W','',r.lower())),None)
    if k is None or k==0: continue
    nums=[int(m.group(1)) for r in R[:k] for m in [re.match(r'\s*(\d{1,2})\s*\.\s*[A-Za-z“"‘\']',r)] if m]
    if not nums: continue
    prev=H[i-1]; nv=len([v for v in prev['verses'] if not v.get('isChorus')])
    if max(nums)>nv: print(f"{prev['number']} has {nv} stanzas; next page ({h['number']}) prints stanza(s) {sorted(set(nums))}")
