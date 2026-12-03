"""Compare extracted.json against the current lyrics: which re-extractions are safe to apply.

Safe = the extraction is readable English, every stanza is present, and its words are the
same words the current (scrambled) text already holds: >=97% of extracted words occur in the
current text (letters only, run-ons included) and the letter totals agree within 12%.
"""
import collections, json, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
d = json.load(open(os.path.join(ROOT, 'public', 'hymnal-data', 'cantus_christi.json'), encoding='utf-8'))
r = json.load(open(os.path.join(HERE, 'extracted.json'), encoding='utf-8'))

def letters(t):
    return re.sub(r'[^a-z]', '', t.lower())

res = {}
for h in d['hymns']:
    n = h['number']; x = r.get(n, {})
    vs = h.get('verses') or []
    title = letters(h['title'])
    old_vs = [v for v in vs if not (letters(v['text']).startswith(title[:12]) and len(v['text']) < 90)] or vs
    old = letters(' '.join(v['text'] for v in old_vs))
    new_t = ' '.join(v['text'] for v in x.get('verses', []))
    new = letters(new_t)
    words = [letters(w) for w in new_t.split()]
    words = [w for w in words if w]
    asc = sum(c.isascii() for c in new_t) / max(1, len(new_t))
    hit = sum(w in old for w in words) / max(1, len(words))
    ratio = len(new) / max(1, len(old))
    ok = bool(words) and asc > 0.97 and hit >= 0.97 and 0.88 <= ratio <= 1.12 and not x.get('issues')
    res[n] = dict(ok=ok, asc=round(asc, 2), hit=round(hit, 3), ratio=round(ratio, 2), issues=x.get('issues'))
json.dump(res, open(os.path.join(HERE, 'compare.json'), 'w'), indent=0)
c = collections.Counter('ok' if v['ok'] else ('garbled' if v['asc'] <= 0.97 else 'mismatch') for v in res.values())
print(c)
