"""Gather research material for queued churches so a reviewer reads excerpts instead of searching.

No AI in this step. For each church it:
  1. finds the church's website: the recorded one, else name-as-domain guesses (the 2026-11 lesson:
     "no website" was wrong for 8 of 10 photographers whose name was their domain), accepted only
     when the page names the church's city or one of its pastors
  2. crawls that site: home page plus up to MAX_PAGES same-site links that look like beliefs,
     staff, leadership, about, ministries, school or sermon pages
  3. searches the web IF a search key is configured (BRAVE_API_KEY): the church, each pastor, and
     each pastor against the six markers, and fetches the top results
  4. cuts every page down to keyword windows (pastor names, the six markers, the conservative
     floor, denominations, schools) and writes a dossier per church, every excerpt with its URL

Output: data/research-fetch/dossiers/<id>.json (pages + excerpts) and <id>.md (for reading).
usage: python scripts/research-fetch/fetch.py [--queue data/research-fetch/queue.json] [--limit N] [--ids 1,2]
"""
import argparse, hashlib, html, json, os, re, sys, time
from urllib.parse import urljoin, urlparse, quote_plus

import requests

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'data', 'research-fetch')
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
MAX_PAGES = 14
TIMEOUT = 20
SKIP_HOSTS = ('facebook.com', 'instagram.com', 'x.com', 'twitter.com', 'tiktok.com', 'linkedin.com',
              'youtube.com', 'google.com', 'apple.com', 'spotify.com', 'amazon.com', 'pinterest.com',
              'archive.org', 'tavily.com', 'wikipedia.org')
MAX_TEXT = 120_000  # longer pages are books/directories, not church pages
PAGE_HINT = re.compile(r'about|belie|faith|doctrin|confess|statement|staff|leader|pastor|elder|who-we-are|'
                       r'our-team|team|ministr|school|academy|sermon|history|distinctive|values|mission', re.I)
PARKED = re.compile(r'domain (is )?for sale|buy this domain|parked free|godaddy|this domain may be for sale|'
                    r'sedo|hugedomains|domain has expired', re.I)

TOPICS = {
    'abolition': r'abolish|abolition|equal protection|personhood|prenatal|criminali[sz]|end abortion|pro-?life|abortion',
    'eschatology': r'postmillenn|post-millenn|amillenn|premillenn|dispensation|pre-?trib|rapture|millennium|millennial',
    'theonomy': r'theonom|god.s law|biblical law|general equity|penal sanction',
    'christian_nationalism': r'christian nation|christendom|nationalis|sphere sovereignty|kuyper|civil magistrate|lordship of christ over|kingship of christ|mediatorial|public square',
    'zionism': r'zion|israel|jewish state|jews',
    'patriarchy_floor': r'complementar|egalitar|patriarch|headship|women (may|can|serve|in)|woman pastor|female pastor|ordain|ordination|qualified men|men only|husband and wife|co-?pastor',
    'sexuality_floor': r'marriage|homosexual|lgbt|same-sex|gender|transgender|one man and one woman|male and female',
    'denomination': r'southern baptist|\bsbc\b|baptist convention|reformed baptist|1689|london baptist|westminster|\bpca\b|\bopc\b|crec|rpcna|assemblies of god|nazarene|methodist|church of god|grace brethren|charis|fellowship of evangelical|\bfire\b|calvary chapel|acts 29|independent|non-?denominational|presbyterian|reformed|lutheran|anglican|pentecostal|charismatic|wesleyan|evangelical free|\befca\b|christian and missionary|\bc&ma\b|vineyard',
    'education': r'classical|academy|christian school|homeschool|seminary|bible institute|accs|circe',
    'leadership': r'senior pastor|lead pastor|pastor|elder|deacon|staff|founded|planted',
}
TOPIC_RE = {k: re.compile(v, re.I) for k, v in TOPICS.items()}
STATE_NAMES = {'OH': 'Ohio', 'KY': 'Kentucky', 'IN': 'Indiana', 'MI': 'Michigan', 'NE': 'Nebraska', 'IA': 'Iowa',
               'MO': 'Missouri', 'PA': 'Pennsylvania', 'WV': 'West Virginia', 'TN': 'Tennessee', 'IL': 'Illinois'}

