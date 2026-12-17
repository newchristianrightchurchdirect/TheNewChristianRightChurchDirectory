"""Health check for every hymnal JSON: what is broken, per hymnal, per entry.

Checks (each entry can trip several):
  empty        no lyric text (HoG readings included)
  garble       share of tokens that are not words (wordfreq + Bible/hymn corpus) >= 6%, or >= 3 such tokens
  badchar      U+FFFD, mojibake (Ã, â€), PDF "(cid:N)" codes, control characters, private-use glyphs
  runon        glued words a splitter can split into common words ("nightandday", "Piercemy")
  dupverse     two consecutive stanzas with identical text
  heading      first "verse" is only the title / a "From Psalm N" heading
  badtitle     title has glued or non-word tokens
  media        a local sheet or audio URL whose file is missing on disk
  reading      (HoG) a scripture reading whose text is not the ESV text of its reference
Writes data/hymnal-health.json and prints a summary. Run after every fix to verify.
usage: python scripts/hymnal-health.py [--list CHECK] [--hymnal NAME]
"""
import collections, json, os, re, sys, unicodedata
from wordfreq import zipf_frequency as zipf

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HD = os.path.join(ROOT, 'public', 'hymnal-data')
PUB = os.path.join(ROOT, 'public')
HYMNALS = ['book_of_psalms_for_worship', 'cantus_christi', 'hymns_of_grace', 'sacred_harp_1991', 'trinity_hymnal_1961',
           'trinity_hymnal_1990', 'trinity_hymnal_baptist', 'trinity_psalter_hymnal']
WORD = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)*")
BADCHAR = re.compile(r'�|Ã.|â€|\(cid:\d+\)|[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]|[-]')


def load(f):
    return json.load(open(os.path.join(HD, f + '.json'), encoding='utf-8'))


# vocabulary: the Bibles only (hymn files may hold the very garbage we are looking for)
CORPUS = collections.Counter()
for b in ('bible_kjv', 'bible_esv', 'bible_nkjv', 'bible_lsb', 'bible_gnv'):
    for bk in load(b)['books']:
        for ch in bk['chapters']:
            for v in ch['verses']:
                CORPUS.update(w.lower().replace('’', "'") for w in WORD.findall(v['text']))
ESV = {bk['name']: {c['number']: {v['number']: v['text'] for v in c['verses']} for c in bk['chapters']} for bk in load('bible_esv')['books']}


def is_word(t):
    n = t.lower().replace('’', "'")
    if CORPUS[n] >= 2 or zipf(n, 'en') >= 1.0:
        return True
    if "'" in n:  # elisions: heav'n, ev'ry, o'er, th'eternal
        return all(len(p) <= 2 or CORPUS[p] >= 2 or zipf(p, 'en') >= 1.0 for p in n.split("'"))
    if re.search(r'(eth|est|edst|st)$', n) and len(n) > 4:  # archaic verb forms
        return True
    return len(n) <= 2


SHORT = {'a', 'i', 'o', 'oh', 'be', 'by', 'do', 'go', 'he', 'if', 'in', 'is', 'it', 'me', 'my', 'no', 'of', 'on', 'or',
         'so', 'to', 'up', 'us', 'we', 'ye', 'lo', 'as', 'at', 'an', 'am'}


def seg_ok(w):
    lw = w.lower()
    if len(lw) <= 2:
        return lw in SHORT
    if len(lw) == 3:
        return zipf(lw, 'en') >= 4.0
    return zipf(lw, 'en') >= (2.5 if len(lw) >= 6 else 3.3)


GLUE = {'for', 'the', 'my', 'your', 'his', 'her', 'he', 'with', 'when', 'we', 'you', 'and', 'of', 'to', 'in', 'is',
        'as', 'if', 'shall', 'will', 'thy', 'thee', 'our', 'all', 'from', 'be', 'that', 'which', 'who', 'are', 'not'}


