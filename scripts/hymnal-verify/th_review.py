"""Review sheets for restored TH1990 stanzas: proposed text above crops of the page rows that print it.
usage: python th_review.py  -> review/th_<k>.png (5 stanzas per sheet) + review/index.json
"""
import json, os, re, sys, textwrap
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding='utf-8')
from PIL import Image, ImageDraw, ImageFont
from stanzas import candidates, _n
IMG = '/home/dustin/Websites/church-directory/public/hymnal-media/th2-sheet/'
F = ImageFont.truetype('/usr/share/fonts/liberation-sans-fonts/LiberationSans-Regular.ttf', 17)
FB = ImageFont.truetype('/usr/share/fonts/liberation-sans-fonts/LiberationSans-Bold.ttf', 18)
W = 1100
os.makedirs('review', exist_ok=True)
R = json.load(open('th_fill2_report.json', encoding='utf-8'))['added']
panels, index = [], []
for k, (num, seen, text, ci, paths, tids) in enumerate(R):
    toks = {pi: sorted(json.load(open(p, encoding='utf-8'))) for pi, p in enumerate(paths)}
    first = {}
    for pi, p in enumerate(paths):
        first.setdefault(os.path.basename(p), pi)   # same image read twice (1x and 2x OCR): crop it once
    ys = sorted({(first[os.path.basename(paths[t[0][0]])], round(toks[t[0][0]][t[0][1]][0] / 6) * 6) for t in tids})
    merged = []
    for pi, y in ys:   # one strip per printed line; neighbouring lines merge
        if merged and merged[-1][0] == pi and y - merged[-1][2] <= 30:
            merged[-1][2] = y
        else:
            merged.append([pi, y, y])
    strips = []
    for pi, a, b in merged:
        im = Image.open(IMG + os.path.basename(paths[pi])[:-5]).convert('L')
        sc = W / im.size[0]
        y0, y1 = max(0, int(a) - 18), min(im.size[1], int(b) + 18)
        strips.append(im.crop((0, y0, im.size[0], y1)).resize((W, max(1, int((y1 - y0) * sc)))))
    lines = []
    for l in text.split(' / '):
        lines += textwrap.wrap(l, 110) or ['']
    head_h = 26 + 21 * len(lines)
    H = head_h + sum(s.size[1] + 4 for s in strips) + 10
    pan = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(pan)
    d.text((6, 4), f'[{k}] TH1990 #{num}   (proposed stanza)', font=FB, fill=(160, 0, 0))
    for j, l in enumerate(lines):
        d.text((14, 26 + 21 * j), l, font=F, fill=(0, 0, 140))
    y = head_h
    for s in strips:
        pan.paste(s.convert('RGB'), (0, y)); y += s.size[1] + 4
    d.line((0, H - 3, W, H - 3), fill=(200, 0, 0), width=3)
    panels.append(pan); index.append((k, num))
sheets = []
cur, h = [], 0
for p in panels:
    if cur and h + p.size[1] > 2400:
        sheets.append(cur); cur, h = [], 0
    cur.append(p); h += p.size[1]
if cur:
    sheets.append(cur)
for s_i, sh in enumerate(sheets):
    im = Image.new('RGB', (W, sum(p.size[1] for p in sh)), 'white'); y = 0
    for p in sh:
        im.paste(p, (0, y)); y += p.size[1]
    im.save(f'review/th_{s_i:02d}.png')
json.dump(index, open('review/index.json', 'w'))
print(len(panels), 'stanzas on', len(sheets), 'sheets')
