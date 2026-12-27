#!/usr/bin/env bash
# Refresh public stars and assign provisional categories for review.
# Usage: scripts/sync-stars.sh [github_username]
set -euo pipefail
cd "$(cd "$(dirname "$0")/.." && pwd)"
account="${1:-${GITHUB_STAR_USER:-}}"
if [[ -n "$account" && ! "$account" =~ ^[A-Za-z0-9-]+$ ]]; then
  echo "Invalid GitHub account" >&2
  exit 2
fi
endpoint="user/starred"
if [[ -n "$account" ]]; then
  endpoint="users/$account/starred"
fi
pages="$(mktemp)"
trap 'rm -f "$pages"' EXIT
gh api "$endpoint?per_page=100" --paginate --slurp \
  -H "Accept: application/vnd.github.star+json" > "$pages"
python3 scripts/catalog.py < "$pages"
python3 scripts/build-readme.py
