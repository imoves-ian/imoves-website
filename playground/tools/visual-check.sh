#!/usr/bin/env bash
# Compare every Playground page now with the same page at an earlier commit, pixel by pixel.
# usage: playground/tools/visual-check.sh [commit]     (default: the last commit, HEAD)
# Run it before pushing. "same" means no visible change; any other line names the page and the
# area that changed. An approved page (docs/PAGES.md) must show "same" unless Ian asked for the change.
set -euo pipefail
REF="${1:-HEAD}"
ROOT="$(git rev-parse --show-toplevel)"
TMP="$(mktemp -d)"
git -C "$ROOT" worktree add -q --detach "$TMP/ref" "$REF"
trap 'git -C "$ROOT" worktree remove --force "$TMP/ref"; rm -rf "$TMP"' EXIT
NODE_PATH="${NODE_PATH:-$(npm root -g)}" node "$ROOT/playground/tools/screenshots.js" "$TMP/ref/playground/site" "$TMP/before"
NODE_PATH="${NODE_PATH:-$(npm root -g)}" node "$ROOT/playground/tools/screenshots.js" "$ROOT/playground/site" "$TMP/after"
python3 "$ROOT/playground/tools/compare-screens.py" "$TMP/before" "$TMP/after"
