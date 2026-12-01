# 7. Testing and Validation

Testing follows component, slice, integration, system and acceptance levels. Ninety backend tests include thirty-five Testcontainers tests in seven classes against PostgreSQL 16; the frontend adds sixty-eight. The post-merge run measures 88.8 per cent line and 64.6 per cent branch coverage, and JaCoCo reports but does not enforce a gate. Concurrency, idempotency, the role matrix, duplicate waybills and migrations are covered.

The strongest defect came from tracing reachability, not a green test: handover tests inserted `shelved` directly, so they passed while the UI could not reach that state; `DEF-PARC-001/002` and `DEF-SEC-001` were fixed. System testing is thinner: three scripted API cases and three first-time-user observations with estimated times; no automated public-API E2E, performance test or exhaustive 375 px check. We report that gap rather than treating component coverage as release evidence. Figure 3 traces FR-12.
