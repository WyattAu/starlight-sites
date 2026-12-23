#!/usr/bin/env node
// lint-redirects.mjs -- the redirect-map gate (landing-page refactor 19).
//
// Every sites/<site>/public/_redirects entry is validated against the site's
// current routes (derived by scripts/lib/routes.cjs, the build rule):
//
//   SOURCE must NOT be a live route  -- redirecting a still-published path
//     would shadow the real page (the entry is stale after a revert or a
//     migration that landed twice).
//   TARGET must be a live route or an external URL -- a redirect into a dead
//     route just moves the 404 one hop.
//   STATUS must be 200/301/302/307/308 when present.
//   Duplicate sources fail -- Cloudflare serves the first match; a duplicate
//     means someone edited the file without looking.
//
// Exit codes: 0 clean, 1 violations. Blocking in CI.

import fs from 'node:fs'
import { createRequire } from 'node:module'
import path from 'node:path'

const require = createRequire(import.meta.url)
const routesLib = require('./lib/routes.cjs')

const REPO = process.cwd()
const VALID_STATUS = new Set(['200', '301', '302', '307', '308'])

const sites = fs
  .readdirSync(path.join(REPO, 'sites'), { withFileTypes: true })
  .filter(e => e.isDirectory() && e.name !== 'main')
  .map(e => e.name)
  .sort()

let violations = 0
let entries = 0
let checkedFiles = 0

for (const site of sites) {
  const file = path.join(REPO, 'sites', site, 'public', '_redirects')
  if (!fs.existsSync(file)) continue
  checkedFiles++
  const routes = new Set(routesLib.routesOf(REPO, site))
  const seenSources = new Map()
  const lines = fs.readFileSync(file, 'utf8').split('\n')

  for (let i = 0; i < lines.length; i++) {
    const lineNo = i + 1
    const raw = lines[i]
    const line = raw.trim()
    if (!line || line.startsWith('#')) continue
    entries++
    const parts = line.split(/\s+/)
    const fail = msg => {
      violations++
      console.log(`FAIL ${site}/_redirects:${lineNo}: ${msg}`)
    }

    const [source, target, status] = parts
    if (!source || !target) {
      fail(`malformed entry: "${raw}" (need "source target [status]")`)
      continue
    }
    if (status && !VALID_STATUS.has(status)) {
      fail(`invalid status "${status}" (use 200/301/302/307/308)`)
    }
    if (seenSources.has(source)) {
      fail(`duplicate source ${source} (first at line ${seenSources.get(source)})`)
    } else {
      seenSources.set(source, lineNo)
    }

    // Source must not shadow a live route. Queries/splats in the source are
    // Cloudflare semantics beyond the route map -- exempt them from this check.
    if (!source.includes('*') && !source.includes(':')) {
      const normalized = source.endsWith('/') ? source : `${source}/`
      if (routes.has(normalized) || (source !== '/' && routes.has(source))) {
        fail(`source ${source} is still a live route -- the redirect shadows the real page`)
      }
    }

    // Target must exist (internal) or be external.
    if (/^https?:\/\//.test(target)) continue
    if (target.includes('*') || target.includes(':')) continue // splat/dynamic passthrough
    const normalized = target.endsWith('/') ? target : `${target}/`
    if (!routes.has(normalized) && !routes.has(target)) {
      fail(`target ${target} is not a live route -- the redirect moves the 404 one hop`)
    }
  }
}

console.log(
  `redirect gate: ${entries} entr(ies) across ${checkedFiles} file(s), ${violations} violation(s)`,
)
if (violations > 0) process.exit(1)
