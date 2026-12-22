#!/usr/bin/env python3
"""One content-fixer CLI: the fixer/checker sprawl unified (roadmap #57).

Subcommands:
  fix <name>...   run the named fixers (tables, asides, math, sync, llms, course-map)
  check [name...] run the named checkers (default: all) -- CI-equivalent fast bundle
  fix-dry <name>... sandbox-preview: the fixers run in a throwaway
                  worktree; the unified diff prints for review before apply
  all             run every fixer in the safe order, then re-check
  list            list the available fixers and checkers

Exit 0 iff every requested command succeeded. `check` runs the CI-equivalent
content gates locally: what fails here fails in CI, caught at the keyboard.
"""
import subprocess
import sys

ROOT = None  # resolved lazily so the script works from any cwd


def root():
    global ROOT
    if ROOT is None:
        ROOT = Path(__file__).resolve().parent.parent
    return ROOT


from pathlib import Path

FIXERS = {
    "tables": ["python3", "scripts/wrap-tables.py"],
    "asides": ["python3", "scripts/fix-aside-fence-glue.py"],
    "math": ["node", "scripts/fix-display-math.mjs"],
    "sync": ["node", "scripts/sync-shared.mjs"],
    "llms": ["node", "scripts/generate-llms-txt.js"],
    "course-map": ["python3", "scripts/gen-course-map.py"],
}

CHECKS = {
    "asides": ["node", "scripts/lint-asides.js"],
    "emoji": ["node", "scripts/lint-no-emoji.js"],
    "tables": ["python3", "scripts/wrap-tables.py", "--check"],
    "math": ["node", "--max-old-space-size=1024", "scripts/fix-display-math.mjs", "--check"],
    "llms": ["node", "scripts/generate-llms-txt.js", "--check"],
    "course-map": ["python3", "scripts/gen-course-map.py", "--check"],
    "spelling-content": [
        "bunx", "cspell", "--no-progress",
        "sites/*/src/content/docs/**/*.md", "sites/*/src/content/docs/**/*.mdx",
    ],
}

# The safe fixer order: content wraps before structural syncs, generated
# artifacts last.
ALL_ORDER = ["tables", "asides", "math", "sync", "llms", "course-map"]


def run(cmd):
    return subprocess.run(cmd, cwd=str(root())).returncode


def fix_dry(names):
    """Roadmap #56: run the fixers in a throwaway worktree and print the
    unified diff -- the sandbox preview reviewed before apply."""
    import tempfile
    wt = tempfile.mkdtemp(prefix="content-fixer-dry-")
    subprocess.run(["git", "worktree", "add", "--force", wt,
                    "HEAD"], cwd=str(root()), check=True)
    try:
        for n in names:
            subprocess.run(FIXERS[n], cwd=wt, check=False)
        diff = subprocess.run(["git", "diff"], cwd=wt,
                              capture_output=True, text=True).stdout
        print(diff or "(no changes)")
    finally:
        subprocess.run(["git", "worktree", "remove", "--force", wt],
                       cwd=str(root()), check=False)


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help", "help"):
        print(__doc__)
        print("fixers:", ", ".join(sorted(FIXERS)))
        print("checkers:", ", ".join(sorted(CHECKS)))
        return 2
    cmd = argv[1]
    names = argv[2:]
    if cmd == "list":
        return 0
    if cmd == "fix":
        bad = [n for n in names if n not in FIXERS]
        if bad or not names:
            print(f"unknown fixers: {bad or '(none given)'}", file=sys.stderr)
            return 2
        return max(run(FIXERS[n]) for n in names)
    if cmd == "check":
        names = names or sorted(CHECKS)
        bad = [n for n in names if n not in CHECKS]
        if bad:
            print(f"unknown checkers: {bad}", file=sys.stderr)
            return 2
        return max(run(CHECKS[n]) for n in names)
    if cmd == "fix-dry":
        bad = [n for n in names if n not in FIXERS]
        if bad or not names:
            print(f"unknown fixers: {bad or '(none given)'}", file=sys.stderr)
            return 2
        fix_dry(names)
        return 0
    if cmd == "all":
        for n in ALL_ORDER:
            if run(FIXERS[n]) != 0:
                return 1
        return max(run(CHECKS[n]) for n in sorted(CHECKS))
    print(f"unknown command: {cmd}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    if ROOT is None:
        ROOT = Path(__file__).resolve().parent.parent
    sys.exit(main(sys.argv))
