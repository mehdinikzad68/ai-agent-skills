# Skill: server-hardening
- **Scope:** Hardening a Linux server or VPS before and during production use: SSH, firewall, users, updates, and audit logging.
- **Rules:**
  1. **Inventory First:** List listening ports (`ss -tulpn`), users with login shells, sudoers, and running services; close or justify every exposed port.
  2. **SSH:** Key-only login, no root login, no password auth, fail2ban or equivalent rate limiting; test a second session before closing the first to avoid lockout.
  3. **Firewall Default-Deny:** Allow only named ports (typically 22 from known sources where feasible, 80/443); database and admin ports stay private or VPN-only (Tailscale).
  4. **Patch Discipline:** Automatic security updates or a dated weekly patch window with reboot check; end-of-life OS/images are a blocking finding.
  5. **Least Privilege:** One named user per human/service, sudo only where needed, secrets in files with `600` permissions outside web roots.
  6. **Evidence:** After hardening, verify from outside: port scan of the public address, SSH password login refused, and logs reaching a place that survives the host.
- **Gates:** Firewall/SSH changes on a live host are Tier 3 with a lockout rollback plan.
