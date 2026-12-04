"""Restore TH1990 stanzas the June PDF-OCR import dropped (usually the last one).

Source text: the same hymn in Trinity Hymnal Baptist Edition (built from the 1990 book).
A Baptist stanza is added only if, aligned against the 1990 page OCR, the page shows no different words
and at least 75% of its words are read on the page. Capitalisation of each matched word is copied from
the page (the 1990 book prints "his"/"him" for God; Baptist prints "His"); a trailing "Amen." is dropped.
usage: python th_fill2.py [--apply]   (writes th_fill2_report.json)
"""
import json, os, re, sys, time, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding='utf-8')
from stanzas import candidates, _n, _close
from verify_stanzas import imgs, realword
WEB = 'C:/Users/Dustina/Websites/church-directory/public'
P = f'{WEB}/hymnal-data/trinity_hymnal_1990.json'
T = lambda t: re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', re.sub(r'\(.*?\)', '', t or '')).encode('ascii', 'ignore').decode().lower())

def align_map(ours, cand):
    """Like stanzas.align, but returns per-our-word the page token text it matched (or None)."""
    O = [(k, _n(w)) for k, w in enumerate(ours)]
    O = [(k, w) for k, w in O if w]
    Pp = [(_n(t), t, tid) for t, tid in cand]
    Pp = [x for x in Pp if x[0]]
    n, m = len(O), len(Pp)
    INF = 1e18
    D = [[INF] * (m + 1) for _ in range(n + 1)]
    B = [[None] * (m + 1) for _ in range(n + 1)]
    for j in range(m + 1):
        D[0][j] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            c = D[i][j]
            if c >= INF:
                continue
            if i > 0 and j < m and c + 0.2 < D[i][j + 1]:
                D[i][j + 1] = c + 0.2; B[i][j + 1] = (i, j, 'p')
            if i < n and c + 1 < D[i + 1][j]:
                D[i + 1][j] = c + 1; B[i + 1][j] = (i, j, 'o')
            if i < n:
                for a in (1, 2, 3):
                    if i + a > n:
                        break
                    ow = ''.join(w for k, w in O[i:i + a])
                    s = ''
                    for k in range(1, 5):
                        if j + k > m:
                            break
                        s += Pp[j + k - 1][0]
                        if s == ow or (len(ow) >= 6 and _close(s, ow)):
                            cc = c + 0.01 * (a - 1) + 0.001 * (k - 1)
                            if cc < D[i + a][j + k]:
                                D[i + a][j + k] = cc; B[i + a][j + k] = (i, j, 'm')
                        if len(s) > len(ow) + 2:
                            break
    j = min(range(m + 1), key=lambda j: D[n][j])
    i = n; ops = []
    while i > 0 and B[i][j]:
        pi, pj, op = B[i][j]
        ops.append((op, O[pi:i], Pp[pj:j])); i, j = pi, pj
    ops.reverse()
    LAST.clear(); MT.clear()
    page_of = {}; diffs = []; unseen = 0; cur = [[], []]; nmatch = 0; midx = set()
    def flush():
        nonlocal unseen
        o, p = cur
        if o and any(realword(a) for a, b, _ in p) and ''.join(w for k, w in o) != ''.join(a for a, b, _ in p):
            diffs.append(([w for k, w in o], [b for a, b, _ in p]))
        elif o:
            unseen += len(o)
    for op, o, p in ops:
        if op == 'm':
            flush(); cur = [[], []]; nmatch += len(o); midx |= {k for k, w in o}
            if len(o) == 1:
                page_of[o[0][0]] = p[0][1] if len(p) == 1 else ('~' + p[0][1])  # ~ = first syllable only
                LAST[o[0][0]] = p[-1][1]
            MT.update(x[2] for x in p)
        else:
            cur[0] += o; cur[1] += p
    flush()
    return -nmatch, diffs, len(O) - nmatch, page_of, midx

PROPER = {'god', 'lord', 'christ', 'jesus', 'father', 'son', 'spirit', 'ghost', 'i', 'o', 'savior', 'saviour', 'king',
          'zion', 'israel', 'jehovah', 'jerusalem', 'lamb', 'redeemer', 'lord’s', "lord's", 'god’s', "god's", 'christ’s', "christ's",
          'immanuel', 'emmanuel', 'alleluia', 'hallelujah', 'hosanna', 'amen', 'bethlehem', 'calvary', 'jordan',
          'trinity', 'jacob', 'abraham', 'david', 'satan'}
ARCH = {'thy', 'thee', 'thou', 'thine', 'thyself', 'doth', 'hath', 'art', 'ye', 'dost', 'hast', 'shalt', 'wilt', 'didst'}
PRON = {'name', 'his', 'him', 'he', 'thy', 'thee', 'thou', 'thine', 'himself', 'thyself', 'your', 'you', 'yours'}
SPELL = []
OCR_STYLE = False  # OCR case/punctuation proved unreliable (1x: ; vs ,  2x: invented periods); a person checks them
MT = set()   # page token ids matched by the last align_map call
LAST = {}   # our word index -> the page token its match ends on (carries the punctuation)
PUNCT = {'confirmed': 0, 'unread': 0}

