# Advisory baseline and refresh rules

Baseline verified: 2026-10-21. Refresh at every run; prefer PHP's official advisories over news, unofficial scanners, or incomplete pre-release notices.

## Authoritative identity

- **CVE-2026-109618 / GHSA-w8hw-w9fx-j79w:** “RCE via OOM corruption.” PHP's out-of-memory `longjmp()` can leave temporarily initialized memory in an invalid state consumed during shutdown. ([Official PHP advisory](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w))
- **CVE-2026-109619 / GHSA-6wmf-4rv5-p3rp:** “RCE via stale global state.” Request-owned state can outlive request memory and be consumed before initialization in a later request. ([Official PHP advisory](https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp))
- Both list fixed upstream releases **8.2.35, 8.3.36, 8.4.27, 8.5.12**; compare within the correct release branch, not as one flat `<8.5.12` range. ([OOM advisory](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w), [state advisory](https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp))
- Research reports affected versions back to PHP 5.4, and the flaws are in the PHP engine rather than a particular application or CMS. Do not declare older/unassessed versions safe. ([Wiz research](https://www.wiz.io/blog/php2shell-php-rce))

## SAPI distinctions that change the assessment

- **mod_php:** The OOM advisory confirms pre-application RCE with default limits; shutdown runs even if request startup fails. ([OOM advisory](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w))
- **FPM:** A child exits on startup failure, breaking that exact startup sequence, but the OOM advisory still identifies susceptibility after successful startup; the stale-state advisory validates a session lifecycle RCE path requiring a suitable application operation. FPM is not categorically immune. ([OOM advisory](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w), [state advisory](https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp))
- **FrankenPHP / LSAPI / other embedded PHP:** SAPI behavior and application/extension reachability matter; do not infer immunity from an unvalidated exploit path or compare wrapper product versions as PHP engine versions. ([OOM advisory](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w), [state advisory](https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp))
- **Early INI diagnostics:** Apache per-directory overrides can apply before initialization; FPM frontend `PHP_VALUE`/`PHP_ADMIN_VALUE` may provide an early consumer. Ordinary startup `php.ini`, FPM pool startup settings, and later `.user.ini` processing are not interchangeable with that early consumer. ([State advisory](https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp))
- **Session upload progress:** Can run before normal initialization; no application `session_start()` call is necessary. Disabling it removes demonstrated session paths, not all vulnerability paths. ([State advisory](https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp))

## Distribution and vendor fixes

Backports can leave the upstream-looking version below the fixed branch threshold. Verify the exact package release, operating-system release, repository origin, architecture where relevant, and coverage of both CVEs using that distributor's notice; never compare Debian/RPM package strings lexically or strip their revision suffix. Ubuntu published fixes including `8.1.2-1ubuntu2.28` for Jammy and `8.3.6-0ubuntu0.24.04.13` for Noble, illustrating why upstream-only detection produces false positives. ([Ubuntu vendor guidance](https://ubuntu.com/blog/php2shell-vulnerability-fixes-available))

Relevant vendor notices: [USN-8948-1](https://ubuntu.com/security/notices/USN-8948-1), [USN-8948-2](https://ubuntu.com/security/notices/USN-8948-2). Fetch the appropriate current vendor advisory rather than extrapolating these examples to other distributions or PHP builds.

## Remediation

Updating to builds containing both complete fixes is the reliable remediation; configuration changes cover only particular paths. ([OOM advisory](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w), [state advisory](https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp))

Prioritize rebuilding/redeploying patched images or installing vendor-fixed runtime packages, replacing all serving workers, and verifying every replica. Updating Composer packages, changing a Dockerfile without deployment, upgrading a CLI binary, or merely enabling a WAF is not patch verification.

If patching cannot happen immediately, explain the tradeoffs and obtain approval before any change:

- Administratively enforced `session.upload_progress.enabled=0` and, on PHP 8.5, `fatal_error_backtraces=0` address specific demonstrated stale-state paths; every worker must restart and other paths remain. ([State advisory](https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp))
- `memory_limit=-1` is the OOM advisory's primary temporary configuration mitigation but is incomplete and removes per-request memory protection. Do not apply it casually: require capacity/DoS review, frontend decoded-body limits and an operational plan; do not recommend `RLIMIT_AS` or `RLIMIT_DATA`, which can trigger the vulnerable allocation-failure path. ([OOM advisory](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w))
- Blocking unneeded multipart requests and restricting exposure can reduce risk; worker recycling, error suppression, and absence of suspicious logs do not prove safety. ([OOM advisory](https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w), [state advisory](https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp))

Do not silently adopt a new mitigation from an unofficial post. Document conflicting information, retrieve the latest upstream/vendor text, and retain uncertainty if the conflict remains.
