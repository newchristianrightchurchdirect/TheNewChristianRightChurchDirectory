import { PrismaClient } from '@prisma/client'
import { writeFileSync, mkdirSync } from 'fs'

// Writes the rows scripts/research-fetch/fetch.py gathers material for.
//   npx tsx prisma/export-research-fetch-queue.ts            -> the live single_issue queue (same test as _siq.ts)
//   npx tsx prisma/export-research-fetch-queue.ts 4411 4418  -> just these ids (used by the tests)
const p = new PrismaClient()
const done = (n: string | null) => {
  const c = (n || '').replace(/\bnot\s+(individually verified|researched)/gi, '')
  return /FULL standard applied|individually verified|read individually|full review to standard|Qualification confirmed/i.test(c)
}

async function main() {
  const ids = process.argv.slice(2).map(Number).filter(Boolean)
  const select = { id: true, name: true, address: true, city: true, state: true, zip: true, denomination: true,
    leadership: true, website: true, recordFlag: true, researchNote: true, culturalEngagement: true }
  let rows = ids.length
    ? await p.church.findMany({ where: { id: { in: ids } }, select })
    : (await p.church.findMany({ where: { culturalEngagement: 'single_issue', approved: true }, select, orderBy: { id: 'asc' } }))
        .filter(r => !(r.recordFlag || '').includes('duplicate_of') && !done(r.researchNote))
  const out = rows.map(r => ({
    id: r.id, name: r.name, address: r.address, city: r.city, state: r.state, zip: r.zip,
    denomination: r.denomination, website: r.website,
    // pastor names: "Pastor: A B" / "Pastors: A; B" / "Senior Pastor: A" etc.
    pastors: [...(r.leadership || '').matchAll(/(?:Pastors?|Elders?|Lead Pastor|Senior Pastor)[^:]*:\s*([^.(]+)/g)]
      .flatMap(m => m[1].split(/;|,| and /)).map(s => s.trim()).filter(s => /^[A-Z][a-z]+\.? [A-Z]/.test(s)).slice(0, 4),
  }))
  mkdirSync('data/research-fetch', { recursive: true })
  const file = ids.length ? 'data/research-fetch/queue-test.json' : 'data/research-fetch/queue.json'
  writeFileSync(file, JSON.stringify(out, null, 1))
  console.log(`${out.length} rows -> ${file}`)
  await p.$disconnect()
}
main()
