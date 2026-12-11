# Skill: linux-wsl-troubleshooting
- **Scope:** Structured, read-only-first diagnostics across Linux servers, Muse VM, and Windows 11 / WSL (`Ubuntu-26.04`).
- **Diagnostic Order (Read-Only First — Tier 1):**
  1. **Host & Resources:** Check uptime, CPU load, RAM/swap (`free -h`), disk (`df -h`), and OOM kills (`dmesg -T | grep -i oom` or `journalctl -k`).
  2. **Process & Service Health:** Check target service (`systemctl status`, `journalctl -u <svc> -n 50 --no-pager`, `tmux ls`, or `docker ps -a`).
  3. **Network, Ports & Tunnel:** Check listening ports (`ss -tulpn`), DNS resolution, and Tailscale/VPN state (remember VPN on device can conflict with Tailscale; verify laptop tunnel latency vs heavy-job saturation).
  4. **WSL / Shell Precision:** Respect `TOOLS.md` quoting rules (`wsl -e` is non-interactive and stateless — pass explicit `cwd`/env; never mix `D:\` and `/mnt/d/` without verifying process context).
- **Output Discipline:**
  - Separate **Verified symptoms** (exact command outputs) from **Ranked root-cause hypotheses**.
  - Never propose a restart, kill, or config edit without naming the expected impact and rollback step.
