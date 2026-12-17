#!/usr/bin/env node
/**
 * Delete stale hymnal-media objects from R2 (e.g. a sheet page image that was removed locally,
 * which the site would otherwise keep showing because it probes <stem>.N.jpg until a 404).
 *
 *   node scripts/delete-hymnal-media-from-r2.mjs th-sheet/178.2.jpg baptist-sheet/426.2.jpg ...
 *   add --dry to only list what would be deleted.
 *   --stale=<prefix/>  only LIST R2 objects under that prefix that no longer exist locally (deletes nothing).
 *
 * Safety: refuses any key whose file still exists under public/hymnal-media (that one is live).
 * Env: same R2_* values as upload-hymnal-media-to-r2.mjs (.env.local).
 */
import { readFileSync, existsSync } from 'fs'
import { join } from 'path'
import { S3Client, HeadObjectCommand, DeleteObjectCommand, ListObjectsV2Command } from '@aws-sdk/client-s3'

const envFile = join(process.cwd(), '.env.local')
if (existsSync(envFile)) {
  for (const line of readFileSync(envFile, 'utf8').split(/\r?\n/)) {
    const m = line.match(/^\s*([A-Z0-9_]+)\s*=\s*(.*)\s*$/)
    if (m && !process.env[m[1]]) process.env[m[1]] = m[2].trim().replace(/^["']|["']$/g, '')
  }
}
const DRY = process.argv.includes('--dry')
const keys = process.argv.slice(2).filter(a => !a.startsWith('--'))
const { R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET } = process.env
for (const [k, v] of Object.entries({ R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET })) {
  if (!v) { console.error(`Missing env ${k}`); process.exit(1) }
}
const client = new S3Client({
  region: 'auto',
  endpoint: `https://${R2_ACCOUNT_ID}.r2.cloudflarestorage.com`,
  credentials: { accessKeyId: R2_ACCESS_KEY_ID, secretAccessKey: R2_SECRET_ACCESS_KEY },
})
const STALE = process.argv.find(a => a.startsWith('--stale='))?.slice(8)
if (STALE) {
  let token, n = 0
  do {
    const r = await client.send(new ListObjectsV2Command({ Bucket: R2_BUCKET, Prefix: STALE, ContinuationToken: token }))
    for (const o of r.Contents || []) {
      if (!existsSync(join(process.cwd(), 'public', 'hymnal-media', o.Key))) { console.log(`stale ${o.Key}`); n++ }
    }
    token = r.IsTruncated ? r.NextContinuationToken : undefined
  } while (token)
  console.log(`DONE stale:${n}`); process.exit(0)
}
let deleted = 0, absent = 0, refused = 0
for (const key of keys) {
  if (existsSync(join(process.cwd(), 'public', 'hymnal-media', key))) {
    console.log(`REFUSE ${key} (still exists locally)`); refused++; continue
  }
  const head = await client.send(new HeadObjectCommand({ Bucket: R2_BUCKET, Key: key })).catch(() => null)
  if (!head) { console.log(`absent ${key}`); absent++; continue }
  if (DRY) { console.log(`would delete ${key} (${head.ContentLength} bytes)`); continue }
  await client.send(new DeleteObjectCommand({ Bucket: R2_BUCKET, Key: key }))
  console.log(`deleted ${key}`); deleted++
}
console.log(`DONE deleted:${deleted} absent:${absent} refused:${refused}`)
