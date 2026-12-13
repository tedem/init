# Contributing

## Commit messages

Commits follow [Conventional Commits](https://www.conventionalcommits.org):

```text
type: subject
```

- **One line.** The header is the whole message; at most 50 characters.
- **Subject:** imperative mood ("add", not "added"), lowercase, no trailing period.
- **No articles:** leave out _a_, _an_ and _the_.
- **Code in backticks:** file names, commands and settings (``chore: add `gh` to Brewfile``).
- **No scope:** `chore: …`, never `chore(zsh): …`.
- **Names as their makers write them:** VS Code, GitHub, Homebrew, macOS.

### Types

| Type       | Use for                                                                 |
| ---------- | ----------------------------------------------------------------------- |
| `feat`     | New capability of the tool: a command, an option, a new kind of file kept |
| `fix`      | The tool or a kept file did something wrong before, not now             |
| `refactor` | The tool's code changed shape, same behavior                            |
| `perf`     | Same behavior, faster                                                   |
| `docs`     | README, CONTRIBUTING, comments                                          |
| `style`    | Formatting only                                                         |
| `test`     | Tests                                                                   |
| `build`    | The Makefile                                                            |
| `ci`       | GitHub Actions workflows                                                |
| `chore`    | Refreshed snapshots and settings: Brewfile, VS Code, Git, zsh, skills, macOS preferences |

### Choosing the type

The type comes from what the change does for someone using the repository, not from which files it touches. Answer in order and stop at the first yes:

1. Does `bin/dotfiles`, the Makefile or `macos/defaults.sh` now do something new, or keep a new kind of file (a new line in `config/manifest`)? → `feat`
2. Did the tool, or a kept file, do something wrong before (a failing command, a broken shell function, an invalid config) that it does right now? → `fix`
3. Same behavior, faster? → `perf`
4. Same behavior, code renamed, moved or split? → `refactor`
5. Only documentation / only formatting / only tests? → `docs` / `style` / `test`
6. Only the Makefile → `build`; only a workflow → `ci`
7. Otherwise, a snapshot from `make backup` or a hand-edited setting → `chore`

Notes:

- **One commit, one change.** A `make backup` that refreshed the Brewfile and VS Code settings is one `chore` if both are routine; split it when one of them is a fix.
- **Settings are `chore`** even when they change how an app behaves (`chore: enable format on save in VS Code`); `fix` is for a setting that was broken.
- **Pushed history stays.** Don't rewrite pushed commits for a wording rule; only a secret or a file committed by mistake is a reason to.

### Examples

```text
chore: refresh Brewfile with `redis` and `gh`
chore: add `commit-type` Claude skill
fix: remove root `.DS_Store` in `clean_zip`
feat: keep VS Code snippets
docs: explain key restore
ci: add gitleaks secret scan
```
