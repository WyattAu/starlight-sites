#!/usr/bin/env bash
# Monthly flagship SEO/AEO crawl (physics + mathematics) for the estate.
# Results land in ~/.local/share/fleet/seo-crawls/<date>/ ; last 12 kept.
# Install: cp scripts/systemd/crawlkit-flagchain.{service,timer} ~/.config/systemd/user/
#          systemctl --user daemon-reload && systemctl --user enable --now crawlkit-flagship.timer
set -euo pipefail
CRAWLKIT="$HOME/dev/src/github.com/WyattAu/crawlkit/target/release/crawlkit"
OUT="$HOME/.local/share/fleet/seo-crawls/$(date +%Y-%m-%d)"
mkdir -p "$OUT"
for site in physics mathematics; do
  "$CRAWLKIT" crawl "https://$site.wyattau.com" \
    --max-pages 400 --depth 6 --concurrency 4 --delay 200 --max-time 900 \
    --format json -o "$OUT/$site/" -q
  "$CRAWLKIT" report --crawl "$OUT/$site/" --format md -o "$OUT/$site/report.md"
  # keep the raw JSON export for cross-run compare
  cp "$OUT/$site/crawl-results.json" "$OUT/$site/" 2>/dev/null || true
done
ls -1dt "$HOME/.local/share/fleet/seo-crawls"/*/ | tail -n +13 | xargs -r rm -rf
echo "flagship seo crawl complete: $OUT"
