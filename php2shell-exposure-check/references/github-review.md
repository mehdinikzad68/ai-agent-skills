# GitHub source and deployment review

## Acquire only approved code

Use an existing read-only GitHub connector or authenticated `gh`. If unavailable, discover the GitHub connector and offer connection; do not ask for a PAT in chat. Continue live checks when GitHub is skipped or inaccessible and mark source coverage incomplete.

Ask for explicit repositories or permission to enumerate a named organization. Connection does not authorize reading every accessible repository. If an organization is approved, list repositories with pagination and record failures, archived repos, forks, and cap omissions. Default review cap: 50 repositories; ask before expanding. GitHub code-search results are candidate discovery, not a complete inventory: indexing, branch, file-size, and result limits can omit relevant files.

Read the deployed commit/tag when known; otherwise read the default branch and mark deployment identity unknown. Capture repository URL and exact commit SHA. Prefer repository trees and file content APIs; for larger reviews a read-only shallow checkout is reasonable. Do not execute repository code, Composer scripts, CI workflows, image entrypoints, build steps, hooks, or unknown scanner binaries. Do not initialize submodules without confirming their separate scope. Treat symlinks as references, not permission to read outside the checkout.

For a local authorized checkout, seed discovery with:

```bash
rg --files --hidden -g '!.git' -g '!node_modules' -g '!vendor'
rg -n -i --hidden -g '!.git' -g '!node_modules' -g '!vendor' \
  'php-fpm|php-cgi|mod_php|frankenphp|lsapi|libapache2-mod-php|session\.upload_progress|fatal_error_backtraces|PHP_ADMIN_VALUE|PHP_VALUE|fastcgi_pass|proxy:fcgi' .
rg -n -i --hidden -g '!.git' -g '!node_modules' -g '!vendor' \
  'FROM[[:space:]].*(php|wordpress|drupal|joomla)|php-version|platform-check|"php"[[:space:]]*:|php[0-9.]*(-fpm|-cgi|-cli)?' .
```

These are leads only. Filename discovery must include PHP files, Dockerfiles with arbitrary stage names, Docker/Compose, CI, Helm/Kubernetes, Terraform, Ansible, Packer, buildpacks, hosting manifests, Apache/nginx/Caddy, FPM pools, `.htaccess`, `.user.ini`, `php.ini`, Composer metadata, SBOMs and lock/digest manifests. Include tracked vendored code when it contains a bundled runtime or controls the deployment; document large/generated/binary omissions instead of labeling excluded directories clean.

## Trace the actual runtime, not just syntax

For each PHP-related deployment, establish:

1. Application entrypoint and PHP role (serving web requests, build-only, CLI-only, tests, docs, vendored fixture, or unknown).
2. Runtime supplier: upstream PHP, OS package, inherited container image, managed hosting, embedded interpreter, or custom build.
3. Exact runtime version or image digest if available, relevant package suffix and OS release, and whether the reference is pinned or floating.
4. Build stage to runtime stage: `COPY --from` can carry PHP into a non-PHP final base. Follow custom bases, OS install steps, copied binaries, bundled runtimes and externally defined image variables. A non-PHP base name is not exclusion evidence.
5. SAPI and effective request path: ingress/proxy to Apache module, FPM/FastCGI, CGI, FrankenPHP, LiteSpeed, or custom routing. PHP-extension recognition alone proves neither interpreter installation nor execution.
6. Host mapping: ingress host, DNS/IaC reference, deployment manifest and running image/commit evidence. A matching name alone is tentative.
7. Both fixes: upstream branch threshold or exact vendor backport evidence; configuration mitigation is a separate field.

`composer.json` PHP constraints and `config.platform.php` describe requirements/resolution assumptions, not the installed engine. `composer.lock` and Dependabot's lack of alerts do not certify PHP core patch status. Floating `php:8.3`, `wordpress:latest`, or unpinned OS installs require the actual deployed digest/build; today's resolved tag may differ from a running image.

## Focused application/configuration analysis

Use `references/advisory.md` to prioritize evidence relevant to each CVE: pre-initialization parsing, session upload progress, per-request INI diagnostics, fatal backtraces, persistent workers, and reachable callback/fatal-error paths. Read surrounding code to trace request reachability and configuration precedence. Do not label ordinary `unserialize()`, `session_start()`, or a deprecated setting as independently confirming PHP2Shell.

If code exposes arbitrary CGI/interpreter execution or user-deployed scripts, distinguish the routing surface, interpreter availability, actual workload and trust boundary. Tests, CMS fixtures and example PHP files belong in the inventory but do not automatically establish production exposure.

Do not require a bespoke application bug before recommending a runtime upgrade. Conversely, do not claim an application-specific producer/consumer exploit path without tracing both sides.

## Evidence and completion

Produce repository rows with commit, file:line references, runtime declaration, deployment mapping confidence, source/config findings, and unresolved runtime questions. Use repository permalinks for authorized users when useful, but do not expose private contents through public reports/services. Redact secret values and unrelated customer information.

Complete source review with explicit counts of approved, enumerated, reviewed, inaccessible and omitted repositories, plus branch/ref and file exclusions. Source-only affected pins are findings about source configuration; keep deployed vulnerability status separate.
