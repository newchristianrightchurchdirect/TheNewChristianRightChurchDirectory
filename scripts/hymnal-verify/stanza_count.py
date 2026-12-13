"""Highest stanza number printed on each hymn's page(s) (from OCR in ocr/<book>/) vs our stanza count.
usage (in the work dir): python stanza_count.py <book>  -> count_<book>.json [[number, page_max, ours], ...]
"""
import glob, json, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
WEB = 'C:/Users/Dustina/Websites/church-directory/public'


def page_max(book, h):
    u = h.get('sheetMusicUrl') or ''
    if not u.startswith('/'):
        return None
    base = WEB + u
    imgs = [base] if u.endswith(('.png', '.jpg')) else sorted(glob.glob(glob.escape(base[:-4]) + '.[0-9]*.jpg'))
    nums, seen = set(), False
    for p in imgs:
        for d in ('ocr', 'ocr2'):
            o = f'{d}/{book}/{os.path.basename(p)}.json'
            if not os.path.exists(o):
                continue
            seen = True
            toks = json.load(open(o, encoding='utf-8'))
            H = max((y for y, x, t in toks), default=1)
            for y, x, t in toks:
                if y < H * 0.12:
                    continue
                m = re.match(r'^\s*([1-9]|1[0-9])\s*[.,]\s*\S', t) or re.fullmatch(r'\s*([1-9]|1[0-9])\s*\.', t)
                if m:
                    nums.add(int(m.group(1)))
    if not seen:
        return None
    k = 0
    while k + 1 in nums:
        k += 1
    return k


if __name__ == '__main__':
    book = sys.argv[1]
    H = json.load(open(f'{WEB}/hymnal-data/{book}.json', encoding='utf-8'))['hymns']
    out = [(h['number'], page_max(book, h), sum(1 for v in h['verses'] if not v.get('isChorus'))) for h in H]
    json.dump(out, open(f'count_{book}.json', 'w'), indent=0)
    short = [o for o in out if o[1] and o[1] > o[2]]
    print(book, len(out), 'hymns;', len(short), 'have fewer stanzas than the page numbers')
