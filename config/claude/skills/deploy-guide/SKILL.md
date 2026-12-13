---
name: deploy-guide
description: Write or rewrite a Laravel project's deploy guide (deploy/README.md and the files beside it) in the shared house structure: a fresh Google Cloud server or next to another site, then the site, going live, updating, operations, troubleshooting. Use when the user asks to write, improve or align a project's deployment documentation.
---

# Deploy guide

Write the project's deploy guide in the structure the user's Laravel sites share, with every
fact taken from **this** project. The model is settiny.com's guide,
`/Users/tedem/Code/settiny.com/deploy/README.md`: read it for structure, tone and level of
detail, never copy its facts. Work only in the current repository; another project's guide
is changed in its own session.

## 1. Learn the project first

Read before writing; every command and value in the guide must come from here:

- `composer.json`, `package.json`: PHP and Node versions, `build`/`build:ssr` scripts,
  packages that need setup (Sentry, Horizon, web push, payments).
- `.env.example` and any `deploy/.env.production.example`: every variable production needs.
- `config/inertia.php` and `vite.config.ts`: whether SSR runs, and on which port.
- `config/database.php`, `config/queue.php`, `config/cache.php`, `config/filesystems.php`:
  drivers and disks; the backup command and its settings (section 2a).
- `routes/console.php`: what the scheduler runs and when.
- `bootstrap/app.php`: the health route (`/up`), trusted proxies, middleware.
- `app/Console/Commands`: deploy, admin and check commands (`deploy:install`,
  `deploy:update`, `admin:create`, `site:check`, …) and exactly what each does.
- Existing `deploy/` files (nginx, PHP-FPM pool, systemd units) and any deploy doc in
  `docs/` or `README.md`.
- `CONTRIBUTING.md` and the language of the repo's other docs: write the guide in that
  language (settiny and tedem.dev: English; talep.app's docs: Turkish).

Then ask the user, in one AskUserQuestion, only what the repo cannot answer: domain and
`www`, whether it gets a server of its own or joins one, whether data moves from an older
version, whether Cloudflare's proxy is in front.

The server never depends on Cloudflare: nginx itself serves HTTP/3 (`listen 443 quic`,
`Alt-Svc`, UDP 443 open in the firewall) and Brotli, redirects to HTTPS and sets cache
headers, so turning the proxy off (plan B) needs no change on the server.

## 2. Names on a shared server

Each site keeps to its own names so sites can share one VM without touching each other:

| What        | Convention                                                     |
| ----------- | -------------------------------------------------------------- |
| Folder      | `/var/www/<domain>`, owned `deploy:www-data`, mode 750          |
| Database    | role and database `<short>` (owns only its own database)        |
| PHP-FPM     | pool `<short>`, socket `/run/php/php8.6-fpm-<short>.sock`, `pm = ondemand` |
| SSR         | `127.0.0.1:<port>`: tedem.dev 13714, settiny.com 13715, the next site 13716 and up |
| systemd     | `<short>-ssr.service`, `<short>-queue.service`, `<short>-schedule.service` + `.timer` |
| GitHub      | deploy key `~/.ssh/github-<short>` under SSH host alias `github-<short>` |
| Certificate | Let's Encrypt via certbot, `/etc/letsencrypt/live/<domain>/`   |
| nginx       | `listen 443 quic` without `reuseport` and `Alt-Svc` repeated in every location with its own `add_header`; the server's one `quic reuseport` lives in the default site `00-default` (Part 1), never in a site's file |

If the project's SSR port clashes with another site's, say so and propose the change to
`config/inertia.php` and `vite.config.ts`. If `deploy/` lacks a file the guide needs (nginx
site, pool, units, `.env.production.example`), write it with a header comment saying what it
does and where it goes. If the project has no `deploy:install`/`deploy:update` commands,
ask before adding them (settiny's `app/Console/Commands/Deploy*` and
`Concerns/RunsDeploySteps.php` are the pattern).

## 2a. One way for every site

Every site deploys, backs up, reports its health and sends its headers the same way. A site
differs only where its server needs differ (its packages, upload size, extra services, its
own sections such as payments), and the guide says why in one clause. When a project does
one of these another way, say so and bring it in line (ask first only when the change is
large); the reference file for each is named:

| Part | The one way | Reference |
| ---- | ----------- | --------- |
| Deploy commands | `deploy:install` and `deploy:update` on a shared `Concerns/RunsDeploySteps`: refuse locally, maintenance on, fetch and reset to the branch (refuse an empty `--branch`), composer, `npm ci`, migrate, project seeders, `optimize`, `build` + `build:ssr`, restart PHP-FPM, SSR, queue; install drops the empty `APP_KEY` from its environment after `key:generate` (`forgetEmptyKey`) | settiny.com and verim.app `app/Console/Commands` |
| Backups | the app's own `backup:run` command, scheduled nightly with `onOneServer`: `pg_dump --format=custom` to `storage/app/backups/<short>-<UTC time>.dump`, kept `BACKUP_KEEP_DAYS` there; copied with `gcloud` (the VM's service account) to `gs://<bucket>/database/`, private uploads rsynced to `gs://<bucket>/files/`; the bucket's lifecycle rule thins old dumps. No backup package, no shell script, no manual-only backups | verim.app `app/Console/Commands/BackupRun.php`, guide 2.4 and Operations → Backups |
| Health | `/up` checks the app and database and, with `HEALTH_HEARTBEATS=true`, that the queue, the scheduler and the last backup ran recently (heartbeats in the cache); a failing check or scheduled task mails `OPS_ALERT_EMAIL`. One uptime monitor on `/up` then watches everything | verim.app `app/Support/Operations/Heartbeat.php`, `app/Listeners/CheckHealth.php`, `app/Jobs/QueueHeartbeat.php`, `routes/console.php` |
| Headers | every security header, HSTS included, comes from the app's `AddSecurityHeaders` middleware (HSTS only in production over HTTPS); nginx adds only caching and `Alt-Svc`, never a security header. Cloudflare's own HSTS stays off | settiny.com `app/Http/Middleware/AddSecurityHeaders.php`, `deploy/nginx.conf` |
| Server files | `deploy/` holds `nginx.conf`, `php-fpm.conf`, `.env.production.example` and the `<short>-*.service`/`.timer` units, flat, nothing else | settiny.com `deploy/` |

