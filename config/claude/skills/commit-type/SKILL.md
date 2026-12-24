---
name: commit-type
description: Decide the Conventional Commits type and subject of every commit message before proposing it, from the repository's CONTRIBUTING.md ("Choosing the type"), then validate it with the repository's own tool (Limon, or commitlint where there is no Limon) using that commit's own files. Use every time a commit message is written or proposed, a `git commit` command is handed to the user, or past commit messages are reviewed or rewritten, in any repository whose CONTRIBUTING.md has a "Choosing the type" section (settiny.com, tedem.dev, limon, commitlint-plugin-copyedit).
---

# Choosing the commit type

The type is decided from what the change does for someone using the site, not from the files touched or from "something was added". Mistakes this procedure exists to stop, all made before:

- `fix: type guide dates as immutable`: only a PHPDoc type changed, the site behaved the same → `refactor`.
- `feat: apply usability review fixes`: two kinds of change in one commit, and a subject that names where the change came from, not what it does → split, or name what changed.
- `feat: add \`deploy:install\``: a deploy command → `ci`.
- A mistake in a deploy or server file takes the type of whom it reached: the site misbehaved for its users (504s, broken redirects) → `fix`; only deploying failed and the site was fine (`deploy:install` stopped halfway) → `ci`. settiny's CONTRIBUTING.md, "`fix` or `ci`".
- `style: align page widths`: a change people see on screen → `fix` or `feat`. `style` is formatting only (what Pint or `vp check --fix` changes), never CSS or layout.
- `chore` touching a `*.test.ts` or app code → split into `test` / `refactor` and `chore`.
- `chore: release 0.2.0` (version bump in `package.json` and its lock file): the plugin's CONTRIBUTING lists `package.json` under `build`, as "the package's own settings", and question 6 comes before `chore` → `build: release 0.2.0`. Chosen from memory without reading CONTRIBUTING: step 1 is not optional.
- `perf: skip footer chicken when saving data`: done for speed, but visitors with Save-Data no longer see the chicken, so the behavior is not the same → `feat`. `perf` only when everyone gets exactly what they got before, faster or lighter; question 1 comes before question 3 even when speed was the reason.

## Procedure, for each commit

1. **Read the rules fresh.** Read the repository's `AGENTS.md`, where it has one (Limon writes it), and its `CONTRIBUTING.md`: the types table, "Choosing the type" and the notes under it (`refactor` or `chore`, settings and the database, one commit one change). Don't answer from memory: the projects differ in details.

2. **List the commit's files** (`git diff --stat` for the files in this commit, or `git show --stat <hash>`). If they do two different things, plan two commits before choosing any type.

3. **Write the behavior line**, for yourself, before the type:
   - *Before:* what someone using the site (or the server, or a developer running the tools) saw or got.
   - *After:* what they see or get now.
   - If before and after are the same, the type cannot be `feat` or `fix`.
   - If the diff alone doesn't show the effect, find it out before choosing; don't fall back to `refactor`. Use what the conversation says the change was for, or work it out: a class swap like `space-y-5` → `flex flex-col gap-5` looks like the same code, but `space-y` adds a margin even around children that render nothing, so it fixed visible extra space (`fix`). When it still can't be known, ask.

4. **Walk the questions in order and stop at the first yes**, as CONTRIBUTING.md lists them:
   1. Someone using the site gets something new, or different on purpose → `feat`
   2. The app did something wrong before, not now → `fix`. Name what was wrong. Types, PHPDoc, phpstan or lint errors alone are not "wrong" unless the site misbehaved.
   3. Same behavior, faster or lighter → `perf`
   4. Same behavior, different code (renamed, moved, merged, split, removed, retyped) → `refactor`
   5. Only docs (Markdown, comments) / only tests / only formatting → `docs` / `test` / `style`
   6. How it is built or its dependencies → `build`; deploy scripts, server config (nginx, Supervisor), automation → `ci`
   7. None of the above and nothing in the app's code (`app/`, `bootstrap/`, `config/`, `database/`, `lang/`, `resources/`, `routes/`) or tests → `chore`

5. **Check the subject against the type.** A `fix` says what is right now (`fix: keep crawlers off mix pages`), a `refactor` says what moved or changed shape, a `feat` says what people get. The subject names what changed, not its origin ("review fixes", "sync with upstream"), and is not vaguer than the diff. Follow the repository's form rules too: 50 characters, imperative, no articles, American English, code in backticks, names spelled as their makers do.

6. **Validate with the commit's own files**, never the whole tree, and with the tool the repository has.

   With a `limon.config.js` (or `.mjs`) at the top of the repository, Limon:

   ```bash
   echo "$m" | COMMIT_FILES="path/a path/b" npx --no limon commit-msg
   ```

   With a `commitlint.config.*` and no Limon, commitlint:

   ```bash
   echo "$m" | COMMIT_FILES="path/a path/b" npx --no -- commitlint
   ```

   Don't run `npx commitlint` where Limon is: the package is there, but the rules are in `limon.config.js`, which only Limon reads.

   For a commit already made (reviewing or rewriting history), name the commit instead, so its own diffs are read; `COMMIT_FILES` sees no diff for committed files:

   ```bash
   git log -1 --format=%B <hash> | COMMIT_REF=<hash> npx --no limon commit-msg
   ```

   With commitlint, the same with `npx --no -- commitlint` at the end (needs `@tedem/commitlint-plugin-copyedit` 0.2.0 or later). Don't use `limon commit-msg --last` for this: in Limon 0.2.0 it takes the message from the last commit but judges the type by the files of the working tree, so it refuses right messages.

   Check the exit code, not only the output. A `type-fits-files` failure means the wrong type or two changes to split, never a reason to reword around it. No tool can tell `feat`, `fix`, `refactor` and `perf` apart: steps 3–5 are what decide those.

7. **Close calls go to the user.** When CONTRIBUTING.md allows two types, say both and ask; don't pick alone.

8. **Pushed history stays.** When reviewing past commits, report what a rule says now, but don't propose rewriting pushed history for a type or message: rules apply from the day they change ("Pushed history stays" in settiny's CONTRIBUTING.md). Only a secret, personal data or a file committed by mistake is a reason to rewrite.

9. **Show the decision** with the proposed command: one short line per commit saying why the type fits, e.g. "`refactor`: same pages, only the date type changed". If two types are close, say which and why the other was rejected.
