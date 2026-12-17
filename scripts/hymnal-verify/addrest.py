"""Record page-checked stanzas into the repo: python addrest.py rf.json [target]"""
import json, sys, os
F = sys.argv[2] if len(sys.argv) > 2 else '/home/dustin/Websites/church-directory/data/hymnal-verify/th1990-rest-transcribed-2.json'
c = json.load(open(F, encoding='utf-8')) if os.path.exists(F) else {'final': {}, 'edits': []}
a = json.load(open(sys.argv[1], encoding='utf-8'))
a.pop('_sheets', None); c['edits'] += a.pop('_edits', [])
c['final'].update(a)
json.dump(c, open(F, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(c['final']), 'hymns recorded in', os.path.basename(F))
