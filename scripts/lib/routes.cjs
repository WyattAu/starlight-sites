#!/usr/bin/env node
/**
 * Single source of truth for URL derivation and the slug-shortening rule.
 *
 * Route URLs derive from the content tree (the rule lint-cross-site-links.js
 * proven against live routes): `docs/<path>.md` -> `/<path>/`, `index` maps
 * to its directory. This module adds the slug-shortening migration rule
 * (the numeric-prefix strip: `01_intro.md` publishes as `/intro/`) so every
 * consumer derives the SAME public URLs from the same file tree.
 *
 * Consumers: route-manifest.mjs, smoke-deep-urls.mjs, hub-coverage.mjs
 * (ESM, import()), generate-llms-txt.js, lint-cross-site-links.js,
 * lint-link-graph.js, lint-links.js (CJS, require()). A site whose
 * content.config.ts overrides docsLoader generateId MUST appear in
 * SLUG_SHORTENED_SITES or every URL consumer disagrees with the build.
 *
 * This module is CommonJS so it is require()-able from the node:test suites
 * and import()-able from ESM scripts.
 */

const fs = require('node:fs')
const path = require('node:path')

/**
 * Sites whose docs file slugs are shortened at build time (docsLoader
 * generateId strips a leading digit run + separator from the file segment).
 * The file NAMES keep their prefixes; only the published URL changes.
 */
const SLUG_SHORTENED_SITES = new Set([
  // The flagships (migrated first, the pilot + fan-out).
  'programming',
  'physics',
  'mathematics',
  // The fleet wave.
  'accounting',
  'alevel',
  'ap',
  'cbse',
  'computer-science',
  'cpp',
  'dart',
  'dse',
  'economics',
  'elixir',
  'finance',
  'gcse',
  'haskell',
  'highers',
  'ib',
  'java',
  'languages',
  'leaving-cert',
  'machine-learning',
  'ruby',
  'rust',
  'swift',
  'tools',
])

/** True when a docs file segment carries the strip-able numeric prefix. */
function hasSlugPrefix(segment) {
  return /^\d+[-_]/.test(segment)
}

/** The URL form of one docs-relative path segment: prefix stripped when present. */
function stripSlugPrefix(segment) {
  return segment.replace(/^\d+[-_]/, '')
}

/**
 * The public URL path for a docs file.
 * @param {string} site - the site slug (selects the shortening rule)
 * @param {string} rel - docs-relative path with extension, forward slashes
 *   (e.g. `performance_engineering/01-the-memory-hierarchy.md`)
 * @returns {string} the URL path, e.g. `/performance_engineering/the-memory-hierarchy/`
 */
function docsUrlPath(site, rel) {
  const noExt = rel.replace(/\.mdx?$/, '')
  if (noExt === 'index') return '/'
  const shorten = SLUG_SHORTENED_SITES.has(site)
  const parts = noExt.split('/')
  const last = parts[parts.length - 1]
  if (last === 'index') {
    parts.pop()
    return `/${parts.join('/')}/`
  }
  if (shorten && hasSlugPrefix(last)) parts[parts.length - 1] = stripSlugPrefix(last)
  return `/${parts.join('/')}/`
}

/** True when the site publishes shortened file slugs. */
function isSlugShortened(site) {
  return SLUG_SHORTENED_SITES.has(site)
}

/**
 * Enumerate the routes a site publishes: content docs plus src/pages.
 * The canonical derivation (must match the build; see the module header).
 * @param {string} repoRoot - absolute repo root
 * @param {string} site - site slug
 * @returns {string[]} sorted URL paths
 */
function routesOf(repoRoot, site) {
  const siteDir = path.join(repoRoot, 'sites', site)
  const routes = new Set(['/'])
  const docs = path.join(siteDir, 'src', 'content', 'docs')
  const walkMd = dir => {
    for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
      if (e.name === 'zh') continue // translations share the English route map
      const p = path.join(dir, e.name)
      if (e.isDirectory()) walkMd(p)
      else if (/\.mdx?$/.test(e.name)) {
        const rel = path.relative(docs, p).split(path.sep).join('/')
        routes.add(docsUrlPath(site, rel))
      }
    }
  }
  if (fs.existsSync(docs)) walkMd(docs)
  const pagesDir = path.join(siteDir, 'src', 'pages')
  const walkPages = dir => {
    for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
      const p = path.join(dir, e.name)
      if (e.isDirectory()) walkPages(p)
      else if (e.name.endsWith('.astro')) {
        const parts = path
          .relative(pagesDir, p)
          .replace(/\.astro$/, '')
          .split(path.sep)
        if (parts[parts.length - 1] === 'index') parts.pop()
        routes.add(`/${parts.join('/')}${parts.length ? '/' : ''}`)
      }
    }
  }
  if (fs.existsSync(pagesDir)) walkPages(pagesDir)
  return [...routes].sort()
}

module.exports = {
  SLUG_SHORTENED_SITES,
  docsUrlPath,
  hasSlugPrefix,
  isSlugShortened,
  routesOf,
  stripSlugPrefix,
}
