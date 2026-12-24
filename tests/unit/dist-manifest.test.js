#!/usr/bin/env node
/**
 * dist-manifest tests: the determinism probe's contract.
 *
 * The manifest hashes content only (path + sha256) so two builds of the
 * same commit are comparable across machines. These tests pin: identical
 * builds compare clean, any content change is caught, file additions and
 * removals are caught, and the JS budget report sums the per-page bundle
 * set from script/preload references.
 *
 * Run: node --test tests/unit/dist-manifest.test.js
 */

const { describe, it } = require('node:test')
const assert = require('node:assert')
const fs = require('node:fs')
const os = require('node:os')
const path = require('node:path')
const { execFileSync } = require('node:child_process')

const SCRIPT = path.join(__dirname, '..', '..', 'scripts', 'dist-manifest.mjs')

function makeDist(files) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'dist-'))
  const dist = path.join(dir, 'dist')
  fs.mkdirSync(path.join(dist, '_astro'), { recursive: true })
  for (const [rel, content] of Object.entries(files)) {
    const p = path.join(dist, rel)
    fs.mkdirSync(path.dirname(p), { recursive: true })
    fs.writeFileSync(p, content)
  }
  return { dir, dist }
}

function run(args) {
  try {
    const stdout = execFileSync('node', [SCRIPT, ...args], {
      encoding: 'utf8',
      stdio: ['ignore', 'pipe', 'pipe'],
    })
    return { code: 0, stdout }
  } catch (err) {
    return { code: err.status ?? 1, stdout: (err.stdout ?? '') + (err.stderr ?? '') }
  }
}

describe('dist-manifest: determinism compare', () => {
  it('identical builds compare clean (exit 0)', () => {
    const { dist } = makeDist({
      'index.html': '<script src="/_astro/a.js"></script>',
      '_astro/a.js': 'console.log(1)',
    })
    run(['--dir', dist, '--out', path.join(dist, '..', 'm1.json')])
    run(['--dir', dist, '--out', path.join(dist, '..', 'm2.json')])
    const r = run(['--compare', path.join(dist, '..', 'm1.json'), path.join(dist, '..', 'm2.json')])
    assert.equal(r.code, 0)
    assert.match(r.stdout, /0 changed, 0 added, 0 removed/)
  })

  it('a content change fails the compare', () => {
    const { dist } = makeDist({
      'index.html': '<script src="/_astro/a.js"></script>',
      '_astro/a.js': 'console.log(1)',
    })
    const m1 = path.join(dist, '..', 'm1.json')
    run(['--dir', dist, '--out', m1])
    fs.writeFileSync(path.join(dist, '_astro', 'a.js'), 'console.log(2)')
    const m2 = path.join(dist, '..', 'm2.json')
    run(['--dir', dist, '--out', m2])
    const r = run(['--compare', m1, m2])
    assert.equal(r.code, 1)
    assert.match(r.stdout, /1 changed/)
  })

  it('added and removed files are caught', () => {
    const { dist } = makeDist({
      'index.html': '<script src="/_astro/a.js"></script>',
      '_astro/a.js': 'a',
      '_astro/b.js': 'b',
    })
    const m1 = path.join(dist, '..', 'm1.json')
    run(['--dir', dist, '--out', m1])
    fs.rmSync(path.join(dist, '_astro', 'a.js'))
    fs.writeFileSync(path.join(dist, '_astro', 'c.js'), 'c')
    const m2 = path.join(dist, '..', 'm2.json')
    run(['--dir', dist, '--out', m2])
    const r = run(['--compare', m1, m2])
    assert.equal(r.code, 1)
    assert.match(r.stdout, /0 changed, 1 added, 1 removed/)
  })
})

