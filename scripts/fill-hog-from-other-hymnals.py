"""Fill empty Hymns of Grace hymns from the same text in another hymnal we already hold.

Only pairs checked by eye (same hymn, same author) are listed. The text is copied as that hymnal
prints it and the entry gets a note saying so: Hymns of Grace capitalizes divine pronouns and may
choose or order stanzas differently, so the book's own page should replace these when available.
usage: python scripts/fill-hog-from-other-hymnals.py [--dry]
"""
import json, os, sys, time
sys.stdout.reconfigure(encoding='utf-8')
HD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'public', 'hymnal-data')
PAIRS = {  # HoG number: (hymnal file, number, label)
    '80': ('trinity_psalter_hymnal', '351', 'Trinity Psalter Hymnal #351'),
    '206': ('trinity_hymnal_1990', '498', 'Trinity Hymnal (1990) #498'),
    '213': ('trinity_hymnal_1990', '523', 'Trinity Hymnal (1990) #523'),
    '328': ('trinity_hymnal_1990', '107', 'Trinity Hymnal (1990) #107'),
    '346': ('trinity_hymnal_1990', '719', 'Trinity Hymnal (1990) #719'),
    '347': ('trinity_hymnal_1990', '450', 'Trinity Hymnal (1990) #450'),
}
DATA = os.path.join(HD, 'hymns_of_grace.json')
d = json.load(open(DATA, encoding='utf-8'))
by = {h['number']: h for h in d['hymns']}
n = 0
for hn, (f, num, label) in PAIRS.items():
    h = by[hn]
    if any(str(v.get('text', '')).strip() for v in h.get('verses') or []):
        continue
    src = {x['number']: x for x in json.load(open(os.path.join(HD, f + '.json'), encoding='utf-8'))['hymns']}[num]
    h['verses'] = [{'number': v.get('number'), 'isChorus': bool(v.get('isChorus')), 'text': v['text']} for v in src['verses']]
    h['lyricsSource'] = f'text from {label}; not yet checked against the Hymns of Grace page'
    n += 1
    print(f'#{hn} {h["title"]} <- {label} ({len(h["verses"])} verses)')
print(n, 'filled')
if n and '--dry' not in sys.argv:
    open(f'{DATA}.bak-other-{int(time.time())}', 'wb').write(open(DATA, 'rb').read())
    json.dump(d, open(DATA + '.tmp', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, separators=(',', ':'))
    json.load(open(DATA + '.tmp', encoding='utf-8'))
    os.replace(DATA + '.tmp', DATA)
