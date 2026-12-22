# Authorized discovery and live checks

## Scope and discovery

1. Normalize user domains (IDNA, lowercase, no credentials/paths). Treat the apex and each wildcard scope explicitly. A candidate is in scope only if it equals an authorized root or ends in `"." + root` with subdomains authorized; `notexample.com` and `example.com.attacker.test` do not match `example.com`.
2. Prefer user-provided DNS exports, deployment inventories, and known hostnames. Supplement with passive certificate-transparency results, public search, and hostname references in approved repositories. Record each provenance. Never upload private inventories to a public enumeration service.
3. Deduplicate candidates; wildcard certificates are patterns, not hosts. Do not brute-force DNS, enumerate neighbors on shared IPs, scan ports, expand reverse IP/ASN results, or scan unrelated certificate SANs.
4. Resolve candidates and retain the DNS/CNAME chain. Certificate presence or a CNAME is not proof of ownership, current service, or provider authorization. Mark delegated/vendor assets separately; ask before checking provider-managed assets outside the approved scope.
5. Default to 100 candidate hosts, 2 concurrent requests, at most 1 request/second globally, 5 requests/host total, 10-second request timeout, and 3 manually checked redirect hops. If scope exceeds the cap, prioritize production plus known PHP/CMS hosts, disclose omissions, and ask to continue. Never silently convert a cap into complete coverage.

## Network boundary

Use an HTTP client that can enforce method, timeout, redirect, response-size, and scope limits; do not rely on a summarizing URL-fetch service as the sole live measurement tool.

Before each connection and redirect, resolve the hostname and reject loopback, private, link-local, multicast, reserved, metadata-service, and other non-public addresses by default (IPv4 and IPv6). Use a client/resolution strategy that pins the validated address while preserving hostname SNI and Host, preventing a second DNS resolution from bypassing the check. If this control is unavailable, do not actively request the target; report the limitation and continue passive/source review. Internal hosts require a separately authorized internal inventory workflow, not bypassing these restrictions.

Follow redirects manually only within the approved host allowlist and ports (80/443 by default). Log an out-of-scope redirect without fetching it. Reject URL userinfo, unsupported schemes, unexpected ports, and malformed hosts. A known origin hostname may be assessed if explicitly authorized; never discover or probe origin IPs to bypass a CDN/WAF.

## Ordinary HTTP observation

- Start with HTTPS `/`. One normal GET, or HEAD followed by GET if needed, is sufficient. Use no authentication, request body, session cookies, or custom bypass headers by default.
- HTTP port 80 fallback is allowed only inside scope; do not disable TLS verification on HTTPS. Record certificate errors separately.
- Cap decompressed response capture at 128 KiB. Retain selected evidence only: UTC time, requested URL, validated destination IP, status, redirect location with sensitive query values redacted, content type, server header, PHP version header if any, cookie names only, and a minimal technology snippet.
- Optionally fetch a small number of public same-scope links already present on the page or routes identified in reviewed deployment configuration. Do not guess login/admin/debug paths, expose `phpinfo()`, retrieve `.env`/backups, or enumerate PHP scripts.
- A public `X-Powered-By: PHP/x.y.z`, a PHP-specific cookie, or CMS HTML is a clue. Headers can be stale, spoofed, stripped, cached, or emitted by a different layer; a CMS can be statically exported.
- A 401/403, login wall, WAF challenge, timeout, 5xx, or absent PHP marker means blocked/unknown, not safe. Stop that path rather than evading it. On 429, stop requests to that host; on unexpected worker/server errors, stop and report without trying to reproduce them.
- Never submit multipart forms, malformed requests, oversized bodies, repeated error triggers, memory-disclosure probes, callbacks, or exploit payloads. Even an alleged “benign” memory-corruption test may crash a worker.

## Host ledger completion condition

Every discovered candidate must have one disposition: observed, DNS-unresolved, unreachable/TLS error, blocked, excluded/out of scope, provider permission pending, private-address skipped, or not tested due to budget. Record separately whether PHP use is confirmed, suspected, or unknown, and whether any runtime/version evidence is trustworthy enough for classification.

External observation alone normally cannot certify absence of these engine flaws. Do not make a “not vulnerable” claim from a clean fingerprint sweep.
