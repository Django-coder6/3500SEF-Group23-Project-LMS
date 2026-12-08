# 5. Architectural and database design

Five ADRs (ADR-002 to ADR-006) record the architecture and rejected options. `ADR-002` fixes a layered monolith: Vue 3 SPA, REST contract, Spring Boot controller/service/repository, PostgreSQL, Flyway and an audit aspect. We rejected microservices because four developers had eight weeks, and because handover needs one transaction across parcel, location and audit.

Figure 2 is the runtime view. Nginx serves the SPA and proxies `/api`; JWT and RBAC guard the boundary; services own transactions; the audit aspect writes one row in the same transaction; row locks and unique constraints enforce one active parcel per location; optimistic locking guards parcel state. `ADR-006` records these concurrency and audit choices. The schema is one Flyway baseline of nine tables and eighteen foreign keys.
