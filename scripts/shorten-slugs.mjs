#!/usr/bin/env node
// shorten-slugs.mjs -- the URL-shortening migration executor (item 17).
//
// Strips the numeric file-slug prefixes (`01_intro.md` -> `/intro/`) for a
// site that publishes shortened slugs (scripts/lib/routes.cjs is the rule;
// the site's content.config.ts must carry the matching generateId). The file
// NAMES keep their prefixes -- only the public URL changes.
//
// The migration is mechanical and fully scripted (no judgment, no LLM):
//   1. build the old->new route map from the content tree
//   2. detect slug collisions (two files stripping to one URL) -- hard stop
//   3. rewrite internal links REPO-WIDE in the three observed forms:
//        site-internal absolute   ](/<track>/<old>/...)     href="/<track>/<old>/..."
//        full cross-site URL      https://<site>.wyattau.com/<track>/<old>/
//        relative                 ](<old>/...)  ](./<old>/...)  ](../<track>/<old>/...)
//   4. emit sites/<site>/public/_redirects (both /old and /old/ sources)
//   5. report the census
//
// Usage:
//   node scripts/shorten-slugs.mjs --site programming --dry   # census only
//   node scripts/shorten-slugs.mjs --site programming         # apply
//
// After applying: regenerate the route manifest (the removals gate demands
// the conscious update), regenerate llms, and let CI + the smoke gate prove
// the chain (the search index rebuilds itself from the live sitemaps).

import fs from 'node:fs'
import { createRequire } from 'node:module'
import path from 'node:path'
import { docsUrlPath, isSlugShortened } from './lib/routes.cjs'

const require = createRequire(import.meta.url)
const REPO = process.cwd()

function parseArgs(argv) {
  const args = { dry: false }
  for (let i = 2; i < argv.length; i++) {
    if (argv[i] === '--dry') args.dry = true
    else if (argv[i] === '--site') args.site = argv[++i]
    else throw new Error(`unknown argument: ${argv[i]}`)
  }
  if (!args.site) throw new Error('--site is required')
  return args
}

function walkMd(dir, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (e.name === 'zh') continue
    const p = path.join(dir, e.name)
    if (e.isDirectory()) walkMd(p, out)
    else if (/\.mdx?$/.test(e.name)) out.push(p)
  }
  return out
}

/** The old (unshortened) URL path of a docs file: the raw noExt path. */
function unshortenedUrlPath(rel) {
  const noExt = rel.replace(/\.mdx?$/, '')
  if (noExt === 'index') return '/'
  if (noExt.endsWith('/index')) return `/${noExt.slice(0, -'/index'.length)}/`
  return `/${noExt}/`
}

function buildMapping(site) {
  const docs = path.join(REPO, 'sites', site, 'src', 'content', 'docs')
  if (!fs.existsSync(docs)) throw new Error(`no docs dir for ${site}`)
  const mapping = new Map() // relNoExt -> { from, to }
  const byOld = new Map() // old URL path -> new URL path
  const byNew = new Map() // new URL path -> old URL path (collision detection)
  for (const file of walkMd(docs)) {
    const rel = path.relative(docs, file).split(path.sep).join('/')
    const from = unshortenedUrlPath(rel)
    const to = docsUrlPath(site, rel)
    if (from === to) continue
    const noExt = rel.replace(/\.mdx?$/, '')
    mapping.set(noExt, { from, to, rel })
    if (byNew.has(to)) {
      throw new Error(
        `slug collision: ${byNew.get(to)} and ${rel} both publish as ${to} -- rename one file first`,
      )
    }
    byNew.set(to, rel)
    byOld.set(from, to)
  }
  return { mapping, byOld, byNew }
}

function escapeRegExp(s) {
  return s.replace(/[.*+?${}()|[\]\\]/g, '\\$&')
}

/**
 * Rewrite internal links that resolve into the mapping. Site-aware:
 *   pass A+B (the shortened site's own files): site-internal absolute
 *     `/old/...` and relative `old/...` links;
 *   pass C (every other site's files): only host-anchored full URLs
 *     `<site>.wyattau.com/old/...` -- another site's own `/concurrency/x/`
 *     path that happens to match must never be touched, because that site
 *     still publishes the prefixed URL.
 */
