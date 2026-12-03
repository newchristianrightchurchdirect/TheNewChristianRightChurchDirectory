"""Fill empty Hymns of Grace scripture readings with ESV text from our own bible_esv.json.

The book's readings are ESV and our filled readings use one verse entry of "N. text" lines, so
the empty ones get the same: one line per verse, numbered; when a reading crosses into another
chapter, the later chapter's verses are numbered "C:V." so the numbers stay unambiguous.
Only readings with NO text are touched, unless listed in --replace (readings holding the WRONG text:
found 2026-12-03 by scripts/hymnal-health.py, e.g. #49 "Romans 8:31-39" held the Star-Spangled Banner).
Writes a .bak first.
usage: python scripts/fill-hog-readings-esv.py [--dry] [--replace 10,12,...]
"""
import json, os, re, sys, time
sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HD = os.path.join(ROOT, 'public', 'hymnal-data')
DATA = os.path.join(HD, 'hymns_of_grace.json')
BOOKS = {b['name']: b for b in json.load(open(os.path.join(HD, 'bible_esv.json'), encoding='utf-8'))['books']}
ALIAS = {'Psalm': 'Psalms'}


def verses_for(ref):
    m = re.match(r'^((?:\d )?[A-Za-z ]+?) (\d.*)$', ref.strip())
    book = BOOKS[ALIAS.get(m.group(1), m.group(1))]
    chap = {c['number']: {v['number']: v['text'] for v in c['verses']} for c in book['chapters']}
    out, ch = [], None
    for seg in re.split(r'[,;]\s*', m.group(2)):
        if ':' in seg:
            c, vv = seg.split(':')
            ch = int(c)
        else:
            vv = seg
        a, _, b = vv.partition('-')
        for v in range(int(a), int(b or a) + 1):
            if v in chap[ch]:  # the ESV omits a few verses (Mark 15:28) to its footnotes
                out.append((ch, v, chap[ch][v]))
    return out


def text_for(ref):
    vs = verses_for(ref)
    first = vs[0][0]
    lines = []
    for c, v, t in vs:
        t = re.sub(r"\b(Lord|God) (?=[,;:.!?'’])", r'\1', t.strip())  # ESV small caps: "Lord ," / "Lord 's"
        lines.append(f'{v}. {t}' if c == first else f'{c}:{v}. {t}')
    return '\n'.join(lines), vs[0][2]


def main():
    d = json.load(open(DATA, encoding='utf-8'))
    n = 0
    force = set(sys.argv[sys.argv.index('--replace') + 1].split(',')) if '--replace' in sys.argv else set()
    for h in d['hymns']:
        ref = h.get('scriptureReference')
        if not ref or (h['number'] not in force and any(str(v.get('text', '')).strip() for v in h.get('verses') or [])):
            continue
        if h['number'] in force:
            h['firstLine'] = ''  # the old first line came from the wrong text
        text, v1 = text_for(ref)
        h['verses'] = [{'number': '', 'isChorus': False, 'text': text}]
        if not (h.get('firstLine') or '').strip() or h.get('firstLine') == ref:
            h['firstLine'] = re.split(r'(?<=[,;:.!?])\s', v1.strip())[0].rstrip(',;:')
        h.pop('notes', None)
        n += 1
        print(f"#{h['number']:>4} {ref:32} {len(text.splitlines())} verses  | {text.splitlines()[0][:60]}")
    print(f'{n} readings filled')
    if '--dry' in sys.argv or not n:
        return
    open(f'{DATA}.bak-esv-{int(time.time())}', 'wb').write(open(DATA, 'rb').read())
    tmp = DATA + '.tmp'
    json.dump(d, open(tmp, 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, separators=(',', ':'))
    json.load(open(tmp, encoding='utf-8'))
    os.replace(tmp, DATA)


if __name__ == '__main__':
    main()
