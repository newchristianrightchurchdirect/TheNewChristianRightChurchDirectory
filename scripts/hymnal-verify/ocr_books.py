"""OCR every sheet image of the given hymnals into ocr/<hymnal>/<image>.json (rows of y, x, text)."""
import glob, json, os, sys
from rapidocr_onnxruntime import RapidOCR
eng = RapidOCR()
WEB = 'C:/Users/Dustina/Websites/church-directory/public'
for f in sys.argv[1:]:
    hs = json.load(open(f'{WEB}/hymnal-data/{f}.json', encoding='utf-8'))['hymns']
    os.makedirs(f'ocr/{f}', exist_ok=True)
    seen = set()
    for i, h in enumerate(hs):
        u = h.get('sheetMusicUrl') or ''
        if not u.startswith('/'):
            continue
        base = WEB + u
        imgs = [base] if u.endswith(('.png', '.jpg')) else sorted(glob.glob(glob.escape(base[:-4]) + '.[0-9]*.jpg'))
        for p in imgs:
            if p in seen:
                continue
            seen.add(p)
            o = f'ocr/{f}/{os.path.basename(p)}.json'
            if os.path.exists(o) or not os.path.exists(p):
                continue
            r, _ = eng(p)
            json.dump([(sum(q[1] for q in b) / 4, min(q[0] for q in b), t) for b, t, c in (r or [])], open(o, 'w', encoding='utf-8'))
        if i % 50 == 0:
            print(f, i, len(hs), flush=True)
    print('done', f, flush=True)