S = requests.Session()
S.headers.update({'User-Agent': UA, 'Accept-Language': 'en-US,en;q=0.9'})
_last = {}


def get(url):
    host = urlparse(url).netloc
    wait = 1.2 - (time.time() - _last.get(host, 0))
    if wait > 0:
        time.sleep(wait)
    _last[host] = time.time()
    try:
        r = S.get(url, timeout=TIMEOUT, allow_redirects=True)
        ct = r.headers.get('content-type', '')
        if r.status_code != 200 or ('html' not in ct and 'text' not in ct):
            return None, r.status_code, r.url
        r.encoding = r.encoding or 'utf-8'
        return r.text, 200, r.url
    except requests.RequestException as e:
        return None, type(e).__name__, url


def to_text(raw):
    t = re.sub(r'(?is)<(script|style|noscript|svg|template)[^>]*>.*?</\1>', ' ', raw)
    t = re.sub(r'(?i)<br\s*/?>|</(p|div|li|h[1-6]|tr|section)>', '\n', t)
    t = re.sub(r'(?s)<[^>]+>', ' ', t)
    t = html.unescape(t)
    t = re.sub(r'[ \t\r\f\v]+', ' ', t)
    t = re.sub(r'\n\s*\n+', '\n', t)
    return t.strip()


def title_of(raw):
    m = re.search(r'(?is)<title[^>]*>(.*?)</title>', raw or '')
    return html.unescape(re.sub(r'\s+', ' ', m.group(1))).strip()[:120] if m else ''


def links_of(raw, base):
    out = []
    for href, label in re.findall(r'(?is)<a[^>]+href=["\']([^"\'#]+)["\'][^>]*>(.*?)</a>', raw or ''):
        u = urljoin(base, href.strip())
        if u.startswith('http'):
            out.append((u.split('#')[0], re.sub(r'<[^>]+>', ' ', label).strip()))
    return out


def slug_variants(name, city):
    base = re.sub(r'[^a-z0-9 ]', '', name.lower().replace('&', 'and'))
    words = base.split()
    no_church = [w for w in words if w not in ('church', 'the', 'of')]
    c = (city or '').lower().replace(' ', '')
    no_filler = [w for w in words if w not in ('the', 'of')]
    cands = {''.join(words), ''.join(no_filler), ''.join(no_church), ''.join(no_church) + 'church',
             ''.join(words) + c, ''.join(no_filler) + c}
    if len(no_church) > 1:
        ini = ''.join(w[0] for w in no_church)
        cands |= {ini + c, ini + 'church' + c, ini + 'church'}
    return [c for c in cands if 4 <= len(c) <= 40]


def accept_site(text, row):
    """A guessed domain is the church only if the page names its city or one of its pastors."""
    low = text.lower()
    if PARKED.search(low[:3000]):
        return False, 'parked'
    st = (row.get('state') or '').upper()
    state_ok = bool(st) and (re.search(rf'\b{st}\b', text) or STATE_NAMES.get(st, '#').lower() in low)
    city = (row.get('city') or '').lower()
    # the city alone is not enough when the church is named after it (Oxford Baptist in Oxford, NC)
    if city and re.search(rf'\b{re.escape(city)}\b', low) and state_ok:
        return True, f"names {row['city']}, {st}"
    for p in row.get('pastors') or []:
        parts = p.split()
        # full name (first and last), not a bare surname: "Allen" alone matches too many churches
        if len(parts) >= 2 and re.search(rf'{re.escape(parts[0].lower())}\W+(?:\w+\.?\s+)?{re.escape(parts[-1].lower())}', low):
            return True, f'names {p}'
    return False, 'city and pastors absent'