describe('dist-manifest: the normalization classes', () => {
  it('a CSS chunk reorder and its HTML hash reference compare clean', () => {
    const { dist } = makeDist({
      'index.html': '<link href="/_astro/middleware.BcFG5j1j.css" rel="stylesheet">',
      '_astro/middleware.BcFG5j1j.css':
        '.overflow-hidden{overflow:hidden}.truncate{text-overflow:ellipsis}',
    })
    const m1 = path.join(dist, '..', 'm1.json')
    run(['--dir', dist, '--out', m1])
    // Build 2: the same rules in a different order, and the renamed chunk.
    fs.writeFileSync(
      dist + '/index.html',
      '<link href="/_astro/middleware.V5YG6TGX.css" rel="stylesheet">',
    )
    fs.rmSync(path.join(dist, '_astro', 'middleware.BcFG5j1j.css'))
    fs.writeFileSync(
      path.join(dist, '_astro', 'middleware.V5YG6TGX.css'),
      '.truncate{text-overflow:ellipsis}.overflow-hidden{overflow:hidden}',
    )
    const m2 = path.join(dist, '..', 'm2.json')
    run(['--dir', dist, '--out', m2])
    const r = run(['--compare', m1, m2])
    // The html reference compares clean (the reader-visible surface); the
    // css rename still shows as added/removed (the file SET changed) --
    // the known-benign class, documented.
    assert.match(r.stdout, /0 changed/)
    assert.match(r.stdout, /1 added, 1 removed/)
  })

  it('a genuinely missing CSS rule fails (the real defect class)', () => {
    const { dist } = makeDist({
      'index.html': '<link href="/_astro/middleware.BcFG5j1j.css" rel="stylesheet">',
      '_astro/middleware.BcFG5j1j.css':
        '.overflow-hidden{overflow:hidden}.truncate{text-overflow:ellipsis}',
    })
    const m1 = path.join(dist, '..', 'm1.json')
    run(['--dir', dist, '--out', m1])
    // Build 2 loses .truncate -- a tailwind scan race would produce exactly
    // this. The selector set changes and the gate must catch it.
    fs.writeFileSync(
      dist + '/index.html',
      '<link href="/_astro/middleware.BcFG5j1j.css" rel="stylesheet">',
    )
    fs.writeFileSync(
      path.join(dist, '_astro', 'middleware.BcFG5j1j.css'),
      '.overflow-hidden{overflow:hidden}',
    )
    const m2 = path.join(dist, '..', 'm2.json')
    run(['--dir', dist, '--out', m2])
    const r = run(['--compare', m1, m2])
    assert.equal(r.code, 1)
    assert.match(r.stdout, /1 changed/)
  })

  it('a real HTML content change still fails', () => {
    const { dist } = makeDist({
      'index.html': '<main>Deterministic content</main>',
    })
    const m1 = path.join(dist, '..', 'm1.json')
    run(['--dir', dist, '--out', m1])
    fs.writeFileSync(path.join(dist, 'index.html'), '<main>Changed content</main>')
    const m2 = path.join(dist, '..', 'm2.json')
    run(['--dir', dist, '--out', m2])
    const r = run(['--compare', m1, m2])
    assert.equal(r.code, 1)
    assert.match(r.stdout, /1 changed/)
  })
})

describe('dist-manifest: the JS budget report', () => {
  it('sums the unique referenced bundles per page', () => {
    const { dist } = makeDist({
      'index.html':
        '<script src="/_astro/a.js"></script><link rel="modulepreload" href="/_astro/b.js">',
      '_astro/a.js': 'x'.repeat(1000),
      '_astro/b.js': 'y'.repeat(2000),
      '_astro/c.js': 'z'.repeat(5000),
    })
    const r = run(['--dir', dist, '--budget-kb', '4'])
    // index.html pulls a (1000B) + b (2000B) = 2.9 KB (1024-based), under
    // the 4KB budget; c is unreferenced and must not count.
    assert.equal(r.code, 0)
    assert.match(r.stdout, /2\.9 KB\s+index\.html/)
    assert.doesNotMatch(r.stdout, /OVER/)
  })

  it('a page over budget exits 1', () => {
    const { dist } = makeDist({
      'index.html': '<script src="/_astro/c.js"></script>',
      '_astro/c.js': 'z'.repeat(5000),
    })
    const r = run(['--dir', dist, '--budget-kb', '4'])
    assert.equal(r.code, 1)
    assert.match(r.stdout, /1 over/)
  })
})
