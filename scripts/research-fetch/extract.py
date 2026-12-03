"""Optional second step: a LOCAL model (Ollama) pulls quotes out of a dossier — then code checks them.

The model is not trusted. It is asked for short claims, each with a quote copied from the excerpts
and the URL it came from. Every quote is then checked mechanically against the saved page text:
  verified   - the quote appears word for word on that page (whitespace, quote marks and case ignored)
  dropped    - it does not: the model paraphrased or invented it; the claim is discarded and counted
A reviewer only ever sees verified quotes, each with its URL, so a hallucination can cost a dropped
line but can never become a "fact". Claims are leads for the reviewer, not findings.

usage: python scripts/research-fetch/extract.py [--model qwen2.5:7b] [--ids 1,2] [--all]
"""
import argparse, glob, json, os, re, sys, time
import requests

sys.stdout.reconfigure(encoding='utf-8')
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DOSS = os.path.join(ROOT, 'data', 'research-fetch', 'dossiers')
OLLAMA = os.environ.get('OLLAMA_URL', 'http://localhost:11434')
FIELDS = ['senior_pastor', 'other_pastors', 'denomination', 'confession', 'women_in_office', 'marriage_sexuality',
          'abortion', 'eschatology', 'theonomy', 'christian_nationalism', 'zionism', 'school_or_education']

PROMPT = """You are extracting facts about ONE church: {name} in {city}, {state}.
Below are excerpts from web pages, each followed by its URL.

Return JSON: {{"claims": [{{"field": ..., "value": ..., "quote": ..., "url": ...}}]}}
- field is one of: {fields}
- value: a few words stating the fact (e.g. "Senior Pastor: John Smith")
- quote: copy 5 to 40 words EXACTLY, character for character, from the excerpt that proves it. Do not change a word.
- url: the URL printed after that excerpt
- Only include a claim if an excerpt states it. If nothing supports a field, leave it out. Never guess.

EXCERPTS:
{excerpts}
"""


def norm(s):
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').replace('–', '-').replace('—', '-')
    return re.sub(r'\s+', ' ', s).strip().lower()


def build_context(d, limit=14000):
    out, n = [], 0
    order = ['leadership', 'names', 'denomination', 'patriarchy_floor', 'sexuality_floor', 'abolition',
             'eschatology', 'theonomy', 'christian_nationalism', 'zionism', 'education']
    seen = set()
    for t in order:
        for x in d['excerpts']:
            if t in x['topics'] and id(x) not in seen:
                line = f"[{x['text']}] URL: {x['url']}"
                if n + len(line) > limit:
                    return '\n'.join(out)
                out.append(line); n += len(line); seen.add(id(x))
    return '\n'.join(out)


def ask(model, prompt):
    r = requests.post(f'{OLLAMA}/api/generate', json={'model': model, 'prompt': prompt, 'format': 'json', 'stream': False,
                      'options': {'temperature': 0, 'num_ctx': 8192}}, timeout=600)
    r.raise_for_status()
    return json.loads(r.json()['response'])


def verify(d, claims):
    pages = {p['url']: norm(p['text']) for p in d['pages']}
    alltext = ' '.join(pages.values())
    ok, dropped = [], []
    for c in claims if isinstance(claims, list) else []:
        if not isinstance(c, dict):
            continue
        q = norm(str(c.get('quote', '')))
        if len(q.split()) < 4:
            dropped.append({**c, 'why': 'quote too short'}); continue
        where = pages.get(c.get('url'))
        if where is not None and q in where:
            ok.append({**c, 'check': 'verbatim on cited page'})
        elif q in alltext:
            url = next(u for u, t in pages.items() if q in t)
            ok.append({**c, 'url': url, 'check': 'verbatim, but on a different page than cited (URL corrected)'})
        else:
            dropped.append({**c, 'why': 'quote not found on any fetched page'})
    return ok, dropped


def run(path, model):
    d = json.load(open(path, encoding='utf-8'))
    if not d['excerpts']:
        d['claims'], d['claimsDropped'] = [], []
        return d, 0.0
    r = d['row']
    prompt = PROMPT.format(name=r['name'], city=r.get('city'), state=r.get('state'), fields=', '.join(FIELDS),
                           excerpts=build_context(d))
    t0 = time.time()
    try:
        claims = ask(model, prompt).get('claims', [])
    except Exception as e:  # noqa: BLE001
        claims = []
        d.setdefault('log', []).append(f'extract: {type(e).__name__}: {e}')
    ok, dropped = verify(d, claims)
    d['claims'], d['claimsDropped'], d['claimsModel'] = ok, dropped, model
    json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    md = path[:-5] + '.md'
    txt = open(md, encoding='utf-8').read().split('\n## Verified quotes')[0]
    lines = [f'\n## Verified quotes ({model}: {len(ok)} kept, {len(dropped)} dropped as not verbatim)']
    for c in ok:
        lines.append(f"- **{c.get('field')}** — {c.get('value')}: “{c.get('quote')}” — {c.get('url')}")
    open(md, 'w', encoding='utf-8').write(txt.rstrip() + '\n' + '\n'.join(lines) + '\n')
    return d, time.time() - t0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--model', default='qwen2.5:7b')
    ap.add_argument('--ids', default='')
    a = ap.parse_args()
    paths = sorted(glob.glob(os.path.join(DOSS, '*.json')))
    if a.ids:
        want = set(a.ids.split(','))
        paths = [p for p in paths if os.path.basename(p)[:-5] in want]
    for p in paths:
        d, secs = run(p, a.model)
        print(f"#{d['row']['id']}: {len(d['claims'])} verified, {len(d['claimsDropped'])} dropped ({secs:.0f}s)", flush=True)


if __name__ == '__main__':
    main()