def find_site(row, log):
    if row.get('website'):
        return row['website'], 'recorded'
    for slug in slug_variants(row['name'], row.get('city')):
        for tld in ('org', 'com', 'net', 'church'):
            url = f'https://{slug}.{tld}/'
            raw, code, final = get(url)
            if not raw:
                log.append(f'guess {url}: {code}')
                continue
            ok, why = accept_site(to_text(raw), row)
            log.append(f'guess {url} -> {final}: {"ACCEPTED, " if ok else "rejected, "}{why}')
            if ok:
                return final, f'guessed domain ({why})'
    return None, 'no site found'


def crawl(site, log):
    pages, seen = [], set()
    raw, code, final = get(site)
    if not raw:
        log.append(f'site {site}: {code}')
        return pages
    host = urlparse(final).netloc.replace('www.', '')
    queue = [(final, 'home', raw)]
    cands = []
    for u, label in links_of(raw, final):
        h = urlparse(u).netloc.replace('www.', '')
        if h == host and (PAGE_HINT.search(urlparse(u).path) or PAGE_HINT.search(label)):
            cands.append(u)
    for u in dict.fromkeys(cands):
        if len(queue) >= MAX_PAGES:
            break
        queue.append((u, 'link', None))
    for u, kind, r in queue:
        if u in seen:
            continue
        seen.add(u)
        if r is None:
            r, code, u2 = get(u)
            if not r:
                log.append(f'page {u}: {code}')
                continue
        pages.append({'url': u, 'title': title_of(r), 'source': 'site', 'text': to_text(r)})
    return strip_boilerplate(pages)