## 3. Structure

Keep these sections, in this order, with these anchors; leave out a subsection only when
the project truly has nothing for it:

1. **Intro**: two starting points, "A server of its own" (Part 1 then Part 2) and "Next to
   another site" (check 1.6, then Part 2). Then **Contents**.
2. **Overview**: the stack table; the request path as a small text diagram; "What the site
   owns on the server" table; "Sites on one server" port table; "Files in this folder" table;
   "Releases" (push to `main`, `deploy:update`; tests run before push, not on the server).
3. **Before you start**: accounts, secrets and data to have at hand; conventions (sudo user
   vs `deploy`, `SERVER_IP`, `your-user`, secrets go to a password manager).
4. **Part 1: The server** (once per server): 1.1 Create the VM (table: region, machine type,
   disk, firewall, each with why; plus the `gcloud` UDP 443 rule for HTTP/3), 1.2 Static IP, 1.3 First login and updates
   (`unattended-upgrades`, UTC), 1.4 Swap, 1.5 Packages and the deploy user (replace nginx's
   default site with `00-default`: `return 444` for unknown names, snakeoil certificate,
   the server's one `quic reuseport`), 1.6 Checking a server that already runs a site (commands with expected
   output as comments, including exactly one `quic reuseport` file (`grep -Rl`: the
   entries of `sites-enabled` are links, which `-r` does not follow) and the UDP 443 rule,
   then what to do for each gap).
5. **Part 2: The site**: 2.1 Database, 2.2 Folder, deploy key and code, 2.3 Environment
   (table of every variable to fill in and why), the backup bucket (create it, give the VM's
   service account `roles/storage.objectUser`, set its lifecycle rule), data import if any,
   Install, PHP-FPM and
   services (`php-fpm8.6 -t`, `systemctl is-active`), Certificate, nginx (`nginx -t`), and a
   last "Check the site on the server" with `curl --resolve <domain>:443:127.0.0.1` against
   `/up` and a rendered page, plus `inertia:check-ssr`, each with its expected result.
6. **Part 3: Going live**: Cloudflare settings table (Where / Setting / Value / Why) and
   "leave these off"; trying the server before DNS moves (hosts-file line on the server for
   checks through nginx, on the Mac for the browser, and removing both); the switch; after
   the switch (certificate renewal, monitors, `curl` checks with what each output means);
   **Turning the proxy off** (plan B): grey clouds, a with/without-proxy table (certificate,
   HTTP/3, Brotli, redirects, caching, visitor IPs, renewals), what is lost, and checks for
   `server: nginx`, `alt-svc: h3` and `content-encoding: br`. The pre-switch hosts-file check
   confirms the same three headers and `h3` in the browser. No staging subdomain.
7. **Updating**: what `deploy:update` does step by step and what happens on failure;
   Rolling back (revert and redeploy; migrations only go forward; restore as last resort);
   a table of what to run after copying each changed `deploy/` file.
8. **Operations**: Services and logs table (part / status command / logs); Backups
   (schedule, retention, where they are, a restore procedure with `pg_restore` from the
   bucket or `storage/app/backups/`, checked against what `backup:run` writes); Monitoring (one uptime monitor on `/up`, which covers queue, scheduler and backups, errors,
   certificate, disk); Server upkeep.
9. **Troubleshooting**: table of symptom / likely cause / what to do, for this stack
   (Cloudflare 52x, 502, stuck maintenance, SSR down, mail not sent, cached config,
   permissions, missing storage link, OOM during build, deploy key).
10. **Removing the site**: everything it owns, in an order that never touches another site.

## 4. Writing

- Every command copy-pasteable, with the user it runs as made clear; expected output as a
  trailing comment or a list right after the block.
- Each non-obvious choice gets its reason in one clause (why 4 GB, why `ondemand`, why a
  host alias, why Full (strict)).
- Plain, professional, no filler; follow the repo's CONTRIBUTING for wording.
- Never put real secrets, IPs or member data in the guide.

## 5. Check before handing over

- Cross-check every command against the code it calls: option names, file paths, service
  names, ports, backup file names, the health route.
- Every in-page link points at a heading (generate GitHub anchors and compare).
- Fix references to the guide from other files (`docs/`, `README.md`, header comments in
  `deploy/` files) when section names change.
- Format with the repo's formatter (`npx prettier --write` on the Markdown if it has none).
- Say plainly what could not be verified without a server (for example a restore never run).
- Do not commit: give the `git add` and a one-line commit command in the repo's convention
  (`docs:` for the guide, `ci:` when deploy commands or server configs are the main change).
