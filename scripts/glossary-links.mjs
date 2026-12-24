#!/usr/bin/env node
// glossary-links.mjs -- glossary back-linking generator + coverage gate
// (roadmap-next items 5 + 28).
//
// Every site keeps a glossary page, but chapters never link into it: a reader
// meeting an unfamiliar term mid-chapter has no path to its definition. This
// script derives each glossary's term list (the fleet's one glossary format:
// a bold term at the start of a line, `**Term**:` or `- **Term**;`) and links
// the first occurrence of each term on every content page to /glossary/.
//
// Usage:
//   node scripts/glossary-links.mjs --site programming --dry  # show the plan
//   node scripts/glossary-links.mjs --site programming        # apply one site
//   node scripts/glossary-links.mjs --check                   # CI gate
//
// Linking rules (the safety-critical part):
//   - one link per term per page: the first occurrence only
//   - never inside fenced code blocks, inline code spans, markdown link
//     spans (anchor or URL), HTML tags/attributes, HTML comments, block
//     script/style/pre elements, frontmatter, or heading lines
//   - case-insensitive match; the link text keeps the original casing
//   - word-boundary match: "call" never matches "calling" or "recall"
//   - terms shorter than 4 characters are skipped
//   - the glossary page itself, zh translations and the demos/diagnostics
//     (plus course/pages) trees are never touched
//   - no link on a page whose slug IS the term (the topic page defines it)
//   - insertions wrap existing text only: no prose edits, no reformatting;
//     a second apply run is a no-op (idempotent)
//
// The gate (--check) re-derives the expectation per page and reports:
//   UNLINKED a term occurs in prose on a page carrying no glossary link
//            for it (failure)
//   DRIFT    a glossary-term link exists where the derivation says it must
//            not: the term does not occur on the page, the link is a
//            duplicate, or the page is the term's topic page (failure)
//   DEAD     a glossary term that occurs in prose nowhere on the site
//            (advisory list, not a failure)
//
// Exit codes: 0 (clean / dry / applied), 1 (gate failures or bad usage).

import fs from 'node:fs'
import path from 'node:path'

const REPO = process.cwd()
const EXCLUDED_DIRS = new Set(['zh', 'demos', 'diagnostics', 'course', 'pages'])
const MIN_TERM_LEN = 4
const LINK_TARGET = '/glossary/'
// HTML elements whose CONTENT is raw even across blank lines (CommonMark
// type 1); everything else that is raw ends at the first blank line.
const RAW_TAGS = new Set(['script', 'style', 'pre', 'textarea'])
// Block-level HTML tags: a line STARTING with one of these opens a raw HTML
// block (CommonMark type 6) that runs until a blank line -- markdown links
// inside it do not render.
const BLOCK_TAGS = new Set([
  'address',
  'article',
  'aside',
  'blockquote',
  'body',
  'caption',
  'center',
  'col',
  'colgroup',
  'dd',
  'details',
  'dialog',
  'dir',
  'div',
  'dl',
  'dt',
  'fieldset',
  'figcaption',
  'figure',
  'footer',
  'form',
  'h1',
  'h2',
  'h3',
  'h4',
  'h5',
  'h6',
  'head',
  'header',
  'hr',
  'html',
  'iframe',
  'legend',
  'li',
  'link',
  'main',
  'menu',
  'nav',
  'noframes',
  'ol',
  'optgroup',
  'option',
  'p',
  'param',
  'section',
  'source',
  'style',
  'summary',
  'table',
  'tbody',
  'td',
  'tfoot',
  'th',
  'thead',
  'title',
  'tr',
  'track',
  'ul',
  'script',
  'pre',
  'textarea',
  'video',
  'audio',
  'picture',
])

function parseArgs(argv) {
  const args = {}
  for (let i = 2; i < argv.length; i++) {
    if (argv[i] === '--site') args.site = argv[++i]
    else if (argv[i] === '--dry') args.dry = true
    else if (argv[i] === '--check') args.check = true
    else throw new Error(`unknown argument: ${argv[i]}`)
  }
  if (!args.check && !args.site) {
    throw new Error('pass --site <slug> (with optional --dry) or --check')
  }
  if (args.check && (args.site || args.dry)) {
    throw new Error('--check takes no other arguments')
  }
  return args
}

