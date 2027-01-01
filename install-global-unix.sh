#!/usr/bin/env bash
#
# install-global-unix.sh
#
# Installs the developer-systems-studio skill globally for supported AI agents
# on Unix-like systems (Linux, macOS, WSL, Git Bash).
#
# Source: .agents/skills/developer-systems-studio
#
set -euo pipefail

###############################################################################
# Constants
###############################################################################
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE_DIR="${SCRIPT_DIR}/.agents/skills/developer-systems-studio"
SKILL_NAME="developer-systems-studio"

# Destination path fragment (under $HOME) per canonical target key.
declare -A DEST_REL=(
  [antigravity]=".gemini/antigravity/skills/${SKILL_NAME}"
  [claude]=".claude/skills/${SKILL_NAME}"
  [codex]=".codex/skills/${SKILL_NAME}"
  [cursor]=".cursor/skills/${SKILL_NAME}"
  [vscode]=".copilot/skills/${SKILL_NAME}"
  [opencode]=".config/opencode/skills/${SKILL_NAME}"
  [gemini]=".gemini/skills/${SKILL_NAME}"
  [windsurf]=".codeium/windsurf/skills/${SKILL_NAME}"
)

VALID_TARGETS="antigravity claude claude-code codex cursor vscode copilot vscode-copilot opencode gemini gemini-cli windsurf all"

DRY_RUN=0
UNINSTALL=0
TARGET="all"

###############################################################################
# Helpers
###############################################################################
usage() {
  cat <<EOF
Usage: ${0##*/} [--target <name>|<name>] [--dry-run] [--uninstall] [--help|-h]

Installs the developer-systems-studio skill globally for supported AI agents.

Source: .agents/skills/developer-systems-studio

Options:
  --target <name>   Target agent to install to. Also accepted as a positional
                    argument. One of:
                      antigravity, claude (claude-code), codex, cursor,
                      vscode (copilot, vscode-copilot), opencode,
                      gemini (gemini-cli), windsurf, all
                    Default: all
  --dry-run         Print planned actions without modifying files.
  --uninstall       Remove the installed skill folder for the selected target(s).
  --help, -h        Show this help message and exit.

Destination paths (all under \$HOME):
  antigravity   \$HOME/.gemini/antigravity/skills/developer-systems-studio
  claude        \$HOME/.claude/skills/developer-systems-studio
  codex         \$HOME/.codex/skills/developer-systems-studio
  cursor        \$HOME/.cursor/skills/developer-systems-studio
  vscode        \$HOME/.copilot/skills/developer-systems-studio
  opencode      \$HOME/.config/opencode/skills/developer-systems-studio
  gemini        \$HOME/.gemini/skills/developer-systems-studio
  windsurf      \$HOME/.codeium/windsurf/skills/developer-systems-studio
EOF
}

normalize_target() {
  # Echoes the canonical target key for a raw alias, or empty string if unknown.
  local raw="$1"
  case "${raw,,}" in
    antigravity) echo "antigravity" ;;
    claude|claude-code) echo "claude" ;;
    codex) echo "codex" ;;
    cursor) echo "cursor" ;;
    vscode|copilot|vscode-copilot) echo "vscode" ;;
    opencode) echo "opencode" ;;
    gemini|gemini-cli) echo "gemini" ;;
    windsurf) echo "windsurf" ;;
    all) echo "all" ;;
    *) echo "" ;;
  esac
}

destination_for() {
  # Echoes the absolute destination directory for a canonical target key.
  local key="$1"
  echo "${HOME}/${DEST_REL[$key]}"
}

# Safety guard: refuse to delete unless the path ends with /developer-systems-studio
# and is neither empty nor $HOME nor "/".
assert_safe_delete_path() {
  local path="$1"
  if [[ -z "$path" || "$path" == "/" || "$path" == "$HOME" ]]; then
    echo "ERROR: Refusing to delete unsafe path: ${path}" >&2
    return 1
  fi
  if [[ "$path" != */"${SKILL_NAME}" ]]; then
    echo "ERROR: Refusing to delete path not ending with /${SKILL_NAME}: ${path}" >&2
    return 1
  fi
  return 0
}

