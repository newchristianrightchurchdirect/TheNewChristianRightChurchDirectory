"""Word-level check of our lyrics against the OCR of the hymn's own sheet, both directions, down to 3-letter words.

ours  = words in our text that the sheet OCR does not contain (fuzzy: one OCR slip is forgiven for 6+ letters)
page  = common words on the sheet body that our text does not contain
A hymn with both is the signature of altered wording or a swapped text; page-only is the signature of a missing stanza.
usage: python strict_words.py <hymnal>...   -> strict_<hymnal>.json, ranked list
"""
import glob, json, os, re, sys, unicodedata
from wordfreq import zipf_frequency as z
WEB = '/home/dustin/Websites/church-directory/public'
L = lambda t: re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', t.replace('’', "'")).encode('ascii', 'ignore').decode().lower())
SKIP = set('major minor copyright company publishing music words text tune harm arr alt public domain used permission reserved rights trinity '
           'hymnal psalter psalm hymn meter refrain amen chorus unison harmony capo descant verse stanza trans from the and renewal based cento '
           'anon mod attr cent melody traditional book church press inc adapted composite'.split())
def near(w, words):
    """w equals some word with one letter changed, dropped or added"""
    for s in words:
        if abs(len(s) - len(w)) > 1: continue
        i = 0
        while i < min(len(s), len(w)) and s[i] == w[i]: i += 1
        if w[i + 1:] == s[i + 1:] or w[i:] == s[i + 1:] or w[i + 1:] == s[i:]: return True
    return False
for f in sys.argv[1:]:
    hs = json.load(open(f'{WEB}/hymnal-data/{f}.json'))['hymns']
    res = []
    for h in hs:
        u = h.get('sheetMusicUrl') or ''
        if not u.startswith('/'): continue
        base = WEB + u
        imgs = [base] if u.endswith(('.png', '.jpg')) else sorted(glob.glob(glob.escape(base[:-4]) + '.[0-9]*.jpg'))
        lines, body = [], []
        for p in imgs:
            o = f'ocr/{f}/{os.path.basename(p)}.json'
            if not os.path.exists(o): continue
            rows = sorted(json.load(open(o))); hi = max((y for y, x, t in rows), default=0)
            lines += [t for y, x, t in rows]
            body += [t for y, x, t in rows if hi * .16 < y < hi * .93 and not re.search(r'\d+:\d+|©|\b1[5-9]\d\d\b', t)]
        if not lines: continue
        j = lambda ts: re.sub(r"(\w)\s*[-–]+\s*('?\w)", r'\1\2', ' '.join(ts))
        rows3 = [t for p in imgs for o in [f'ocr3/{f}/{os.path.basename(p)}.json'] if os.path.exists(o) for y, t in json.load(open(o))]
        sheet3 = L(''.join(rows3))      # second engine, whole rows: words are glued but complete
        sheet = L(j(lines)) + '|' + sheet3; toks = {L(t) for t in re.findall(r"[A-Za-z'’]+", j(lines))} | {L(t) for t in lines}
        ours = ' '.join(str(v.get('text') or '') for v in h['verses']).replace('[Refrain]', ' '); ol = L(ours)
        ow = {L(w) for w in re.findall(r"[A-Za-z'’]+", ours)}
        frag = {t for t in toks if len(t) > 1}
        def cov(w):
            c = set()
            for t in frag:
                i = w.find(t)
                while i >= 0: c |= set(range(i, i + len(t))); i = w.find(t, i + 1)
            return len(c) >= len(w) - (2 if len(w) >= 6 else 1 if len(w) >= 4 else 0)   # a lone 'a-' or lost letter is OCR
        a = sorted(w for w in ow if len(w) >= 3 and w not in sheet and not cov(w) and not (len(w) >= 5 and near(w, toks)))
        bw = {L(w) for w in re.findall(r"[A-Za-z'’]+", j(body))}
        b = sorted(w for w in bw if len(w) >= 4 and (not rows3 or w in sheet3) and z(w, 'en') >= 3.3 and w not in SKIP and w not in ol and not (len(w) >= 6 and near(w, ow)))
        if rows3:     # a word split over two lyric rows, or one letter misread, is not a difference
            def slip(w):
                return len(w) >= 4 and any(re.search(re.escape(w[:i]) + '.{0,2}' + re.escape(w[i + 1:]), sheet3) for i in range(len(w)))
            def split(w):
                return len(w) >= 5 and any(w[:i] in sheet3 and w[i:] in sheet3 for i in range(2, len(w) - 1))
            a = [w for w in a if not slip(w) and not split(w)]
        res.append((h['number'], len(a), len(b), a, b, bool(rows3)))
    json.dump(res, open(f'strict_{f}.json', 'w'))
    both = [r for r in res if r[1] and r[2]]
    print(f'{f}: {len(res)} compared; {sum(not r[1] and not r[2] for r in res)} clean; {len(both)} both; {sum(r[1]>=3 or r[2]>=5 for r in res)} with 3+ ours or 5+ page')