def recase(text, best_cand, num=''):
    """Make a Baptist-edition stanza read as the 1990 page prints it: the page's case (whole word, or first
    syllable) and the page's spelling where OCR read the whole word as a different dictionary word of
    near-identical spelling (Saviour/Savior); otherwise our TH1990 conventions (lower-case line starts that
    continue a sentence; lower-case pronouns for God)."""
    lines = text.split('\n')
    flat = [w for l in lines for w in l.split()]
    cost, diffs, unseen, page_of, midx = align_map(flat, best_cand)
    out, k = [], 0
    prev_end = True
    for li, l in enumerate(lines):
        ws = []
        for wi, w in enumerate(l.split()):
            pg = page_of.get(k)
            core = re.sub(r"[^A-Za-z’']", '', w)
            done = False
            if pg and core and OCR_STYLE:
                syl = pg.startswith('~')
                pcore = re.sub(r"[^A-Za-z’']", '', pg.lstrip('~'))
                if pcore and pcore[0].isalpha() and core.lower().startswith(pcore.lower()[:max(1, min(len(pcore), len(core)))]):
                    # OCR can't tell w/W, o/O, s/S, c/C, v/V, x/X, z/Z apart: take the page's case only for other letters
                    if pcore[0].lower() not in 'cosvwxz':
                        first = pcore[0].upper() if pcore[0].isupper() else pcore[0].lower()
                        if not (li == 0 and wi == 0):
                            w = w.replace(core, first + core[1:], 1)
                        done = True
                elif pcore and not syl and realword(_n(pcore)) and _n(pcore) != _n(core):
                    SPELL.append((num, core, pcore))  # page shows another dictionary word here: a person must look
            if not done and core:
                lc = core.lower()
                if wi == 0 and li > 0 and not prev_end and lc not in PROPER and core[0].isupper():
                    w = w.replace(core, core[0].lower() + core[1:], 1)
                elif wi > 0 and lc in PRON and core[0].isupper():
                    w = w.replace(core, core[0].lower() + core[1:], 1)
            # punctuation after the word: the page's, wherever the OCR read the end of the word
            if core and k in LAST and OCR_STYLE:
                lt = LAST[k].rstrip("\"”’'")
                mp = re.search(r'[,;:.!?]+$', lt)
                pm = mp.group(0)[0] if mp else ''   # OCR sometimes stacks marks ("tell;,"): the first is the printed one
                mo = re.search(r"[,;:.!?]+(?=[\"”’'—-]*$)", w)
                if mo:
                    w = w[:mo.start()] + pm + w[mo.end():]
                elif pm:
                    tail = re.search(r"[\"”’'—-]*$", w).group(0)
                    w = w[:len(w) - len(tail)] + pm + tail
                PUNCT['confirmed'] += 1
            elif core:
                PUNCT['unread'] += 1
            ws.append(w); k += 1
        out.append(' '.join(ws))
        prev_end = bool(re.search(r'[.!?]["”’]?$', l.strip()))
    return '\n'.join(out)

REVIEWED = FIXES = None
USED = set()