function rewriteLinks(site, byOld, dry) {
  let filesChanged = 0
  let linksChanged = 0
  const host = `${site}.wyattau.com`

  const entries = [...byOld].map(([from, to]) => ({
    oldNoExt: from.replace(/^\/|\/$/g, ''),
    newNoExt: to.replace(/^\/|\/$/g, ''),
  }))
  // A match must be a complete path segment run followed by /, #, a quote,
  // a close paren, or end -- never the prefix of a longer slug.
  const fullPathRe = new RegExp(
    `(?<=[/("])(${entries.map(e => escapeRegExp(e.oldNoExt)).join('|')})(?=$|[/#)"])`,
    'g',
  )
  const replacer = new Map(entries.map(e => [e.oldNoExt, e.newNoExt]))
  const crossSiteRe = new RegExp(
    `(https?://${escapeRegExp(host)})/(${entries.map(e => escapeRegExp(e.oldNoExt)).join('|')})(?=$|[/#)"])`,
    'g',
  )

  const countReplaced = (text, re, mapFn) => {
    let n = 0
    const out = text.replace(re, (...a) => {
      const res = mapFn(...a)
      if (res !== a[0]) n++
      return res
    })
    return [out, n]
  }

  for (const dirent of fs.readdirSync(path.join(REPO, 'sites'), { withFileTypes: true })) {
    if (!dirent.isDirectory() || dirent.name === 'main') continue
    const fileSite = dirent.name
    const docs = path.join(REPO, 'sites', fileSite, 'src', 'content', 'docs')
    if (!fs.existsSync(docs)) continue
    const own = fileSite === site

    for (const file of walkMd(docs)) {
      const text = fs.readFileSync(file, 'utf8')
      let next = text
      if (own) {
        let n
        ;[next, n] = countReplaced(next, fullPathRe, m => replacer.get(m) ?? m)
        linksChanged += n
      } else {
        let n
        ;[next, n] = countReplaced(
          next,
          crossSiteRe,
          (_m, proto, oldPath) => `${proto}/${replacer.get(oldPath)}`,
        )
        linksChanged += n
        if (!n) continue
      }

      // Relative links exist only inside the shortened site itself.
      if (own) {
        const fileRel = path.relative(docs, file).split(path.sep).join('/')
        const fileDir = fileRel.includes('/') ? fileRel.slice(0, fileRel.lastIndexOf('/')) : ''
        const linkRe = /\]\(([^)\s]+)\)|href="([^"]+)"/g
        next = next.replace(linkRe, (match, md, html) => {
          const href = md ?? html
          if (!href || /^[a-z]+:|^\/|^#/.test(href)) return match
          const hashAt = href.indexOf('#')
          const pathPart = hashAt === -1 ? href : href.slice(0, hashAt)
          const frag = hashAt === -1 ? '' : href.slice(hashAt)
          const segments = pathPart
            .replace(/\/$/, '')
            .split('/')
            .filter(s => s && s !== '.')
          const ups = segments.filter(s => s === '..').length
          const targetSegments = segments.filter(s => s !== '..')
          const relDirParts = fileDir ? fileDir.split('/') : []
          const resolved = [
            ...relDirParts.slice(0, relDirParts.length - ups),
            ...targetSegments,
          ].join('/')
          const to = byOld.get(`/${resolved}/`)
          if (!to) return match
          const newSlug = to
            .replace(/^\/|\/$/g, '')
            .split('/')
            .pop()
          linksChanged++
          return md
            ? `](${pathPart.replace(/[^/]+$/, newSlug)}${frag})`
            : `href="${pathPart.replace(/[^/]+$/, newSlug)}${frag}"`
        })
      }

      if (next !== text) {
        filesChanged++
        if (!dry) fs.writeFileSync(file, next)
      }
    }
  }
  return { filesChanged, linksChanged }
}

function emitRedirects(site, byOld, dry) {
  const lines = []
  for (const [from, to] of [...byOld].sort()) {
    lines.push(`${from.replace(/\/$/, '') || '/'} ${to} 301`)
    lines.push(`${from} ${to} 301`)
  }
  const out = [
    '# Generated by scripts/shorten-slugs.mjs -- the numeric-prefix strip migration.',
    '# Sources cover both slash forms; targets are canonical (trailing slash).',
    '# Validated in CI by scripts/lint-redirects.mjs.',
    '',
    ...lines,
    '',
  ].join('\n')
  if (!dry) {
    const dir = path.join(REPO, 'sites', site, 'public')
    fs.mkdirSync(dir, { recursive: true })
    fs.writeFileSync(path.join(dir, '_redirects'), out)
  }
  return lines.length
}

async function main() {
  const args = parseArgs(process.argv)
  if (!isSlugShortened(args.site)) {
    throw new Error(
      `${args.site} is not in SLUG_SHORTENED_SITES (scripts/lib/routes.cjs) -- add it and set the content.config.ts generateId first`,
    )
  }
  const { byOld } = buildMapping(args.site)
  console.log(`mapping: ${byOld.size} route(s) shorten, e.g. ${[...byOld][0]?.join(' -> ')}`)
  const { filesChanged, linksChanged } = rewriteLinks(args.site, byOld, args.dry)
  const redirectLines = emitRedirects(args.site, byOld, args.dry)
  console.log(
    `${args.dry ? 'DRY: ' : ''}links rewritten in ${filesChanged} file(s) (${linksChanged} link(s)); ${redirectLines} redirect line(s) ${args.dry ? 'would be ' : ''}emitted`,
  )
  if (args.dry) console.log('dry run -- nothing written')
  else console.log('applied -- now: route-manifest --emit, llms regen, gates, commit')
}

main().catch(e => {
  console.error(`shorten-slugs: ${e?.message}`)
  process.exit(2)
})
