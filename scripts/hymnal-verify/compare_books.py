"""Compare each hymnal's lyrics with the OCR of its own sheet images.

precision = share of our words (4+ letters) found in the sheet OCR  -> low: our text is not what is printed
recall    = share of the sheet's dictionary words found in our text -> low: printed words we lack
Words are compared on letters only, with syllable hyphens removed, against the OCR as one string, so
glued OCR words still match. Author/composer/tune names and credit words are ignored for recall.
usage: python compare_books.py hymnal [hymnal...]   -> cmp_<hymnal>.json + flagged list
"""
import glob, json, os, re, sys, unicodedata
from wordfreq import zipf_frequency as z
sys.stdout.reconfigure(encoding='utf-8')
WEB = 'C:/Users/Dustina/Websites/church-directory/public'
L = lambda t: re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode().lower())
CREDIT = set('major minor copyright company publishing music words text tune harm arr alt public domain used permission '
             'reserved rights trinity hymnal psalter psalm hymn meter refrain amen chorus unison harmony descant '
             'verse stanza copyrighted license licensed administered admin international ccli press publications'.split())

for f in sys.argv[1:]:
    hs = json.load(open(f'{WEB}/hymnal-data/{f}.json', encoding='utf-8'))['hymns']
    names = set()
    for h in hs:
        for k in ('author', 'composer', 'tune'):
            names |= {w.lower() for w in re.findall(r'[A-Za-z]+', str(h.get(k) or ''))}
    res = []
    for h in hs:
        u = h.get('sheetMusicUrl') or ''
        if not u.startswith('/'):
            res.append((h['number'], None, None, 0, 'no local sheet')); continue
        base = WEB + u
        imgs = [base] if u.endswith(('.png', '.jpg')) else sorted(glob.glob(glob.escape(base[:-4]) + '.[0-9]*.jpg'))
        toks, body = [], []
        for p in imgs:
            o = f'ocr/{f}/{os.path.basename(p)}.json'
            if os.path.exists(o):
                rows = sorted(json.load(open(o, encoding='utf-8')))
                top = max((y for y, x, t in rows), default=0) * 0.16
                toks += [t for y, x, t in rows]
                body += [t for y, x, t in rows if y > top and not re.search(r'[—–-]\s*[0-9]?\s*[A-Z][a-z]+\.? ?\d+:\d+', t)]
        if not toks:
            res.append((h['number'], None, None, 0, 'no ocr')); continue
        sheet = re.sub(r'(\w)\s*[-–]\s*(\w)', r'\1\2', ' '.join(toks))
        sl = L(sheet)
        ours = ' '.join(str(v.get('text') or '') for v in h.get('verses') or [])
        ol = L(ours)
        ow = [L(w) for w in re.findall(r"[A-Za-z'’]+", ours)]
        ow = [w for w in ow if len(w) >= 4]
        frags = {L(t) for t in toks}
        frags = {t for t in frags if len(t) >= 2}
        def found(w):
            if w in sl:
                return True
            # syllables OCR'd as separate tokens: the word is covered by 2+ fragments that occur on the sheet
            parts = [t for t in frags if t in w and len(t) >= 2]
            cov = set()
            for t in parts:
                i = w.find(t)
                while i >= 0:
                    cov |= set(range(i, i + len(t))); i = w.find(t, i + 1)
            return len(cov) >= len(w) - 1
        prec = sum(found(w) for w in ow) / max(1, len(ow)) if ow else None
        bsheet = re.sub(r'(\w)\s*[-–]\s*(\w)', r'\1\2', ' '.join(body))
        sw = [L(w) for w in re.findall(r"[A-Za-z'’]+", bsheet)]
        sw = [w for w in sw if len(w) >= 5 and z(w, 'en') >= 3.0 and w not in names and w not in CREDIT]
        rec = sum(w in ol for w in sw) / max(1, len(sw)) if sw else None
        miss = sorted({w for w in sw if w not in ol})
        res.append((h['number'], None if prec is None else round(prec, 2), None if rec is None else round(rec, 2), len(sw), ' '.join(miss[:12])))
    json.dump(res, open(f'cmp_{f}.json', 'w'), indent=0)
    ok = [r for r in res if r[1] is not None and r[1] >= 0.8 and (r[2] is None or r[2] >= 0.8 or r[3] < 8)]
    bad = [r for r in res if r not in ok]
    print(f'{f}: {len(ok)}/{len(res)} match their sheet ({100 * len(ok) / len(res):.0f}%); {len(bad)} flagged')
