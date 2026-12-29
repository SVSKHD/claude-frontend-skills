#!/usr/bin/env bash
# claude-frontend-skills installer — idempotent, non-destructive.
#
#   ./scripts/install.sh                 # user level  (~/.claude/skills)
#   ./scripts/install.sh --project       # project level (./.claude/skills)
#   ./scripts/install.sh --dest DIR      # explicit destination
#   ./scripts/install.sh --only a,b,c    # subset by directory name
#   ./scripts/install.sh --category ui-ux,animation
#   ./scripts/install.sh --profile motiondozze
#   ./scripts/install.sh --force         # overwrite skills already present
#   ./scripts/install.sh --link          # symlink instead of copy
#   ./scripts/install.sh --dry-run
#
# Default behaviour PRESERVES anything already installed: a skill whose
# destination directory already exists is skipped unless --force is given.
# Skills not shipped by this hub are never touched.
set -uo pipefail

HUB="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEST="$HOME/.claude/skills"
ONLY=""; CATS=""; PROFILE=""; FORCE=0; LINK=0; DRY=0

while [ $# -gt 0 ]; do
  case "$1" in
    --project)  DEST="$PWD/.claude/skills" ;;
    --dest)     DEST="${2:?--dest needs a path}"; shift ;;
    --only)     ONLY="${2:?--only needs a list}"; shift ;;
    --profile)  PROFILE="${2:?--profile needs a name}"; shift ;;
    --category) CATS="${2:?--category needs a list}"; shift ;;
    --force)    FORCE=1 ;;
    --link)     LINK=1 ;;
    --dry-run)  DRY=1 ;;
    -h|--help)  sed -n '2,20p' "$0"; exit 0 ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac
  shift
done

command -v python3 >/dev/null || { echo "python3 is required" >&2; exit 1; }
SELECTION="$(python3 "$HUB/scripts/select-skills.py" --profile "$PROFILE" --only "$ONLY" --category "$CATS")" || exit $?

# The ig-* skills also ship as the instagram-agent plugin. Where that plugin is
# installed for this user, skip them so each skill does not appear twice.
IG_PLUGIN=0
if [ "$DEST" = "$HOME/.claude/skills" ] && grep -q '"instagram-agent@' "$HOME/.claude/plugins/installed_plugins.json" 2>/dev/null; then
  IG_PLUGIN=1
fi

[ "$DRY" = 1 ] || mkdir -p "$DEST" || exit 1
inst=0; skip=0; over=0; fail=0

echo "hub:         $HUB"
echo "destination: $DEST"
echo "mode:        $([ $LINK = 1 ] && echo symlink || echo copy)$([ $FORCE = 1 ] && echo ' (force)')$([ $DRY = 1 ] && echo ' [dry-run]')"
echo

while IFS=: read -r cat name; do
  [ -z "${name:-}" ] && continue

  src="$HUB/skills/$cat/$name"
  dst="$DEST/$name"

  if [ "$IG_PLUGIN" = 1 ] && [ "$cat" = instagram ] && [ "${name#ig-}" != "$name" ]; then
    printf '  %-32s skip   provided by the instagram-agent plugin\n' "$name"
    skip=$((skip+1)); continue
  fi

  if [ ! -f "$src/SKILL.md" ]; then
    printf '  %-32s FAIL   no SKILL.md in hub\n' "$name"; fail=$((fail+1)); continue
  fi

  if [ -e "$dst" ] || [ -L "$dst" ]; then
    if [ "$FORCE" = 0 ]; then
      printf '  %-32s skip   already present (use --force to replace)\n' "$name"
      skip=$((skip+1)); continue
    fi
    over=$((over+1))
  fi

  if [ "$DRY" = 1 ]; then
    printf '  %-32s would install from %s\n' "$name" "$cat"; inst=$((inst+1)); continue
  fi

  # Install atomically: stage beside the target, then swap.
  tmp="$dst.hub-tmp.$$"
  rm -rf "$tmp"
  if [ "$LINK" = 1 ]; then
    ln -s "$src" "$tmp"; staged=$?
  else
    cp -R "$src" "$tmp"; staged=$?
  fi
  if [ "$staged" != 0 ] || [ ! -f "$tmp/SKILL.md" ]; then
    rm -rf "$tmp"
    printf '  %-32s FAIL   could not stage skill\n' "$name"; fail=$((fail+1)); continue
  fi
  rm -rf "$dst"
  if mv "$tmp" "$dst" 2>/dev/null; then
    printf '  %-32s ok     %s\n' "$name" "$cat"; inst=$((inst+1))
  else
    rm -rf "$tmp"
    printf '  %-32s FAIL   could not move into place\n' "$name"; fail=$((fail+1))
  fi
done <<< "$SELECTION"

echo
echo "installed=$inst (replaced=$over)  skipped=$skip  failed=$fail"
[ "$fail" -gt 0 ] && exit 1
exit 0
