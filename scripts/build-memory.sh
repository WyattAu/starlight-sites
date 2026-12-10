#!/usr/bin/env bash
# Build-memory capture: peak RSS of `astro build` per site.
# Designed to run on hosting01 (32 threads, headroom) -- the local
# workstation is memory-tight and builds there stall (CI-only policy).
#
# Usage: ./scripts/build-memory.sh [site ...]   (default: all sites)
# Output: build-memory.json (peak RSS MiB + wall seconds per site)
set -euo pipefail
cd "$(dirname "$0")/.."

OUT="${BUILD_MEMORY_OUT:-build-memory.json}"
SITES=("${@:-}")
if [ ${#SITES[@]} -eq 0 ]; then
  SITES=($(node scripts/list-sites.js --slugs))
fi

echo '{ "sites": [' > "$OUT"
first=1
for site in "${SITES[@]}"; do
  echo "building $site ..." >&2
  d="sites/$site"
  [ -d "$d" ] || { echo "skip missing $d" >&2; continue; }
  (cd "$d" && bun install --frozen-lockfile >/dev/null 2>&1 || true)
  # /usr/bin/time -v: "Maximum resident set size (kbytes)" is the peak RSS
  metrics=$(/usr/bin/time -v bun run build 2>&1 | grep -E "Maximum resident set size|Elapsed \(wall clock\)" || true)
  rss_kb=$(echo "$metrics" | grep "Maximum resident" | grep -oE '[0-9]+' | tail -1)
  wall=$(echo "$metrics" | grep "Elapsed" | sed 's/.*(\(.*\)).*/\1/')
  rss_mib=$(( ${rss_kb:-0} / 1024 ))
  [ $first -eq 1 ] || echo ',' >> "$OUT"
  first=0
  printf '  { "site": "%s", "peak_rss_mib": %d, "wall": "%s" }' "$site" "$rss_mib" "${wall:-unknown}" >> "$OUT"
  echo "  $site: ${rss_mib} MiB peak, wall ${wall:-?}" >&2
done
echo '' >> "$OUT"
echo ']}' >> "$OUT"
echo "wrote $OUT" >&2
