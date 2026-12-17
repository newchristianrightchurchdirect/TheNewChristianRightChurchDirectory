import json,sys
H={h['number']:h for h in json.load(open(f'/home/dustin/Websites/church-directory/public/hymnal-data/{sys.argv[1]}.json'))['hymns']}
for n in sys.argv[2:]:
    print('##',n,H[n]['title'])
    for v in H[n]['verses']: print('C' if v.get('isChorus') else v.get('number','?'),v['text'].replace('\n',' / '))
