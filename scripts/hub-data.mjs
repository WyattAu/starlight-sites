#!/usr/bin/env node
// hub-data.mjs -- the generated Track Directory (hub refactor item 1-2).
//
// The drift class: a hub page's track inventory is hand-maintained, so a new
// track (or a renamed chapter) leaves it stale. hub-coverage.mjs catches the
// missing-LINK case; this generator removes the possibility: a marked block
// inside each hub.md is REGENERATED from the content tree on every change.
//
//   <!-- hub-data:start ... -->
//   ## Track Directory
//   ... a wrapped table: track, chapter count, start-here link ...
//   <!-- hub-data:end -->
//
// Hand edits inside the markers are overwritten by design -- the block is
// the build's output, not a source. Placement on first insert: right after
// the Table of Contents section (before the next `## `); without a ToC, at
// the end of the file.
//
// Usage:
//   node scripts/hub-data.mjs --site programming            # apply one site
//   node scripts/hub-data.mjs --apply-all                   # every site with hub.md + tracks
//   node scripts/hub-data.mjs --check                       # CI gate: every hub carries a
//                                                           # current block (exit 1 on drift)
//
// The derivation is scripts/lib/routes.cjs-adjacent but separate: it reads
// the tree (titles, counts) rather than deriving URLs, so it stays a plain
// walk here. The title comes from the track index's frontmatter, else the
// first chapter's, else the directory name.

import fs from 'node:fs'
import { createRequire } from 'node:module'
import path from 'node:path'

const require = createRequire(import.meta.url)
const routesLib = require('./lib/routes.cjs')

const REPO = process.cwd()
const MARK_START = /<!-- hub-data:start[^>]*-->/
const MARK_END = '<!-- hub-data:end -->'
const EXCLUDED_DIRS = new Set(['zh', 'demos', 'diagnostics', 'course', 'pages'])
const TRACK_DIR_RE = /^[a-z0-9][a-z0-9_-]*$/

function parseArgs(argv) {
  const args = {}
  for (let i = 2; i < argv.length; i++) {
    if (argv[i] === '--site') args.site = argv[++i]
    else if (argv[i] === '--apply-all') args.applyAll = true
    else if (argv[i] === '--check') args.check = true
    else throw new Error(`unknown argument: ${argv[i]}`)
  }
  if (!args.site && !args.applyAll && !args.check) {
    throw new Error('pass --site <slug>, --apply-all, or --check')
  }
  return args
}

function walkMd(dir, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (EXCLUDED_DIRS.has(e.name)) continue
    const p = path.join(dir, e.name)
    if (e.isDirectory()) walkMd(p, out)
    else if (/\.mdx?$/.test(e.name)) out.push(p)
  }
  return out
}

