"""Repair Cantus Christi lyrics in public/hymnal-data/cantus_christi.json.

Three kinds of damage from the original flat text dump of the christkirk PDFs:
  1. heading verse  - verse 1 was the song's heading ("As the Hart, about to Falter / From Psalm 42")
  2. lost quotes    - curly quotes/apostrophes became U+FFFD ("Salem�s", "�Why")
  3. run-on words   - syllables glued together ("nightandday", "Piercemy", "matchless,godlike")
and a 4th, worse one in ~19 songs: stanza lines read in the wrong order. Those are rebuilt
from the PDF text layer (extract_cc.py) where the result was checked by eye (FROM_PDF), and
transcribed by hand from the sheet (MANUAL in cc_manual.py) where the layout defeats extraction.

usage: python scripts/cantus-christi-repair/fix_cc.py [--dry] [--show N ...]
"""
import collections, json, math, os, re, sys, time
from wordfreq import zipf_frequency as zipf
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
HD = os.path.join(ROOT, 'public', 'hymnal-data')
DATA = os.path.join(HD, 'cantus_christi.json')

# Scrambled songs whose PDF extraction reads correctly (checked against the sheet text).
FROM_PDF = ['83', '235', '407', '241b', '252', '306a', '575', 'Handouta', 'From #640']

# ---------------------------------------------------------------- vocabulary
WORD = re.compile(r"[A-Za-z]+(?:['’][A-Za-z]+)*")


def vocab():
    c = collections.Counter()
    for f in os.listdir(HD):
        if not f.endswith('.json') or f.startswith('cantus') or f == 'confessions.json':
            continue
        d = json.load(open(os.path.join(HD, f), encoding='utf-8'))
        if f.startswith('bible_'):
            for b in d['books']:
                for ch in b['chapters']:
                    for v in ch['verses']:
                        c.update(w.lower() for w in WORD.findall(v['text']))
        else:
            for h in d.get('hymns', []):
                for v in h.get('verses') or []:
                    c.update(w.lower() for w in WORD.findall(str(v.get('text', ''))))
    for w in ('o', 'a', 'i', 'ere', 'thee', 'thou', 'thy', 'hallelujah', 'alleluia'):
        c[w] += 50
    return c


V = None


def logp(w):
    n = V.get(w.lower(), 0)
    return math.log((n + 0.01) / TOTAL)


SHORT = {'a', 'i', 'o', 'oh', 'be', 'by', 'do', 'go', 'he', 'if', 'in', 'is', 'it', 'me', 'my',
         'no', 'of', 'on', 'or', 'so', 'to', 'up', 'us', 'we', 'ye', 'lo', 'as', 'at', 'an', 'am'}


KEEP = {'revrent', 'chariotry', 'lightsome', 'quenchless', 'outstretch', 'outpass', 'dovelike',
        'afeeding', 'forthtell', 'unknit', 'heav’n'}
# hand-checked replacements the splitter can't make
FORCE = {'forgaveyou': 'forgave you', 'prosperourways': 'prosper our ways', '(cid:6)hrist': 'Christ',
         'onyour': 'on your', 'ofthosewhohateMe': 'of those who hate Me', 'ayeUHHpp!': 'aye!'}


def known(w):
    lw = w.lower()
    if lw in KEEP:
        return True
    if V.get(lw, 0) >= 2 or zipf(lw, 'en') >= 1.0:
        return True
    # archaic verb forms (spreadst, wieldest, gloweth) and word fragments split across a line
    return re.search(r'(eth|est|edst|st)$', lw) is not None or len(lw) <= 4


def seg_ok(w):
    lw = w.lower()
    if len(lw) <= 2:
        return lw in SHORT
    if len(lw) == 3:
        return zipf(lw, 'en') >= 4.0 or V.get(lw, 0) >= 200
    if len(lw) >= 6:
        return zipf(lw, 'en') >= 2.5 or V.get(lw, 0) >= 5
    return zipf(lw, 'en') >= 3.3 or V.get(lw, 0) >= 20


def split_runon(tok):
    """Best split of an unknown token into 2-4 common words (wordfreq + Bible/hymn corpus), or None."""
    if len(tok) < 4 or known(tok):
        return None
    n = len(tok)
    best = {0: (0.0, [])}
    for j in range(1, n + 1):
        for i in range(max(0, j - 15), j):
            if i not in best:
                continue
            w = tok[i:j]
            if not seg_ok(w):
                continue
            sc = best[i][0] + max(zipf(w.lower(), 'en'), 2.0) - 9.0  # log10 word probability
            if j not in best or sc > best[j][0]:
                best[j] = (sc, best[i][1] + [w])
    if n not in best or len(best[n][1]) > 4:
        return None
    parts = best[n][1]
    if parts[0].lower() == 'a' and len(parts) == 2:  # aglow, avowed, afeeding: archaic a- words
        return None
    return parts


def fix_runons(text, log):
    def one(m):
        tok = m.group(0)
        # comma/period glued to the next word: "matchless,godlike" -> split, then fix each piece
        if re.search(r'[a-z][,;:.!?][A-Za-z]', tok):
            pieces = re.sub(r'([a-z][,;:.!?])([A-Za-z])', r'\1 \2', tok).split(' ')
            sub = []
            new = ' '.join(fix_runons(p, sub) for p in pieces)
            log.append((tok, new))
            return new
        core = re.match(r"^([A-Za-z’']+)(.*)$", tok)
        if not core:
            return tok
        w, tail = core.groups()
        parts = None
        if re.search(r'[a-z][A-Z]', w) and w not in ('McCheyne',):
            parts = re.sub(r'([a-z])([A-Z])', r'\1 \2', w).split()
            if not all(V.get(p.lower(), 0) >= 2 for p in parts):
                parts = None
        if parts is None and "’" not in w and "'" not in w:
            parts = split_runon(w)
        if not parts:
            return tok
        new = ' '.join(parts) + tail
        log.append((tok, new))
        return new
    return re.sub(r'\S+', one, text)


