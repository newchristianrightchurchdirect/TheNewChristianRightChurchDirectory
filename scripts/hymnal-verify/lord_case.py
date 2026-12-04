import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
H=json.load(open('C:/Users/Dustina/Websites/church-directory/public/hymnal-data/book_of_psalms_for_worship.json',encoding='utf-8'))['hymns']
def rows_of(o):
    it=sorted(json.load(open(o,encoding='utf-8'))); rows=[];cur=[];y0=None
    for y,x,t in it:
        if y0 is None or abs(y-y0)<=10: cur.append((x,t)); y0=y if y0 is None else y0
        else: rows.append(' '.join(t for x,t in sorted(cur))); cur=[(x,t)]; y0=y
    if cur: rows.append(' '.join(t for x,t in sorted(cur)))
    return rows
LW=r"[Ll][OoO0][Rr][DdPp]"
out={}
for h in H:
    rows=rows_of(f"ocr/book_of_psalms_for_worship/bpw_{h['number']}.png.json")
    page=re.sub(r'\s*-\s*','',' '.join(rows))           # join syllables: "Je - ho - vah" -> "Jehovah"
    page=re.sub(r'[’\']','',page)
    changes=[]
    for vi,v in enumerate(h['verses']):
        text=str(v['text'])
        for m in re.finditer(r'\b(LORD|Lord)\b',text):
            before=re.findall(r"[A-Za-z’']+",text[:m.start()])[-1:] ; after=re.findall(r"[A-Za-z’']+",text[m.end():])[:1]
            forms=[]
            if before and after:
                b=re.sub(r"[’']",'',before[0]); a=re.sub(r"[’']",'',after[0])
                forms=re.findall(r"\b"+re.escape(b)+r"\W{0,3}("+LW+r")\W{0,4}"+re.escape(a),page,re.I)
            if not forms: continue
            up=sum(1 for f in forms if f[1:] in ('ORD','ORP','0RD','oRD') or (f[1]=='O' or f[1]=='0'))
            lo=sum(1 for f in forms if f[1:]=='ord')
            page_form='LORD' if up>lo else ('Lord' if lo>up else None)
            if page_form and page_form!=m.group(1):
                changes.append((vi,m.start(),m.group(1),page_form,' '.join(before+['_']+after)))
    if changes: out[h['number']]=changes
json.dump(out,open('lord_case.json','w'),indent=0)
print(len(out),'psalms,',sum(len(c) for c in out.values()),'occurrences where the page prints a different form')
for n,c in list(out.items()):
    print(' ',n,[(x[2]+'->'+x[3],x[4]) for x in c])
