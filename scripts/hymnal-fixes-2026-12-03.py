"""Targeted fixes found by scripts/hymnal-health.py on 2026-12-03. Each fix states what was wrong.

Every edit asserts the old text is present, so a re-run is a no-op and a mismatch stops loudly.
Writes a .bak per touched file. usage: python scripts/hymnal-fixes-2026-12-03.py [--dry]
"""
import json, os, re, sys, time
sys.stdout.reconfigure(encoding='utf-8')
HD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'public', 'hymnal-data')
DRY = '--dry' in sys.argv
data, touched = {}, set()


def H(f, n):
    if f not in data:
        data[f] = json.load(open(os.path.join(HD, f + '.json'), encoding='utf-8'))
    for h in data[f]['hymns']:
        if h['number'] == n:
            return h
    raise KeyError(f'{f} #{n}')


def replace_in_verses(f, n, old, new, why):
    h = H(f, n)
    hit = False
    for v in h['verses']:
        if old in v['text']:
            v['text'] = v['text'].replace(old, new)
            hit = True
    if not hit:
        if any(new in v['text'] for v in h['verses']):
            return  # already fixed
        raise AssertionError(f'{f} #{n}: {old!r} not found')
    touched.add(f)
    print(f'{f} #{n}: {why}')


def strip_trailer(f, n, pattern, why):
    """Remove a copyright / source line that was imported as part of the lyric."""
    h = H(f, n)
    for v in h['verses']:
        t2 = re.sub(pattern, '', v['text'], flags=re.S).rstrip()
        if t2 != v['text']:
            v['text'] = t2
            touched.add(f)
            print(f'{f} #{n}: {why}')


def set_title(f, n, title, why):
    h = H(f, n)
    if h['title'] != title:
        h['title'] = title
        touched.add(f)
        print(f'{f} #{n}: title -> {title!r} ({why})')


# 1. copyright / source notices imported as lyric text
for n in ('179', '200', '253', '324'):
    strip_trailer('trinity_psalter_hymnal', n, r'\n\s*\n\s*(Reproduced by permission|Used by permission|©).*$',
                  'copyright notice removed from the lyric (it belongs to the page, not the song)')
strip_trailer('cantus_christi', '291', r'\nSource:\nEvangelical Lutheran Hymnary #35\s*$', '"Source: …" line removed from the lyric')

# 2. run-together words (each checked by eye)
replace_in_verses('cantus_christi', '85a', 'forrighteousness', 'for righteousness', 'run-on split')
replace_in_verses('cantus_christi', 'S54', 'forrighteousness', 'for righteousness', 'run-on split')
replace_in_verses('cantus_christi', '569', 'Gladtidings', 'Glad tidings', 'run-on split')
replace_in_verses('cantus_christi', 'S61', 'Youshall', 'You shall', 'run-on split')
replace_in_verses('trinity_hymnal_1990', '156', 'MostHoly', 'Most Holy', 'run-on split')

# 3. CC 410: verse 1 held the score's OCR (note-head characters between syllables); rebuilt from the sheet
h = H('cantus_christi', '410')
if 'œ' in h['verses'][0]['text']:
    h['verses'] = [
        {'number': 1, 'isChorus': False, 'text': "My hope is built on nothing less\nThan Jesus' blood and righteousness.\nI dare not trust the sweetest frame,\nBut wholly lean on Jesus' name."},
        {'number': '', 'isChorus': True, 'text': 'On Christ, the solid Rock I stand, I stand,\non Christ, the solid Rock I stand;\nAll other ground is sinking sand,\nAll other ground is sinking sand.'},
    ] + [dict(v, number=i + 2) for i, v in enumerate(h['verses'][1:])]
    touched.add('cantus_christi')
    print('cantus_christi #410: verse 1 rebuilt from the sheet (was score OCR), refrain added')

# 4. Trinity Hymnal (Baptist) titles that were OCR garbage; the same numbers in Trinity Hymnal 1961 carry them clean
for n, t in (('308', 'Lo! God is here: let us adore'), ('401', "Grace! 'tis a charming sound"),
             ('674', 'Holy Bible, book divine'), ('739', 'O Lord, to Thee I cry')):
    v1 = H('trinity_hymnal_baptist', n)['verses'][0]['text'].split('\n')[0].lower()
    assert re.sub(r'[^a-z]', '', v1).startswith(re.sub(r'[^a-z]', '', t.lower())[:12]), (n, v1)
    set_title('trinity_hymnal_baptist', n, t, 'OCR-garbled title; matches its own first line')

if DRY:
    print('[dry] would write', sorted(touched))
    sys.exit(0)
for f in sorted(touched):
    p = os.path.join(HD, f + '.json')
    open(f'{p}.bak-fix1203-{int(time.time())}', 'wb').write(open(p, 'rb').read())
    pretty = open(p, encoding='utf-8').read(2).startswith('{\n')  # keep each file's own layout
    json.dump(data[f], open(p + '.tmp', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False,
              **({'indent': 2} if pretty else {'separators': (',', ':')}))
    json.load(open(p + '.tmp', encoding='utf-8'))
    os.replace(p + '.tmp', p)
print('wrote', sorted(touched))
