"""Stanza-level check of a hymnal against the OCR of its own pages.
For each of our verses: align it against every reading of the page (stanzas.py) and keep the best.
  diffs   = the page shows real words where we have different/none (needs a look)
  unseen  = our words the OCR did not read (not contradicted, just not seen)
  missing = printed text (8+ real words in a row) that none of our verses accounts for
usage: python verify_stanzas.py <hymnal> [numbers...]  -> vs_<hymnal>.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding='utf-8')
from wordfreq import zipf_frequency as z
from stanzas import candidates, align, _n
WEB = 'C:/Users/Dustina/Websites/church-directory/public'
CREDIT = set('words music tune text arranged arr harmonized harm alt altered copyright public domain used permission '
             'reserved rights psalm psalter hymnal trinity meter refrain amen'.split())

def imgs(book, h):
    u = h.get('sheetMusicUrl') or ''
    if not u.startswith('/'):
        return []
    base = WEB + u
    ps = [base] if u.endswith(('.png', '.jpg')) else sorted(glob.glob(glob.escape(base[:-4]) + '.[0-9]*.jpg'))
    return [o for o in (f'ocr/{book}/{os.path.basename(p)}.json' for p in ps) if os.path.exists(o)]

def realword(t):
    return len(t) >= 3 and z(t, 'en') >= 3.0

def check(book, h, names=frozenset(), neighbours=()):
    paths = imgs(book, h)
    if not paths:
        return None
    C = candidates(paths)
    if not C:
        return None
    joined = [''.join(_n(t) for t, _ in c) for c in C]
    res = {'verses': [], 'missing': []}
    covered = set()
    for v in h.get('verses') or []:
        ow = str(v.get('text') or '').split()
        on = [w for w in (_n(x) for x in ow) if len(w) >= 3]
        if not on:
            continue
        sc = [sum(w in j for w in on) / len(on) for j in joined]
        top = sorted(range(len(C)), key=lambda i: -sc[i])[:4]
        best = None
        for i in top:
            cost, gaps, matched = align(ow, C[i])
            if best is None or cost < best[0]:
                best = (cost, gaps, matched, i)
        cost, gaps, matched, i = best
        for i2 in sorted(range(len(C)), key=lambda i: -sc[i])[:6]:
            if sc[i2] >= 0.5:
                covered |= align(ow, C[i2])[2]
        diffs = [(o, p) for o, p in gaps if any(realword(t) for t in p) and ''.join(o) != ''.join(p)]
        unseen = sum(len(o) for o, p in gaps if not any(realword(t) for t in p))
        res['verses'].append({'cand': i, 'diffs': diffs, 'unseen': unseen, 'words': len(ow)})
    for nv in neighbours:  # a page shared with the hymn before/after: its words are not "missing" from this one
        ow = str(nv.get('text') or '').split()
        on = [w for w in (_n(x) for x in ow) if len(w) >= 3]
        if not on:
            continue
        sc = [sum(w in j for w in on) / len(on) for j in joined]
        for i2 in sorted(range(len(C)), key=lambda i: -sc[i])[:6]:
            if sc[i2] >= 0.5:
                covered |= align(ow, C[i2])[2]
    # printed stanzas nobody accounts for: each reading, also cut at stanza numbers ("4."), with 8+ real words
    # and under half of them covered by our verses' alignments
    pieces = []
    for c in C:
        cur = []
        for t, tid in c:
            if re.fullmatch(r'\d{1,2}\.\S*', t) and cur:
                pieces.append(cur); cur = []
            cur.append((t, tid))
        pieces.append(cur)
        pieces.append(c)
    reported = set()
    for pc in pieces:
        rw = [(t, tid) for t, tid in pc if realword(_n(t)) and _n(t) not in names and _n(t) not in CREDIT]
        if len(rw) < 8 or re.search(r'[1-3]?\s?[A-Z][a-z]{1,6}\.\s?\d+:\d+', ' '.join(t for t, _ in pc)):
            continue
        cov = sum(tid in covered for t, tid in rw) / len(rw)
        ids = {tid for t, tid in rw}
        if cov < 0.5 and len(ids & reported) < len(ids) / 2:
            res['missing'].append(' '.join(t for t, _ in pc)[:200]); reported |= ids
    return res

def main():
    book = sys.argv[1]; only = set(sys.argv[2:])
    H = json.load(open(f'{WEB}/hymnal-data/{book}.json', encoding='utf-8'))['hymns']
    names = set()
    for h in H:
        for k in ('author', 'composer', 'tune', 'title'):
            names |= {_n(w) for w in re.findall(r'[A-Za-z]+', str(h.get(k) or ''))} if k != 'title' else set()
    out = {}
    for ix, h in enumerate(H):
        if only and h['number'] not in only:
            continue
        nb = [v for j in (ix - 1, ix + 1) if 0 <= j < len(H) for v in (H[j].get('verses') or [])]
        r = check(book, h, frozenset(names), nb)
        if r:
            out[h['number']] = r
    json.dump(out, open(f'vs_{book}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    nd = sum(1 for r in out.values() if any(v['diffs'] for v in r['verses']))
    nm = sum(1 for r in out.values() if r['missing'])
    clean = sum(1 for r in out.values() if not r['missing'] and not any(v['diffs'] for v in r['verses']))
    print(f'{book}: {len(out)} checked; {clean} clean; {nd} with word differences; {nm} with printed text we lack')

if __name__ == '__main__':
    main()
