"""OCR sheet images at 2x into ocr2/<book>/ (same JSON format as ocr/: [y, x, text] in 1x coordinates)."""
import json, os, sys, glob
from PIL import Image
from rapidocr_onnxruntime import RapidOCR
book, listfile = sys.argv[1], sys.argv[2]
WEB = 'C:/Users/Dustina/Websites/church-directory/public'
H = {h['number']: h for h in json.load(open(f'{WEB}/hymnal-data/{book}.json', encoding='utf-8'))['hymns']}
nums = json.load(open(listfile))
eng = RapidOCR(); os.makedirs(f'ocr2/{book}', exist_ok=True)
imgs = []
for n in nums:
    u = H[n].get('sheetMusicUrl') or ''
    if u.startswith('/'):
        base = WEB + u
        imgs += [base] if u.endswith(('.png', '.jpg')) else sorted(glob.glob(glob.escape(base[:-4]) + '.[0-9]*.jpg'))
for k, p in enumerate(imgs):
    o = f'ocr2/{book}/{os.path.basename(p)}.json'
    if os.path.exists(o):
        continue
    im = Image.open(p).convert('L'); w, h = im.size
    tmp = f'ocr2/{book}/_tmp.png'; im.resize((w * 2, h * 2)).save(tmp)
    r, _ = eng(tmp)
    json.dump([(sum(q[1] for q in b) / 8, min(q[0] for q in b) / 2, t) for b, t, c in (r or [])], open(o, 'w', encoding='utf-8'))
    if k % 25 == 0:
        print(book, k, len(imgs), flush=True)
print('done', book, len(imgs))
