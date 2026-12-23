#!/usr/bin/env node
// smoke-deep-urls.mjs -- post-deploy deep-URL smoke test (deploy item 21).
//
// The deploy pipeline already verifies per site: the root URL returns 200 and
// a content-hashed asset exists (freshness). Neither catches the failure class
// where a DEEP route 404s while the site root is fine: a new track landing
// page missing from the build, a slug that changed under a sidebar entry, a
// section index that never got generated. Readers find those; this script
// finds them first, immediately after the rollout wave.
//
// Per deployed site it samples real routes derived from the content tree
// using the same rule lint-cross-site-links.js uses (proven: zero false
// positives against live routes):
//
//   /                          (the site root)
//   /hub/                      (when the site ships a hub page)
//   the first document         (alphabetically first content file)
//   the newest document        (highest numbered prefix -- the fleet's
//                              newest-chapter convention)
//   one mid document           (median of the sorted list)
//
// Verdicts:
//   200/304                    pass
//   404                        HARD FAIL -- the page exists in source, so a
//                              404 is a deploy/routing fault, never content
//   429/5xx/refused/timeout    inconclusive -- retried with backoff, then a
//                              warning. Throttling must not block the fleet
//                              (documented in deploy.yml's freshness check:
//                              tools' 429 storm blocked 43 sites once).
//
// Usage:
//   node scripts/smoke-deep-urls.mjs --matrix-env ROLLOUT_MATRIX
//   node scripts/smoke-deep-urls.mjs --matrix '[{"site":"physics",...}]'
//   node scripts/smoke-deep-urls.mjs --site physics --url https://physics.wyattau.com
//
// Exit codes: 0 clean (warnings allowed), 1 at least one hard 404.

import fs from 'node:fs'
import { createRequire } from 'node:module'
import path from 'node:path'

const require = createRequire(import.meta.url)
const routesLib = require('./lib/routes.cjs')

function parseArgs(argv) {
  const args = { maxPerSite: 5, budgetSec: 150, concurrency: 6 }
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i]
    if (a === '--matrix-env') args.matrixEnv = argv[++i]
    else if (a === '--matrix') args.matrixJson = argv[++i]
    else if (a === '--site') {
      args.site = argv[++i]
    } else if (a === '--url') {
      args.url = argv[++i]
    } else if (a === '--max-per-site') args.maxPerSite = Number(argv[++i])
    else if (a === '--budget') args.budgetSec = Number(argv[++i])
    else throw new Error(`unknown argument: ${a}`)
  }
  return args
}

/** Routes a site publishes, from its content tree (the shared lib rule). */
function routesOf(siteDir, site) {
  const docs = path.join(siteDir, 'src', 'content', 'docs')
  const files = []
  const walk = dir => {
    for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
      if (e.name === 'zh') continue // translations share the English route map
      const p = path.join(dir, e.name)
      if (e.isDirectory()) walk(p)
      else if (/\.mdx?$/.test(e.name)) files.push(p)
    }
  }
  if (fs.existsSync(docs)) walk(docs)
  const urlPaths = []
  for (const file of files) {
    const rel = path.relative(docs, file).split(path.sep).join('/')
    const urlPath = routesLib.docsUrlPath(site, rel)
    if (urlPath === '/') continue // the docs-root index IS the root route
    urlPaths.push({ file, urlPath })
  }
  return urlPaths.sort((a, b) => a.urlPath.localeCompare(b.urlPath))
}

/**
 * The sample per site: root, hub, first doc, newest doc, one mid doc.
 * The fleet numbers chapters (01_, 02_, ...), so the highest-numbered doc is
 * the newest -- deterministic and checkable, no git calls needed.
 */
