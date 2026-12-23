#!/usr/bin/env node
/**
 * Route-rule tests: the shared URL derivation (scripts/lib/routes.cjs).
 *
 * The lib is the single source of truth for public URLs -- route-manifest,
 * the smoke gate, hub coverage, the link linters and llms generation all
 * derive from it, and the build's docsLoader generateId must agree with it.
 * These tests pin the rule itself and the parity between the lib's
 * shortening rule and the generateId implementation in each shortened
 * site's content.config.ts.
 *
 * Run: node --test tests/unit/route-rules.test.js
 */

const { describe, it } = require('node:test')
const assert = require('node:assert')
const fs = require('node:fs')
const path = require('node:path')
const {
  docsUrlPath,
  hasSlugPrefix,
  routesOf,
  stripSlugPrefix,
} = require('../../scripts/lib/routes.cjs')

const ROOT = path.join(__dirname, '..', '..')

describe('docsUrlPath: the base derivation', () => {
  it('maps a plain file to its slashed path', () => {
    assert.equal(docsUrlPath('admissions', 'mat-preparation.md'), '/mat-preparation/')
  })
  it('maps index.md to its directory', () => {
    assert.equal(
      docsUrlPath('physics', '1-classical-mechanics/index.md'),
      '/1-classical-mechanics/',
    )
  })
  it('maps the docs-root index to /', () => {
    assert.equal(docsUrlPath('physics', 'index.md'), '/')
  })
  it('does not shorten a non-shortened site', () => {
    assert.equal(docsUrlPath('admissions', 'x/01_intro.md'), '/x/01_intro/')
  })
})

describe('docsUrlPath: the shortening rule', () => {
  it('strips digit prefixes from the FILE segment on shortened sites', () => {
    assert.equal(
      docsUrlPath('programming', 'performance_engineering/01-the-memory-hierarchy.md'),
      '/performance_engineering/the-memory-hierarchy/',
    )
    assert.equal(
      docsUrlPath('programming', 'compilation_model/1_translation/1_preprocessing_ast_object.md'),
      '/compilation_model/1_translation/preprocessing_ast_object/',
    )
    assert.equal(
      docsUrlPath('physics', '1-classical-mechanics/10_rigid-body-dynamics-advanced-topics.md'),
      '/1-classical-mechanics/rigid-body-dynamics-advanced-topics/',
    )
    assert.equal(
      docsUrlPath('mathematics', '1-abstract-algebra/10_polynomial-rings.md'),
      '/1-abstract-algebra/polynomial-rings/',
    )
  })
  it('keeps track directories prefixed (file-level migration scope)', () => {
    assert.equal(
      docsUrlPath('programming', 'compilation_model/1_translation/index.md'),
      '/compilation_model/1_translation/',
    )
  })
  it('leaves non-prefixed segments alone', () => {
    assert.equal(docsUrlPath('programming', 'about.md'), '/about/')
    assert.equal(docsUrlPath('programming', 'glossary.md'), '/glossary/')
  })
  it('does not strip digit runs without a separator', () => {
    assert.equal(hasSlugPrefix('2fa'), false)
    assert.equal(hasSlugPrefix('5ghz-notes'), false)
    assert.equal(stripSlugPrefix('2fa'), '2fa')
  })
  it('handles mdx and fragments-free paths only', () => {
    assert.equal(
      docsUrlPath('programming', 'concurrency/1_coroutines.mdx'),
      '/concurrency/coroutines/',
    )
  })
})

describe('the lib and the build agree (generateId parity)', () => {
  const sites = fs
    .readdirSync(path.join(ROOT, 'sites'), { withFileTypes: true })
    .filter(e => e.isDirectory() && e.name !== 'main')
    .map(e => e.name)

  it('every site with shortening config is in SLUG_SHORTENED_SITES', () => {
    for (const site of sites) {
      const cfgPath = path.join(ROOT, 'sites', site, 'src', 'content.config.ts')
      if (!fs.existsSync(cfgPath)) continue
      const cfg = fs.readFileSync(cfgPath, 'utf8')
      const hasShorten = /generateId|shortenSlug/.test(cfg)
      const listed = require('../../scripts/lib/routes.cjs').isSlugShortened(site)
      if (hasShorten)
        assert.ok(listed, `${site} overrides generateId but is not in SLUG_SHORTENED_SITES`)
    }
  })

  it('SLUG_SHORTENED_SITES entries carry the generateId config', () => {
    const { SLUG_SHORTENED_SITES } = require('../../scripts/lib/routes.cjs')
    for (const site of SLUG_SHORTENED_SITES) {
      const cfgPath = path.join(ROOT, 'sites', site, 'src', 'content.config.ts')
      assert.ok(fs.existsSync(cfgPath), `${site} listed but has no content.config.ts`)
      const cfg = fs.readFileSync(cfgPath, 'utf8')
      assert.match(cfg, /generateId/, `${site} listed but content.config.ts has no generateId`)
    }
  })
})

describe('routesOf: the enumerated route set', () => {
  it('includes the root and excludes zh translations', () => {
    const routes = routesOf(ROOT, 'programming')
    assert.ok(routes.includes('/'))
    const zhOnly = routes.some(r => r.startsWith('/zh/'))
    assert.equal(zhOnly, false)
  })
  it('programming publishes shortened routes', () => {
    const routes = routesOf(ROOT, 'programming')
    assert.ok(routes.includes('/performance_engineering/the-memory-hierarchy/'))
    assert.ok(!routes.includes('/performance_engineering/01-the-memory-hierarchy/'))
  })
  it('no site publishes prefixed file routes after the fleet migration', () => {
    const routes = routesOf(ROOT, 'accounting')
    assert.ok(routes.some(r => /\/the-accounting-equation\//.test(r)))
    assert.ok(!routes.some(r => /\/1_the-accounting-equation\//.test(r)))
  })
})
