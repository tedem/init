#!/usr/bin/env bash
#
# defaults.sh — apply macOS preferences with `defaults write`.
#
# Usage: macos/defaults.sh [--dry-run]
#
# Review every setting before running and comment out what you don't want.
# Keyboard changes take effect after logging out and back in.

set -euo pipefail

DRY_RUN=0
[[ "${1:-}" == "-n" || "${1:-}" == "--dry-run" ]] && DRY_RUN=1

[[ "$(uname -s)" == "Darwin" ]] || { echo "macOS only" >&2; exit 1; }

run() {
  if (( DRY_RUN )); then
    printf '  [dry-run] %s\n' "$*"
  else
    "$@"
  fi
}

# Set one of the Mac's names; asks for your password only when it has to change.
set_name() {
  [[ "$(scutil --get "$1" 2>/dev/null)" == "$2" ]] || run sudo scutil --set "$1" "$2"
}

echo "==> Computer name"
# Change these on another Mac. The last two cannot contain spaces.
set_name ComputerName "Medet Mac mini"   # Finder and AirDrop
set_name LocalHostName "Medet-Mac-mini"  # local network (.local)
set_name HostName "Medet-Mac-mini"       # terminal

echo "==> Keyboard"
# Fast key repeat with a short delay before it starts.
run defaults write NSGlobalDomain KeyRepeat -int 2
run defaults write NSGlobalDomain InitialKeyRepeat -int 15
# Repeat a held key instead of showing the accent menu.
run defaults write NSGlobalDomain ApplePressAndHoldEnabled -bool false
# Leave quotes, dashes, capitals and spelling alone while typing code.
run defaults write NSGlobalDomain NSAutomaticQuoteSubstitutionEnabled -bool false
run defaults write NSGlobalDomain NSAutomaticDashSubstitutionEnabled -bool false
run defaults write NSGlobalDomain NSAutomaticCapitalizationEnabled -bool false
run defaults write NSGlobalDomain NSAutomaticSpellingCorrectionEnabled -bool false

echo "==> Finder"
# Show every file extension, the path bar and the status bar.
run defaults write NSGlobalDomain AppleShowAllExtensions -bool true
run defaults write com.apple.finder ShowPathbar -bool true
run defaults write com.apple.finder ShowStatusBar -bool true
# Folders first when sorting by name; search the current folder.
run defaults write com.apple.finder _FXSortFoldersFirst -bool true
run defaults write com.apple.finder FXDefaultSearchScope -string "SCcf"
# No warning when changing a file extension.
run defaults write com.apple.finder FXEnableExtensionChangeWarning -bool false
# No .DS_Store files on network and USB drives.
run defaults write com.apple.desktopservices DSDontWriteNetworkStores -bool true
run defaults write com.apple.desktopservices DSDontWriteUSBStores -bool true

echo "==> Screenshots"
# PNG files in ~/Screenshots, without the window shadow.
run mkdir -p "$HOME/Screenshots"
run defaults write com.apple.screencapture location -string "$HOME/Screenshots"
run defaults write com.apple.screencapture type -string "png"
run defaults write com.apple.screencapture disable-shadow -bool true

echo "==> Dock and Spaces"
# Keep Spaces in the order you put them.
run defaults write com.apple.dock mru-spaces -bool false
# Uncomment to hide the Dock automatically:
# run defaults write com.apple.dock autohide -bool true

echo "==> Restarting Finder, Dock and SystemUIServer"
for app in Finder Dock SystemUIServer; do
  run killall "$app" 2>/dev/null || true
done

echo "Done. Log out and back in for the keyboard settings."