function walkMd(dir, out = []) {
  if (!fs.existsSync(dir)) return out
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (EXCLUDED_DIRS.has(e.name)) continue
    const p = path.join(dir, e.name)
    if (e.isDirectory()) walkMd(p, out)
    else if (/\.mdx?$/.test(e.name)) out.push(p)
  }
  return out
}

function escapeRegExp(s) {
  return s.replace(/[.*+?${}()|[\]\\]/g, '\\$&')
}

function slugify(s) {
  return s
    .toLowerCase()
    .normalize('NFKD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')
}

// Starlight-style slug of a docs page: slugified path segments, trailing
// index dropped ("basics/variables.md" -> "basics/variables").
function pageSlug(docs, file) {
  const rel = path.relative(docs, file).split(path.sep).join('/')
  const segs = rel.replace(/\.(md|mdx)$/, '').split('/')
  if (segs.length > 1 && segs[segs.length - 1] === 'index') segs.pop()
  return segs.map(slugify).join('/')
}

function docsOf(site) {
  return path.join(REPO, 'sites', site, 'src', 'content', 'docs')
}

// The one glossary format the fleet uses: `**Term**:` (or `;`), optionally
// inside a list item or an ordered item. First match per line wins.
function readGlossaryTerms(site) {
  const file = path.join(docsOf(site), 'glossary.md')
  if (!fs.existsSync(file)) return null
  const text = fs.readFileSync(file, 'utf8')
  const body = text.replace(/^---\r?\n[\s\S]*?\r?\n---\r?\n/, '')
  const terms = []
  const seen = new Set()
  for (const line of body.split('\n')) {
    const m = line.match(/^\s*(?:(?:[-*+]|\d+[.)])\s+)?\*\*([^*]+?)\*\*\s*[;:]/)
    if (!m) continue
    const term = m[1].trim()
    if (term.length < MIN_TERM_LEN) continue
    const key = term.toLowerCase()
    if (seen.has(key)) continue
    seen.add(key)
    terms.push(term)
  }
  return { file, terms }
}

function termRegex(term) {
  const body = term.split(/\s+/).map(escapeRegExp).join('\\s+')
  return new RegExp(`(?<![\\p{L}\\p{N}])(?:${body})(?![\\p{L}\\p{N}])`, 'giu')
}

function termEntries(terms) {
  return terms.map(term => ({ term, key: term.toLowerCase(), regex: termRegex(term) }))
}