confirm_source() {
  if [[ ! -f "${SOURCE_DIR}/SKILL.md" ]]; then
    echo "ERROR: Source skill not found: ${SOURCE_DIR}/SKILL.md" >&2
    echo "       Run this script from the repository root so that" >&2
    echo "       .agents/skills/developer-systems-studio/SKILL.md exists." >&2
    return 1
  fi
  return 0
}

list_targets_for() {
  # Echoes canonical target keys to operate on, space separated.
  local requested="$1"
  if [[ "$requested" == "all" ]]; then
    echo "antigravity claude codex cursor vscode opencode gemini windsurf"
  else
    echo "$requested"
  fi
}

do_install() {
  local key="$1"
  local dest
  dest="$(destination_for "$key")"
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[dry-run] Would install ${SKILL_NAME} to ${dest}"
    return 0
  fi
  if [[ -e "$dest" ]]; then
    assert_safe_delete_path "$dest" || return 1
    rm -rf "$dest"
  fi
  local parent
  parent="$(dirname "$dest")"
  mkdir -p "$parent"
  cp -r "${SOURCE_DIR}/." "$dest"
  echo "Installed ${SKILL_NAME} -> ${dest}"
}

do_uninstall() {
  local key="$1"
  local dest
  dest="$(destination_for "$key")"
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[dry-run] Would remove ${dest}"
    return 0
  fi
  if [[ -e "$dest" ]]; then
    assert_safe_delete_path "$dest" || return 1
    rm -rf "$dest"
    echo "Removed ${dest}"
  else
    echo "Not present (skipped): ${dest}"
  fi
}

###############################################################################
# Argument parsing
###############################################################################
POSITIONAL=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      if [[ $# -lt 2 ]]; then
        echo "ERROR: --target requires an argument." >&2
        usage
        exit 2
      fi
      TARGET="$2"
      shift 2
      ;;
    --target=*)
      TARGET="${1#--target=}"
      shift
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    --uninstall)
      UNINSTALL=1
      shift
      ;;
    --help|-h)
      usage
      exit 0
      ;;
    --*)
      echo "ERROR: Unknown option: $1" >&2
      usage
      exit 2
      ;;
    -*)
      echo "ERROR: Unknown option: $1" >&2
      usage
      exit 2
      ;;
    *)
      POSITIONAL+=("$1")
      shift
      ;;
  esac
done

# A positional argument acts as the target (last wins if both given).
if [[ ${#POSITIONAL[@]} -gt 0 ]]; then
  TARGET="${POSITIONAL[0]}"
fi

###############################################################################
# Main
###############################################################################
CANONICAL="$(normalize_target "$TARGET")"
if [[ -z "$CANONICAL" ]]; then
  echo "ERROR: Unknown target: ${TARGET}" >&2
  echo "       Valid targets: ${VALID_TARGETS}" >&2
  exit 2
fi

confirm_source

if [[ "$UNINSTALL" -eq 1 && "$DRY_RUN" -eq 1 ]]; then
  echo "=== Dry-run: uninstall ${SKILL_NAME} for target '${CANONICAL}' ==="
elif [[ "$UNINSTALL" -eq 1 ]]; then
  echo "=== Uninstall ${SKILL_NAME} for target '${CANONICAL}' ==="
elif [[ "$DRY_RUN" -eq 1 ]]; then
  echo "=== Dry-run: install ${SKILL_NAME} for target '${CANONICAL}' ==="
else
  echo "=== Install ${SKILL_NAME} for target '${CANONICAL}' ==="
fi

targets="$(list_targets_for "$CANONICAL")"
for key in $targets; do
  if [[ "$UNINSTALL" -eq 1 ]]; then
    do_uninstall "$key"
  else
    do_install "$key"
  fi
done

echo "=== Done ==="
