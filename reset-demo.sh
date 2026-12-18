#!/usr/bin/env bash
# Rebuild the demo repo at a given checkpoint, so you can recover mid-demo.
#
# Usage: ./reset-demo.sh <checkpoint> [dir]     (default dir: ~/my-calculator)
#
# Part 1 checkpoints (state AFTER that section of 01-git-basics-script.md):
#   0  empty folder, no repo
#   2  first commit: basic calculator
#   3  "show Error when dividing by zero" commit
#   4  .gitignore committed (__pycache__, .env)
#   5  feature/power merged into main
#   6  conflict READY: both branches committed, run `git merge feature/title`
#   7  conflict resolved and merged
# Part 2 checkpoints (02-github-script.md):
#   8  PART 2 START: + README, tests and CI workflow (no remote yet)
#   9  PART 2 END (code only): √ feature merged, for reference
set -euo pipefail

STEP="${1:?usage: $0 <0|2|3|4|5|6|7|8|9> [dir]}"
DIR="${2:-$HOME/my-calculator}"

case "$STEP" in 0|2|3|4|5|6|7|8|9) ;; *) echo "unknown checkpoint: $STEP" >&2; exit 1 ;; esac

WORKSHOP_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SNAP="$WORKSHOP_DIR/snapshots"

# Safety: only wipe a folder this script created before (marker lives inside .git).
if [ -e "$DIR" ]; then
  if [ -f "$DIR/.git/workshop-demo" ] || [ -z "$(ls -A "$DIR")" ]; then
    rm -rf "$DIR"
  else
    echo "Refusing to delete $DIR: it was not created by this script." >&2
    exit 1
  fi
fi
mkdir -p "$DIR"
cd "$DIR"
[ "$STEP" -eq 0 ] && { echo "Checkpoint 0: empty folder at $DIR"; exit 0; }

git init -q -b main
touch .git/workshop-demo
git config rerere.enabled false   # never auto-resolve the demo conflict
if [ -z "$(git config user.name || true)" ]; then
  git config user.name "Workshop Demo"
  git config user.email "demo@example.com"
fi

use() { cp "$SNAP/$1" "$2"; }   # use <snapshot file> <target>
title() { sed "s/root.title(\"Calculator\")/root.title(\"$1\")/" "$SNAP/$2" > app.py; }
done_at() {
  if [ "$STEP" -eq "$1" ]; then
    git log --oneline --graph --all
    if [ -n "${2:-}" ]; then echo; echo "$2"; fi
    exit 0
  fi
}

# --- checkpoint 2
use calc-v1.py calc.py
use app-v1.py app.py
git add calc.py app.py && git commit -qm "Add basic calculator"
done_at 2

# --- checkpoint 3
use app-v2.py app.py
git commit -qam "Show Error when dividing by zero"
done_at 3

# --- checkpoint 4
echo "API_KEY=super-secret-123" > .env
printf '.env\n__pycache__/\n' > .gitignore
git add .gitignore && git commit -qm "Ignore secrets and Python cache"
done_at 4

# --- checkpoint 5
git switch -qc feature/power
use calc-v2.py calc.py
use app-v3.py app.py
git commit -qam "Add power operation"
git switch -q main
git merge -q feature/power
done_at 5

# --- checkpoint 6
git switch -qc feature/title
title "Workshop Calculator" app-v3.py
git commit -qam "Name the window after the workshop"
git switch -q main
title "Calculator 1.0" app-v3.py
git commit -qam "Show the version in the title"
done_at 6 "Now run: git merge feature/title"

# --- checkpoint 7
git merge -q feature/title >/dev/null 2>&1 || true
title "Workshop Calculator 1.0" app-v3.py
git add app.py && git commit -q --no-edit
done_at 7

# --- checkpoint 8 (Part 2 start): README, tests and CI, prepared before class
git branch -q -d feature/power feature/title
use README.md README.md
use test_calc-v1.py test_calc.py
mkdir -p .github/workflows
use ci.yml .github/workflows/ci.yml
printf '.pytest_cache/\n.venv/\n' >> .gitignore
git add README.md test_calc.py .github .gitignore
git commit -qm "Add README, tests and CI workflow"
done_at 8

# --- checkpoint 9 (Part 2 end): the √ feature, as merged from the pull request
use test_calc-v2.py test_calc.py
git commit -qam "Add tests for square root"
use calc-v3.py calc.py
use app-v4.py app.py
git commit -qam "Add square root button"
done_at 9
