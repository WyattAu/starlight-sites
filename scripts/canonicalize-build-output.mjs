#!/usr/bin/env node
// canonicalize-build-output.mjs -- post-build output canonicalization.
//
// Two build outputs of the same commit carry semantically identical content
// in varying order:
//   1. pagefind's pagefind-entry.json serializes its language map in async
//      scan-completion order ({en,zh} vs {zh,en}) -- key order is irrelevant
//      to every consumer, so it is sorted.
//   2. (CSS chunk merge order is handled in the determinism gate's
//      normalization, not here: sorting CSS rules would reorder the cascade.)
//
// Usage: node scripts/canonicalize-build-output.mjs --dir dist
// Runs AFTER pagefind in the site build (the build scripts append it).

import fs from 'node:fs'
import path from 'node:path'

function sortDeep(value) {
  if (Array.isArray(value)) return value.map(sortDeep)
  if (value && typeof value === 'object') {
    return Object.fromEntries(
      Object.keys(value)
        .sort()
        .map(k => [k, sortDeep(value[k])]),
    )
  }
  return value
}

function main() {
  const dirIdx = process.argv.indexOf('--dir')
  const dir = dirIdx > -1 ? process.argv[dirIdx + 1] : 'dist'
  const entry = path.join(dir, 'pagefind', 'pagefind-entry.json')
  if (!fs.existsSync(entry)) return
  const data = JSON.parse(fs.readFileSync(entry, 'utf8'))
  fs.writeFileSync(entry, JSON.stringify(sortDeep(data)))
  console.log('canonicalized: pagefind/pagefind-entry.json (language map keys sorted)')
}

main()
