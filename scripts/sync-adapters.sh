#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SOURCE="$ROOT/skills/barenhui"

copy_skill() {
  local target="$1"
  rm -rf "$target"
  mkdir -p "$target"
  cp -R "$SOURCE/." "$target/"
}

if [[ ! -f "$SOURCE/SKILL.md" ]]; then
  echo "Missing canonical skill: $SOURCE/SKILL.md" >&2
  exit 1
fi

copy_skill "$ROOT/.agents/skills/barenhui"
copy_skill "$ROOT/.claude/skills/barenhui"
copy_skill "$ROOT/plugin/barenhui/skills/barenhui"

echo "Synced adapters from skills/barenhui."