function sampleRoutes(siteDir, maxPerSite, site) {
  const docs = routesOf(siteDir, site)
  const pages = docs.filter(d => d.urlPath !== '/') // the root index is covered by the root probe
  const want = new Map([['/', 'root']])
  if (pages.length) {
    want.set(pages[0].urlPath, 'first-doc')
    want.set(pages[pages.length - 1].urlPath, 'newest-doc')
    if (pages.length > 2) want.set(pages[Math.floor(pages.length / 2)].urlPath, 'mid-doc')
  }
  const hub = path.join(siteDir, 'src', 'content', 'docs', 'hub.md')
  if (fs.existsSync(hub)) want.set('/hub/', 'hub')
  // The index page has no /index/ URL -- its route IS the section directory.
  for (const d of docs) {
    if (d.file.endsWith('/index.md') || d.file.endsWith('/index.mdx')) {
      if (d.urlPath !== '/' && !want.has(d.urlPath)) {
        if (want.size < maxPerSite) want.set(d.urlPath, 'section-index')
        break
      }
    }
  }
  return [...want].slice(0, maxPerSite).map(([urlPath, kind]) => ({ urlPath, kind }))
}

const sleep = ms => new Promise(r => setTimeout(r, r ? ms : 0))

async function probe(url) {
  try {
    const res = await fetch(url, {
      redirect: 'follow',
      signal: AbortSignal.timeout(15000),
      headers: { 'user-agent': 'starlight-sites-deploy-smoke/1 (route verification)' },
    })
    // Drain so the socket frees for Cloudflare's rate accounting.
    await res.arrayBuffer()
    return res.status
  } catch (e) {
    return e.name === 'TimeoutError' ? 'timeout' : 'refused'
  }
}

async function probeUntilVerdict(url, budgetSec) {
  const deadline = Date.now() + budgetSec * 1000
  let code = 'refused'
  let delay = 5000
  while (Date.now() < deadline) {
    code = await probe(url)
    if (code === 200 || code === 304 || code === 404) return code // definitive
    await sleep(Math.min(delay, deadline - Date.now()))
    delay = Math.min(delay * 2, 45000) // throttling-friendly backoff
  }
  return code
}

async function main() {
  const args = parseArgs(process.argv)
  let targets = []
  if (args.site) {
    if (!args.url) throw new Error('--site needs --url')
    targets.push({ site: args.site, url: args.url.replace(/\/$/, '') })
  } else {
    const raw = args.matrixEnv ? process.env[args.matrixEnv] : args.matrixJson
    if (!raw) throw new Error('no matrix: pass --matrix-env NAME or --matrix JSON')
    targets = JSON.parse(raw)
    if (!Array.isArray(targets) || !targets.length) {
      console.log('smoke: empty matrix -- nothing deployed, nothing to check')
      return
    }
  }

  const failures = []
  const warnings = []
  let checked = 0

  for (const t of targets) {
    const siteDir = path.join('sites', t.site)
    if (!fs.existsSync(siteDir)) throw new Error(`no such site: ${t.site}`)
    const sample = sampleRoutes(siteDir, args.maxPerSite, t.site)
    for (const s of sample) {
      const url = t.url + s.urlPath
      checked++
      const code = await probeUntilVerdict(url, args.budgetSec)
      if (code === 200 || code === 304) {
        console.log(`PASS  ${t.site}:${s.kind}  ${url}`)
      } else if (code === 404) {
        console.log(`FAIL  ${t.site}:${s.kind}  ${url} -> 404 (route exists in source)`)
        failures.push(`${t.site}${s.urlPath}`)
      } else {
        console.log(`WARN  ${t.site}:${s.kind}  ${url} -> ${code} (inconclusive after retries)`)
        warnings.push(`${t.site}${s.urlPath} -> ${code}`)
      }
      await sleep(300) // gentle pacing; 46 sites x ~5 URLs must not trip CF limits
    }
  }

  console.log(
    `\nsmoke: ${checked} URLs checked, ${failures.length} hard fail, ${warnings.length} inconclusive`,
  )
  if (warnings.length)
    console.log(`inconclusive (throttling class, not blocking): ${warnings.join(', ')}`)
  if (failures.length) {
    console.error(`\n404 routes: ${failures.join(', ')}`)
    console.error(
      'The deploy shipped a route that 404s. Check the sidebar slugs and the content tree for these pages.',
    )
    process.exit(1)
  }
}

main().catch(e => {
  console.error(`smoke: ${e?.message}`)
  process.exit(2)
})
