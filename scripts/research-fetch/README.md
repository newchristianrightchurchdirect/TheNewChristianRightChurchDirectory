# research-fetch

Gathers reading material for the research queue so the reviewer reads excerpts instead of
running 15-20 searches per church. Nothing here decides a stance; the dossiers are leads.

1. `npx tsx prisma/export-research-fetch-queue.ts` → `data/research-fetch/queue.json` (the live
   single_issue queue, same test as `prisma/_siq.ts`).
2. `python scripts/research-fetch/fetch.py [--limit N] [--skip-done]` → `data/research-fetch/dossiers/<id>.md|.json`
   - website: recorded one, else name-as-domain guesses, accepted only if the page names the
     church's city AND state, or one of its pastors (look-alike churches in other states are rejected)
   - crawls about/beliefs/staff/leadership/ministry/school/sermon pages; strips repeated menus
   - web search only if `BRAVE_API_KEY` is set (free scrape endpoints block bots)
3. Optional: `python scripts/research-fetch/extract.py [--model qwen2.5:7b]` — a local Ollama model
   pulls claims with quotes; every quote is checked word for word against the saved page and
   dropped if absent. Only verified quotes reach the dossier.

Tests (ground truth = churches already researched by hand):
`npx tsx prisma/export-research-fetch-queue.ts 4418 4411 4400 4405 4222 4419 4415 4402 4413 4410`
then `python scripts/research-fetch/test_fetch.py` — 11 cases incl. hidden-website guessing and three
look-alike traps (Lubbock TX, Oxford NC, Charlotte NC). All pass as of 2026-12-03.
