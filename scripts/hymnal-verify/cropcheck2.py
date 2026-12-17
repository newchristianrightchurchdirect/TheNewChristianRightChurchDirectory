"""lyric-matching crop check. For each cropped page: rows that belong to THIS hymn's lyrics but lie outside the crop = CUT;
rows of a NEIGHBOUR hymn's lyrics inside the crop = EXTRA (harmless but noted)."""
import json,glob,os,re,sys
WEB='/home/dustin/Websites/church-directory/public'
BOOK={'th-sheet':'trinity_hymnal_1961','th2-sheet':'trinity_hymnal_1990','baptist-sheet':'trinity_hymnal_baptist'}
tok=lambda t:[w for w in re.findall(r'[a-z]+',re.sub(r'[-‐]\s*','',t.lower())) if len(w)>=3]
def words(h): return set(tok(' '.join(v['text'] for v in h['verses'])))
def run(pre,show=True):
    H=json.load(open(f'{WEB}/hymnal-data/{BOOK[pre]}.json'))['hymns']
    byfile={}
    for i,h in enumerate(H): byfile.setdefault(os.path.basename(h.get('sheetMusicUrl') or '')[:-4],[]).append(i)
    out=[]
    for f in sorted(glob.glob(f'cropscan/{pre}/*.json')):
        b=os.path.basename(f); stem,k=b.rsplit('.',2)[0],int(b.rsplit('.',2)[1])
        if stem not in byfile: continue
        idx=byfile[stem]; own=set().union(*(words(H[i]) for i in idx))
        nb=set()
        for i in range(max(0,min(idx)-2),min(len(H),max(idx)+3)):
            if i not in idx: nb|=words(H[i])
        oo,nn=own-nb,nb-own
        d=json.load(open(f)); Hh=d['media'][3]-d['media'][1]; c=d['crop']; ct,cb=Hh-c[3],Hh-c[1]
        cut=[];extra=[]
        for y0,y1,x,t in d['rows']:
            w=tok(t)
            if len(w)<2: continue
            a=sum(x in oo for x in w); n=sum(x in nn for x in w)
            inside= y0>=ct-3 and y1<=cb+3
            if a>=2 and a>=2*n and not inside: cut.append((round(y0),t))
            if n>=2 and n>=2*a and inside: extra.append((round(y0),t))
        if cut: out.append((stem,k,(round(ct),round(cb)),cut,extra))
        if cut and show: print(pre,stem,k,'crop',(round(ct),round(cb)),'CUT',len(cut),[ (y,t[:28]) for y,t in cut[:3]],'| extra',len(extra))
    return out
if __name__=='__main__':
    for pre in sys.argv[1:]: print(pre,'cut pages',len(run(pre)))
