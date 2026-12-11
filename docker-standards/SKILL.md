# Skill: docker-standards
- **Scope:** Authoring, reviewing, and hardening Dockerfiles, Compose files, and container runtimes.
- **Rules:**
  1. **Read-Only Audit First:** Inspect existing `Dockerfile`, `.dockerignore`, `docker-compose.yml`, and live `docker ps`/`docker stats` before proposing edits.
  2. **Image Hygiene:** Use multi-stage builds, pinned base image tags (never `:latest` in production), minimal runtime packages, and a non-root `USER`. Always include a `.dockerignore` excluding `.git`, `.env`, local caches, and scratch files.
  3. **Zero Secrets in Layers:** Never put tokens, passwords, or `.env` files into `ENV`, `ARG`, `COPY`, or image layers. Inject secrets at runtime via env/secret mounts only.
  4. **Resource & Health Guards (16 GB Laptop Aware):** Set explicit `mem_limit` / `deploy.resources.limits`, restart policies (`unless-stopped`), log rotation (`max-size`, `max-file`), and `HEALTHCHECK` on long-running services.
  5. **Safe Change & Rollback:** Before recreating containers or touching volumes, state the exact previous image tag/compose backup and rollback command. Volume deletion (`-v`) and `docker system prune` are strictly Tier 3.
  6. **Verify Live:** After any approved build/up, confirm container health (`docker ps`, `docker inspect --format '{{.State.Health.Status}}'`, and recent logs) before reporting success.
