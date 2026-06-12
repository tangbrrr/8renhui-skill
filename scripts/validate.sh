#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CANONICAL="$ROOT/skills/barenhui"

require_file() {
  local path="$1"
  if [[ ! -f "$path" ]]; then
    echo "Missing file: $path" >&2
    exit 1
  fi
}

require_dir_equal() {
  local left="$1"
  local right="$2"
  if ! diff -ru "$left" "$right" >/dev/null; then
    echo "Directory drift detected:" >&2
    echo "  $left" >&2
    echo "  $right" >&2
    echo "Run scripts/sync-adapters.sh and inspect the diff." >&2
    exit 1
  fi
}

validate_skill_frontmatter() {
  local skill="$1"
  python3 - "$skill" <<'PY'
from pathlib import Path
import sys

path = Path(sys.argv[1])
text = path.read_text(encoding="utf-8")
if not text.startswith("---\n"):
    raise SystemExit(f"Missing frontmatter start: {path}")
try:
    _, frontmatter, _ = text.split("---", 2)
except ValueError:
    raise SystemExit(f"Malformed frontmatter: {path}")
required = ("name:", "description:")
missing = [key for key in required if key not in frontmatter]
if missing:
    raise SystemExit(f"Missing {', '.join(missing)} in {path}")
PY
}

require_file "$CANONICAL/SKILL.md"
require_file "$CANONICAL/references/members.md"
require_file "$CANONICAL/references/output-protocol.md"
require_file "$CANONICAL/agents/openai.yaml"

for skill in \
  "$CANONICAL/SKILL.md" \
  "$ROOT/.agents/skills/barenhui/SKILL.md" \
  "$ROOT/.claude/skills/barenhui/SKILL.md" \
  "$ROOT/plugin/barenhui/skills/barenhui/SKILL.md"
do
  require_file "$skill"
  validate_skill_frontmatter "$skill"
done

require_dir_equal "$CANONICAL" "$ROOT/.agents/skills/barenhui"
require_dir_equal "$CANONICAL" "$ROOT/.claude/skills/barenhui"
require_dir_equal "$CANONICAL" "$ROOT/plugin/barenhui/skills/barenhui"

require_file "$ROOT/.cursor/rules/barenhui.mdc"
require_file "$ROOT/.opencode/agents/barenhui.md"
require_file "$ROOT/AGENTS.md"
require_file "$ROOT/plugin/barenhui/.codex-plugin/plugin.json"
require_file "$ROOT/scripts/validate-open-source.py"

if rg "TODO|TBD|\\[TODO" "$ROOT" \
  -g '!.git/**' \
  -g '!docs/superpowers/**' \
  -g '!scripts/validate.sh'
then
  echo "Placeholder markers found." >&2
  exit 1
fi

if ! rg "skills/barenhui/SKILL.md" "$ROOT/.cursor/rules/barenhui.mdc" >/dev/null; then
  echo "Cursor rule must reference skills/barenhui/SKILL.md" >&2
  exit 1
fi

if ! rg "skills/barenhui/SKILL.md" "$ROOT/.opencode/agents/barenhui.md" "$ROOT/AGENTS.md" >/dev/null; then
  echo "OpenCode/AGENTS adapters must reference skills/barenhui/SKILL.md" >&2
  exit 1
fi

python3 "$ROOT/scripts/validate-open-source.py"

echo "Distribution validation passed."