def main():
    global REVIEWED, FIXES
    if os.path.exists('review/corrections.json') and '--apply' in sys.argv:
        REVIEWED = {(a[0], a[2]) for a in json.load(open('review/reviewed_report.json', encoding='utf-8'))['added']}
        FIXES = {}
        for n, o, nw in json.load(open('review/corrections.json', encoding='utf-8'))['fixes']:
            FIXES.setdefault(n, []).append((o, nw))
    raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
    A = d['hymns']
    Bh = json.load(open(f'{WEB}/hymnal-data/trinity_hymnal_baptist.json', encoding='utf-8'))['hymns']
    byT, byF = {}, {}
    for h in Bh:
        byT.setdefault(T(h['title']), h)
        if h.get('verses'):
            byF.setdefault(T(str(h['verses'][0]['text']).split('\n')[0]), h)
    W = lambda t: {w for w in (_n(x) for x in t.split()) if len(w) >= 3}
    report = {'added': [], 'rejected': [], 'no_source': []}
    for h in A:
        b = byT.get(T(h['title'])) or (byF.get(T(str(h['verses'][0]['text']).split('\n')[0])) if h.get('verses') else None)
        if not b:
            report['no_source'].append(h['number']); continue
        ours = [W(str(v.get('text') or '')) for v in h['verses']]
        extra = []
        for bi, bv in enumerate(b['verses']):
            bw = W(str(bv['text']))
            if not bw or any(o and len(bw & o) / len(bw | o) >= 0.4 for o in ours):
                continue
            extra.append((bi, bv))
        if not extra:
            continue
        one = imgs('trinity_hymnal_1990', h)   # both OCR passes: each reads rows the other misses
        two = [p.replace('ocr/trinity_hymnal_1990/', 'ocr2/trinity_hymnal_1990/') for p in one]
        paths = [p for p in two if os.path.exists(p)] + one
        C = candidates(paths) if paths else []
        if not C:
            report['rejected'] += [(h['number'], 'no page OCR', str(bv['text'])[:40]) for bi, bv in extra]; continue
        joined = [''.join(_n(t) for t, _ in c) for c in C]
        new_verses = [dict(v) for v in h['verses']]
        for bi, bv in extra:
            text = re.sub(r'(\s*Amen\.?)+\s*$', '', str(bv['text']).strip())
            ws = text.split()
            on = [w for w in (_n(x) for x in ws) if len(w) >= 3]
            sc = [sum(w in j for w in on) / max(1, len(on)) for j in joined]
            best = None; allm = set(); alltid = set()
            for i in sorted(range(len(C)), key=lambda i: -sc[i])[:6]:
                r = align_map(ws, C[i]); allm |= r[4]
                if -r[0] >= 0.4 * len(ws):  # only readings that carry much of the stanza mark rows for review
                    alltid |= MT
                if best is None or (r[0], len(r[1])) < (best[0][0], len(best[0][1])):
                    best = (r, i)
            (cost, diffs, unseen, page_of, midx), ci = best
            seen = len(allm) / max(1, len([w for w in ws if _n(w)]))
            arch_unseen = [w for k, w in enumerate(ws) if _n(w) in ARCH and k not in allm]
            if diffs or seen < 0.75 or arch_unseen:
                if arch_unseen and not diffs and seen >= 0.75:
                    diffs = [('archaic word not read on the page', arch_unseen)]
                report['rejected'].append((h['number'], f'diffs={diffs[:2]} seen={seen:.2f}', text.split('\n')[0][:50])); continue
            nsp = len(SPELL)
            fixed = recase(text, C[ci], h['number'])
            if len(SPELL) > nsp:
                report['rejected'].append((h['number'], f'page shows another word: {SPELL[nsp:]}', text.split('\n')[0][:50])); continue
            # only stanzas a person reviewed against the page, with that review's corrections (review/corrections.json)
            if REVIEWED is not None:
                if (h['number'], fixed.replace('\n', ' / ')) not in REVIEWED:
                    report['rejected'].append((h['number'], 'not in the reviewed set', text.split('\n')[0][:50])); continue
                fixed = re.sub(r'\n\s*\n', '\n', fixed).replace('(Refrain)', '[Refrain]')
                for old_s, new_s in FIXES.get(h['number'], []):
                    if old_s in fixed and (h['number'], old_s) not in USED:
                        fixed = fixed.replace(old_s, new_s, 1); USED.add((h['number'], old_s))
            # place after the last of our verses that the Baptist book puts before it
            pos = len(new_verses)
            later = [k for k, v in enumerate(new_verses) if any(
                W(str(v.get('text') or '')) and len(W(str(v.get('text') or '')) & W(str(b2['text']))) / len(W(str(v.get('text') or '')) | W(str(b2['text']))) >= 0.4
                for b2 in b['verses'][bi + 1:])]
            if later:
                pos = min(later)
            new_verses.insert(pos, {'isChorus': bool(bv.get('isChorus')), 'text': fixed, '_new': True})
            report['added'].append((h['number'], round(seen, 2), fixed.replace('\n', ' / '), ci, paths, sorted(alltid)))
        if any(v.get('_new') for v in new_verses):
            k = 0
            for v in new_verses:
                v.pop('_new', None)
                if v.get('isChorus'):
                    v['number'] = ''
                else:
                    k += 1; v['number'] = str(k)
            h['verses'] = new_verses
    report['spelling'] = SPELL; report['punct'] = PUNCT
    json.dump(report, open('th_fill2_report.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f"added {len(report['added'])} stanzas to {len({a[0] for a in report['added']})} hymns; "
          f"rejected {len(report['rejected'])}; no Baptist source {len(report['no_source'])}")
    if FIXES is not None:
        unused = [(n, o) for n, l in FIXES.items() for o, nw in l if (n, o) not in USED]
        print('corrections applied:', len(USED), '| NOT applied:', unused)
        if unused:
            print('stopping: every correction must apply'); return
    if '--apply' in sys.argv:
        open(f'{P}.bak-fill-{int(time.time())}', 'w', encoding='utf-8').write(raw)
        pretty = raw.startswith('{\n')
        json.dump(d, open(P + '.tmp', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False,
                  **({'indent': 2} if pretty else {'separators': (',', ':')}))
        json.load(open(P + '.tmp', encoding='utf-8')); os.replace(P + '.tmp', P)
        print('written')

if __name__ == '__main__':
    main()
