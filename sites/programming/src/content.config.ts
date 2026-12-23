import { defineCollection } from 'astro:content'
import { docsLoader } from '@astrojs/starlight/loaders'
import { docsSchema } from '@astrojs/starlight/schema'

// The URL-shortening migration (item 17): file NAMES keep their numeric
// prefixes; the published slug strips them (`01_intro.md` -> `/intro/`).
// The rule lives in scripts/lib/routes.cjs -- every URL consumer derives the
// same public URLs from the same tree. Redirects: sites/programming/public/_redirects.
function shortenSlug({ entry }: { entry: string }) {
  const noExt = entry.replace(/\.(md|mdx)$/, '')
  const parts = noExt.split('/')
  const last = parts[parts.length - 1]
  // Starlight's default generateId maps `track/index.mdx` to the id
  // `track` (dropping `/index`) -- hardcoded sidebar slugs reference that
  // form, so index handling must match the default exactly.
  if (last === 'index') {
    // The docs-root index keeps its id (`index` -- astro's default never
    // strips it because there is no leading slash); a subdir index becomes
    // its directory (the form hardcoded sidebar slugs reference).
    if (parts.length === 1) return 'index'
    parts.pop()
    return parts.join('/')
  }
  parts[parts.length - 1] = last.replace(/^\d+[-_]/, '')
  return parts.join('/')
}

export const collections = {
  docs: defineCollection({
    loader: docsLoader({ generateId: shortenSlug }),
    schema: docsSchema(),
  }),
}
