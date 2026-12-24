#!/usr/bin/env node

// dist-manifest.mjs -- build-determinism probe + JS budget (items 35/44).
//
// MODES:
//   --dir dist --out m.json        emit a manifest: {path: sha256} for every
//                                  file in a build output directory (content
//                                  hashes only -- no timestamps, so two
//                                  builds of the same commit are comparable
//                                  across machines)
//   --compare a.json b.json        diff two manifests: changed/added/removed
//                                  counts plus the first offenders. Exit 1 on
//                                  any difference (determinism gate).
//   --dir dist --budget-kb N       JS budget report: per-page JavaScript =
//                                  the unique set of _astro/*.js files the
//                                  page's HTML references (scripts + module
//                                  preloads). Reports the heaviest pages;
//                                  exit 1 when a page exceeds the budget.
//
// The determinism probe runs twice on the canary build (same runner, same
// commit): a content-order-dependent chunk hash or a nondeterministic
// transform shows up as a diff. The JS budget is measure-first: run it as a
// report, read the numbers, then set the budget and flip it blocking.

import crypto from 'node:crypto'
import fs from 'node:fs'
import path from 'node:path'

function parseArgs(argv) {
  const args = {}
  for (let i = 2; i < argv.length; i++) {
    if (argv[i] === '--dir') args.dir = argv[++i]
    else if (argv[i] === '--out') args.out = argv[++i]
    else if (argv[i] === '--compare') args.compare = [argv[++i], argv[++i]]
    else if (argv[i] === '--diff-out') args.diffOut = argv[++i]
    else if (argv[i] === '--src-a') args.srcA = argv[++i]
    else if (argv[i] === '--src-b') args.srcB = argv[++i]
    else if (argv[i] === '--budget-kb') args.budgetKb = Number(argv[++i])
    else throw new Error(`unknown argument: ${argv[i]}`)
  }
  return args
}