def runon(tok):
    """True for glued words: camelCase inside a word ("MostHoly"), or a common function word glued to
    another word ("forrighteousness", "hegroaned"). Elisions (o'erflow) and real old compounds
    (fadeless, upborne, outpoured) are words, not run-ons."""
    if "'" in tok or '’' in tok or len(tok) < 6 or is_word(tok) or tok.lower() in ('besprinkled', 'indwells'):
        return False
    if re.search(r'[a-z][A-Z]', tok):
        return True
    low = tok.lower()
    n, best = len(low), {0: []}
    for j in range(1, n + 1):
        for i in range(max(0, j - 15), j):
            if i in best and seg_ok(low[i:j]):
                cand = best[i] + [low[i:j]]
                if j not in best or len(cand) < len(best[j]):
                    best[j] = cand
    parts = best.get(n)
    return bool(parts) and 2 <= len(parts) <= 4 and (parts[0] in GLUE or parts[-1] in GLUE)


# Checked by eye 2026-12-03 and correct as printed: (hymnal, number, check) -> why
KNOWN_OK = {
    ('book_of_psalms_for_worship', '117C', 'garble'): 'Spanish stanza (Alabad a Jehová)',
    ('hymns_of_grace', '71', 'garble'): 'German stanza',
    ('cantus_christi', 'S59', 'garble'): 'chant pointing marks "/" and "*" split words on purpose',
    ('cantus_christi', '409', 'garble'): '"Abrah\'m" as printed',
    ('trinity_psalter_hymnal', '43B', 'garble'): '"disquiets" is a word',
    ('trinity_psalter_hymnal', '334', 'garble'): 'Gerasene, Jerus\'lem, Encrowned are as printed',
    ('trinity_psalter_hymnal', '423', 'garble'): '"harvesttime" as printed',
    ('sacred_harp_1991', '538', 'garble'): '"halelujahs" as printed',
    ('cantus_christi', '262', 'dupverse'): 'Agnus Dei sung three times (third ends "Thy peace")',
    ('trinity_hymnal_1961', '252', 'heading'): 'verse 1 begins with the title words',
    ('trinity_hymnal_1990', '33', 'heading'): 'verse 1 begins with the title words',
    ('hymns_of_grace', '375', 'badtitle'): 'tune name BRANDENSTEIN in the title, as the book distinguishes settings',
}


def esv_text(ref):
    m = re.match(r'^((?:\d )?[A-Za-z ]+?) (\d.*)$', ref.strip())
    if not m:
        return None
    book = ESV.get({'Psalm': 'Psalms'}.get(m.group(1), m.group(1)))
    if not book:
        return None
    out, ch = [], None
    for seg in re.split(r'[,;]\s*', m.group(2)):
        if ':' in seg:
            c, vv = seg.split(':'); ch = int(c)
        else:
            vv = seg
        a, _, b = re.sub(r'[a-z]', '', vv).partition('-')
        for v in range(int(a), int(b or a) + 1):
            if ch in book and v in book[ch]:
                out.append(book[ch][v])
    return ' '.join(out)


def letters(t):
    return re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode().lower())


def local_missing(u):
    if not u or not u.startswith('/'):
        return False
    p = os.path.join(PUB, u.lstrip('/').replace('/', os.sep))
    return not (os.path.exists(p) and os.path.getsize(p) > 100)


