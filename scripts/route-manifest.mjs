#!/usr/bin/env node
// route-manifest.mjs -- the route manifest as data (landing-page refactor 15).
//
// Every URL the fleet publishes, derived from the content trees with the
// proven lint-cross-site-links rule, persisted at route-manifest.json
// (estate.data v1 envelope). The CI gate diffs the committed manifest against
// the derived set:
//
//   route REMOVED from the tree but still in the manifest  -> FAIL
//   route ADDED                                            -> note only
//
// A removal is the URL-death class: a page someone linked to yesterday
// silently vanishing. Blocking removals forces the decision to be conscious
// (delete the entry, add a redirect) instead of incidental (a rename that
// dropped a file). This manifest is also the safety net the URL-shortening
// migration needs: run --emit, review the diff, land the redirects together.
//
// Usage:
//   node scripts/route-manifest.mjs --emit      regenerate route-manifest.json
//   node scripts/route-manifest.mjs --check     CI gate (fail on removals)
//   node scripts/route-manifest.mjs --report    human diff summary, exit 0

import fs from 'node:fs'
import { createRequire } from 'node:module'
import path from 'node:path'

const require = createRequire(import.meta.url)
const routesLib = require('./lib/routes.cjs')

const REPO = process.cwd()
const MANIFEST = path.join(REPO, 'route-manifest.json')
const MODE = process.argv.includes('--emit')
  ? 'emit'
  : process.argv.includes('--check')
    ? 'check'
    : 'report'

const SITES = fs
  .readdirSync(path.join(REPO, 'sites'), { withFileTypes: true })
  .filter(e => e.isDirectory() && e.name !== 'main')
  .map(e => e.name)
  .sort()

function routesOf(site) {
  return routesLib.routesOf(REPO, site)
}

function derive() {
  const data = {}
  for (const site of SITES) data[site] = routesOf(site)
  return data
}

function counts(data) {
  return Object.values(data).reduce((n, r) => n + r.length, 0)
}

if (MODE === 'emit') {
  const data = derive()
  const prev = fs.existsSync(MANIFEST) ? JSON.parse(fs.readFileSync(MANIFEST, 'utf8')).data : {}
  const before = counts(prev)
  const after = counts(data)
  const envelope = {
    fmt: 'estate.data',
    ver: 1,
    kind: 'starlight-sites.route-manifest',
    updated_at: new Date().toISOString(),
    data,
  }
  fs.writeFileSync(MANIFEST, `${JSON.stringify(envelope, null, 2)}\n`)
  console.log(
    `route manifest: ${after} routes across ${SITES.length} sites (${before} before, ${after - before >= 0 ? '+' : ''}${after - before} delta)`,
  )
} else {
  if (!fs.existsSync(MANIFEST)) {
    console.error('route-manifest.json missing -- run: node scripts/route-manifest.mjs --emit')
    process.exit(2)
  }
  const committed = JSON.parse(fs.readFileSync(MANIFEST, 'utf8')).data
  const derived = derive()
  let removed = 0
  let added = 0
  const removedList = []
  for (const site of SITES) {
    const c = new Set(committed[site] ?? [])
    const d = new Set(derived[site] ?? [])
    for (const r of c) {
      if (!d.has(r)) {
        removed++
        if (removedList.length < 20) removedList.push(`${site}${r}`)
      }
    }
    for (const r of d) if (!c.has(r)) added++
  }
  console.log(
    `route manifest: ${counts(committed)} committed, ${counts(derived)} derived, ${removed} removed, ${added} added`,
  )
  if (removedList.length)
    console.log(
      'removed: ' +
        removedList.join(', ') +
        (removed > removedList.length ? ` ...and ${removed - removedList.length} more` : ''),
    )
  if (MODE === 'check') {
    if (removed > 0) {
      console.error(`\n${removed} route(s) removed without a manifest update.`)
      console.error(
        'A removal must be conscious: if the page moved, add a redirect (public/_redirects or the site config);',
      )
      console.error(
        'if the removal is intended, regenerate the manifest (node scripts/route-manifest.mjs --emit) and say so in the commit message.',
      )
      process.exit(1)
    }
    if (added > 0)
      console.log(
        `note: ${added} new route(s) -- run --emit on merge if you want the manifest current`,
      )
    console.log('route gate: green')
  }
}
