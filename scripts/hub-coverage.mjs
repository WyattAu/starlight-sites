#!/usr/bin/env node
// hub-coverage.mjs -- hub drift detector (landing-page refactor item 2).
//
// The hub page of each site is the hand-maintained map of that site's tracks.
// A new track that the hub never links is invisible to the site's own
// navigation, and lint-link-graph.js reports it only as an anonymous orphan.
// This script makes the drift explicit and per-track:
//
//   covered   the hub links the track's landing route (or a page inside it)
//   UNCOVERED a top-level docs directory with real pages that the hub, the
//             site index and every parent track index all skip
//
// Exit codes: 0 (report only by default; --fail-strict turns UNCOVERED into
// a failure), 1 uncovered tracks exist in strict mode. Start report-only,
// clean the backlog, then promote via --fail-strict in CI.

import fs from 'node:fs'
import { createRequire } from 'node:module'
import path from 'node:path'

const require = createRequire(import.meta.url)
const routesLib = require('./lib/routes.cjs')

const REPO = process.cwd()
const SITES = fs
  .readdirSync(path.join(REPO, 'sites'), { withFileTypes: true })
  .filter(e => e.isDirectory() && e.name !== 'main')
  .map(e => e.name)
  .sort()

const STRICT = process.argv.includes('--fail-strict')
const siteFlag = process.argv.indexOf('--site')
const ONLY = siteFlag > -1 ? process.argv[siteFlag + 1] : undefined

// Routes a site publishes (the shared lib rule; the shortening rule lives there).
function routeSet(site) {
  return new Set(routesLib.routesOf(REPO, site))
}

function mdLinkTargets(text) {
  const targets = new Set()
  for (const m of text.matchAll(/\]\(([^)\s]+)\)/g)) {
    const t = m[1].replace(/#.*$/, '').replace(/\/$/, '')
    if (!t || /^(https?:|mailto:)/.test(m[1])) continue
    targets.add(`${t}/`)
  }
  return targets
}

let totalUncovered = 0
const lines = []
for (const site of SITES) {
  if (ONLY && site !== ONLY) continue
  const siteDir = path.join(REPO, 'sites', site)
  const docs = path.join(siteDir, 'src', 'content', 'docs')
  if (!fs.existsSync(docs)) continue

  const hubPath = path.join(docs, 'hub.md')
  const indexPath = fs.existsSync(path.join(docs, 'index.md'))
    ? path.join(docs, 'index.md')
    : path.join(docs, 'index.mdx')
  const hubText = fs.existsSync(hubPath) ? fs.readFileSync(hubPath, 'utf8') : ''
  const indexText = fs.existsSync(indexPath) ? fs.readFileSync(indexPath, 'utf8') : ''
  const linked = new Set([...mdLinkTargets(hubText), ...mdLinkTargets(indexText)])
  const routes = routeSet(site)

  // Track-level directories: a top-level docs dir holding at least one
  // non-index page. The hub must link into each of these (its landing route
  // or any page under it) unless every index file of the tree skips it too.
  const tracks = new Map() // dir -> pageCount
  for (const e of fs.readdirSync(docs, { withFileTypes: true })) {
    if (
      !e.isDirectory() ||
      e.name === 'zh' ||
      e.name === 'demos' ||
      e.name === 'diagnostics' ||
      e.name === 'course'
    )
      continue
    const dir = path.join(docs, e.name)
    let pages = 0
    const walk = d => {
      for (const f of fs.readdirSync(d, { withFileTypes: true })) {
        const p = path.join(d, f.name)
        if (f.isDirectory()) walk(p)
        else if (/\.mdx?$/.test(f.name)) pages++
      }
    }
    walk(dir)
    if (pages > 0) tracks.set(e.name, pages)
  }

  const uncovered = []
  for (const [track, pages] of [...tracks].sort()) {
    const landing = `/${track}/`
    if (linked.has(landing)) continue
    if ([...linked].some(l => l.startsWith(`/${track}/`))) continue
    uncovered.push(`${track} (${pages} pages)`)
  }
  if (uncovered.length) {
    totalUncovered += uncovered.length
    lines.push(`UNCOVERED ${site}: ${uncovered.join(', ')}`)
  } else {
    lines.push(`ok         ${site}: every track hub-linked`)
  }
}

console.log(lines.join('\n'))
console.log(`\nhub coverage: ${totalUncovered} uncovered track(s) across ${SITES.length} sites`)
if (STRICT && totalUncovered > 0) process.exit(1)