// Per line, two protection masks:
//   prose  a term occurring here counts as an occurrence of the term
//   insert a link may be inserted here (a subset of prose)
// Prose excludes frontmatter, fenced code, headings, HTML comments, block
// script/style/pre elements and inline code spans. Insert further excludes
// markdown link spans: a link inside a link is invalid markdown, so the
// anchor text of an existing link is counted but never re-linked.
function inlineMasks(line) {
  const prose = new Array(line.length).fill(true)
  const insert = new Array(line.length).fill(true)
  const protect = re => {
    for (const m of line.matchAll(re)) {
      for (let j = m.index; j < m.index + m[0].length; j++) {
        prose[j] = false
        insert[j] = false
      }
    }
  }
  protect(/`[^`]*`/g) // inline code spans
  protect(/<[^>]*>/g) // HTML tags and attributes
  // Inline math spans: a markdown link inside $...$ renders as literal text
  // in the KaTeX output. The escaped-\$ guard keeps currency amounts out.
  protect(/(?<!\\)\$[^$\n]+(?<!\\)\$/g)
  // Bracket and brace regions are off-limits for insertion: link anchors,
  // directive titles (:::note[...]), wiki-style [[links]], JSX expressions
  // and LaTeX arguments. Nesting is handled by depth, not by a span regex,
  // so a nested link can never be wrapped into an outer bracket group.
  const depthProtect = (openCh, closeCh) => {
    let depth = 0
    let openAt = -1
    for (let j = 0; j < line.length; j++) {
      const c = line[j]
      if (c === openCh) {
        if (depth === 0) openAt = j
        depth++
      } else if (c === closeCh && depth > 0) {
        depth--
        if (depth === 0) {
          for (let k = openAt; k <= j; k++) insert[k] = false
        }
      }
    }
    if (depth > 0) for (let k = openAt; k < line.length; k++) insert[k] = false
  }
  depthProtect('[', ']')
  depthProtect('{', '}')
  for (const m of line.matchAll(/\[[^\]]*\]\([^()\s]*\)/g)) {
    for (let j = m.index; j < m.index + m[0].length; j++) insert[j] = false
  }
  return { prose, insert }
}

// Split a page into lines annotated with masks (null = fully protected line).
function scanLines(text) {
  const lines = text.split('\n')
  const out = []
  let fence = null
  let inComment = false
  let rawTag = null
  let htmlBlock = false
  let displayMath = false
  // The opening --- of frontmatter is lines[0]; the closing one is a later ---.
  let inFrontmatter = lines.length > 0 && lines[0].trim() === '---'
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i]
    if (inFrontmatter) {
      if (i > 0 && line.trim() === '---') inFrontmatter = false
      out.push({ text: line, masks: null })
      continue
    }
    const t = line.trim()
    if (fence) {
      if (t.startsWith(fence)) fence = null
      out.push({ text: line, masks: null })
      continue
    }
    // Display math ($$ ... $$, possibly multi-line): links inside render as
    // literal text in the KaTeX output. The whole region is protected.
    if (displayMath) {
      if (t.includes('$$')) displayMath = false
      out.push({ text: line, masks: null })
      continue
    }
    const displayOpens = (t.match(/\$\$/g) || []).length
    if (displayOpens === 1) {
      displayMath = true
      out.push({ text: line, masks: null })
      continue
    }
    if (displayOpens >= 2) {
      // Single-line display math: the content between the delimiters is
      // math, but the line may carry trailing prose. Protect the whole line.
      out.push({ text: line, masks: null })
      continue
    }
    const fenceOpen = t.match(/^(`{3,}|~{3,})/)
    if (fenceOpen) {
      fence = fenceOpen[1]
      out.push({ text: line, masks: null })
      continue
    }
    if (inComment) {
      if (t.includes('-->')) inComment = false
      out.push({ text: line, masks: null })
      continue
    }
    if (t.includes('<!--') && !t.includes('-->')) {
      inComment = true
      out.push({ text: line, masks: null })
      continue
    }
    if (rawTag) {
      if (new RegExp(`</${rawTag}\\s*>`, 'i').test(t)) rawTag = null
      out.push({ text: line, masks: null })
      continue
    }
    // A type-6 HTML block opens on a line starting with a block-level tag
    // and runs until the first blank line; the content does not render
    // markdown, so links there are impossible.
    if (htmlBlock) {
      if (t === '') htmlBlock = false
      else {
        out.push({ text: line, masks: null })
        continue
      }
    }
    const rawOpen = t.match(/<([a-zA-Z]+)[^>]*>/)
    if (rawOpen && RAW_TAGS.has(rawOpen[1].toLowerCase()) && !t.includes(`</${rawOpen[1]}`)) {
      rawTag = rawOpen[1].toLowerCase()
      out.push({ text: line, masks: null })
      continue
    }
    // Directive lines (:::note[...]) are component metadata, not prose; MDX
    // import/export lines are JS. Neither renders markdown links.
    if (/^\s*::/.test(t) || /^\s*(import|export)\s/.test(t)) {
      out.push({ text: line, masks: null })
      continue
    }
    // A line starting with a block-level HTML tag is a raw HTML block:
    // markdown links inside it render as literal text.
    const htmlStart = t.match(/^<([a-zA-Z][a-zA-Z0-9-]*)(?:[\s/>]|$)/)
    if (htmlStart && BLOCK_TAGS.has(htmlStart[1].toLowerCase())) {
      htmlBlock = true
      out.push({ text: line, masks: null })
      continue
    }
    if (/^#{1,6}\s/.test(t)) {
      out.push({ text: line, masks: null }) // heading lines stay clean
      continue
    }
    out.push({ text: line, masks: inlineMasks(line) })
  }
  return out
}

function allTrue(mask, start, end) {
  for (let j = start; j < end; j++) if (!mask[j]) return false
  return true
}

const EXISTING_LINK_RE = /\[([^\]]*)\]\(\/glossary\/?\)/g

