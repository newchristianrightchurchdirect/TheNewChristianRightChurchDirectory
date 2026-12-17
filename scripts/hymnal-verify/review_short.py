"""Review sheets for hymns whose page prints more stanzas than we have.
Each panel: our stanzas' first lines + our last stanza (for layout), up to 3 draft stanzas from the same hymn in our
other hymnals (stanzas we don't have), then every text row of the page image(s).
usage (work dir): python review_short.py <book> <img-folder-under-hymnal-media> <done.json or ->  -> review/<book>/s_NNN.png
"""
import glob, json, os, re, sys, textwrap, unicodedata
sys.stdout.reconfigure(encoding='utf-8')
from PIL import Image, ImageDraw, ImageFont
WEB = '/home/dustin/Websites/church-directory/public'
F = ImageFont.truetype('/usr/share/fonts/liberation-sans-fonts/LiberationSans-Regular.ttf', 16); FB = ImageFont.truetype('/usr/share/fonts/liberation-sans-fonts/LiberationSans-Bold.ttf', 17)
W = 1100
book = sys.argv[1]
done = set(json.load(open(sys.argv[3], encoding='utf-8'))['final']) if len(sys.argv) > 3 and sys.argv[3] != '-' else set()
T = lambda t: re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', re.sub(r'\(.*?\)', '', t or '')).encode('ascii', 'ignore').decode().lower())
Wd = lambda t: {w for w in re.findall(r'[a-z]+', t.lower()) if len(w) >= 3}
H = {h['number']: h for h in json.load(open(f'{WEB}/hymnal-data/{book}.json', encoding='utf-8'))['hymns']}
pool = {}
for f in glob.glob(f'{WEB}/hymnal-data/*.json'):
    if book in f:
        continue
    try:
        d = json.load(open(f, encoding='utf-8'))
    except Exception:
        continue
    for h in d.get('hymns', []) if isinstance(d, dict) else []:
        if h.get('verses'):
            src = f'{os.path.basename(f)[:-5]} {h["number"]}'
            pool.setdefault(T(h['title']), []).append((src, h))
            pool.setdefault(T(str(h['verses'][0]['text']).split('\n')[0]), []).append((src, h))
counts = [c for c in json.load(open(f'count_{book}.json')) if c[1] and c[1] > c[2] and c[0] not in done]
os.makedirs(f'review/{book}', exist_ok=True)
panels = []
for num, pm, ours in counts:
    h = H[num]
    lines = [(FB, (160, 0, 0), f'{book} #{num} {h["title"]} — page numbers stanzas to {pm}, we have {ours}')]
    for v in h['verses']:
        lines.append((F, (90, 90, 90), f'  ours {"C" if v.get("isChorus") else v.get("number")}: ' + str(v['text']).split('\n')[0][:90]))
    for v in [v for v in h['verses'] if not v.get('isChorus')][-1:]:
        lines.append((F, (150, 70, 0), '  our last stanza (layout): ' + repr(str(v['text']))[:160]))
    ow = [Wd(str(v['text'])) for v in h['verses']]
    cands, seenw = [], []
    for src, sh in pool.get(T(h['title']), []) + (pool.get(T(str(h['verses'][0]['text']).split('\n')[0]), []) if h.get('verses') else []):
        for v in sh['verses']:
            tw = Wd(str(v['text']))
            if not tw or v.get('isChorus') or any(o and len(tw & o) / len(tw | o) >= 0.4 for o in ow) or \
                    any(len(tw & s) / len(tw | s) >= 0.6 for s in seenw):
                continue
            seenw.append(tw); cands.append((src, str(v['text'])))
    for src, t in cands[:3]:
        lines.append((FB, (0, 110, 0), f'  draft from {src}:'))
        for l in t.split('\n'):
            for w in textwrap.wrap(l, 115) or ['']:
                lines.append((F, (0, 0, 140), '      ' + w))
    strips = []
    u = h.get('sheetMusicUrl') or ''
    imgs = [WEB + u] if u.endswith(('.png', '.jpg')) else sorted(glob.glob(glob.escape((WEB + u)[:-4]) + '.[0-9]*.jpg'))
    for p in imgs:
        o = f'ocr/{book}/{os.path.basename(p)}.json'
        im = Image.open(p).convert('L'); hh = im.size[1]
        toks = json.load(open(o, encoding='utf-8')) if os.path.exists(o) else [(y, 0, '') for y in range(0, hh, 30)]
        ys = sorted({int(y) for y, x, t in toks if y > hh * 0.06})
        spans = []
        for y in ys:
            if spans and y - spans[-1][1] <= 40:
                spans[-1][1] = y
            else:
                spans.append([y, y])
        for a, b in spans:
            y0, y1 = max(0, a - 16), min(hh, b + 16)
            strips.append(im.crop((0, y0, im.size[0], y1)).resize((W, max(1, int((y1 - y0) * W / im.size[0])))))
    head = 8 + 20 * len(lines)
    Hh = head + sum(s.size[1] + 3 for s in strips) + 8
    pan = Image.new('RGB', (W, Hh), 'white'); dr = ImageDraw.Draw(pan)
    for j, (f, c, t) in enumerate(lines):
        dr.text((6, 4 + 20 * j), t, font=f, fill=c)
    y = head
    for s in strips:
        pan.paste(s.convert('RGB'), (0, y)); y += s.size[1] + 3
    dr.line((0, Hh - 3, W, Hh - 3), fill=(200, 0, 0), width=3)
    panels.append(pan)
sheets, cur, hh = [], [], 0
for p in panels:
    if cur and hh + p.size[1] > 2700:
        sheets.append(cur); cur, hh = [], 0
    cur.append(p); hh += p.size[1]
if cur:
    sheets.append(cur)
for i, sh in enumerate(sheets):
    im = Image.new('RGB', (W, sum(p.size[1] for p in sh)), 'white'); y = 0
    for p in sh:
        im.paste(p, (0, y)); y += p.size[1]
    im.save(f'review/{book}/s_{i:03d}.png')
print(len(panels), 'hymns on', len(sheets), 'sheets')