def strip_boilerplate(pages):
    """Drop lines (menus, footers) that repeat on most of a site's pages, so excerpts are content."""
    if len(pages) < 3:
        return pages
    from collections import Counter
    cnt = Counter()
    for p in pages:
        cnt.update({ln.strip() for ln in p['text'].split('\n') if len(ln.strip()) > 20})
    common = {ln for ln, c in cnt.items() if c >= max(3, len(pages) // 2)}
    for p in pages:
        p['text'] = '\n'.join(ln for ln in p['text'].split('\n') if ln.strip() not in common)
    return pages


def brave(q, log):
    key = os.environ.get('BRAVE_API_KEY')
    if not key:
        return []
    try:
        r = requests.get('https://api.search.brave.com/res/v1/web/search', params={'q': q, 'count': 8, 'country': 'us'},
                         headers={'X-Subscription-Token': key, 'Accept': 'application/json'}, timeout=TIMEOUT)
        time.sleep(1.1)  # free plan: 1 query/second
        if r.status_code != 200:
            log.append(f'search "{q}": HTTP {r.status_code}')
            return []
        res = r.json().get('web', {}).get('results', [])
        return [{'q': q, 'url': x['url'], 'title': x.get('title', ''), 'snippet': to_text(x.get('description', ''))} for x in res]
    except requests.RequestException as e:
        log.append(f'search "{q}": {type(e).__name__}')
        return []


def tavily(q, log):
    """Tavily free plan: 1,000 credits a month, no card; a basic search costs 1 credit."""
    key = os.environ.get('TAVILY_API_KEY')
    if not key:
        return []
    try:
        r = requests.post('https://api.tavily.com/search', json={'query': q, 'max_results': 8, 'search_depth': 'basic'},
                          headers={'Authorization': f'Bearer {key}'}, timeout=TIMEOUT)
        if r.status_code != 200:
            log.append(f'search "{q}": HTTP {r.status_code}')
            return []
        res = r.json().get('results', [])
        return [{'q': q, 'url': x['url'], 'title': x.get('title', ''), 'snippet': (x.get('content') or '')[:300]} for x in res]
    except requests.RequestException as e:
        log.append(f'search "{q}": {type(e).__name__}')
        return []


def search(q, log):
    return tavily(q, log) if os.environ.get('TAVILY_API_KEY') else brave(q, log)


def search_pages(row, log, have):
    if not (os.environ.get('TAVILY_API_KEY') or os.environ.get('BRAVE_API_KEY')):
        log.append('web search skipped: no TAVILY_API_KEY or BRAVE_API_KEY set')
        return [], []
    place = f"{row.get('city') or ''} {row.get('state') or ''}".strip()
    qs = [f'"{row["name"]}" {place}', f'"{row["name"]}" {place} pastor']
    for p in (row.get('pastors') or [])[:2]:
        qs.append(f'"{p}" pastor {place}')
        qs.append(f'"{p}" abolition OR postmillennial OR theonomy OR "Christian nationalism" OR Zionism OR patriarchy')
    results, pages = [], []
    for q in qs:
        res = search(q, log)
        results += res
        for x in res[:3]:
            u = x['url']
            if u in have or any(h in urlparse(u).netloc for h in SKIP_HOSTS):
                continue
            have.add(u)
            raw, code, final = get(u)
            if raw:
                text = to_text(raw)
                if len(text) > MAX_TEXT:
                    log.append(f'result {u}: skipped, {len(text)} chars (a book or directory, not a church page)')
                    continue
                low = text.lower()
                if row['name'].lower() not in low and not any(p.lower() in low for p in row.get('pastors') or []):
                    log.append(f'result {u}: skipped, names neither the church nor a pastor')
                    continue
                pages.append({'url': final, 'title': title_of(raw), 'source': f'search: {q}', 'text': text})
            else:
                log.append(f'result {u}: {code}')
    return results, pages


def excerpts(pages, row, width=220):
    names = [p for p in row.get('pastors') or []] + [row['name']]
    name_re = re.compile('|'.join(re.escape(n.split()[-1]) if ' ' in n else re.escape(n) for n in names if n), re.I)
    out, seen = [], set()
    for pg in pages:
        t = pg['text']
        hits = []
        for topic, rx in list(TOPIC_RE.items()) + [('names', name_re)]:
            for m in rx.finditer(t):
                hits.append((m.start(), m.end(), topic))
        hits.sort()
        last_end = -1
        for s, e, topic in hits:
            if s < last_end:  # inside the previous window
                continue
            a, b = max(0, s - width), min(len(t), e + width)
            snip = re.sub(r'\s+', ' ', t[a:b]).strip()
            key = hashlib.md5(snip[30:-30].lower().encode()).hexdigest()
            if key in seen:
                continue
            seen.add(key)
            topics = sorted({tp for tp, rx in list(TOPIC_RE.items()) + [('names', name_re)] if rx.search(snip)})
            out.append({'url': pg['url'], 'topics': topics, 'text': snip})
            last_end = b
    return out


DIRECTORY_HOSTS = ('churchfinder', 'faithstreet', 'churcheslist', 'usachurches', 'disciplepair', 'mapquest', 'yelp',
                   'bible.com', 'podcasts', 'player.fm', 'buzzsprout', 'subsplash', 'sermonaudio', 'linkedin', 'fecministries',
                   'scbo.org', 'thevillagereporter', 'naicslist', 'pewsearch', 'churchstaffing', 'ivy.fm', 'omny.fm')


def site_from_results(row, results, log, have):
    """A search result on the church's own domain: its home page must pass the same city+state test."""
    words = [w for w in re.sub(r'[^a-z ]', '', row['name'].lower()).split() if w not in ('church', 'the', 'of', 'community')]
    tried = set()
    for x in results:
        host = urlparse(x['url']).netloc.lower().replace('www.', '')
        if host in tried or any(h in host for h in SKIP_HOSTS + DIRECTORY_HOSTS):
            continue
        if not any(w[:5] in host.replace('-', '') for w in words if len(w) >= 4):
            continue  # the church's own domain carries its name
        tried.add(host)
        root = f'https://{host}/'
        raw, code, final = get(root)
        if not raw:
            continue
        ok, why = accept_site(to_text(raw), row)
        log.append(f'site from search {root}: {"ACCEPTED, " if ok else "rejected, "}{why}')
        if ok:
            pages = [p for p in crawl(final, log) if p['url'] not in have]
            have.update(p['url'] for p in pages)
            return final, f'found by search ({why})', pages
    return None, 'no site found', []


def dossier(row):
    log, have = [], set()
    site, how = find_site(row, log)
    pages = crawl(site, log) if site else []
    have.update(p['url'] for p in pages)
    results, spages = search_pages(row, log, have)
    if not site:
        site, how, extra = site_from_results(row, results, log, have)
        pages += extra
    pages += spages
    ex = excerpts(pages, row)
    return {'row': row, 'site': site, 'siteHow': how, 'log': log, 'searchResults': results,
            'pages': [{k: v for k, v in p.items()} for p in pages], 'excerpts': ex,
            'fetchedAt': time.strftime('%Y-%m-%d %H:%M')}


ORDER = ['leadership', 'names', 'denomination', 'patriarchy_floor', 'sexuality_floor', 'abolition', 'eschatology',
         'theonomy', 'christian_nationalism', 'zionism', 'education']


def write(d):
    os.makedirs(os.path.join(OUT, 'dossiers'), exist_ok=True)
    r = d['row']
    base = os.path.join(OUT, 'dossiers', str(r['id']))
    json.dump(d, open(base + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    L = [f"# #{r['id']} {r['name']} — {r.get('city')}, {r.get('state')}",
         f"Petition pastors: {', '.join(r.get('pastors') or []) or '—'} · fetched {d['fetchedAt']}",
         f"Site: {d['site'] or '—'} ({d['siteHow']}) · {len(d['pages'])} pages · {len(d['excerpts'])} excerpts", '']
    if d['searchResults']:
        L.append('## Search results')
        for x in d['searchResults']:
            L.append(f"- [{x['title'][:80]}]({x['url']}) — {x['snippet'][:160]}")
        L.append('')
    L.append('## Pages')
    for p in d['pages']:
        L.append(f"- {p['title'] or '(no title)'} — {p['url']} ({len(p['text'])} chars, {p['source']})")
    L.append('')
    for topic in ORDER:
        xs = [x for x in d['excerpts'] if topic in x['topics']]
        if not xs:
            continue
        L.append(f'## {topic}')
        for x in xs[:12]:
            L.append(f"- …{x['text']}… — {x['url']}")
        L.append('')
    L.append('## Log')
    L += [f'- {x}' for x in d['log']]
    open(base + '.md', 'w', encoding='utf-8').write('\n'.join(L))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--queue', default=os.path.join(OUT, 'queue.json'))
    ap.add_argument('--limit', type=int, default=0)
    ap.add_argument('--ids', default='')
    ap.add_argument('--skip-done', action='store_true', help='skip rows that already have a dossier')
    a = ap.parse_args()
    rows = json.load(open(a.queue, encoding='utf-8'))
    if a.ids:
        want = {int(x) for x in a.ids.split(',')}
        rows = [r for r in rows if r['id'] in want]
    if a.skip_done:
        rows = [r for r in rows if not os.path.exists(os.path.join(OUT, 'dossiers', f"{r['id']}.json"))]
    if a.limit:
        rows = rows[:a.limit]
    for i, r in enumerate(rows, 1):
        t0 = time.time()
        d = dossier(r)
        write(d)
        print(f"[{i}/{len(rows)}] #{r['id']} {r['name']}: site={d['site'] or '-'} pages={len(d['pages'])} "
              f"excerpts={len(d['excerpts'])} ({time.time() - t0:.0f}s)", flush=True)


if __name__ == '__main__':
    main()
