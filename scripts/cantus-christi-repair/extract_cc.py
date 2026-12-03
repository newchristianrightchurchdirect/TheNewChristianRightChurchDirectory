"""Re-extract Cantus Christi lyrics from the christkirk sheet PDFs' own text layer.

Why: the lyrics in cantus_christi.json came from a flat text dump of these PDFs, which
read the stacked stanza lines in the wrong order (verse 6 holding the ends of verses 1-5),
glued syllables into run-on words ("nightandday", "Piercemy") and lost curly quotes (U+FFFD).

The PDFs are typeset (Finale, Palatino lyrics), so every syllable is a positioned span and
the hyphens between syllables are their own "-" spans. Rebuild:
  1. lyric spans = the dominant Palatino size; music fonts (Petrucci) and small print ignored
  2. rows = spans sharing a baseline; systems = runs of rows separated by a staff-sized gap
  3. in each system, row k belongs to stanza k; a system with one row is the refrain
  4. syllables joined across "-" spans / trailing hyphens; words keep their punctuation

Output: scripts/cantus-christi-repair/extracted.json  {number: {verses:[...], issues:[...]}}
usage: python scripts/cantus-christi-repair/extract_cc.py [numbers...]
"""
import collections, json, os, re, sys
import fitz

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, 'public', 'hymnal-data', 'cantus_christi.json')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'extracted.json')
MUSIC = re.compile(r'petrucci|maestro|opus|engraver|sonata|bravura|jazz|tamburo|finale', re.I)


def spans_of(page):
    for b in page.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            for s in l['spans']:
                yield s


def lyric_font(doc):
    """Dominant text size. Stanzas may alternate regular / bold-italic, so match by size only."""
    c = collections.Counter()
    for p in doc:
        for s in spans_of(p):
            if MUSIC.search(s['font']) or 'Bold' in s['font'] or 'Ital' in s['font']:
                continue
            c[round(s['size'], 1)] += sum(ch.isalpha() for ch in s['text'])
    return c.most_common(1)[0][0] if c else None


def is_lyric(s, size):
    if MUSIC.search(s['font']) or s['size'] < 4:
        return False
    if abs(s['size'] - size) <= 1.0 and s['size'] >= 6:
        return True
    # small caps: the "ORD" of LORD is set smaller
    t = s['text'].strip(' ,.;:!?')
    return bool(t) and t.isupper() and t.isalpha() and 0.55 * size <= s['size'] < size


def rows_of(doc, font):
    """Rows of (x0, x1, text) across all pages, page-offset so systems never merge across pages."""
    rows = []
    for pi, p in enumerate(doc):
        items = []
        for s in spans_of(p):
            if not is_lyric(s, font):
                continue
            x0, y0, x1, y1 = s['bbox']
            items.append((round(y1, 1), x0, x1, s['text']))
        items.sort()
        cur, base = [], None
        for y, x0, x1, t in items:
            if base is not None and abs(y - base) > 2.5:
                rows.append((pi, base, sorted(cur)))
                cur = []
            if not cur:
                base = y
            cur.append((x0, x1, t))
        if cur:
            rows.append((pi, base, sorted(cur)))
    return rows


def join_row(spans):
    """Spans -> text, joining syllables split by '-' spans or trailing hyphens."""
    words, glue, prev_x1 = [], False, None
    for x0, x1, t in spans:
        t = t.replace('\xa0', ' ')
        # spans that touch (no space between) are one word: L + ORD, or a font change mid-word
        touching = (prev_x1 is not None and x0 - prev_x1 < 0.6 and t[:1].isalpha()
                    and bool(words) and words[-1][-1:].isalpha())
        prev_x1 = x1
        if touching and t.strip():
            words[-1] += t.strip()
            continue
        if t.strip() in ('-', '–', '—') and t.strip() != '—':
            glue = True
            continue
        t = t.strip()
        if not t:
            continue
        if t.endswith('-') and len(t) > 1 and t[-2].isalpha():
            nxt_glue, t = True, t[:-1]
        else:
            nxt_glue = False
        if glue and words:
            words[-1] += t
        else:
            words.append(t)
        glue = nxt_glue
    text = ' '.join(words)
    text = re.sub(r'(\w) - (\w)', r'\1\2', text)
    return re.sub(r'([a-z])- ([a-z])', r'\1\2', text)