function fmTitle(file) {
  const text = fs.readFileSync(file, 'utf8')
  const parts = text.split('---')
  if (parts.length < 2) return null
  const m = parts[1].match(/^title:\s*(.+)$/m)
  if (!m) return null
  return m[1].trim().replace(/^["']|["']$/g, '')
}

function trackInventory(site) {
  const docs = path.join(REPO, 'sites', site, 'src', 'content', 'docs')
  if (!fs.existsSync(docs)) return []
  const tracks = []
  for (const e of fs.readdirSync(docs, { withFileTypes: true })) {
    if (!e.isDirectory() || EXCLUDED_DIRS.has(e.name)) continue
    if (!TRACK_DIR_RE.test(e.name)) continue
    const dir = path.join(docs, e.name)
    const files = walkMd(dir)
    if (!files.length) continue
    const chapters = files.filter(f => !/\/index\.(md|mdx)$/.test(f))
    if (!chapters.length) continue
    const urlFor = f =>
      routesLib.docsUrlPath(site, path.relative(docs, f).split(path.sep).join('/'))
    const indexFile = files.find(
      f => path.relative(dir, f) === 'index.md' || path.relative(dir, f) === 'index.mdx',
    )
    const ownIndex = indexFile && path.dirname(indexFile) === dir
    // Landing: the track's own index, else the first section-level index,
    // else the first chapter.
    let landing
    if (ownIndex) landing = urlFor(indexFile)
    else {
      const sectionIndex = files.find(f => {
        const rel = path.relative(dir, f)
        return /^[^/]+\/index\.(md|mdx)$/.test(rel)
      })
      landing = sectionIndex ? urlFor(sectionIndex) : urlFor(chapters[0])
    }
    // Humanize the dir name by default; the fm title wins only when it is a
    // real title (no underscores, not the dir name itself -- nested section
    // indexes carry low-effort titles like "1_translation").
    const human = e.name
      .split(/[-_]/)
      .map(w => (w ? w[0].toUpperCase() + w.slice(1) : w))
      .join(' ')
    const fmT = ownIndex ? fmTitle(indexFile) : null
    const title = fmT && !fmT.includes('_') ? fmT : human
    // Reading order: the fleet's numbered-chapter convention, else alphabetical.
    const sorted = [...chapters].sort((a, b) => {
      const na = path.basename(a).match(/^(\d+)[-]/)
      const nb = path.basename(b).match(/^(\d+)[-]/)
      if (na && nb) return Number(na[1]) - Number(nb[1])
      if (na) return -1
      if (nb) return 1
      return a.localeCompare(b)
    })
    const startHref = urlFor(sorted[0])
    const startName =
      fmTitle(sorted[0]) ||
      path
        .basename(sorted[0])
        .replace(/\.(md|mdx)$/, '')
        .replace(/^\d+[-_]/, '')
    tracks.push({ dir: e.name, title, landing, chapters: chapters.length, startHref, startName })
  }
  tracks.sort((a, b) => {
    const na = a.dir.match(/^(\d+)/)
    const nb = b.dir.match(/^(\d+)/)
    if (na && nb) return Number(na[1]) - Number(nb[1])
    if (na) return -1
    if (nb) return 1
    return a.dir.localeCompare(b.dir)
  })
  return tracks
}

function renderBlock(tracks) {
  const rows = tracks
    .map(t => `| [${t.title}](${t.landing}) | ${t.chapters} | [${t.startName}](${t.startHref}) |`)
    .join('\n')
  return [
    `<!-- hub-data:start (generated by scripts/hub-data.mjs -- hand edits inside are overwritten) -->`,
    ``,
    `## Track Directory`,
    ``,
    `Every track on this site, derived from the content tree at build time.`,
    `Regenerated by the generator, never hand-edited: drift is caught by the CI gate.`,
    ``,
    `<div class="table-wrap">`,
    ``,
    `| Track | Chapters | Start here |`,
    `| --- | --- | --- |`,
    rows,
    ``,
    `</div>`,
    ``,
    MARK_END,
  ].join('\n')
}

function escapeRegExp(s) {
  return s.replace(/[.*+?${}()|[\]\\]/g, '\\$&')
}

function applyBlock(hubPath, tracks) {
  const text = fs.readFileSync(hubPath, 'utf8')
  const block = renderBlock(tracks)
  if (MARK_START.test(text)) {
    const re = new RegExp(`${MARK_START.source}[\\s\\S]*?${escapeRegExp(MARK_END)}`)
    const next = text.replace(re, block)
    if (next !== text) fs.writeFileSync(hubPath, next)
    return { changed: next !== text }
  }
  // First insert: after the Table of Contents section when present, else at
  // the end. Finding the section end: the next `## ` heading after the ToC.
  const tocIdx = text.search(/^## Table of Contents$/m)
  let next
  if (tocIdx > -1) {
    const after = text.slice(tocIdx)
    const nextHeading = after.search(/^## (?!Table of Contents)/m)
    const insertAt = nextHeading > -1 ? tocIdx + nextHeading : text.length
    next = text.slice(0, insertAt) + block + '\n\n' + text.slice(insertAt)
  } else {
    next = text.trimEnd() + '\n\n' + block + '\n'
  }
  if (next !== text) fs.writeFileSync(hubPath, next)
  return { changed: next !== text }
}

function sitesWithHubs() {
  return fs
    .readdirSync(path.join(REPO, 'sites'), { withFileTypes: true })
    .filter(e => e.isDirectory() && e.name !== 'main')
    .map(e => e.name)
    .sort()
    .filter(s => fs.existsSync(path.join(REPO, 'sites', s, 'src', 'content', 'docs', 'hub.md')))
}

function main() {
  const args = parseArgs(process.argv)
  const targets = args.site ? [args.site] : sitesWithHubs()
  let applied = 0
  let drifted = 0
  let missing = 0
  let empty = 0

  for (const site of targets) {
    const hubPath = path.join(REPO, 'sites', site, 'src', 'content', 'docs', 'hub.md')
    if (!fs.existsSync(hubPath)) continue
    const tracks = trackInventory(site)
    if (!tracks.length) {
      empty++
      continue
    }
    const block = renderBlock(tracks)
    const text = fs.readFileSync(hubPath, 'utf8')
    const hasBlock = MARK_START.test(text)
    if (args.check) {
      if (!hasBlock) {
        missing++
        console.log(`MISSING ${site} (hub has no generated block)`)
      } else {
        const start = text.search(MARK_START)
        const end = text.indexOf(MARK_END) + MARK_END.length
        const current = text.slice(start, end)
        if (current.trim() !== block.trim()) {
          drifted++
          console.log(`DRIFT  ${site} (regenerate with --site ${site})`)
        }
      }
      continue
    }
    const { changed } = applyBlock(hubPath, tracks)
    if (changed) {
      applied++
      console.log(`applied ${site} (${tracks.length} tracks)`)
    } else {
      console.log(`clean   ${site} (${tracks.length} tracks)`)
    }
  }

  if (args.check) {
    console.log(
      `hub-data gate: ${missing} missing, ${drifted} drifted, ${empty} hub(s) without tracks`,
    )
    if (missing > 0 || drifted > 0) process.exit(1)
    return
  }
  console.log(`hub-data: ${applied} updated, ${targets.length} site(s) scanned`)
}

main()
