#!/usr/bin/env bash
# Automation quarantine (roadmap #24): the content-fixer automations push
# directly to main; when their pushes fail the CI gates, this workflow
# reverts the offending commit automatically so main stays deployable.
#
# The revert targets ONLY pushes whose commit message matches the known
# automation signatures (the de-filler, the latex-brace fixer, the llms
# refresher). Human pushes that fail CI are flagged by CI itself and are
# never auto-reverted.
set -euo pipefail

HEAD_MSG="$(git log -1 --format=%s origin/main)"
HEAD_SHA="$(git rev-parse origin/main)"

case "$HEAD_MSG" in
  *de-filler*|*latex-brace*|*boilerplate*|*llms-full\ after*)
    echo "automation push failed gates: $HEAD_SHA $HEAD_MSG"
    git revert --no-edit "$HEAD_SHA"
    git push origin main
    echo "quarantine revert pushed"
    ;;
  *)
    echo "failure is not an automation push -- leaving it for human triage"
    ;;
esac
