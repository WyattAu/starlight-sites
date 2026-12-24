#!/usr/bin/env node
// new-site.mjs -- the site-scaffolding generator (landing-page refactor 47).
//
// Bootstraps a new Starlight site with every fleet convention baked in, so a
// new site is correct by construction instead of correct by hand-copying:
//
//   - package.json (tools-based dep set; pagefind off by default -- the fleet
//     search-api covers site search)
//   - astro.config.mjs (the canonical integrations, the component overrides
//     incl. the Footer, tailwind, compress, the URL + title + description)
//   - src/content.config.ts with the slug-shortening generateId (item 17)
//   - src/content/docs/: hub.md, index.md, before-you-begin.md, glossary.md,
//     about.md -- title-specific skeletons above the depth tiers (generic
//     filler would be fingerprinted and removed by the boilerplate gate)
//   - public/_headers (the canonical Cloudflare headers)
//   - sites.meta.json registration (name, color, authority)
//   - scripts/lib/routes.cjs: the slug joins SLUG_SHORTENED_SITES (the
//     parity test enforces the lib/build agreement)
//
// After scaffolding, run: bun install && node scripts/sync-shared.mjs --
// sync-shared fills src/components, src/styles (incl. the design system),
// src/design and public/ (sw.js, favicon) from the canonical shared/ sources.
// The first push builds the site through the canary wave and the fleet smoke.
//
// Usage:
//   node scripts/new-site.mjs --slug mytopic --title "My Topic" \
//     --description "What the site covers." [--color "#2a9d8f"] [--authority 3]

import fs from 'node:fs'
import { createRequire } from 'node:module'
import path from 'node:path'

const require = createRequire(import.meta.url)
const REPO = process.cwd()
const REFERENCE = 'tools' // the newest-conventions site

function parseArgs(argv) {
  const args = { color: '#8ecae6', authority: 3 }
  for (let i = 2; i < argv.length; i++) {
    if (argv[i] === '--slug') args.slug = argv[++i]
    else if (argv[i] === '--title') args.title = argv[++i]
    else if (argv[i] === '--description') args.description = argv[++i]
    else if (argv[i] === '--color') args.color = argv[++i]
    else if (argv[i] === '--authority') args.authority = Number(argv[++i])
    else throw new Error(`unknown argument: ${argv[i]}`)
  }
  if (!args.slug || !/^[a-z][a-z0-9-]*$/.test(args.slug)) {
    throw new Error('--slug is required (lowercase letters, digits, dashes)')
  }
  if (!args.title) throw new Error('--title is required')
  if (!args.description)
    throw new Error('--description is required (used verbatim in the skeletons)')
  return args
}

function readJson(p) {
  return JSON.parse(fs.readFileSync(p, 'utf8'))
}

function writeIfAbsent(p, content) {
  if (fs.existsSync(p)) throw new Error(`refusing to overwrite existing file: ${p}`)
  fs.mkdirSync(path.dirname(p), { recursive: true })
  fs.writeFileSync(p, content)
}

/** The site's sidebar: the fleet standard (Study Hub, Docs, About, Glossary). */
function sidebarBlock() {
  return `      sidebar: [
        { label: 'Study Hub', slug: 'hub' },
        {
          label: 'Docs',
          items: [{ autogenerate: { directory: 'docs' } }],
          collapsed: true,
        },
        { label: 'About', slug: 'about' },
        { label: 'Glossary', slug: 'glossary' },
      ],`
}

function buildConfig(args) {
  const ref = fs.readFileSync(path.join(REPO, 'sites', REFERENCE, 'astro.config.mjs'), 'utf8')
  let t = ref
  t = t.replace(
    `site: 'https://${REFERENCE}.wyattau.com'`,
    `site: 'https://${args.slug}.wyattau.com'`,
  )
  t = t.replace(/title: 'Tools'/, `title: '${args.title.replace(/'/g, "\\'")}'`)
  // The starlight description and the head description both carry the
  // reference site's wording -- replace every occurrence.
  t = t.replaceAll(refDescription(ref), `'${args.description.replace(/'/g, "\\'")}'`)
  // The sidebar: replace the whole block with the minimal fleet standard.
  const sidebarStart = t.indexOf('      sidebar: [')
  if (sidebarStart === -1) throw new Error('the reference config has no sidebar block')
  let depth = 0
  let i = sidebarStart + '      sidebar: ['.length
  for (; i < t.length; i++) {
    if (t[i] === '[') depth++
    if (t[i] === ']') {
      if (depth === 0) break
      depth--
    }
  }
  const sidebarEnd = t.indexOf(',', i) // the trailing comma after the block
  t = t.slice(0, sidebarStart) + sidebarBlock() + t.slice(sidebarEnd + 1)
  return t
}