def extract(path):
    doc = fitz.open(path)
    font = lyric_font(doc)
    issues = []
    if not font:
        return None, ['no text layer']
    rows = rows_of(doc, font)
    rows = [(pi, y, join_row(sp)) for pi, y, sp in rows]
    rows = [(pi, y, t) for pi, y, t in rows if sum(ch.isalpha() for ch in t) >= 3]
    # split rows into systems: consecutive rows on a page closer than ~1.8 line heights
    systems, cur, prev = [], [], None
    for pi, y, t in rows:
        if prev and (pi != prev[0] or y - prev[1] > 16):
            systems.append(cur)
            cur = []
        cur.append(t)
        prev = (pi, y)
    if cur:
        systems.append(cur)
    # drop credit/title-ish systems: lines starting Music:/Text:/©, or single rows above the first numbered row
    def is_credit(t):
        return re.match(r'^(Music|Text|Words|Tune|Arr|Harm|©|Copyright|Public|CCLI|Setting|Cont)\b', t) is not None
    def is_label(t):  # tune names and part labels: KINGSFOLD, SOPRANO, REFRAIN
        return re.fullmatch(r"[A-Z][A-Z’' ()/]{2,}", t.strip()) is not None
    systems = [[t for t in s if not is_credit(t) and not is_label(t)] for s in systems]
    systems = [s for s in systems if s]
    first = next((i for i, s in enumerate(systems) if re.match(r'^\d+\.\s', s[0])), None)
    unnumbered = first is None
    if unnumbered:
        first = 0
    head = systems[:first]
    systems = systems[first:]
    if unnumbered:
        # no stanza labels: one stanza per row position, using the usual system size
        sizes = collections.Counter(len(s) for s in systems)
        group = sizes.most_common(1)[0][0] if sizes else 1
        systems = [s for s in systems if not (len(s) == 1 and s[0].isupper())]  # section headers: ADVENT
        if group == 1:
            return {'verses': [{'isChorus': False, 'text': '\n'.join(s[0] for s in systems)}],
                    'head': head, 'size': font}, ['unnumbered single stanza']
        issues.append(f'unnumbered, {group} rows per system')
    # Stanza labels ("5. ...") start a new group of stanzas; later unlabeled systems continue it.
    verses = collections.defaultdict(list)
    refrain = []
    offset = 0
    if not unnumbered:
        group = 0
    for s in systems:
        m = re.match(r'^(\d+)\.\s', s[0])
        if m:
            offset, group = int(m.group(1)) - 1, len(s)
        if len(s) == group:
            for k, t in enumerate(s):
                verses[offset + k].append(t)
        elif len(s) == 1 and group > 1:
            refrain.append(s[0])
        else:
            issues.append(f'system with {len(s)} of {group} rows: {s[0][:40]!r}')
            for k, t in enumerate(s):
                verses[offset + k].append(t)
    n = max(verses) + 1 if verses else 0
    if sorted(verses) != list(range(n)):
        issues.append(f'stanza gap: {sorted(verses)}')
    verses = [verses[k] for k in range(n)]
    out = []
    for k, lines in enumerate(verses):
        text = '\n'.join(lines)
        text = re.sub(r'^\d+\.\s*', '', text)
        text = re.sub(r' ?- ?\n(\S+) ?', r'\1\n', text)  # "di -" / "vine;" across systems
        out.append({'isChorus': False, 'text': text})
        if k == 0 and refrain:
            out.append({'isChorus': True, 'text': '\n'.join(refrain)})
    return {'verses': out, 'head': head, 'size': font}, issues


def main():
    d = json.load(open(DATA, encoding='utf-8'))
    want = set(sys.argv[1:])
    res = {}
    for h in d['hymns']:
        if want and h['number'] not in want:
            continue
        url = h.get('sheetMusicUrl') or ''
        path = os.path.join(ROOT, 'public', url.lstrip('/'))
        if not url.endswith('.pdf') or not os.path.exists(path):
            res[h['number']] = {'issues': ['no pdf']}
            continue
        try:
            r, issues = extract(path)
        except Exception as e:  # noqa: BLE001
            r, issues = None, [f'error {e}']
        res[h['number']] = dict(r or {}, issues=issues)
    json.dump(res, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    c = collections.Counter('ok' if not v['issues'] else v['issues'][0][:22] for v in res.values())
    print(len(res), c.most_common(12))


if __name__ == '__main__':
    main()
