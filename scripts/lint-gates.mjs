#!/usr/bin/env node
// lint-gates.mjs -- the gate registry as data (roadmap-next item 44).
//
// The fleet runs the same content gates from three surfaces: ci.yml's lint
// job, deploy.yml's gate job, and scripts/check-content-gates.sh (the local
// runner). Nothing stopped those three from drifting -- the deploy gate ran
// biome 2.5.0 for weeks while ci.yml ran 2.5.15, and both looked green in
// isolation. This script fingerprints every gate step per surface into
// gates.json (estate.data v1) and fails on ANY drift from it:
//
//   a gate added/removed from one surface            -> drift
//   a gate's command changed in one surface          -> drift
//   a gate present in the registry but gone upstream -> drift
//
// Any deliberate change (a version bump, a new gate, a flag change) lands
// with a conscious --emit in the same commit -- the route-manifest pattern.
//
// Usage:
//   node scripts/lint-gates.mjs --emit    regenerate gates.json
//   node scripts/lint-gates.mjs           CI gate: fail on drift

import fs from 'node:fs'
import path from 'node:path'

const REPO = process.cwd()
const REGISTRY = path.join(REPO, 'gates.json')

const MODE = process.argv.includes('--emit') ? 'emit' : 'check'

/**
 * Extract the (step, command) gate pairs from a workflow file without a YAML
 * dependency: the fleet's workflows are machine-shaped (steps at a fixed
 * indent, run blocks until the next step or job key). A "gate" = a step
 * whose run references scripts/, biome, an audit, or the ladder auditor --
 * the operations whose drift between surfaces is the defect class.
 */
function workflowGates(file, jobFilter) {
  const lines = fs.readFileSync(path.join(REPO, '.github', 'workflows', file), 'utf8').split('\n')
  const gates = []
  let job = null
  let step = null
  let runLines = null
  const flush = () => {
    if (step && runLines) {
      const cmd = runLines.join('\n').replace(/\s+/g, ' ').trim()
      if (
        /scripts\/|biome|audit --audit-level|check-katex|audit-questions/.test(cmd) &&
        (!jobFilter || jobFilter(job))
      ) {
        gates.push({ step, cmd })
      }
    }
    step = null
    runLines = null
  }
  for (const line of lines) {
    const jobMatch = line.match(/^ {2}([a-z][a-zA-Z-]*):\s*$/)
    if (jobMatch) {
      flush()
      job = jobMatch[1]
      continue
    }
    const stepMatch = line.match(/^ {6}- name:\s*(.+)$/)
    if (stepMatch) {
      flush()
      step = stepMatch[1].trim()
      continue
    }
    if (step && /^ {8}run:\s*(\S.*)$/.test(line)) {
      const inline = line.replace(/^ {8}run:\s*/, '')
      runLines = inline.trim() ? [inline] : []
      if (inline.trim()) flush() // single-line run: done
      continue
    }
    if (step && runLines && /^ {10}/.test(line)) {
      runLines.push(line.replace(/^ {10}/, ''))
      continue
    }
    if (runLines) flush() // the run block ended
  }
  flush()
  gates.sort((a, b) => (a.step + a.cmd).localeCompare(b.step + b.cmd))
  return gates
}

function runnerGates() {
  const text = fs.readFileSync(path.join(REPO, 'scripts', 'check-content-gates.sh'), 'utf8')
  const gates = []
  for (const m of text.matchAll(/^run '([^']+)'\s+(.+)$/gm)) {
    gates.push({ step: m[1], cmd: m[2].replace(/\s+/g, ' ').trim() })
  }
  gates.sort((a, b) => (a.step + a.cmd).localeCompare(b.step + b.cmd))
  return gates
}

function fingerprint() {
  return {
    'ci.yml': workflowGates('ci.yml', () => true),
    'deploy.yml': workflowGates('deploy.yml', name => name === 'gate'),
    'check-content-gates.sh': runnerGates(),
  }
}

function diffSurfaces(current, registry) {
  const deltas = []
  for (const surface of Object.keys(registry)) {
    const reg = registry[surface] ?? []
    const cur = current[surface] ?? []
    const regKeys = new Map(reg.map(g => [g.step + '::' + g.cmd, g]))
    const curKeys = new Map(cur.map(g => [g.step + '::' + g.cmd, g]))
    for (const [key, g] of curKeys) {
      if (!regKeys.has(key)) deltas.push(`${surface}: ADDED   ${g.step} :: ${g.cmd.slice(0, 90)}`)
    }
    for (const [key, g] of regKeys) {
      if (!curKeys.has(key)) deltas.push(`${surface}: REMOVED ${g.step} :: ${g.cmd.slice(0, 90)}`)
    }
  }
  for (const surface of Object.keys(current)) {
    if (!(surface in registry))
      deltas.push(`registry: surface ${surface} not tracked -- regenerate`)
  }
  return deltas
}

function main() {
  const current = fingerprint()
  if (MODE === 'emit') {
    const envelope = {
      fmt: 'estate.data',
      ver: 1,
      kind: 'starlight-sites.gate-registry',
      updated_at: new Date().toISOString(),
      data: current,
    }
    fs.writeFileSync(REGISTRY, JSON.stringify(envelope, null, 2) + '\n')
    const total = Object.values(current).reduce((n, g) => n + g.length, 0)
    console.log(
      `gate registry: ${total} gate step(s) across ${Object.keys(current).length} surfaces -> gates.json`,
    )
    return
  }
  if (!fs.existsSync(REGISTRY)) {
    console.error('gates.json missing -- run: node scripts/lint-gates.mjs --emit')
    process.exit(2)
  }
  const registry = JSON.parse(fs.readFileSync(REGISTRY, 'utf8')).data
  const deltas = diffSurfaces(current, registry)
  for (const d of deltas.slice(0, 20)) console.log(`DRIFT ${d}`)
  if (deltas.length > 20) console.log(`...and ${deltas.length - 20} more`)
  console.log(`gate registry: ${deltas.length} drift entr(ies)`)
  if (deltas.length) {
    console.error('a gate changed without a registry update. If the change is deliberate,')
    console.error('run: node scripts/lint-gates.mjs --emit  (and land it in the same commit).')
    process.exit(1)
  }
}

main()
