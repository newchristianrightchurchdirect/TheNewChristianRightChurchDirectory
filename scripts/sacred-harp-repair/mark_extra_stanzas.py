"""Label the Sacred Harp entries that carry more stanzas than the book prints.

Kept on purpose (owner's call 2026-12-03: "keep the extra verses but make sure they are correct").
The extra stanzas came from hymnary.org transcriptions of other hymnals. Which stanzas the book
prints was read from the stanza numbers on each sheet (full-book OCR); every extra stanza was then
found in a published copy of the same hymn (hymnary.org, CCEL, Southern Harmony...) and the URL is
recorded in extra_stanzas_verified.json. This writes a note on each entry; lyrics are untouched.
usage: python scripts/sacred-harp-repair/mark_extra_stanzas.py
"""
import json, os, sys, time
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', '..', 'public', 'hymnal-data', 'sacred_harp_1991.json')
V = json.load(open(os.path.join(HERE, 'extra_stanzas_verified.json'), encoding='utf-8'))
d = json.load(open(DATA, encoding='utf-8'))
by = {h['number']: h for h in d['hymns']}
for n, v in V.items():
    h = by[n]
    assert all(e['verifiedAt'] for e in v['extra']), n
    nums = [e['verseIndex'] + 1 for e in v['extra']]
    k = v['printed']
    rng = f'{nums[0]}' if len(nums) == 1 else f'{nums[0]}-{nums[-1]}'
    h['notes'] = (f"The Sacred Harp prints {'only stanza 1' if k == 1 else f'stanzas 1-{k}'}. "
                  f"Stanza{'s' if len(nums) > 1 else ''} {rng} {'come' if len(nums) > 1 else 'comes'} from "
                  f"{h.get('textSource') or 'earlier hymnals'}; each checked against a published copy of the hymn (2026-12-03).")
    h['extraStanzas'] = nums
    print(n, h['notes'][:110])
open(f'{DATA}.bak-extra-{int(time.time())}', 'wb').write(open(DATA, 'rb').read())
json.dump(d, open(DATA + '.tmp', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, separators=(',', ':'))
json.load(open(DATA + '.tmp', encoding='utf-8'))
os.replace(DATA + '.tmp', DATA)
