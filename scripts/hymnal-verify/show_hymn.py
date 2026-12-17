"""Panel(s) for eye-checking whole hymns: our full text above the page image(s).
usage (work dir): python show_hymn.py <book> <out.png> <number> [number ...]
"""
import glob, json, sys, textwrap
from PIL import Image, ImageDraw, ImageFont
WEB = '/home/dustin/Websites/church-directory/public'
F = ImageFont.truetype('/usr/share/fonts/liberation-sans-fonts/LiberationSans-Regular.ttf', 15); FB = ImageFont.truetype('/usr/share/fonts/liberation-sans-fonts/LiberationSans-Bold.ttf', 16)
W = 1100
book, out, nums = sys.argv[1], sys.argv[2], sys.argv[3:]
H = {h['number']: h for h in json.load(open(f'{WEB}/hymnal-data/{book}.json', encoding='utf-8'))['hymns']}
panels = []
for n in nums:
    h = H[n]
    lines = [(FB, (160, 0, 0), f'{book} #{n} {h["title"]}')]
    for v in h['verses']:
        lab = 'C' if v.get('isChorus') else v.get('number')
        for i, l in enumerate(str(v['text']).split('\n')):
            for w in textwrap.wrap(l, 120) or ['']:
                lines.append((F, (0, 0, 140), (f'{lab:>3} ' if i == 0 else '    ') + w))
    u = h.get('sheetMusicUrl') or ''
    imgs = [WEB + u] if u.endswith(('.png', '.jpg')) else sorted(glob.glob(glob.escape((WEB + u)[:-4]) + '.[0-9]*.jpg'))
    pics = []
    for p in imgs:
        im = Image.open(p).convert('L')
        pics.append(im.resize((W, int(im.size[1] * W / im.size[0]))))
    head = 8 + 18 * len(lines)
    Hh = head + sum(p.size[1] + 4 for p in pics) + 6
    pan = Image.new('RGB', (W, Hh), 'white'); d = ImageDraw.Draw(pan)
    for j, (f, c, t) in enumerate(lines):
        d.text((6, 4 + 18 * j), t, font=f, fill=c)
    y = head
    for p in pics:
        pan.paste(p.convert('RGB'), (0, y)); y += p.size[1] + 4
    d.line((0, Hh - 3, W, Hh - 3), fill=(200, 0, 0), width=3)
    panels.append(pan)
im = Image.new('RGB', (W, sum(p.size[1] for p in panels)), 'white'); y = 0
for p in panels:
    im.paste(p, (0, y)); y += p.size[1]
im.save(out)
print(out, im.size)
