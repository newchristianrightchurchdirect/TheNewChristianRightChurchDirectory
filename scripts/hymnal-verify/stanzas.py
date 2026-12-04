"""Read a hymn page's OCR into candidate word sequences, and align our verses against them.

A page has blocks of closely spaced text rows. A block between staves is "interlined": row k is stanza k.
A block under the music is running text, in one or two columns. We don't know which a block is, so each
block yields both readings; each of our verses is aligned (semi-globally) against every reading and the
best one wins. Tokens carry ids so we can tell which printed words no verse of ours accounts for.
"""
import json, re, statistics, difflib

def _n(w):
    return re.sub(r'[^a-z]', '', w.lower().replace('0', 'o'))

def rows(path, pi):
    it = sorted(json.load(open(path, encoding='utf-8')))
    out = []
    for i, (y, x, t) in enumerate(it):
        if out and abs(y - out[-1]['y']) <= 9:
            out[-1]['toks'].append((x, t, (pi, i)))
        else:
            out.append({'y': y, 'toks': [(x, t, (pi, i))]})
    for r in out:
        r['toks'].sort()
    return out

def _split(x, t, tid):
    ws = t.split()
    return [(x + k * 0.01, w, (tid, k)) for k, w in enumerate(ws)]

def _words(r):
    return [(t, tid) for x0, t0, tid0 in r['toks'] for x, t, tid in _split(x0, t0, tid0)]

def is_text(r):
    s = ' '.join(t for x, t, _ in r['toks'])
    return len(re.findall(r"[A-Za-z’']{2,}", s)) >= 2 and not re.search(r'\b(L\.M|C\.M|S\.M|\d{4})\b', s)

def candidates(paths):
    """Return list of candidate sequences; each is a list of (token_text, token_id)."""
    cands = []
    for pi, p in enumerate(paths):
        R = [r for r in rows(p, pi) if is_text(r)]
        if not R:
            continue
        maxx = max(x for r in R for x, t, _ in r['toks']) or 1
        gaps = [b['y'] - a['y'] for a, b in zip(R, R[1:])]
        line = statistics.median(gaps) if gaps else 30
        blocks = [[R[0]]]
        for a, b in zip(R, R[1:]):
            if b['y'] - a['y'] <= line * 1.6:
                blocks[-1].append(b)
            else:
                blocks.append([b])
        inter = {}
        for bl in blocks:
            for k, r in enumerate(bl):
                inter.setdefault(k, []).extend(_words(r))
            seq = [w for r in bl for w in _words(r)]
            cands.append(seq)
            left = [w for r in bl for x, t, tid in r['toks'] if x < maxx * 0.45 for w in [(a, b) for _, a, b in _split(x, t, tid)]]
            right = [w for r in bl for x, t, tid in r['toks'] if x >= maxx * 0.45 for w in [(a, b) for _, a, b in _split(x, t, tid)]]
            if left and right:
                cands += [left, right]
        cands += [v for k, v in sorted(inter.items())]
    return cands

def _close(a, b):
    return difflib.SequenceMatcher(None, a, b).ratio() >= 0.85

def align(ours, cand):
    """Semi-global alignment: free page skips before and after the verse.
    Returns (cost, gaps, matched_token_ids). gaps = [(our_words, page_tokens)] between matches."""
    O = [w for w in (_n(x) for x in ours) if w]
    P = [(_n(t), tid) for t, tid in cand]
    P = [(t, tid) for t, tid in P if t]
    n, m = len(O), len(P)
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
            if i > 0 and j < m and c + 0.5 < D[i][j + 1]:
                D[i][j + 1] = c + 0.5; B[i][j + 1] = (i, j, 'p')
            if i < n and c + 1 < D[i + 1][j]:
                D[i + 1][j] = c + 1; B[i + 1][j] = (i, j, 'o')
            if i < n:
                for a in (1, 2, 3):
                    if i + a > n:
                        break
                    ow = ''.join(O[i:i + a])
                    s = ''
                    for k in range(1, 5):
                        if j + k > m:
                            break
                        s += P[j + k - 1][0]
                        if s == ow or (len(ow) >= 6 and _close(s, ow)):
                            if c < D[i + a][j + k]:
                                D[i + a][j + k] = c; B[i + a][j + k] = (i, j, 'm')
                        if len(s) > len(ow) + 2:
                            break
    j = min(range(m + 1), key=lambda j: D[n][j])
    cost = D[n][j]
    i = n; ops = []
    while i > 0 and B[i][j]:
        pi, pj, op = B[i][j]
        ops.append((op, O[pi:i], P[pj:j])); i, j = pi, pj
    ops.reverse()
    gaps, cur, matched = [], [[], []], set()
    for op, o, p in ops:
        if op == 'm':
            matched |= {tid for t, tid in p}
            if cur[0] or cur[1]:
                gaps.append(tuple(cur)); cur = [[], []]
        else:
            cur[0] += o; cur[1] += [t for t, tid in p]
    if cur[0] or cur[1]:
        gaps.append(tuple(cur))
    return cost, gaps, matched
