# init

![init: Back up my Mac and rebuild it with one command. A terminal window inside a round arrow, above the label "make install"](.github/assets/social-preview.png)

Everything needed to rebuild my Mac for development: shell, Git, SSH, and VS Code settings; Homebrew packages and VS Code extensions; Claude Code rules, skills, hooks, and settings; and macOS preferences. One command backs them up, and another installs them.

Files are **copied**, not linked: The repository is a snapshot you refresh with `make backup`, and `make install` puts it back.

## Quick start

On a new Mac:

1. Install the apps you use by hand: VS Code (then run **Shell Command: Install 'code' command in PATH** from its Command Palette), Laravel Herd, JetBrains Mono, and Claude Code.
2. Install the Command Line Tools, which bring `git` and `make`:

   ```bash
   xcode-select --install
   ```

3. Clone the repository and install:

   ```bash
   git clone https://github.com/tedem/init.git ~/Code/init
   ```

   ```bash
   cd ~/Code/init && make install
   ```

4. Restore your keys ([Keys](#keys)), sign in to `gh` and `npm`, then review [`macos/defaults.sh`](macos/defaults.sh) and run `make macos`.

On the Mac you use every day, after changing a setting or installing a package:

```bash
make backup
```

Then review `git diff` and commit.

## Commands

| Command        | What it does                                                                                            |
| -------------- | ------------------------------------------------------------------------------------------------------- |
| `make backup`  | Copies every file in [`config/manifest`](config/manifest) into `config/` and regenerates the Brewfile   |
| `make install` | Checks the Command Line Tools, installs Homebrew if it's missing, then runs `restore` and `brew bundle` |
| `make restore` | Copies `config/` onto this Mac. Files it would overwrite go to `~/.dotfiles-backup/<time>/` first       |
| `make status`  | Lists every file as "same", "differs", "only in repository", or "only on this Mac"                      |
| `make diff`    | Shows the differences from the repository to this Mac                                                   |
| `make macos`   | Applies the macOS preferences in `macos/defaults.sh`                                                    |
| `make lint`    | Runs shellcheck on the scripts                                                                          |
| `make secrets` | Scans the repository and its history with gitleaks                                                      |

Add `DRY_RUN=1` to `backup`, `install`, `restore`, or `macos` to see what would happen without changing anything: `make install DRY_RUN=1`.

`restore` never deletes: A file that exists only on the Mac stays where it is.

## What is kept

```text
.
├── bin/dotfiles               # the backup / install tool behind the Makefile
├── config/
│   ├── manifest               # which files are kept and where they live
│   ├── claude/                # Claude Code rules, skills, hooks, settings → ~/.claude/
│   ├── git/.gitconfig         # Git, GPG-signed commits      → ~/.gitconfig
│   ├── homebrew/Brewfile      # Homebrew packages and VS Code extensions
│   ├── ssh/config             # SSH hosts                    → ~/.ssh/config
│   ├── vscode/                # settings, keybindings, snippets → ~/Library/Application Support/Code/User/
│   └── zsh/                   # .zprofile, .zshrc, .hushlogin → ~/
├── macos/defaults.sh          # macOS preferences (Finder, keyboard, screenshots)
├── .github/
│   └── assets/                # social preview, as SVG and PNG
└── Makefile
```

To keep another file, add a line to [`config/manifest`](config/manifest) and run `make backup`. A path ending in `/` keeps a whole folder:

```text
zsh/.zshrc              ~/.zshrc
claude/skills/          ~/.claude/skills/
```

### Claude Code

`config/claude/CLAUDE.md` holds my rules for every project, the writing style above all. Claude Code reads it at the start of each session.

`config/claude/skills/` holds the skills in `~/.claude/skills/`. After `make install`, Claude Code finds them on its next start, and nothing else needs turning on. A new skill is picked up by the next `make backup`.

`config/claude/hooks/commit-rules.py`, turned on in `config/claude/settings.json`, works in every project: Claude Code can't check, write, or propose a commit message until it has read the project's `AGENTS.md` and `CONTRIBUTING.md`, again after each message of mine. A project with neither file is left alone. It runs on the `python3` of the Command Line Tools.

### What isn't kept

These hold tokens or account data and stay out of the repository on purpose:

| File                    | Instead                                   |
| ----------------------- | ----------------------------------------- |
| `~/.npmrc`              | `npm login`                               |
| `~/.config/gh/`         | `gh auth login`                           |
| `~/.claude.json`        | sign in to Claude Code                    |
| `~/.ssh/id_*`, `~/.gnupg/` | password manager ([Keys](#keys))       |

Applications themselves (VS Code, Herd, fonts) are installed by hand, not through Homebrew casks.

## Keys

Private keys never go into this repository. Keep them in a password manager.

**On the old Mac**, export the GPG key named in `user.signingkey`:

```bash
gpg --export-secret-keys --armor 649D93CE392AFE7F0F12F1A9B991C5541DF4794B > gpg-private.asc
```

Store `gpg-private.asc` and `~/.ssh/id_ed25519` in the password manager, then delete the exported file.

**On the new Mac:**

```bash
gpg --import gpg-private.asc
```

```bash
gpg --edit-key 649D93CE392AFE7F0F12F1A9B991C5541DF4794B trust quit
```

Choose `5` (ultimate) when asked. Then put the SSH key back:

```bash
chmod 600 ~/.ssh/id_ed25519 && ssh-add --apple-use-keychain ~/.ssh/id_ed25519
```

```bash
ssh -T git@github.com
```

## Safety

- `restore` saves every file it overwrites, so a bad restore can be undone from `~/.dotfiles-backup/`.
- `.gitignore` blocks common secret files, and `make secrets` runs [gitleaks](https://github.com/gitleaks/gitleaks) on the full history. Run it before pushing.
- `.zshrc` and `vscode/settings.json` contain Herd paths under `/Users/tedem`. They assume the same user name and Laravel Herd.

## Contributing

[CONTRIBUTING.md](CONTRIBUTING.md) links to the rules shared by all my projects and adds what this repository needs.
