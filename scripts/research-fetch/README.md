# research-fetch

Gathers reading material for the research queue so the reviewer reads excerpts instead of
running 15-20 searches per church. Nothing here decides a stance; the dossiers are leads.

1. `npx tsx prisma/export-research-fetch-queue.ts` → `data/research-fetch/queue.json` (the live
   single_issue queue, same test as `prisma/_siq.ts`).
2. `python scripts/research-fetch/fetch.py [--limit N] [--skip-done]` → `data/research-fetch/dossiers/<id>.md|.json`
   - website: recorded one, else name-as-domain guesses, accepted only if the page names the
     church's city AND state, or one of its pastors (look-alike churches in other states are rejected)
   - crawls about/beliefs/staff/leadership/ministry/school/sermon pages; strips repeated menus
   - web search only if `TAVILY_API_KEY` (free: 1,000 searches a month, no card) or `BRAVE_API_KEY` is set;
     free scrape endpoints (DuckDuckGo, Bing) block bots
3. Optional: `python scripts/research-fetch/extract.py [--model qwen2.5:7b]` — a local Ollama model
   pulls claims with quotes; every quote is checked word for word against the saved page and
   dropped if absent. Only verified quotes reach the dossier.

Tests (ground truth = churches already researched by hand):
`npx tsx prisma/export-research-fetch-queue.ts 4418 4411 4400 4405 4222 4419 4415 4402 4413 4410`
then `python scripts/research-fetch/test_fetch.py` — 11 cases incl. hidden-website guessing and three
look-alike traps (Lubbock TX, Oxford NC, Charlotte NC). All pass as of 2026-12-03.

## extract.py test result (2026-12-03, qwen2.5:7b on CPU) — DO NOT RELY ON IT

5 hand-researched churches: 13 claims passed the word-for-word quote check, 4 dropped, 1 church timed
out (600 s). Of the 13 "verified" claims, 4 were WRONG even though the quote was real:
- Fearless (#4411): "Lead Pastor Andy Hahn" — the lead pastor is Chris Williams; Hahn is Executive Pastor
- Journey (#4418): "women in office: Penny Pettit" — Penny is the pastor's wife, not an officer
- Village Church (#4400): a line about Christ as head of the church filed as "eschatology"; a line about
  wives of ordained leaders filed as "women in office"
So the quote check stops invented quotes but not misread ones (~30% wrong labels here), at 40-600 s
per church. The excerpt dossiers from fetch.py (no AI) are the useful part; extract.py stays an
experiment and is not part of the nightly run.
