"""Move "Source: <hymnal>" footers out of lyric text into the entry's textSource field.

173 entries (SH 45, CC 50, HoG 76, TH1990 2) got their text from hymnary.org transcriptions of OTHER
hymnals, and the import left hymnary's "Source:" credit line as the last lines of a stanza, so the
app showed it as lyrics. The credit is kept (textSource), the lyric loses it. Keeps each file's
JSON layout. usage: python scripts/move-source-footers.py [--dry]
"""
import json, os, re, sys, time
sys.stdout.reconfigure(encoding='utf-8')
HD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'public', 'hymnal-data')
FOOT = re.compile(r'\n+Source:\s*\n?(.+?)\s*$', re.S)
total = 0
for f in ['sacred_harp_1991', 'cantus_christi', 'hymns_of_grace', 'trinity_hymnal_1990']:
    p = os.path.join(HD, f + '.json')
    pretty = open(p, encoding='utf-8').read(2).startswith('{\n')
    d = json.load(open(p, encoding='utf-8'))
    n = 0
    for h in d['hymns']:
        for v in h.get('verses') or []:
            m = FOOT.search(str(v.get('text') or ''))
            if m and len(m.group(1)) < 300:
                h['textSource'] = re.sub(r'\s+', ' ', m.group(1)).strip()
                v['text'] = v['text'][:m.start()].rstrip()
                n += 1
        h['verses'] = [v for v in h.get('verses') or [] if str(v.get('text') or '').strip()]  # a stanza that was only the credit
    print(f, n)
    total += n
    if n and '--dry' not in sys.argv:
        open(f'{p}.bak-source-{int(time.time())}', 'wb').write(open(p, 'rb').read())
        json.dump(d, open(p + '.tmp', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False,
                  **({'indent': 2} if pretty else {'separators': (',', ':')}))
        json.load(open(p + '.tmp', encoding='utf-8'))
        os.replace(p + '.tmp', p)
print('moved', total)
# 2026-12-03 follow-up (run inline): 30 more stanzas ended in a bare "Source:" with the credit lost;
# that line was simply removed. After both passes no lyric holds a "Source:" line.
