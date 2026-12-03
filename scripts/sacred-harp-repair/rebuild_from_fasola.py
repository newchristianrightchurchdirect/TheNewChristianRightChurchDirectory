"""Rebuild Sacred Harp entries whose text is not the 1991 book's, from fasola.org's index of the book.

fasola.org (Sacred Harp Musical Heritage Association) publishes the words of every song in The Sacred
Harp, 1991 Edition. For the songs listed in fasola_stanzas.json (picked by comparing every entry with
fasola: printed words missing, or verses that are not the book's), this:
  1. takes the printed stanzas from fasola (repeats condensed as fasola condenses them; "Chorus:" kept
     as a chorus verse, "(Chorus)" cue lines dropped)
  2. keeps any of OUR verses the book does not print ("extra" verses, owner's call 2026-12-03) only if
     (a) it is not just another wording of a printed stanza and (b) it was found in a published copy
     of the hymn (extra_verified.json, built with Tavily searches; URL recorded)
  3. writes a note naming which stanzas are the book's and where the extras come from.
usage: python rebuild_from_fasola.py [--dry] [--show N ...]
"""
import json, os, re, sys, time
sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', '..', 'public', 'hymnal-data', 'sacred_harp_1991.json')
FS = json.load(open(os.path.join(HERE, 'fasola_stanzas.json'), encoding='utf-8'))
EV = json.load(open(os.path.join(HERE, 'extra_verified.json'), encoding='utf-8')) if os.path.exists(os.path.join(HERE, 'extra_verified.json')) else {}
STOP = {'the', 'and', 'thy', 'thee', 'thou', 'his', 'our', 'you', 'for', 'oh', 'hallelujah', 'halle', 'with', 'that',
        'are', 'was', 'will', 'shall', 'all', 'who', 'chorus'}


def W(t):
    t = t.lower().replace('’', "'"); t = re.sub(r"(\w)'(\w)", r'\1\2', t)
    return {re.sub('e', '', w) for w in re.findall(r'[a-z]+', t) if len(w) >= 3 and w not in STOP}


def book_verses(stanzas):
    out = []
    for st in stanzas:
        lines = [l for l in st if not re.fullmatch(r'\(?(Chorus|Refrain)\)?\.?', l, re.I)]
        if not lines:
            continue
        chorus = False
        if re.match(r'^(Chorus|Refrain)\s*:', lines[0], re.I):
            chorus = True
            first = re.sub(r'^(Chorus|Refrain)\s*:\s*', '', lines[0], flags=re.I)
            lines = ([first] if first else []) + lines[1:]
        # a "Chorus:" line in the middle of a stanza starts a chorus verse
        idx = next((i for i, l in enumerate(lines) if re.match(r'^(Chorus|Refrain)\s*:', l, re.I)), None)
        if idx:
            out.append({'isChorus': chorus, 'text': '\n'.join(lines[:idx])})
            rest = [re.sub(r'^(Chorus|Refrain)\s*:\s*', '', lines[idx], flags=re.I)] + lines[idx + 1:]
            out.append({'isChorus': True, 'text': '\n'.join(l for l in rest if l)})
        elif lines:
            out.append({'isChorus': chorus, 'text': '\n'.join(lines)})
    return out


def main():
    d = json.load(open(DATA, encoding='utf-8'))
    by = {h['number']: h for h in d['hymns']}
    show = sys.argv[sys.argv.index('--show') + 1:] if '--show' in sys.argv else []
    changed, kept, dropped = 0, 0, []
    for n, stanzas in FS.items():
        h = by[n]
        if (h.get('lyricsSource') or '').startswith('The Sacred Harp (1991) words as indexed by fasola'):
            continue  # already rebuilt; re-running would misread its new verse order
        book = book_verses(stanzas)
        bw = [W(v['text']) for v in book]
        allb = set().union(*bw) if bw else set()
        extras = []
        for i, v in enumerate(h['verses']):
            vw = W(v['text'])
            if not vw:
                continue
            if len(vw & allb) / len(vw) >= 0.6:
                continue  # the book's own stanza (we now take its fasola wording)
            if max((len(vw & b) / len(vw) for b in bw), default=0) >= 0.4:
                continue  # another wording of a printed stanza: the book's wording replaces it
            src = (EV.get(n) or {}).get(str(i))
            if src:
                extras.append((v, src)); kept += 1
            else:
                dropped.append((n, i + 1, v['text'].split('\n')[0][:50]))
        new = [dict(v) for v in book] + [dict(isChorus=bool(v.get('isChorus')), text=v['text']) for v, s in extras]
        k = 0
        for v in new:
            if v['isChorus']:
                v['number'] = ''
            else:
                k += 1; v['number'] = k
        nb = sum(1 for v in book if not v['isChorus'])
        note = None
        if extras:
            first_extra = nb + 1
            note = (f"Stanza{'s' if nb > 1 else ''} 1{'-' + str(nb) if nb > 1 else ''} as printed in The Sacred Harp (1991); "
                    f"stanza{'s' if len(extras) > 1 else ''} {first_extra}{'-' + str(nb + len(extras)) if len(extras) > 1 else ''} "
                    f"from earlier hymnals, each found in a published copy of the hymn (2026-12-03).")
        if n in show:
            print('=====', n, h['title']); [print('  ', '[C]' if v['isChorus'] else v['number'], v['text'].replace('\n', ' / ')[:200]) for v in new]
            print('   note:', note)
        h['verses'] = new
        h['lyricsSource'] = 'The Sacred Harp (1991) words as indexed by fasola.org, checked against the sheet (2026-12-03)'
        if note:
            h['notes'] = note; h['extraStanzas'] = list(range(nb + 1, nb + 1 + len(extras)))
        else:
            h.pop('extraStanzas', None)
            if (h.get('notes') or '').startswith(('The Sacred Harp prints', 'Stanza')):
                h.pop('notes', None)
        if new and not new[0]['isChorus']:
            h['firstLine'] = new[0]['text'].split('\n')[0].rstrip(',;:')
        changed += 1
    print(f'{changed} songs rebuilt; {kept} extra verses kept (verified); {len(dropped)} verses dropped (unverified):')
    for x in dropped:
        print('   dropped', x)
    if '--dry' in sys.argv:
        return
    open(f'{DATA}.bak-fasola-{int(time.time())}', 'wb').write(open(DATA, 'rb').read())
    json.dump(d, open(DATA + '.tmp', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, separators=(',', ':'))
    json.load(open(DATA + '.tmp', encoding='utf-8'))
    os.replace(DATA + '.tmp', DATA)


if __name__ == '__main__':
    main()
