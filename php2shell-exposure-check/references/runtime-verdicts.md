# Runtime verification and verdict rules

## Evidence priority

1. Actual serving process/container identity, SAPI, complete installed package release/provenance, verified patches for both CVEs, and all replica/worker replacement evidence.
2. Deployed immutable image digest and an SBOM or build/package attestation covering the embedded PHP runtime.
3. Deployment manifests and source pins at the deployed commit.
4. HTTP banners or hosting claims.
5. Technology heuristics or file extensions.

Ask for the smallest missing read-only evidence. Runtime access is optional and must be authorized for the selected service. Do not assume Cloud sandbox `php -v` describes the target. Do not read process environments or dump full `phpinfo()`/configuration with secrets.

For owner-supplied evidence, request the OS release and package identity, serving process/container image digest, actual PHP SAPI/version, relevant non-secret configuration values, deployment time and worker/replica replacement status. Package metadata examples, run only on an authorized target:

```bash
dpkg-query -W -f='${binary:Package}\t${Version}\t${Architecture}\n' 'php*' 'libapache2-mod-php*'
rpm -qa --qf '%{NAME}\t%{VERSION}-%{RELEASE}\t%{ARCH}\n' 'php*'
```

A binary version command or package inventory is useful but does not prove that a running worker uses that binary. `php -v` is normally CLI evidence; reconcile executable/module paths, FPM or Apache/mod_php binaries, long-lived processes, image digests, package origins, and deployment identities. Read only needed configuration excerpts; do not deploy a diagnostic PHP endpoint.

## Offline version helper

Run from any working directory, replacing `<skill-directory>` with the loaded skill's absolute directory:

```bash
python3 <skill-directory>/scripts/assess_php_version.py --version 8.3.35 --provenance upstream
python3 <skill-directory>/scripts/assess_php_version.py --version 8.3.6-0ubuntu0.24.04.13 --provenance vendor
```

The helper is deliberately conservative and network-free. It compares the four baseline upstream branches only. Prereleases, future branches, unknown provenance, distro suffixes, and vendor builds require current evidence. It returns package/version triage, never a host verdict. Refresh the source advisory before relying on its thresholds; do not modify it mid-assessment merely to force a desired verdict.

## Per-CVE classification

Use separate columns for each CVE even if the observed result is identical. Keep remediation status, Internet reachability, exploitation confidence and inventory coverage distinct.

| Status | Required evidence |
|---|---|
| Confirmed affected runtime | Trustworthy evidence that the actual in-scope serving runtime lacks the relevant upstream/vendor fix. This confirms the affected runtime, not successful exploitation or a complete application-specific exploit chain. |
| Suspected affected | Vulnerable-looking banner, affected source/image pin not tied to deployment, or likely PHP service with insufficient runtime provenance. |
| Patched verified | Actual serving runtime/build contains the relevant fix; provenance verified; all in-scope replicas and long-lived workers replaced or otherwise shown to be running the fixed build. State exact coverage. |
| Not applicable to assessed service | Authoritative inventory and request routing establish no PHP web runtime in that particular service. Do not infer this from missing fingerprints, a static homepage, or zero source-search hits. CLI/build-only PHP is not an Internet-serving endpoint finding; record patch hygiene separately. |
| Unknown / not assessed | Insufficient, contradictory, inaccessible, stale, provider-controlled, or capped evidence. State the missing evidence needed to resolve it. |

Temporary mitigation never converts an affected runtime into patched. A WAF, auth wall, upload-progress setting, or worker recycling can change reachability or path-specific risk without eliminating the engine flaws.

For estate summaries, “no confirmed affected runtime found in N assessed hosts” is acceptable with explicit unknowns. “Not vulnerable” or “all domains safe” is not acceptable if untested hosts, versions, replicas, private services, vendor properties, or repositories remain.

## Prioritization and next actions

Prioritize Internet-reachable confirmed affected runtimes, then suspected public PHP deployments, then internal/blocked services and inventory gaps. Note the strongest demonstrated SAPI-specific risks without inventing exploitability for a deployment.

Recommend a current supported fixed upstream release or an exact vendor-fixed package, rebuild/redeploy, replace workers, verify every replica, then repeat ordinary observations and runtime evidence collection. Do not run the changes as part of this read-only skill.

If the user suspects compromise, distinguish exposure from incident evidence and offer a separately scoped log investigation. Do not harvest memory, session material or credentials to test compromise.