def check(hymnal, h):
    flags = {}
    vs = h.get('verses') or []
    texts = [str(v.get('text') or '') for v in vs]
    full = '\n'.join(texts)
    if not full.strip():
        flags['empty'] = 'no text'
    else:
        toks = WORD.findall(full)
        bad = [t for t in toks if not is_word(t)]
        if toks and (len(bad) / len(toks) >= 0.06 or len(bad) >= 3):
            flags['garble'] = f'{len(bad)}/{len(toks)} non-words: ' + ' '.join(bad[:8])
        ro = [t for t in bad if runon(t)]
        if ro:
            flags['runon'] = ' '.join(ro[:8])
        if BADCHAR.search(full):
            flags['badchar'] = repr(BADCHAR.search(full).group(0))
        lic = re.search(r'(?i)media is licensed|licensed under|onelicense|ccli|all rights reserved|used by permission|©', full)
        if lic:
            flags['licence'] = full[lic.start():lic.start() + 50]  # licence notice pasted into the lyrics (fixed 2026-12-03)
        for va, vb in zip(vs, vs[1:]):
            a, b = str(va.get('text') or ''), str(vb.get('text') or '')
            if va.get('isChorus') or vb.get('isChorus'):
                continue  # a refrain may repeat a stanza's words (TH 696 "I've Found the Pearl")
            if a.strip() and a.strip() == b.strip():
                flags['dupverse'] = a.strip()[:50]
                break
        if len(texts) > 1:
            first = texts[0].strip().split('\n')[0]
            if len(texts[0]) < 90 and len(texts[0].strip().split('\n')) <= 3 and not re.search(r'[,;:.!?]$', first) and (
                    letters(first) == letters(h.get('title', '')) or re.match(r'(?i)^(from )?psalm \d', first)):
                flags['heading'] = first[:60]
    tbad = [t for t in WORD.findall(h.get('title', '')) if not is_word(t)]
    if tbad:
        flags['badtitle'] = ' '.join(tbad)
    miss = [k for k in ('sheetMusicUrl', 'audioUrl') if local_missing(h.get(k))]
    if miss:
        flags['media'] = ', '.join(miss)
    if hymnal == 'hymns_of_grace' and h.get('scriptureReference') and full.strip():
        want = esv_text(h['scriptureReference'])
        if want:
            got = re.sub(r'(?m)^\s*(\d+:)?\d+\.\s*', '', full)
            a, b = letters(got), letters(want)
            if not b or abs(len(a) - len(b)) / len(b) > 0.08 or a[:60] != b[:60]:
                flags['reading'] = f'not the ESV text ({len(a)} vs {len(b)} letters)'
    return flags


def main():
    only = sys.argv[sys.argv.index('--list') + 1] if '--list' in sys.argv else None
    hyms = [sys.argv[sys.argv.index('--hymnal') + 1]] if '--hymnal' in sys.argv else HYMNALS
    report, totals = {}, collections.Counter()
    print(f"{'hymnal':28} {'entries':>7}  " + '  '.join(f'{c:>8}' for c in
          ['empty', 'garble', 'badchar', 'runon', 'dupverse', 'heading', 'badtitle', 'media', 'reading']))
    for f in hyms:
        d = load(f)
        rows = {}
        c = collections.Counter()
        for h in d['hymns']:
            fl = {k: v for k, v in check(f, h).items() if (f, h['number'], k) not in KNOWN_OK}
            if 'garble' in fl and all(re.search(r"['’]", t) or t.lower() in ('outpoured', 'christless', 'heavyladen')
                                      for t in fl['garble'].split(': ', 1)[1].split()):
                del fl['garble']  # only elisions (conqu'ring, forgiv'n) were "non-words"
            if 'badtitle' in fl and all(is_word(t) or "'" in t or '’' in t or t.lower() in ('fadeless', 'unresponding')
                                        for t in fl['badtitle'].split()):
                del fl['badtitle']
            if fl:
                rows[h['number']] = {'title': h.get('title', ''), **fl}
                c.update(fl.keys())
        report[f] = rows
        totals.update(c)
        print(f"{f:28} {len(d['hymns']):>7}  " + '  '.join(f'{c[k]:>8}' for k in
              ['empty', 'garble', 'badchar', 'runon', 'dupverse', 'heading', 'badtitle', 'media', 'reading']))
        if only:
            for n, r in rows.items():
                if only in r:
                    print(f'    #{n:>8} {r["title"][:40]:40} | {r[only]}')
    os.makedirs(os.path.join(ROOT, 'data'), exist_ok=True)
    json.dump(report, open(os.path.join(ROOT, 'data', 'hymnal-health.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('TOTAL', dict(totals))


if __name__ == '__main__':
    main()
