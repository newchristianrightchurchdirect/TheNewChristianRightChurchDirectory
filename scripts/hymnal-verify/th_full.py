"""Compact full-page views for the hymns whose crops missed lines: proposed stanza + every text row of the page."""
import json, os, sys, textwrap
sys.stdout.reconfigure(encoding='utf-8')
from PIL import Image, ImageDraw, ImageFont
IMG = '/home/dustin/Websites/church-directory/public/hymnal-media/th2-sheet/'
F = ImageFont.truetype('/usr/share/fonts/liberation-sans-fonts/LiberationSans-Regular.ttf', 17); FB = ImageFont.truetype('/usr/share/fonts/liberation-sans-fonts/LiberationSans-Bold.ttf', 18)
W = 1100
R = json.load(open('th_fill2_report.json', encoding='utf-8'))['added']
C = json.load(open('review/corrections.json'))
want = list(dict.fromkeys(C['fullcheck']))
os.makedirs('review/full', exist_ok=True)
panels = []
for num in want:
    for k, (n, seen, text, ci, paths, tids) in enumerate(R):
        if n != num:
            continue
        imgs = list(dict.fromkeys(os.path.basename(p)[:-5] for p in paths))
        strips = []
        for b in imgs:
            o = f'ocr/trinity_hymnal_1990/{b}.json'
            toks = json.load(open(o, encoding='utf-8'))
            im = Image.open(IMG + b).convert('L'); h = im.size[1]
            ys = sorted({int(y) for y, x, t in toks if y > h * 0.10})
            spans = []
            for y in ys:
                if spans and y - spans[-1][1] <= 40:
                    spans[-1][1] = y
                else:
                    spans.append([y, y])
            for a, bb in spans:
                y0, y1 = max(0, a - 16), min(h, bb + 16)
                sc = W / im.size[0]
                strips.append(im.crop((0, y0, im.size[0], y1)).resize((W, max(1, int((y1 - y0) * sc)))))
        lines = []
        for l in text.split(' / '):
            lines += textwrap.wrap(l, 110) or ['']
        head = 26 + 21 * len(lines)
        H = head + sum(s.size[1] + 3 for s in strips) + 8
        pan = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(pan)
        d.text((6, 4), f'[{k}] TH1990 #{n}  (proposed)', font=FB, fill=(160, 0, 0))
        for j, l in enumerate(lines):
            d.text((14, 26 + 21 * j), l, font=F, fill=(0, 0, 140))
        y = head
        for s in strips:
            pan.paste(s.convert('RGB'), (0, y)); y += s.size[1] + 3
        d.line((0, H - 3, W, H - 3), fill=(200, 0, 0), width=3)
        panels.append(pan)
sheets, cur, h = [], [], 0
for p in panels:
    if cur and h + p.size[1] > 2600:
        sheets.append(cur); cur, h = [], 0
    cur.append(p); h += p.size[1]
if cur:
    sheets.append(cur)
for i, sh in enumerate(sheets):
    im = Image.new('RGB', (W, sum(p.size[1] for p in sh)), 'white'); y = 0
    for p in sh:
        im.paste(p, (0, y)); y += p.size[1]
    im.save(f'review/full/f_{i:02d}.png')
print(len(panels), 'panels on', len(sheets), 'sheets')
