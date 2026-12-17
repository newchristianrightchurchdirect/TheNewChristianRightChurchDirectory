"""One-off 2026-12-16: the 1961 and Baptist Trinity Hymnals print these hymns from the same plates, but our two texts
disagreed. Each disagreement was read on both pages; TH1961 is corrected here, then its stanzas are used for both."""
import json, re, copy
P = 'public/hymnal-data/%s.json'
A0 = json.load(open(P % 'trinity_hymnal_1961')); B0 = json.load(open(P % 'trinity_hymnal_baptist'))
A = {h['number']: h for h in A0['hymns']}; B = {h['number']: h for h in B0['hymns']}
FIX = [('32', r"Triumphant over the", "Triumphant o'er the"), ('119', 'your soul distress', 'your souls distress'),
 ('132', r'\b[Oo]h,? receive', 'O, receive'), ('132', r'\b[Oo]h,? bring', 'O, bring'), ('132', 'there forever', 'there for ever'),
 ('143', "o'er flow", "o'erflow"), ('191', 'human sorrow,', 'human sorrows,'), ('206', 'keep its prey', 'keep his prey'),
 ('206', 'lives forever', 'lives for ever'), ('244', 'all the week', 'all the weak'), ('375', 'Expend', 'Expand'),
 ('403', r'\bThis cross|this cross', 'His cross'), ('411', 'make my clean', 'make me clean'), ('445', 'No idle', 'Nor idle'),
 ('551', 'How oft when', 'How often when'), ('552', 'shall my servant', 'shall thy servant'), ('657', 'hearts to love', 'hearts that love'),
 ('707', 'at thy throne', 'at a throne'), ('707', 'Savior', 'Saviour'), ('717', "Wildly tho'", 'Wildly though')]
for n, a, b in FIX:
    k = 0
    for v in A[n]['verses']:
        v['text'], c = re.subn(a, b, v['text']); k += c
    print(n, b, k if k else '*** NOT FOUND')
for f in ('title', 'firstLine'):
    A['244'][f] = A['244'][f].replace('all the week', 'all the weak')
A['206']['verses'] = [{**v, 'text': re.sub(r'- ?Jesus', '—\nJesus', re.sub(r' \((He arose!)\)', '', v['text'])).replace(' He arose, ', ' he arose,').replace('He arose, ', 'he arose,').replace('o’er His foes', "o'er his foes").replace('And He lives', 'And he lives').replace('His saints', 'his saints')} for v in A['206']['verses']]
for v in A['206']['verses']: print(repr(v['text']))
SAME = '21 22 32 33 68 69 110 119 125 132 134 143 191 197 206 244 276 281 336 359 368 375 377 403 411 445 449 450 456 464 502 503 529 536 551 552 572 657 700 704 707 709 711 717 725'.split()
for n in SAME:
    B[n]['verses'] = copy.deepcopy(A[n]['verses'])
for name, d in (('trinity_hymnal_1961', A0), ('trinity_hymnal_baptist', B0)):
    open(P % name, 'w', newline='\n').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')))
