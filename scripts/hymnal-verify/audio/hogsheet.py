import json,subprocess,re,collections
H=json.load(open('public/hymnal-data/hymns_of_grace.json'))['hymns']
W=lambda s:set(re.findall(r'[a-z]{4,}',re.sub(r'\s*-\s*','',s.lower())))
STOP=set('public domain arranged traditional melody tune capo copyright music words text with from that this your have will they unto thee thou shall them their what when were there been into upon tenor soprano alto bass fine'.split())
out=[]; usage=collections.Counter(h.get('sheetMusicUrl') for h in H)
for h in H:
    u=h.get('sheetMusicUrl')
    if not u: continue
    t=subprocess.run(['pdftotext','public'+u,'-'],capture_output=True,text=True).stdout
    sw=W(t)-STOP; ours=W(' '.join(v['text'] for v in h['verses']))-STOP
    reading=bool(re.match(r'^(\d )?[A-Z][a-z]+ \d+:\d',h['title']))
    cov=len(sw&ours)/max(1,len(sw))
    out.append(dict(n=h['number'],title=h['title'],reading=reading,sheetwords=len(sw),cov=round(cov,2),shared=usage[u],url=u,audio=h.get('audioUrl'),head=' '.join(t.split())[:60]))
json.dump(out,open('/home/dustin/hymnal-verify-work/hogsheet.json','w'),indent=0)
bad=[o for o in out if o['reading'] or (o['sheetwords']>=15 and o['cov']<0.35) or o['shared']>1]
print('sheets',len(out),'suspect',len(bad),'readings',sum(o['reading'] for o in out))
for o in bad: print(o['n'],'R' if o['reading'] else ' ',o['cov'],o['sheetwords'],'x%d'%o['shared'],o['title'][:34],'|',o['head'][:50])