# ---------------------------------------------------------------- quotes
def fix_fffd(text):
    s = text.replace('', '’')
    s = re.sub(r'(?<=[A-Za-z])�(?=[A-Za-z])', '’', s)                    # Salem’s, pray’r
    s = re.sub(r'�(?=(?:tis|twas|neath|mid|gainst|twixt|er)\b)', '’', s, flags=re.I)
    s = re.sub(r'(?:(?<=^)|(?<=[\s(—-]))�(?=\S)', '“', s)                 # opening
    s = re.sub(r'(?<=\S)�', '”', s)                                          # closing
    s = s.replace('�', '’')
    # a closing ” with no opening “ in the stanza was an apostrophe (brethren’ etc.)
    if s.count('”') > s.count('“'):
        s = re.sub(r'(?<=[sS])”(?=[\s,;.])', '’', s)
    return s


def norm_letters(t):
    return re.sub(r'[^a-z]', '', t.lower())


def is_heading(v, h, nxt):
    """Verse 1 is really the printed heading: short, unpunctuated, and the title or the next verse's start."""
    t = v['text'].strip()
    lines = t.split(chr(10))
    first = lines[0].strip()
    if not nxt or len(lines) > 3 or len(t) > 90 or re.search(r'[,;:.!?]$', first):
        return False
    a, b = norm_letters(first), norm_letters(h['title'])
    c = norm_letters(nxt['text'])[:len(a)]
    return bool(a) and (a == b or a == c)


def main():
    global V, TOTAL
    V = vocab()
    TOTAL = sum(V.values())
    dry = '--dry' in sys.argv
    show = sys.argv[sys.argv.index('--show') + 1:] if '--show' in sys.argv else []
    d = json.load(open(DATA, encoding='utf-8'))
    ext = json.load(open(os.path.join(HERE, 'extracted.json'), encoding='utf-8'))
    manual = {}
    mp = os.path.join(HERE, 'cc_manual.py')
    if os.path.exists(mp):
        ns = {}
        exec(open(mp, encoding='utf-8').read(), ns)
        manual = ns['MANUAL']
    stats = collections.Counter()
    runlog = []
    for h in d['hymns']:
        n = h['number']
        vs = h.get('verses') or []
        before = json.dumps(vs, ensure_ascii=False)
        src = None
        if n in manual:
            vs = [dict(v) for v in manual[n]]
            src = 'manual'
        elif n in FROM_PDF:
            vs = [dict(v) for v in ext[n]['verses']]
            src = 'pdf'
        elif len(vs) > 1 and is_heading(vs[0], h, vs[1]):
            print('heading removed:', n, repr(vs[0]['text'][:70]), '| next:', repr(vs[1]['text'][:40]))
            vs = vs[1:]
            stats['heading removed'] += 1
        new = []
        for v in vs:
            t = str(v.get('text', ''))
            t2 = fix_fffd(t)
            if t2 != t:
                stats['fffd'] += 1
            log = []
            for a_, b_ in FORCE.items():
                if a_ in t2:
                    t2 = t2.replace(a_, b_)
                    log.append((a_, b_))
            t3 = fix_runons(t2, log) if src != 'manual' else t2
            t3 = re.sub(r'\b(LORD|GOD) (?=[,;:.!?])', r'\1', t3)   # small-caps "LORD !"
            t3 = re.sub(r'(\w) - ’', r'\1’', t3)                    # "ev - ’ry"
            t3 = t3.replace('Saba\noth ', 'Sabaoth\n')
            if log:
                stats['run-on words'] += len(log)
                runlog += [(n, a, b) for a, b in log]
            new.append({'number': len(new) + 1, 'isChorus': bool(v.get('isChorus')), 'text': t3.strip()})
        old_vs = h.get('verses') or []
        if not src and len(old_vs) == len(new) and all(a.get('text') == b['text'] for a, b in zip(old_vs, new)):
            continue  # text untouched: leave the entry exactly as it was
        # number stanzas, not the chorus
        k = 0
        for v in new:
            if v['isChorus']:
                v['number'] = ''
            else:
                k += 1
                v['number'] = k
        if src:
            stats[src] += 1
        if json.dumps(new, ensure_ascii=False) != before:
            stats['hymns changed'] += 1
            h['verses'] = new
            if new and not h.get('firstLine', '').strip():
                pass
        if n in show:
            print('=====', n, h['title'])
            for v in new:
                print(' [C]' if v['isChorus'] else f" {v['number']}.", v['text'].replace('\n', ' / '))
    print(dict(stats))
    if '--runons' in sys.argv:
        for n, a, b in runlog:
            print(f'{n:>8}  {a!r:32} -> {b!r}')
    if dry:
        return
    open(f'{DATA}.bak-ccfix-{int(time.time())}', 'wb').write(open(DATA, 'rb').read())
    tmp = DATA + '.tmp'
    json.dump(d, open(tmp, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, separators=(',', ':'))
    json.load(open(tmp, encoding='utf-8'))
    os.replace(tmp, DATA)
    print('written')


if __name__ == '__main__':
    main()
