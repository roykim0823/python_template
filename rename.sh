#!/usr/bin/env bash
#
# rename.sh — one-shot rename of this template from `myproject` to a name
# of your choice. Run it once after cloning, then delete the script.
#
# Usage:
#   ./rename.sh my_new_name
#
# What it does:
#   1. Validates the new name is a legal Python identifier (PEP 8: lowercase
#      letters, digits, underscores; cannot start with a digit).
#   2. `git mv`s src/myproject → src/<new_name>.
#   3. Rewrites occurrences of "myproject" in pyproject.toml, mkdocs.yml,
#      docs/, README.md, CHANGELOG.md, src/, tests/.
#   4. Leaves a final summary so you can review with `git status`.

set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "Usage: $0 <new-name>"
  exit 1
fi

NEW_NAME="$1"
OLD_NAME="myproject"

# PEP 8 module name: lowercase letters, digits, underscores; not starting with a digit.
if ! [[ "$NEW_NAME" =~ ^[a-z_][a-z0-9_]*$ ]]; then
  echo "Error: '$NEW_NAME' must be a valid Python module name" >&2
  echo "       (lowercase letters, digits, underscores; cannot start with a digit)" >&2
  exit 1
fi

cd "$(dirname "$0")"

if [[ ! -d "src/${OLD_NAME}" ]]; then
  echo "Error: src/${OLD_NAME}/ not found — already renamed?" >&2
  exit 1
fi

# 1. Move the package directory.
git mv "src/${OLD_NAME}" "src/${NEW_NAME}"

# 2. Rewrite "myproject" → "${NEW_NAME}" across the textual files.
#    -E enables extended regex; the \b word boundary stops us from clobbering
#    substrings like "mymyprojectfoo".
TARGETS=(
  pyproject.toml
  mkdocs.yml
  README.md
  CHANGELOG.md
  CONTRIBUTING.md
  CODE_OF_CONDUCT.md
  SECURITY.md
)
for f in "${TARGETS[@]}"; do
  [[ -f "$f" ]] || continue
  # macOS sed needs an explicit '' after -i; Linux sed is fine with -i alone.
  if [[ "$(uname)" == "Darwin" ]]; then
    sed -i '' -E "s/\b${OLD_NAME}\b/${NEW_NAME}/g" "$f"
  else
    sed -i -E "s/\b${OLD_NAME}\b/${NEW_NAME}/g" "$f"
  fi
done

# 3. Same rewrite across all .py and .md files under src/, tests/, docs/.
find src tests docs -type f \( -name '*.py' -o -name '*.md' \) -print0 \
  | while IFS= read -r -d '' f; do
      if [[ "$(uname)" == "Darwin" ]]; then
        sed -i '' -E "s/\b${OLD_NAME}\b/${NEW_NAME}/g" "$f"
      else
        sed -i -E "s/\b${OLD_NAME}\b/${NEW_NAME}/g" "$f"
      fi
    done

cat <<EOF

Renamed ${OLD_NAME} → ${NEW_NAME}.

Next steps:
  1. Review the diff:        git diff
  2. Sync the venv:          uv sync --all-groups
  3. Run the quality gate:   uv run ruff check && uv run mypy && uv run pytest
  4. Delete this script:     rm rename.sh && git add -A && git commit -m "chore: rename project to ${NEW_NAME}"

EOF
