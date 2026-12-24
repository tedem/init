# Contributing

The [shared contributing rules](https://github.com/tedem/.github/blob/main/CONTRIBUTING.md) hold here: signing, commit messages, writing style, types, branches, and pull requests. This file adds only what this repository needs.

- **Way of working:** straight to `main`.
- **Releases:** none. The repository is a snapshot of one Mac, so it has no versions, tags, or release notes.

## Setup

You need a Mac with the Command Line Tools (`xcode-select --install`). The checks need two more tools:

```bash
brew install shellcheck gitleaks
```

There are no Git hooks and no CI, so run the checks yourself before each commit:

- `make lint`: checks the shell scripts with shellcheck
- `make secrets`: looks for secrets in the commits with gitleaks. It doesn't see changes that aren't committed yet, so read `git diff --cached` too, and run it again before a push.

To try a change to `bin/dotfiles` or `macos/defaults.sh` without changing the Mac, add `DRY_RUN=1`: `make install DRY_RUN=1`.

## Code

- **Stock macOS only:** The scripts run on a new Mac, so they work with its own bash (3.2) and tools.
- **Nothing lost:** `restore` saves each file before it overwrites it, and never deletes one.
- **No secrets:** A file that holds a token or a private key is never added to `config/manifest`.
- **Snapshots:** `make backup` overwrites the files under `config/` that `config/manifest` lists, and the Brewfile. Change them on the Mac, then run it.

## Commit messages

### Choosing the type

The shared rules decide. Here, "whoever uses the project" is someone who backs up or sets up a Mac with it:

- **The project's code** is `bin/dotfiles`, `macos/defaults.sh`, `config/manifest`, and the commands in the `Makefile` that run them. A new command, option, or macOS preference is `feat`, and so is a new line in `config/manifest`.
- **Snapshots** under `config/`, from `make backup` or edited by hand, are `chore`, even when they change how an app behaves. One that was broken and now works is `fix`.
- **The Brewfile** lists the packages of the Mac, not dependencies of this project, so a change to it is `chore`, not `build`.
- **The social preview** and the commands in the `Makefile` that only check the repository are `chore`.

One `make backup` that refreshes several files is one `chore` if all of it is routine. A fix among them is a commit of its own.

```text
chore: refresh Brewfile with `redis` and `gh`
feat: keep VS Code snippets
fix: correct path of rustup in `.zshrc`
docs: explain key restore
```
