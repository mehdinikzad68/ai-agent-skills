# Skill: nginx-reverse-proxy-tls
- **Scope:** Nginx (or Traefik/Caddy) as reverse proxy and TLS terminator in front of application containers and services.
- **Rules:**
  1. **Audit First:** Read the live config (`nginx -T`), certificate expiry, DNS, and upstream health before editing; keep a dated copy of the previous config.
  2. **TLS Baseline:** TLS 1.2+, automatic renewal with a tested renewal path, HSTS only after HTTPS is proven stable, and expiry alerting at 30/14/7 days.
  3. **Security Headers and Limits:** Set frame/content-type/referrer headers, request size limits, timeouts, and rate limiting on auth and upload endpoints.
  4. **Private Upstreams:** Databases and admin panels are never proxied publicly; app ports bind to localhost or a private network behind the proxy.
  5. **Safe Reload:** Validate with `nginx -t`, reload (not restart) where possible, then verify live: HTTPS status, redirect chain, headers, and a real application route.
  6. **Rollback:** Name the previous config file and the exact restore+reload command before applying.
