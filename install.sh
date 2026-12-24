#!/usr/bin/env bash
# Install the Vhargh'zu skill into Claude Code.
# Copies skill/vharghzu/ -> ${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/vharghzu
# Usage:  ./install.sh
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
src="$here/skill/vharghzu"
base="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
dest="$base/skills/vharghzu"

if [ ! -f "$src/SKILL.md" ]; then
  echo "error: $src/SKILL.md not found (run build.py first, or clone the whole repo)." >&2
  exit 1
fi

mkdir -p "$base/skills"
rm -rf "$dest"
cp -R "$src" "$dest"

echo "Installed the Vhargh'zu skill to:"
echo "  $dest"
echo
echo "Restart Claude Code (or reload skills) and invoke it with:  /vharghzu"