// Derive everything the site needs, per page:
//   counts  term key -> prose occurrence count (topic-page terms excluded)
//   linked  term key -> number of existing glossary-term links (any page text)
//   chosen  first insertable occurrence per term, one per term per page
function derivePage(entries, text, topicKeys) {
  const rows = scanLines(text)
  const counts = new Map()
  const linked = new Map()
  for (const row of rows) {
    // Only lines where markdown renders can carry a meaningful glossary
    // link; links inside raw blocks are ignored by the gate entirely.
    if (!row.masks) continue
    for (const m of row.text.matchAll(EXISTING_LINK_RE)) {
      const anchor = m[1].replace(/[*`]/g, '').trim().toLowerCase()
      const entry = entries.find(e => e.key === anchor)
      if (entry) linked.set(entry.key, (linked.get(entry.key) || 0) + 1)
    }
  }
  const candidates = []
  for (let li = 0; li < rows.length; li++) {
    const { text: line, masks } = rows[li]
    if (!masks) continue
    for (const entry of entries) {
      if (topicKeys.has(entry.key)) continue
      for (const m of line.matchAll(entry.regex)) {
        const start = m.index
        const end = start + m[0].length
        if (!allTrue(masks.prose, start, end)) continue
        counts.set(entry.key, (counts.get(entry.key) || 0) + 1)
        if (linked.has(entry.key)) continue
        if (!allTrue(masks.insert, start, end)) continue
        candidates.push({ li, start, end, text: m[0], key: entry.key, term: entry.term })
      }
    }
  }
  // First occurrence per term wins; overlapping candidates defer to the
  // earliest (then longest) match so two terms never share characters.
  candidates.sort(
    (a, b) => a.li - b.li || a.start - b.start || b.end - b.start || a.key.localeCompare(b.key),
  )
  const chosen = []
  const chosenKeys = new Set()
  for (const c of candidates) {
    if (chosenKeys.has(c.key)) continue
    const clash = chosen.some(o => o.li === c.li && c.start < o.end && o.start < c.end)
    if (clash) continue
    chosen.push(c)
    chosenKeys.add(c.key)
  }
  return { rows, counts, linked, chosen }
}

// Full site derivation: per-page plans plus site-wide occurrence totals.
function deriveSite(site, terms) {
  const docs = docsOf(site)
  const entries = termEntries(terms)
  const termSlugs = new Map(entries.map(e => [e.key, slugify(e.term)]))
  const pages = []
  const siteCounts = new Map()
  for (const file of walkMd(docs)) {
    if (path.basename(file) === 'glossary.md') continue
    const slug = pageSlug(docs, file)
    const topicKeys = new Set(entries.filter(e => termSlugs.get(e.key) === slug).map(e => e.key))
    const { counts, linked, chosen } = derivePage(entries, fs.readFileSync(file, 'utf8'), topicKeys)
    for (const [k, n] of counts) siteCounts.set(k, (siteCounts.get(k) || 0) + n)
    pages.push({
      file,
      rel: path.relative(REPO, file).split(path.sep).join('/'),
      counts,
      linked,
      chosen,
    })
  }
  return { entries, pages, siteCounts }
}

function applySite(site, terms) {
  const { pages, entries } = deriveSite(site, terms)
  let inserted = 0
  let touched = 0
  for (const page of pages) {
    if (!page.chosen.length) continue
    const rows = scanLines(fs.readFileSync(page.file, 'utf8'))
    const ins = [...page.chosen].sort((a, b) => b.li - a.li || b.start - a.start)
    for (const c of ins) {
      const line = rows[c.li].text
      rows[c.li].text = line.slice(0, c.start) + `[${c.text}](${LINK_TARGET})` + line.slice(c.end)
    }
    fs.writeFileSync(page.file, rows.map(r => r.text).join('\n'))
    inserted += page.chosen.length
    touched++
  }
  console.log(
    `applied ${site}: ${inserted} link(s) across ${touched} page(s) ` +
      `(${entries.length} glossary term(s))`,
  )
  return { inserted, touched }
}

function drySite(site, terms) {
  const { entries, pages, siteCounts } = deriveSite(site, terms)
  const linkedKeys = new Set()
  let total = 0
  console.log(`terms: ${entries.length} (from glossary.md)`)
  console.log('')
  console.log('Term map:')
  for (const e of entries) {
    const n = siteCounts.get(e.key) || 0
    const pageCount = pages.filter(p => p.counts.has(e.key)).length
    console.log(`  ${e.term} -> ${LINK_TARGET} (${n} occurrence(s) on ${pageCount} page(s))`)
    if (n > 0) linkedKeys.add(e.key)
  }
  const dead = entries.filter(e => !siteCounts.has(e.key))
  console.log('')
  console.log('Planned insertions:')
  for (const page of pages) {
    if (!page.chosen.length) continue
    total += page.chosen.length
    console.log(`  ${page.rel}`)
    const byLine = [...page.chosen].sort((a, b) => a.li - b.li || a.start - b.start)
    for (const c of byLine) {
      console.log(`    + [${c.text}](${LINK_TARGET}) (line ${c.li + 1}, col ${c.start + 1})`)
    }
  }
  console.log('')
  console.log(
    `dry: ${total} link(s) planned across ` +
      `${pages.filter(p => p.chosen.length).length} page(s); ` +
      `${dead.length} dead term(s): ${dead.map(e => e.term).join(', ') || 'none'}`,
  )
}

function checkSite(site, terms, fails) {
  const { entries, pages, siteCounts } = deriveSite(site, terms)
  let unlinked = 0
  let drift = 0
  let linkedTerms = 0
  const dead = entries.filter(e => !siteCounts.has(e.key))
  for (const page of pages) {
    const expected = new Set([...page.counts.keys()].filter(k => page.counts.get(k) > 0))
    for (const k of expected) if (page.linked.has(k)) linkedTerms++
    // UNLINKED needs an insertable occurrence (one apply would take): a term
    // whose only prose occurrence sits inside another link cannot be linked.
    const chosenKeys = new Set(page.chosen.map(c => c.key))
    const miss = [...expected].filter(k => !page.linked.has(k) && chosenKeys.has(k))
    if (miss.length) {
      unlinked += miss.length
      fails.push(
        `UNLINKED   ${site}: ${page.rel}: ` +
          miss.map(k => entries.find(e => e.key === k).term).join(', '),
      )
    }
    const bad = [...page.linked.keys()].filter(k => !expected.has(k))
    const dup = [...page.linked.entries()].filter(([, n]) => n > 1).map(([k]) => k)
    const problems = [
      ...bad.map(k => `${entries.find(e => e.key === k).term} (link present, not derived)`),
      ...dup.map(k => `${entries.find(e => e.key === k).term} (duplicate link)`),
    ]
    if (problems.length) {
      drift += problems.length
      fails.push(`DRIFT      ${site}: ${page.rel}: ${problems.join(', ')}`)
    }
  }
  const used = entries.filter(e => siteCounts.has(e.key)).length
  if (unlinked === 0 && drift === 0) {
    console.log(`ok         ${site}: ${used}/${entries.length} term(s) used, all linked`)
  }
  if (dead.length) {
    console.log(`DEAD (advisory) ${site}: ${dead.map(e => e.term).join(', ')}`)
  }
  return { unlinked, drift }
}

function sitesWithGlossary() {
  return fs
    .readdirSync(path.join(REPO, 'sites'), { withFileTypes: true })
    .filter(e => e.isDirectory() && e.name !== 'main')
    .map(e => e.name)
    .sort()
    .filter(s => fs.existsSync(path.join(docsOf(s), 'glossary.md')))
}

function main() {
  const args = parseArgs(process.argv)
  if (args.check) {
    const fails = []
    let unlinked = 0
    let drift = 0
    let sites = 0
    for (const site of sitesWithGlossary()) {
      const r = checkSite(site, readGlossaryTerms(site).terms, fails)
      sites++
      unlinked += r.unlinked
      drift += r.drift
    }
    console.log(fails.join('\n'))
    console.log(
      `\nglossary-links gate: ${unlinked} unlinked, ${drift} drift across ${sites} site(s)`,
    )
    if (unlinked > 0 || drift > 0) process.exit(1)
    return
  }
  const glossary = readGlossaryTerms(args.site)
  if (!glossary) {
    console.error(`no glossary for site: ${args.site}`)
    process.exit(1)
  }
  if (args.dry) drySite(args.site, glossary.terms)
  else applySite(args.site, glossary.terms)
}

main()
