# init

Personal macOS development environment: dotfiles, editor settings and package lists, with a single script to back up and restore them.

## Contents

```text
.
├── dotfiles/
│   ├── brew/Brewfile          # Homebrew packages & VS Code extensions
│   ├── git/.gitconfig         # Git (GPG signing, rebase pulls, ff-only merges)
│   ├── ssh/config             # SSH hosts
│   ├── vscode/                # VS Code settings
│   └── zsh/                   # .zprofile, .zshrc (Herd, helper functions)
├── scripts/dotfiles.sh        # backup / restore / diff
└── Makefile                   # shortcuts for the script
```

| Repository file              | Location on the machine                                |
| ---------------------------- | ------------------------------------------------------ |
| `git/.gitconfig`             | `~/.gitconfig`                                         |
| `ssh/config`                 | `~/.ssh/config`                                        |
| `zsh/.zprofile`, `.zshrc`    | `~/.zprofile`, `~/.zshrc`                              |
| `vscode/settings.json`       | `~/Library/Application Support/Code/User/`             |
| `vscode/keybindings.json`    | `~/Library/Application Support/Code/User/` (optional)  |
| `brew/Brewfile`              | installed via `brew bundle` (incl. VS Code extensions) |

## Requirements

- macOS
- [Homebrew](https://brew.sh)
- VS Code with the `code` command on your `PATH` (needed to install extensions from the Brewfile)
  (Command Palette → *Shell Command: Install 'code' command in PATH*)

## Usage

```bash
make            # list commands
make diff       # what differs between the repo and this machine
make backup     # machine → repo
make dry-restore  # preview a restore
make restore    # repo → machine
```

`make restore` saves any file it would overwrite to `~/.dotfiles-backup/<timestamp>/` first, and skips files that are already identical.

### New machine

```bash
git clone git@github.com:tedem/init.git ~/Code/init
cd ~/Code/init
make dry-restore
make restore
```

After restoring, import your GPG key (the one in `user.signingkey`) and SSH key before making signed commits.

## Notes

- Secrets (private keys, `.env`, tokens) must never be committed; `.gitignore` blocks the common ones.
- Herd-specific paths in `.zshrc` and `vscode/settings.json` assume [Laravel Herd](https://herd.laravel.com) is installed.
