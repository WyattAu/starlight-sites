# Astro 8 Preparation

Status 2026-12-23: astro 7.5.3 is current upstream (7.5.2 on main via PR
#26); no 8.0 alpha in the release feed yet. This document pins what is known,
what to watch, and how the fleet trials the next major without betting the
46-site rollout on it.

## What Astro 8 is expected to change

1. **Content layer, TS-first.** The content config's mapping of file types to
   loaders keeps moving toward typed TypeScript content mappers. The fleet's
   per-site `src/content.config.ts` files are already Astro 6 content-layer
   shape (enforced by the lint-config gate), so the expected delta is the
   mapper API surface, not the concept.
2. **Vite major bump.** Astro majors historically ride a Vite major. The
   fleet already carries one vite-8-shaped wound: the coverage remap cannot
   parse CountUp.tsx (excluded from the aggregate; smoke tests cover it).
   Re-run that exclusion decision at the 8 upgrade.
3. **Starlight compat window.** @astrojs/starlight must ship an 8-compatible
   release BEFORE any fleet upgrade; the last starlight lag (the Astro 6
   window) blocked the reland for days.

## The watch triggers

- `withastro/astro` releases: the first `8.0.0-beta` (or `alpha`) tag.
- `withastro/starlight` releases: the matching compat bump.
- The experimental flags section of the astro CHANGELOG: content mapper
  renames land there first.

## The trial plan (proxy site, never the fleet)

1. Branch, bump ONLY the CI canary proxy site's astro dependency to the
   prerelease (the proxy builds one site in CI on every push; nothing user
   facing).
2. Enable the experimental content-mapper flag in the proxy's config; run
   the proxy build. Record: build time, page count parity (against the
   route manifest), KaTeX output parity on one math-heavy page.
3. Diff the proxy's dist HTML against the 7.x build for the same commit:
   same routes (route-manifest.json), same JSON-LD blocks, same aside
   rendering.
4. Only after the proxy is green on two consecutive astro prereleases does
   the fleet upgrade PR go up (canary wave, then rollout; auto-rollback
   armed).

## The parse5 lesson applied forward

The parse5 incident (2026-12-22): flooring parse5 to 8.1.1 -- the only
release patched for GHSA-wp8c-jm64-5g84 -- broke the markdown pipeline on
real content; the deploy failed across content-sync jobs (run 51024205089),
and the accept moved into a documented, machine-checked audit ignore.
Forward rule: never floor a transitive render-pipeline dependency ahead of
astro's own constraint. If an audit forces a version, the proof is a green
canary build, not the changelog. Expect the same trap on every astro major:
vite, parse5, shiki, and rehype pins all sit inside the render pipeline.

## Upgrade-day checklist

- [ ] starlight compat release exists
- [ ] proxy trial green twice
- [ ] route manifest diffed (no unexpected removals)
- [ ] CountUp.tsx coverage exclusion re-decided
- [ ] bun audit clean (or documented accepts only)
- [ ] canary wave green, rollout auto-rollback armed
- [ ] llms regeneration + URL smoke green