function refDescription(ref) {
  const m = ref.match(/description:\s*\n?\s*'([^']+)'/)
  if (!m) throw new Error('the reference config has no starlight description')
  return `'${m[1]}'`
}

function buildPackageJson(args) {
  const ref = readJson(path.join(REPO, 'sites', REFERENCE, 'package.json'))
  ref.name = `starlight-${args.slug}`
  // pagefind is the reference site's local search UI; the fleet search-api
  // covers new sites. Drop the dep and the build step.
  delete ref.devDependencies.pagefind
  delete ref.devDependencies['@pagefind/default-ui']
  ref.scripts.build = 'astro build'
  return `${JSON.stringify(ref, null, 2)}\n`
}

function buildContentConfig() {
  const ref = fs.readFileSync(
    path.join(REPO, 'sites', REFERENCE, 'src', 'content.config.ts'),
    'utf8',
  )
  // The reference already carries the shortening config -- the fleet rule is
  // identical for every site.
  return ref
}

function skeletonDocs(args) {
  const T = args.title
  const D = args.description
  const date = new Date().toISOString().slice(0, 10)
  return {
    'hub.md': `---
title: "${T} Study Hub"
description: "${D} This hub maps every resource on the site and provides the learning path."
date: ${date}
tags:
  - ${args.slug}
  - study-guide
categories:
  - guide
---

<script type="application/ld+json">
{"@context":"https://schema.org","@type":"WebSite","name":"${T}","url":"https://${args.slug}.wyattau.com"}
</script>

## Why This Hub Exists

${D} The hub is the map: start at the Study Hub, work through the Docs track
in order, and use the Glossary when a term is unfamiliar.

<!-- hub-data:start (generated by scripts/hub-data.mjs -- hand edits inside are overwritten) -->
<!-- hub-data:end -->

## How To Use This Site

1. Read the hub page you are on now: it names the tracks and the order.
2. Open the Docs track and follow its chapters top to bottom.
3. Keep the Glossary open in a second tab; every chapter links unfamiliar
   terms to it.

## Start Here

The first chapter of the Docs track is the entry point. Everything else on
this site hangs off that reading order.
`,
    'index.md': `---
title: "${T}"
description: "${D}"
date: ${date}
tags:
  - ${args.slug}
  - study-guide
categories:
  - guide
---

## ${T}

${D}

The notes cover the topic the way it is actually examined and used: worked
examples first, the general principle second, and the edge cases where the
simple story breaks. Every chapter carries a set of practice questions with
answers that explain the reasoning, not just the result.

## What You Will Be Able To Do

- Follow the ${T} track's reading order without guessing what comes next.
- Work the worked examples before reading the solutions.
- Recognize the edge cases the simple story hides.

## The Reading Path

The hub page names the order. The Docs track is the spine: its chapters are
numbered in reading order, and each chapter's quick-check questions verify
the chapter before you move on.
`,
    'before-you-begin.md': `---
title: "Before You Begin"
description: "What to have ready before starting the ${T} track."
date: ${date}
tags:
  - ${args.slug}
categories:
  - guide
---

## Before You Begin

No prior exposure to ${T} is assumed. The track builds from definitions, so
the entry requirements are deliberately small: comfort reading English prose
with formulas, and the patience to work examples with a pen before reading
the solution.

## What Helps

- A notebook for the worked examples: copying a derivation by hand is the
  fastest way to find the step you do not actually understand.
- The Glossary: every chapter links unfamiliar terms to it.
- The quick-check questions at the end of each chapter: they are the
  verification layer, not decoration.
`,
    'glossary.md': `---
title: "Glossary"
description: "Terms used across the ${T} track, defined once and linked from every chapter."
date: ${date}
tags:
  - ${args.slug}
  - glossary
categories:
  - reference
---

## Glossary

Terms are defined once here and linked from the chapters that use them. The
definitions are short on purpose: the chapters carry the full reasoning.

| Term | Definition |
| --- | --- |
| ${T} | The subject of this site: ${D} |

New terms land here as the chapters introduce them. If a chapter uses a term
before defining it, that is a bug: the link should point here instead.
`,
    'about.md': `---
title: "About"
description: "What this ${T} site is, and how it fits the wider study-notes network."
date: ${date}
tags:
  - ${args.slug}
categories:
  - guide
---

## About

This site is the ${T} volume of Wyatt's Notes: one study resource spanning
the whole catalogue. The notes are built the same way across every volume --
definitions first, worked examples second, edge cases third -- so the reading
habits you build here transfer to the other sites.

## The Method

Every chapter ends with quick-check questions whose answers explain the
reasoning. The questions are the verification layer: if you cannot answer
one, the chapter names the section to reread.
`,
  }
}

