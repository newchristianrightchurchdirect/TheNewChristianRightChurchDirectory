"""Test the fetcher against churches already researched by hand (ground truth from the research log).

For each case: run the fetcher, then check each fact we know is on the church's own site turns
up in the dossier's EXCERPTS (what a reviewer reads), not just somewhere in the raw pages.
Two cases blank the recorded website to test the name-as-domain guessing.
usage: python scripts/research-fetch/test_fetch.py   (needs data/research-fetch/queue-test.json:
       npx tsx prisma/export-research-fetch-queue.ts 4418 4411 4400 4405 4222 4419 4415 4402 4413 4410)
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fetch

ROOT = fetch.ROOT
rows = {r['id']: r for r in json.load(open(os.path.join(fetch.OUT, 'queue-test.json'), encoding='utf-8'))}

# id: (blank the website?, expected site host or None, facts the excerpts must contain)
CASES = {
    4418: (False, 'journeychurchcolumbus.org', ['Brian Pettit', 'Southwestern Baptist']),
    4411: (False, 'befearless.org', ['Chris Williams', 'Sudduth', 'one man and one woman']),
    4400: (False, None, ['Ancient Paths', 'Ruder']),
    4222: (False, 'nlfchurchgrant.org', ['Duval', '1689']),
    # domain guessing: the website is hidden from the fetcher
    -4418: (True, 'journeychurchcolumbus.org', ['Brian Pettit']),
    -4222: (True, 'nlfchurchgrant.org', ['Duval']),
    # hand research (batch 16) found no site; the fetcher found the real one, which names all three
    # petition pastors — kept as a regression case
    4415: (False, 'piquabaptist.org', ['Wellman', 'Brent Phillips', 'Matt Flora']),
    # no website exists for this one (as far as hand research found): the fetcher must not invent one
    4419: (False, 'southsidewooster.com', ['Grimwood']),  # needs TAVILY_API_KEY; without search: no site
    # look-alike traps from batches 14-15: same-named churches in other states must be rejected
    4402: (False, '', []),   # montereybaptist.org is Monterey Baptist, LUBBOCK TX
    # 4413: the podcasting Oxford Baptist (Oxford, NC) must be rejected; with search the fetcher finds the REAL one,
    # oxfordbaptistchurchohio.com ("Pastor Rudy Allen", Hamilton OH) — hand research missed it
    4413: (False, 'oxfordbaptistchurchohio.com', ['Rudy Allen']),
    4410: (False, '', []),   # Freedom House at fhweb.squarespace.com is in CHARLOTTE NC
}

ok_all, lines = True, []
for cid, (blank, host, facts) in CASES.items():
    row = dict(rows[abs(cid)])
    if blank:
        row['website'] = None
    d = fetch.dossier(row)
    site = d['site'] or ''
    ex = ' '.join(x['text'] for x in d['excerpts']).lower()
    raw = ' '.join(p['text'] for p in d['pages']).lower()
    res = []
    if host is not None:
        good = (host in site) if host else (site == '')
        res.append(('site ' + (host or 'none'), good, site or '-'))
    for f in facts:
        res.append((f, f.lower() in ex, 'in excerpts' if f.lower() in ex else ('only in raw pages' if f.lower() in raw else 'missing')))
    passed = all(g for _, g, _ in res)
    ok_all &= passed
    lines.append(f"{'PASS' if passed else 'FAIL'} #{cid} {row['name']} — {len(d['pages'])} pages, {len(d['excerpts'])} excerpts")
    for name, g, note in res:
        lines.append(f"    {'ok ' if g else 'BAD'} {name}: {note}")
print('\n'.join(lines))
print('ALL PASS' if ok_all else 'SOME FAILED')
