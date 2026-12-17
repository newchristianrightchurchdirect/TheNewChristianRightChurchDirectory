"""Add the TH1990 stanzas transcribed from the page images (data/hymnal-verify/th1990-rest-transcribed.json).

Entry forms: {"num": [[k, text], ...]}  -> printed stanza k, inserted as our k-th stanza (normally appended);
             {"num": {"all": [...], "why": ...}} -> our text was a different hymn/translation; replace all stanzas;
             {"num": "skip: reason"} -> nothing to add.
"edits": [[num, old, new]] corrections to stanzas we already had.
usage: python apply_th1990_rest.py [transcribed.json] [--apply]  (apply each file once)
"""
import json, os, re, sys, time
sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
BOOK = next((a.split('=',1)[1] for a in sys.argv if a.startswith('--book=')), 'trinity_hymnal_1990')
P = os.path.join(ROOT, 'public', 'hymnal-data', BOOK + '.json')
SRC = next((a for a in sys.argv[1:] if a.endswith('.json')), os.path.join(ROOT, 'data', 'hymnal-verify', 'th1990-rest-transcribed.json'))
R = json.load(open(SRC, encoding='utf-8'))
REPEATS = {'33', '206', '464', '604'} if BOOK == 'trinity_hymnal_1990' else set(R.get('repeats', []))  # page prints a closing stanza that echoes stanza 1 (checked on the page)
W = lambda t: {w for w in re.findall(r'[a-z]+', t.lower()) if len(w) >= 3}


def renumber(vs):
    k = 0
    for v in vs:
        if v.get('isChorus'):
            v['number'] = ''
        else:
            k += 1; v['number'] = str(k)


def main():
    raw = open(P, encoding='utf-8').read(); d = json.loads(raw)
    H = {h['number']: h for h in d['hymns']}
    added = replaced = skipped = 0; problems = []
    for num, entry in R['final'].items():
        h = H[num]
        if isinstance(entry, str):
            skipped += 1; continue
        if isinstance(entry, dict):
            h['verses'] = [{'isChorus': t.startswith('[C]'), 'text': t.removeprefix('[C]')} for t in entry['all']]
            h['notes'] = (h.get('notes') + ' ' if h.get('notes') else '') + \
                f"Text replaced 2026-12 with the page's own ({entry['why']})."
            renumber(h['verses']); replaced += 1; continue
        for k, text in entry:
            tw = W(text)
            dup = [v for v in h['verses'] if W(v['text']) and len(tw & W(v['text'])) / len(tw | W(v['text'])) >= 0.6]
            if dup and num not in REPEATS:
                problems.append((num, k, 'already have it: ' + dup[0]['text'].split('\n')[0])); continue
            stanzas = [i for i, v in enumerate(h['verses']) if not v.get('isChorus')]
            if len(stanzas) >= k - 1 and k - 1 < len(stanzas):
                pos = stanzas[k - 1]            # goes before our current k-th stanza
            else:
                pos = len(h['verses'])
            if len(stanzas) != k - 1:
                problems.append((num, k, f'we had {len(stanzas)} stanzas; inserted as stanza {k}'))
            h['verses'].insert(pos, {'isChorus': False, 'text': text}); added += 1
        renumber(h['verses'])
    seen = set()
    for num, old, new in R['edits']:
        if (num, old) in seen:
            continue
        seen.add((num, old))
        hits = [v for v in H[num]['verses'] if old in v['text']]
        if len(hits) != 1:
            problems.append((num, '-', f'edit not applied ({len(hits)} matches): {old}')); continue
        hits[0]['text'] = hits[0]['text'].replace(old, new, 1)
    print(f'{added} stanzas added, {replaced} hymns replaced, {skipped} skipped')
    for p in problems:
        print('  NOTE', p)
    if '--apply' in sys.argv:
        open(f'{P}.bak-rest-{int(time.time())}', 'w', encoding='utf-8').write(raw)
        json.dump(d, open(P + '.tmp', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False,
                  **({'indent': 2} if raw.startswith('{\n') else {'separators': (',', ':')}))
        json.load(open(P + '.tmp', encoding='utf-8')); os.replace(P + '.tmp', P)
        print('written')


if __name__ == '__main__':
    main()
