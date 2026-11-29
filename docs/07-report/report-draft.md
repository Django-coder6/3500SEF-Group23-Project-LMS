https://github.com/Django-coder6/3500SEF-Group23-Project-LMS

# Community Parcel Collection Point Management System
**COMP 3500SEF Group 23 | November 2026**

# 1. The Problem and the Context

Community collection points receive bulk parcels for local residents. Staff already use digital tools: among seven staff respondents, three use spreadsheets, two use existing software, and two use chat histories. Because records are fragmented, staff cannot reliably answer where a parcel is or who collected it.

Four role-specific questionnaires (29 responses) put different problems first: late or missing notification for 4 of 11 residents, and batch registration for 4 of 7 staff. The project builds a web system that records parcel locations, issues pickup codes, and audits every handover.

# 2. Process

The project spans eight weeks across five sprints: Sprint 0 and Sprint 1 one week each, then three two-week sprints. Every task has an identifier, owner and folder in `PLAN.md`; completion requires its artefact.

We used a hybrid incremental and plan-driven model: two-week sprints, a product backlog and retrospectives inside a fixed SRS/architecture baseline and change log. This fitted a fixed assessment calendar with moving requirements; waterfall would have frozen the wrong scope, while pure Scrum would have under-produced the artefact trail the rubric assesses. The cadence is in `team-charter.md` and the sprint minutes: a Wednesday checkpoint, a Sunday logbook deadline, non-author review before merge, and protected branches. A change not in `change-log.md` did not happen. Design held to schedule; requirements did not: documents were still changing in week 3, after coding began, and `RSK-01`'s no-buffer risk spilled into build. Figure 1 shows the cadence.

![Figure 1](figures/fig1-process.png)
*Figure 1. Hybrid process and sprint cadence.*

# 3. Requirements Engineering

Four role-specific questionnaires (29 responses) drove scope: batch registration became Must (4/7 staff), location recommendation was demoted (0/7), and delegated collection was excluded (0/11). Composite personas and journey maps grounded the findings. The SRS states 47 FRs and 14 NFRs with rationale, MoSCoW priority and a verification method; a three-respondent prototype walkthrough closed 14 findings, and every change carries a before/reason/after/impact record. The RTM maps all 46 Must requirements to a design artefact and a reserved test, but delivery is narrower: 32 Must FRs, of which 11 are implemented and tested, 6 are contract-only, and 15 are deferred or partial. The assessed increment is the staff intake-to-handover vertical slice.

# 4. System Modeling

Twelve PlantUML sources cover context, use case, interaction, class, activity and state views; each answers a different question and traces to the SRS, ERD or OpenAPI. The parcel state machine reduces seven statuses to three — `registered`, `shelved`, `collected` — because the others described courier stages outside the system boundary. Exceptions are a separate `open → processing → resolved` record, so a damage or loss case does not corrupt the parcel's physical state. The models are not decoration: tracing them exposed two contract defects (`operatorId`, missing `409`), both fixed. A final reconciliation removed a Courier actor that contradicted SRS 2.3 and marked deferred recommendation/notification flows as design options, not as-built.

# 5. Architectural and Database Design

Four ADRs record the architecture and rejected options. `ADR-002` fixes a layered monolith: Vue SPA, REST contract, Spring Boot controller/service/repository, PostgreSQL and Flyway. We rejected microservices because four developers had eight weeks and handover needs one transaction across parcel, location and audit. Figure 2 is the runtime view: Nginx serves the SPA and proxies `/api`; JWT and RBAC guard the boundary; services own transactions; an AOP audit aspect writes one row in the same transaction; row locks and unique constraints enforce one active parcel per location; optimistic locking guards parcel state. `ADR-006` records these concurrency and audit choices.

![Figure 2](figures/fig2-architecture.png)
*Figure 2. Runtime architecture and deployment of the delivered slice.*

# 6. Design and Implementation

Design and implementation share a contract-first boundary. The OpenAPI contract was frozen before frontend feature work, so Vue pages and Spring services could be built in parallel; six operations across five path templates remain contract-only. The frontend uses one Axios wrapper and semantic design tokens; the backend keeps state changes in services, uses Flyway for every schema change, and writes audit rows through one aspect. Login, intake, locations and pickup are working; ten routes remain placeholders.

# 7. Testing and Validation

Testing follows component, slice, integration, system and acceptance levels. Ninety backend tests include thirty-five Testcontainers tests in seven classes against PostgreSQL 16; the frontend adds sixty-eight. The post-merge run measures 88.8% line and 64.6% branch coverage, and JaCoCo reports but does not enforce a gate. Concurrency, idempotency, the role matrix, duplicate waybills and migrations are covered. The strongest defect came from tracing reachability, not a green test: handover tests inserted `shelved` directly, so they passed while the UI could not reach that state; `DEF-PARC-001/002` and `DEF-SEC-001` were fixed. System testing is thinner: three scripted API cases and three first-time-user observations with estimated times; no automated public-API E2E, performance test or 375 px check. We report that gap rather than treating component coverage as release evidence. Figure 3 traces FR-12.

![Figure 3](figures/fig3-traceability.png)
*Figure 3. FR-12 traceability from requirement to CI evidence.*

# 8. Software Evolution

Evolution is recorded, not remembered: 37 change records (22 implemented, 15 approved) carry before/reason/after/impact; six defects are closed with evidence; `v0.1.0` and `v0.2.0` are tagged. Classified by maintenance intent: corrective (`CR-034–036` reachability, `DEF-PARC-001/002`), adaptive (`CR-001` framework change, `CR-013` resident scope), perfective (`CR-033` idempotent handover, `CR-034` register+shelve) and preventive (`CR-012` single-sourcing, `CR-027` quality tooling). The strongest case is `CR-028` to `CR-029`: a proposed `PENDING` slot could not be represented by the schema, so the design became "a parcel may be registered without a location". Regression is CI on every pull request; the limitation is no post-`v0.2` release and no refactoring/reengineering case beyond formatting and reachability fixes.

# 9. Conclusion and Reflection

Two lessons would change the order of work: freeze requirements before design, and write the RTM with the requirements rather than reconstruct it. A public-API E2E test should exist before the slice is called complete. The project's strength is its decision trail; its weakness is scope.
