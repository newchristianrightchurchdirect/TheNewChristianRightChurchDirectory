"""Second pass on Sacred Harp continuation pages: the ones SHARED with the next song.

add_continuation_pages.py (2026-11-26) restored continuation pages that carry no song number of
their own, and deliberately skipped pages that ALSO start the next numbered song (e.g. printed
page 515 = "JOYFUL. Concluded" on top + FEDERAL STREET below), reasoning that the page is already
served as the next song's sheet. In practice that left 42 songs whose own sheet stops mid-song
(513 JOYFUL ends at "to meet to part no more"), and their lyrics were transcribed from the
truncated sheet. Found 2026-12-03 by matching every "<TUNE>. Continued/Concluded" heading in the
source book's text layer against each song's sheet page count.

This appends those pages (the whole page; the next song's start shows below the conclusion) to
each owning song's sheet PDF. Backups go OUTSIDE public/ (the R2 uploader ships everything there).
Then: python scripts/render-sheet-images.py public/hymnal-media/sh-sheet
      node scripts/upload-hymnal-media-to-r2.mjs --only=sh-sheet/
usage: python scripts/sacred-harp-repair/add_shared_continuations.py [--dry]
"""
import json, os, re, shutil, sys, unicodedata
import fitz
from pypdf import PdfReader, PdfWriter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..')
SRC = r'C:\Users\Dustina\NXR Hymnal\Source PDFs\The Sacred harp _ the best collection of sacred songs.pdf'
DATA = os.path.join(ROOT, 'public', 'hymnal-data', 'sacred_harp_1991.json')
OUT = os.path.join(ROOT, 'public', 'hymnal-media', 'sh-sheet')
BACKUP = r'C:\Users\Dustina\NXR Hymnal\sh-sheet-before-shared-continuations'
OFFSET = 4  # PDF page (1-based) = printed page + 4


def nm(s):
    return re.sub(r'[^A-Z]', '', unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().upper())


doc = fitz.open(SRC)
last = {}
for i in range(doc.page_count):
    for m in re.finditer(r"([A-Z][A-Z'’ .()&-]{2,40})\.?\s*(Concluded|Continued)", doc[i].get_text()):
        k = nm(m.group(1))
        last[k] = max(last.get(k, 0), i + 1 - OFFSET)

hymns = json.load(open(DATA, encoding='utf-8'))['hymns']
plan = {}
for h in hymns:
    tune = nm(h.get('tune'))
    if tune not in last:
        continue
    start = int(re.match(r'\d+', h['number']).group())
    end = last[tune]
    if not (start < end <= start + 4):  # same tune name used twice in the book (MY HOME 51 vs 560)
        continue
    url = h.get('sheetMusicUrl') or ''
    path = os.path.join(OUT, os.path.basename(url))
    if not url.endswith('.pdf') or not os.path.exists(path):
        continue
    have = len(PdfReader(path).pages)
    want = end - start + 1
    if have < want:
        plan[path] = (h['number'], h.get('tune'), list(range(start, end + 1)), have)

dry = '--dry' in sys.argv
reader = PdfReader(SRC)
for path, (num, tune, pages, have) in sorted(plan.items()):
    print(f'#{num} {tune}: {have} page(s) -> printed pages {pages}')
    if dry:
        continue
    os.makedirs(BACKUP, exist_ok=True)
    b = os.path.join(BACKUP, os.path.basename(path))
    if not os.path.exists(b):
        shutil.copy2(path, b)
    w = PdfWriter()
    for p in pages:
        w.add_page(reader.pages[p + OFFSET - 1])
    tmp = path + '.tmp'
    with open(tmp, 'wb') as f:
        w.write(f)
    assert len(PdfReader(tmp).pages) == len(pages)
    os.replace(tmp, path)
print(f'{len(plan)} songs')
