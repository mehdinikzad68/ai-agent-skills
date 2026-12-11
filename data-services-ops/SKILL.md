# Skill: data-services-ops
- **Scope:** Operating supporting data services: Redis/cache, job queues (Celery/RQ), and S3-compatible object storage (MinIO/S3).
- **Decision Rules:**
  1. **Cache Is Not a Database:** Redis holds disposable data unless persistence (AOF/RDB) and restore are explicitly designed and tested.
  2. **Queue Contract:** Every job is idempotent, time-bounded, retried with backoff, and dead-lettered after a named attempt limit; queue depth and oldest-job age are monitored.
  3. **Object Storage:** Versioning and lifecycle rules on buckets holding user data; presigned URLs short-lived; public buckets are a blocking finding unless intended.
  4. **Capacity Guards:** Memory limits and eviction policy for Redis, disk alerts for MinIO, and backpressure when workers fall behind.
  5. **Backup by Data Class:** State for each service whether it is rebuilt, re-derivable, or must be backed up — and test the must-back-up path.
  6. **Private by Default:** None of these services listen publicly; access is container-network or VPN only with authentication on.
