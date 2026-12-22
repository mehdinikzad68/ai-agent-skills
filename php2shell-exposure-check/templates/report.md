# PHP2Shell Exposure Assessment

Assessed at: `<UTC timestamp>`

Advisory verified at: `<UTC timestamp; current or baseline-only>`

Scope and authorization: `<roots, subdomains, repositories, exclusions>`
Method: passive discovery, bounded ordinary HTTP inspection, read-only source/runtime review. No exploit, OOM, malformed multipart, memory disclosure, or code-execution probes.

## Summary

`<Counts of confirmed affected, suspected, patched verified, not applicable, and unknown services. Lead with urgent action; distinguish runtime exposure from demonstrated exploitation.>`

## Live environment

| Host/service | Discovery provenance | Observation / reachability | PHP runtime + evidence quality | CVE-2026-109618 | CVE-2026-109619 | Next action |
|---|---|---|---|---|---|---|
| `<host>` | `<inventory/CT/repo>` | `<UTC, status, SAPI if known>` | `<version, provenance, runtime vs banner>` | `<status>` | `<status>` | `<owner/evidence/fix>` |

## GitHub and deployment mapping

| Repository + commit | Evidence file:lines | Runtime declaration / role | Host or workload mapping | Source finding | Runtime gap |
|---|---|---|---|---|---|
| `<repo@SHA>` | `<Dockerfile:line etc.>` | `<pin/digest/package; prod/test/build>` | `<confirmed/tentative/unmapped>` | `<affected pin, unknown floating tag, config path>` | `<required evidence>` |

## Findings and remediation

For each finding include:

- **Evidence:** Minimal redacted observation, timestamp, exact version/provenance, commit/file reference and relevant advisory URL.
- **Conclusion:** Per-CVE status, confidence, Internet reachability, scope and remaining exploitability uncertainty.
- **Fix:** Current upstream/vendor-fixed release, affected workload(s), rebuild/package update and worker replacement plan.
- **Verification:** Exact evidence needed to establish that every serving replica is fixed.
- **Interim controls:** Optional path-specific controls and operational risks; never a replacement for patching.

## Coverage and limitations

- **Hosts:** Discovered `<N>`; in scope `<N>`; observed `<N>`; unresolved/unreachable `<N>`; blocked `<N>`; provider permission pending `<N>`; excluded `<N>`; budget-deferred `<N>`. Reconcile counts or explain overlaps.
- **Repositories:** Approved `<N>`; enumerated `<N>`; reviewed `<N>`; inaccessible `<N>`; omitted `<N>`; deployed refs verified `<N>`. State branch/file/search limits.
- **Runtime:** Verified workloads/replicas `<scope>`; unverified versions, packages, images, vendor properties and stale workers `<gaps>`.
- **Discovery:** Passive discovery is incomplete and may miss unadvertised/private hosts.
- **Access:** GitHub/runtime connections unavailable or declined `<details>`.

## Recommended next step

`<One concrete verification or remediation action, with authorization requested if consequential.>`

Place external citations directly beside the factual claim, using actual URLs. Cite the applicable official advisory and vendor notice in each load-bearing finding; do not substitute a bare bibliography. Local evidence should use descriptive file/line identifiers and redacted excerpts, not inaccessible workspace links.
