#!/usr/bin/env bash
# build-skill.sh - package this skill as a claude.ai-upload-ready .skill file
# Usage: bash /path/to/last30days/scripts/build-skill.sh
#
# The script locates the git root from the loaded skill directory, so it works
# from the canonical skills store as well as an upstream `skills/` checkout.
set -euo pipefail

SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd -P)"
REPO_ROOT="$(git -C "$SKILL_DIR" rev-parse --show-toplevel)"
SKILL_REL="$(git -C "$REPO_ROOT" ls-files --full-name "$SKILL_DIR/SKILL.md" | sed 's#/SKILL.md$##')"

if [ -z "$SKILL_REL" ] || [ ! -f "$SKILL_DIR/SKILL.md" ]; then
  echo "error: skill is not tracked from git root $REPO_ROOT" >&2
  exit 1
fi

cd "$REPO_ROOT"

if ! git diff --quiet || ! git diff --cached --quiet; then
  echo "error: working tree is dirty; commit or stash before building" >&2
  exit 1
fi

mkdir -p dist
OUT="dist/last30days.skill"
git archive --format=zip --prefix=last30days/ --output="$OUT" "HEAD:$SKILL_REL"

COUNT=$(unzip -l "$OUT" | tail -1 | awk '{print $2}')
SIZE=$(du -h "$OUT" | cut -f1)

if [ "$COUNT" -gt 200 ]; then
  echo "error: $COUNT files in zip, claude.ai's cap is 200" >&2
  echo "       check .gitattributes export-ignore entries and this script's zip -d excludes" >&2
  exit 1
fi

SKILL_MD_COUNT=$(unzip -l "$OUT" | grep -c "SKILL.md" || true)
if [ "$SKILL_MD_COUNT" -ne 1 ]; then
  echo "error: expected exactly one SKILL.md, found $SKILL_MD_COUNT" >&2
  exit 1
fi

echo "built $OUT ($COUNT files, $SIZE)"
echo "upload via the claude.ai skill UI"