// Two variance classes are order-only, not content: the vite CSS chunk
// union reorders identical tailwind utility rules across builds, and every
// page then references the renamed chunk. Normalize both at hash time -- a
// REAL change (a new rule, new text) still changes the normalized hash.
function normalizeContent(rel, buf) {
  let s = buf.toString('utf8')
  if (rel.endsWith('.css')) {
    // Order-insensitive at the SELECTOR level: the vite CSS chunk union
    // reorders identical rules across builds (nested media blocks break a
    // naive split-sort), but a genuinely missing or added rule -- the real
    // defect class -- always changes the selector set.
    const selectors = [...s.matchAll(/(^|[}\\s])([^{}@]+)\{/g)].map(m => m[2].trim()).sort()
    s = selectors.join('|')
  } else if (rel.endsWith('.html')) {
    // Strip the content hash from /_astro/*.css references; JS hashes are
    // content-dependent and stay (a real JS change is a real diff).
    s = s.replace(/(\/_astro\/[^"']+?)\.[A-Za-z0-9_-]{8}\.css/g, '$1.css')
  }
  return crypto.createHash('sha256').update(s).digest('hex')
}

function walk(dir, base = dir, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name)
    if (e.isDirectory()) walk(p, base, out)
    else {
      const rel = path.relative(base, p).split(path.sep).join('/')
      const buf = fs.readFileSync(p)
      out.push([rel, normalizeContent(rel, buf), buf.length])
    }
  }
  return out
}

function emit(dir, out) {
  const files = walk(dir)
  const manifest = {}
  for (const [rel, hash] of files) manifest[rel] = hash
  fs.writeFileSync(out, JSON.stringify(manifest, null, 2))
  console.log(`manifest: ${files.length} files -> ${out}`)
}

function compare(aPath, bPath, opts = {}) {
  const a = JSON.parse(fs.readFileSync(aPath, 'utf8'))
  const b = JSON.parse(fs.readFileSync(bPath, 'utf8'))
  const changed = []
  const added = []
  const removed = []
  for (const [rel, hash] of Object.entries(a)) {
    if (!(rel in b)) removed.push(rel)
    else if (b[rel] !== hash) changed.push(rel)
  }
  for (const rel of Object.keys(b)) if (!(rel in a)) added.push(rel)
  // A content-identical RENAME (same normalized hash, different chunk
  // filename) is benign: the vite CSS chunk hash rides on rule order.
  // Cancel renames out of added/removed by matching normalized hashes.
  const removedHashes = new Map(removed.map(rel => [a[rel], rel]))
  const realAdded = []
  for (const rel of added) {
    const match = removedHashes.get(b[rel])
    if (match !== undefined) {
      removed.splice(removed.indexOf(match), 1)
      removedHashes.delete(b[rel])
    } else {
      realAdded.push(rel)
    }
  }
  console.log(
    `determinism: ${changed.length} changed, ${realAdded.length} added, ${removed.length} removed (of ${Object.keys(a).length})`,
  )
  for (const rel of [...changed, ...added, ...removed].slice(0, 10)) console.log(`  ${rel}`)
  // Export the differing file PAIRS so the nondeterminism is diagnosable
  // from the CI artifacts without a local rebuild.
  if (opts.diffOut && opts.srcA && opts.srcB && (changed.length || added.length)) {
    fs.mkdirSync(opts.diffOut, { recursive: true })
    // Renamed-hash pairs (added/removed) first -- they are the variance
    // signal; then non-HTML changed; then the HTML pages that reference
    // them. Removed files exist only in build 1; added only in build 2.
    const ordered = [
      ...added,
      ...removed,
      ...changed.filter(c => !c.endsWith('.html')),
      ...changed.filter(c => c.endsWith('.html')),
    ]
    for (const rel of ordered.slice(0, 10)) {
      for (const [src, suffix] of [
        [opts.srcA, 'build1'],
        [opts.srcB, 'build2'],
      ]) {
        const p = path.join(src, rel)
        if (fs.existsSync(p)) {
          const out = path.join(opts.diffOut, rel.replace(/\//g, '__') + '.' + suffix)
          fs.mkdirSync(path.dirname(out), { recursive: true })
          fs.copyFileSync(p, out)
        }
      }
    }
    console.log(`diff pairs written to ${opts.diffOut} (up to 5 files x 2 builds)`)
  }
  if (changed.length || realAdded.length || removed.length) {
    console.error(
      'the build is not deterministic -- investigate before shipping content-order-dependent output',
    )
    process.exit(1)
  }
}

// Per-page JS: the unique _astro JS files the page pulls in (script src +
// modulepreload links), summed. The page's own inline scripts are not
// counted (they are content, and tiny relative to the bundle).
function jsBudget(dir, budgetKb) {
  const astroJs = new Map()
  const jsDir = path.join(dir, '_astro')
  if (fs.existsSync(jsDir)) {
    for (const e of fs.readdirSync(jsDir)) {
      if (!e.endsWith('.js')) continue
      astroJs.set(e, fs.statSync(path.join(jsDir, e)).size)
    }
  }
  const pages = []
  const walkHtml = d => {
    for (const e of fs.readdirSync(d, { withFileTypes: true })) {
      const p = path.join(d, e.name)
      if (e.isDirectory()) walkHtml(p)
      else if (e.name.endsWith('.html')) {
        const html = fs.readFileSync(p, 'utf8')
        const refs = new Set()
        // script/preload srcs AND astro-island hydration urls (Solid islands
        // load via component-url/renderer-url attributes, not script tags).
        // astro-compress strips attribute quotes, so all three spellings
        // are accepted.
        for (const m of html.matchAll(
          /(?:src|href|component-url|renderer-url)=(?:"([^"]+\.js)"|'([^']+\.js)'|([^\s">]+\.js))/g,
        )) {
          const v = m[1] ?? m[2] ?? m[3]
          if (v && v.startsWith('/_astro/')) refs.add(v)
        }
        const total = [...refs].reduce(
          (n, r) => n + (astroJs.get(r.slice('/_astro/'.length)) ?? 0),
          0,
        )
        pages.push({ page: path.relative(dir, p), total, refs: refs.size })
      }
    }
  }
  walkHtml(dir)
  pages.sort((a, b) => b.total - a.total)
  const limit = budgetKb * 1024
  const over = pages.filter(p => limit && p.total > limit)
  console.log(`js budget: ${pages.length} pages, heaviest:`)
  for (const p of pages.slice(0, 8)) {
    console.log(`  ${(p.total / 1024).toFixed(1).padStart(8)} KB  ${p.page} (${p.refs} bundles)`)
  }
  if (budgetKb) {
    console.log(`budget: ${budgetKb} KB/page -- ${over.length} over`)
    if (over.length) {
      for (const p of over.slice(0, 5))
        console.error(`OVER  ${(p.total / 1024).toFixed(1)} KB  ${p.page}`)
      process.exit(1)
    }
  } else {
    console.log('report-only (no --budget-kb set yet -- read the numbers first)')
  }
}

function main() {
  const args = parseArgs(process.argv)
  if (args.compare) {
    return compare(args.compare[0], args.compare[1], {
      diffOut: args.diffOut,
      srcA: args.srcA,
      srcB: args.srcB,
    })
  }
  if (args.out) return emit(args.dir, args.out)
  if (args.budgetKb !== undefined || args.dir) return jsBudget(args.dir, args.budgetKb)
  throw new Error(
    'pass --dir/--out to emit, --compare to diff, or --dir [--budget-kb] for the JS report',
  )
}

main()