function registerMeta(args) {
  const metaPath = path.join(REPO, 'sites.meta.json')
  const meta = readJson(metaPath)
  if (!meta.sites) throw new Error('sites.meta.json has no sites map')
  if (meta.sites[args.slug])
    throw new Error(`${args.slug} is already registered in sites.meta.json`)
  meta.sites[args.slug] = { name: args.title, color: args.color, authority: args.authority }
  fs.writeFileSync(metaPath, `${JSON.stringify(meta, null, 2)}\n`)
}

function registerShortening(args) {
  const routesPath = path.join(REPO, 'scripts', 'lib', 'routes.cjs')
  const t = fs.readFileSync(routesPath, 'utf8')
  const m = t.match(/const SLUG_SHORTENED_SITES = new Set\(\[([\s\S]*?)\]\)/)
  if (!m) throw new Error('routes.cjs: SLUG_SHORTENED_SITES not found')
  if (t.includes(`'${args.slug}'`)) return // already registered
  // Strip the trailing comma: the list's last entry already carries one, and
  // appending blindly creates an array hole (an undefined element).
  const list = m[1].trimEnd().replace(/,$/, '')
  const next = t.replace(
    m[0],
    `const SLUG_SHORTENED_SITES = new Set([\n${list},\n  '${args.slug}',\n])`,
  )
  fs.writeFileSync(routesPath, next)
}

function main() {
  const args = parseArgs(process.argv)
  const siteDir = path.join(REPO, 'sites', args.slug)
  if (fs.existsSync(siteDir)) throw new Error(`sites/${args.slug} already exists`)

  // 1. package.json + astro.config.mjs + content.config.ts
  writeIfAbsent(path.join(siteDir, 'package.json'), buildPackageJson(args))
  writeIfAbsent(path.join(siteDir, 'astro.config.mjs'), buildConfig(args))
  writeIfAbsent(path.join(siteDir, 'src', 'content.config.ts'), buildContentConfig())

  // 2. The canonical public assets (the headers; sw/favicon/design come
  //    from sync-shared).
  const headers = fs.readFileSync(path.join(REPO, 'sites', REFERENCE, 'public', '_headers'), 'utf8')
  writeIfAbsent(path.join(siteDir, 'public', '_headers'), headers)

  // 3. The content skeletons.
  for (const [name, content] of Object.entries(skeletonDocs(args))) {
    writeIfAbsent(path.join(siteDir, 'src', 'content', 'docs', name), content)
  }

  // 4. The registrations.
  registerMeta(args)
  registerShortening(args)

  console.log(`scaffolded sites/${args.slug} (${args.title})`)
  console.log('next steps:')
  console.log('  1. bun install                      # link the workspace package')
  console.log(
    '  2. node scripts/sync-shared.mjs     # fill components/styles/design/public from shared/',
  )
  console.log('  3. node scripts/hub-data.mjs --site ' + args.slug)
  console.log(
    '  4. write the real chapters, then commit and push -- the canary wave builds it first',
  )
}

main()
