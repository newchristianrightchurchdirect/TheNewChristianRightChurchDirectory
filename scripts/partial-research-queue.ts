// Writes data/partial-research-queue.md: every approved church still flagged signature_only or partial_research, grouped by state,
// marked PARTIAL (researched in part, with the latest partial note's reason) or UNTOUCHED (signature only).
// Re-run after each research batch:  npx tsx scripts/partial-research-queue.ts
import { PrismaClient } from '@prisma/client'
import { writeFileSync } from 'fs'
const p = new PrismaClient()
async function main() {
  const rows = await p.church.findMany({ where: { approved: true, NOT: { recordFlag: { contains: 'no_public_info' } }, OR: [{ recordFlag: { contains: 'signature_only' } }, { recordFlag: { contains: 'partial_research' } }] },
    select: { id: true, name: true, city: true, state: true, recordFlag: true, researchNote: true }, orderBy: [{ state: 'asc' }, { id: 'asc' }] })
  const out: string[] = [`# Partial-research queue`, ``, `Generated ${new Date().toISOString().slice(0, 10)} by \`scripts/partial-research-queue.ts\` — approved rows still \`signature_only\` (petition rows) or \`partial_research\` (non-petition rows researched in part).`,
    `PARTIAL = researched in part (latest reason quoted); UNTOUCHED = only the petition signature so far.`, ``]
  const byState: Record<string, typeof rows> = {}
  for (const r of rows) (byState[r.state || '?'] ||= []).push(r)
  const tally: string[] = []
  for (const [st, list] of Object.entries(byState)) {
    const part = list.filter(r => /PARTIAL RESEARCH/.test(r.researchNote || ''))
    tally.push(`${st} ${list.length} (${part.length} partial)`)
    out.push(`## ${st} — ${list.length} rows, ${part.length} partial`, ``)
    for (const r of list) {
      const n = r.researchNote || ''
      const i = n.lastIndexOf('=== PARTIAL RESEARCH')
      let why = ''
      if (i >= 0) { const body = n.slice(n.indexOf('===\n', i + 4) + 4).split('\n=== ')[0].replace(/\s+/g, ' ').trim(); why = body.length > 260 ? body.slice(0, 257) + '…' : body }
      const date = i >= 0 ? (n.slice(i).match(/PARTIAL RESEARCH (\d{4}-\d\d-\d\d)/) || [])[1] : ''
      const flags = (r.recordFlag || '').split(';').filter(f => f && f !== 'signature_only' && f !== 'partial_research').join(', ')
      out.push(`- **#${r.id} ${r.name}**, ${r.city || '?'} — ${i >= 0 ? `PARTIAL ${date}` : 'UNTOUCHED'}${flags ? ` · flags: ${flags}` : ''}${why ? `\n  ${why}` : ''}`)
    }
    out.push('')
  }
  out.splice(4, 0, `**Totals:** ${rows.length} rows — ${tally.join(' · ')}`, ``)
  writeFileSync('data/partial-research-queue.md', out.join('\n'))
  console.log(rows.length, tally.join(' · '))
  await p.$disconnect()
}
main()
