#!/usr/bin/env bash
#
# dotfiles.sh — back up, restore and compare personal configuration files.
#
# Usage: scripts/dotfiles.sh <command> [--dry-run]
#
# Commands:
#   backup    Copy configs from this machine into the repository
#   restore   Copy configs from the repository onto this machine
#             (existing files are saved to ~/.dotfiles-backup/<timestamp>)
#   diff      Show differences between the repository and this machine
#   help      Show this message
#
# Compatible with the stock macOS bash (3.2).

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DOTFILES="$REPO_ROOT/dotfiles"
VSCODE_USER="$HOME/Library/Application Support/Code/User"
BACKUP_DIR="$HOME/.dotfiles-backup/$(date +%Y%m%d-%H%M%S)"
DRY_RUN=0

# "repository path|system path" pairs.
FILES=(
  "git/.gitconfig|$HOME/.gitconfig"
  "ssh/config|$HOME/.ssh/config"
  "zsh/.zprofile|$HOME/.zprofile"
  "zsh/.zshrc|$HOME/.zshrc"
  "vscode/settings.json|$VSCODE_USER/settings.json"
  "vscode/keybindings.json|$VSCODE_USER/keybindings.json"
)

# --- Output helpers -----------------------------------------------------------

if [[ -t 1 ]]; then
  C_RESET=$'\033[0m' C_BLUE=$'\033[34m' C_GREEN=$'\033[32m' C_YELLOW=$'\033[33m' C_RED=$'\033[31m'
else
  C_RESET='' C_BLUE='' C_GREEN='' C_YELLOW='' C_RED=''
fi

info() { printf '%s==>%s %s\n' "$C_BLUE" "$C_RESET" "$*"; }
ok()   { printf '%s  ✓%s %s\n' "$C_GREEN" "$C_RESET" "$*"; }
warn() { printf '%s  !%s %s\n' "$C_YELLOW" "$C_RESET" "$*"; }
die()  { printf '%serror:%s %s\n' "$C_RED" "$C_RESET" "$*" >&2; exit 1; }

run() {
  if (( DRY_RUN )); then
    printf '  [dry-run] %s\n' "$*"
  else
    "$@"
  fi
}

has() { command -v "$1" >/dev/null 2>&1; }

# --- Commands -----------------------------------------------------------------

cmd_backup() {
  info "Backing up configuration files"
  local entry src dest
  for entry in "${FILES[@]}"; do
    src="${entry#*|}"
    dest="$DOTFILES/${entry%%|*}"
    if [[ -f "$src" ]]; then
      run mkdir -p "$(dirname "$dest")"
      run cp "$src" "$dest"
      ok "${entry%%|*}"
    else
      warn "skipped ${entry%%|*} (not found: $src)"
    fi
  done

  info "Backing up Homebrew packages and VS Code extensions"
  if has brew; then
    run brew bundle dump --force --file="$DOTFILES/brew/Brewfile"
    ok "brew/Brewfile"
  else
    warn "skipped (brew not found)"
  fi
}

cmd_restore() {
  info "Restoring configuration files"
  local entry src dest
  for entry in "${FILES[@]}"; do
    src="$DOTFILES/${entry%%|*}"
    dest="${entry#*|}"
    if [[ ! -f "$src" ]]; then
      warn "skipped ${entry%%|*} (not in repository)"
      continue
    fi
    if [[ -f "$dest" ]] && cmp -s "$src" "$dest"; then
      ok "${entry%%|*} (unchanged)"
      continue
    fi
    if [[ -f "$dest" ]]; then
      run mkdir -p "$BACKUP_DIR"
      run cp "$dest" "$BACKUP_DIR/$(basename "$dest")"
    fi
    run mkdir -p "$(dirname "$dest")"
    run cp "$src" "$dest"
    ok "${entry%%|*}"
  done
  [[ -d "$BACKUP_DIR" ]] && info "Previous files saved to $BACKUP_DIR"

  if [[ -f "$HOME/.ssh/config" ]] && (( ! DRY_RUN )); then
    chmod 700 "$HOME/.ssh"
    chmod 600 "$HOME/.ssh/config"
  fi

  info "Installing Homebrew packages and VS Code extensions"
  if has brew; then
    run brew bundle --file="$DOTFILES/brew/Brewfile"
  else
    warn "skipped (brew not found — see https://brew.sh)"
  fi
}

cmd_diff() {
  local entry src dest changed=0
  for entry in "${FILES[@]}"; do
    src="$DOTFILES/${entry%%|*}"
    dest="${entry#*|}"
    [[ -f "$src" || -f "$dest" ]] || continue
    [[ -f "$src" ]] || src=/dev/null
    [[ -f "$dest" ]] || dest=/dev/null
    if ! diff -u --label "repo/${entry%%|*}" --label "${entry#*|}" "$src" "$dest"; then
      changed=1
    fi
  done
  (( changed )) || ok "Repository and system are in sync"
}

usage() { sed -n '3,14p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; }

# --- Entry point --------------------------------------------------------------

main() {
  local cmd="${1:-help}"
  shift || true
  for arg in "$@"; do
    case "$arg" in
      -n|--dry-run) DRY_RUN=1 ;;
      *) die "unknown option: $arg" ;;
    esac
  done

  [[ "$(uname -s)" == "Darwin" ]] || warn "These dotfiles target macOS; paths may not match."

  case "$cmd" in
    backup)  cmd_backup ;;
    restore) cmd_restore ;;
    diff)    cmd_diff ;;
    help|-h|--help) usage ;;
    *) usage; die "unknown command: $cmd" ;;
  esac
}

main "$@"
