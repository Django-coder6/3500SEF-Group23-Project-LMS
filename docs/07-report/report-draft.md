https://github.com/Django-coder6/3500SEF-Group23-Project-LMS

# Community Parcel Collection Point Management System
**COMP 3500SEF Group 23 | November 2026**

# 1. The Problem and the Context

Community collection points receive bulk parcels for local residents. Staff already use digital tools: among seven staff respondents, three use spreadsheets, two use existing software, and two use chat histories. Because records are fragmented, staff cannot reliably answer where a parcel is or who collected it.

Four role-specific questionnaires (29 responses) put different problems first: late or missing notification for 4 of 11 residents, and batch registration for 4 of 7 staff. The project builds a web system that records parcel locations, issues pickup codes, and audits every handover.

# 2. Process

The project spans eight weeks across five sprints: Sprint 0 and Sprint 1 one week each, then three two-week sprints. Every task has an identifier, owner and folder in `PLAN.md`; completion requires its artefact.

We used a hybrid incremental and plan-driven model: two-week sprints, a product backlog and retrospectives inside a fixed SRS/architecture baseline and change log. This fitted a fixed calendar with moving requirements: waterfall would freeze the wrong scope, pure Scrum would under-produce the artefact trail. `team-charter.md` sets a Wednesday checkpoint, Sunday logbook deadline, non-author review and protected branches; a change not in `change-log.md` did not happen. Design held; requirements did not: documents changed in week 3, after coding, and `RSK-01`'s no-buffer risk spilled into build. Figure 1 shows the cadence; Appendix D.1 records the sprint evidence.

![Figure 1](figures/fig1-process.png)
*Figure 1. Hybrid process and sprint cadence.*

# 3. Requirements Engineering

Four role-specific questionnaires (29 responses) drove scope: batch registration became Must (4/7 staff), location recommendation was demoted (0/7), delegated collection excluded (0/11). Personas and journey maps grounded the findings. The SRS states 47 FRs and 14 NFRs with rationale, MoSCoW priority and a verification method; FRs state services, while NFRs state quality constraints (Appendix A; Appendix B lists every Must FR). A three-respondent prototype walkthrough closed 14 findings, and every change carries a before/reason/after/impact record. The RTM maps all 46 Must requirements to a design artefact and a reserved test, but delivery is narrower: 32 Must FRs, of which 11 are implemented and tested, 6 are contract-only, and 15 are deferred or partial. The assessed increment is the staff intake-to-handover vertical slice.

# 4. System Modeling

Twelve PlantUML sources cover context, use case, interaction, class, activity and state views; each answers a different question and traces to the SRS, ERD or OpenAPI. The parcel state machine reduces seven statuses to three — `registered`, `shelved`, `collected` — because the others described courier stages outside the system boundary. Exceptions are a separate `open → processing → resolved` record, so a damage or loss case does not corrupt the parcel's physical state. The models are not decoration: tracing them exposed two contract defects (`operatorId`, missing `409`), both fixed. A final reconciliation removed a Courier actor that contradicted SRS 2.3 and marked deferred recommendation/notification flows as design options, not as-built.

# 5. Architectural and Database Design

Five ADRs (ADR-002 to ADR-006) record the architecture and alternatives. `ADR-002` fixes a layered monolith: Vue SPA, REST contract, Spring Boot controller/service/repository, PostgreSQL and Flyway. We rejected microservices because four developers had eight weeks and handover needs one transaction across parcel, location and audit. Figure 2 is the runtime view: Nginx serves the SPA and proxies `/api`; JWT/RBAC guard the boundary; services own transactions; an audit aspect writes one row in the same transaction; locks and constraints enforce one active parcel per location; optimistic locking guards parcel state. `ADR-006` records these concurrency and audit choices; Appendix D.2 records the ADRs and schema.

![Figure 2](figures/fig2-architecture.png)
*Figure 2. Runtime architecture and deployment of the delivered slice.*

# 6. Design and Implementation

Design and implementation share a contract-first boundary. An OpenAPI baseline was published before frontend work, so Vue and Spring could build in parallel; later changes were controlled through the change log. Six operations across five path templates remain contract-only. The frontend uses one Axios wrapper and semantic design tokens; the backend keeps state changes in services, uses Flyway for every schema change, and writes audit rows through one aspect. Login, intake, locations and pickup are working; ten routes remain placeholders. Appendix D.2 lists the API status.

# 7. Testing and Validation

Testing follows component, slice, integration, system and acceptance levels. Ninety backend tests include thirty-five Testcontainers tests in seven classes against PostgreSQL 16; the frontend adds sixty-eight. The post-merge run measures 88.8% line / 64.6% branch; JaCoCo reports but does not gate. Concurrency, idempotency, the role matrix, duplicate waybills and migrations are covered. The strongest defect came from tracing reachability, not a green test: handover tests inserted `shelved` directly, so they passed while the UI could not reach that state; `DEF-PARC-001/002` and `DEF-SEC-001` were fixed. System testing is thinner: three scripted API cases and three first-time-user observations with estimated times; no automated public-API E2E, performance or exhaustive 375 px check. We report that gap rather than treat component coverage as release evidence. Figure 3 traces FR-12; Appendix C lists all 14 NFRs; Appendix D.3 records the test evidence.

![Figure 3](figures/fig3-traceability.png)
*Figure 3. FR-12 traceability from requirement to CI evidence.*

# 8. Software Evolution

Evolution is recorded, not remembered: 39 change records (24 implemented, 15 approved) carry before/reason/after/impact; six defects are closed; `v0.1.0` and `v0.2.0` are tagged. Classified by maintenance intent: corrective (`CR-034–036` reachability, `DEF-PARC-001/002`), adaptive (`CR-001` framework change, `CR-013` resident scope), perfective (`CR-033` idempotent handover, `CR-034` register+shelve) and preventive (`CR-012` single-sourcing, `CR-027` quality tooling). The strongest case is `CR-028` → `CR-029`: a proposed `PENDING` slot could not be represented, so the design became “a parcel may be registered without a location”. Regression is CI on every pull request; the limitation is no post-`v0.2` release and no refactoring/reengineering case beyond formatting and reachability fixes. Appendix D.4 classifies the change records.

# 9. Conclusion and Reflection

Two lessons would change the order of work: freeze requirements before design, and write the RTM with the requirements rather than reconstruct it. A public-API E2E test should exist before the slice is called complete. The project's strength is its decision trail; its weakness is scope.

# Appendix A — How to read the requirements

*Supporting material. The 1,000-word limit applies to the report body; this appendix is excluded.*

## A.1 What is an FR and what is an NFR?

A **functional requirement (FR)** is a service the system must provide. It normally names an actor, an action and a result, and it is written as “the system shall …”. FR-12 is “a staff member registers one arriving parcel”; FR-17 is “a duplicate waybill is rejected”.

A **non-functional requirement (NFR)** is a constraint on how well the system provides those services: speed, reliability, security, usability or maintainability. NFR-4 is “the same pickup code cannot create two handovers”; NFR-10 is “the page works at 375 px”; NFR-3 is “every endpoint checks the caller’s role”.

Neither is a page, a screen, a database table or a test case. One FR can span several screens; one screen can serve several FRs. The counts in the report count **statements**, not features.

## A.2 Why 47 functional requirements?

47 is the sum of four role groups, not a wish list: 10 resident + 15 staff + 14 owner + 8 administrator = 47. Each role sees a different part of the same parcel lifecycle, and grouping by role kept every statement testable and assignable.

| Role | FR range | Total | Must | Other | What the role needs |
|---|---|---:|---:|---|---|
| Resident | FR-1–FR-10 | 10 | 8 | 2 deferred | sign in; own list/detail; status, location and code; notifications |
| Staff | FR-11–FR-25 | 15 | 11 | 2 Should + 2 Could | single/batch intake; duplicate; shelve; locations; pickup; handover; audit |
| Owner | FR-26–FR-39 | 14 | 7 | 7 Should | daily/overdue reports; compare points; staff; point filter; audit |
| Administrator | FR-40–FR-45, FR-47 + FR-46 data | 8 | 6 | 2 Should | users; points; RBAC; point id; global audit |
| **Total** |  | **47** | **32** | **15** |  |

MoSCoW explains the second column: **Must** is the product-baseline priority, **Should** is important but not release-blocking, **Could** is optional, and **Should not** is explicitly deferred. “Must” is a product-baseline decision, not a promise that all 32 ship in the eight-week increment. That distinction is why the report can say “46 Must requirements” and “11 Must FRs delivered” without contradicting itself. All 46 Must priorities are approved in SRS v0.13; R2 approved the 14 NFR priorities on 2026-11-29.

The 47 count is large because it covers four roles and the full parcel lifecycle, not because the team invented 47 screens. Many rows are deliberately small variants: list vs detail (FR-2/FR-3), status vs location (FR-4/FR-5), filtering by point vs comparing points (FR-28/FR-30), or owner vs administrator audit scope (FR-35/FR-47). Each variant is a separate testable statement. FR-46 is the one cross-cutting data requirement: it is counted in the 32 Must FRs but is not an administrator screen; it stays under the administrator group only to preserve the approved identifier.

## A.3 Why 14 non-functional requirements?

The 14 NFRs are five quality categories, not 14 features. Each is a binary or numeric target, so it can be marked verified, partial or open rather than argued about.

| Category | NFRs | Count | Examples |
|---|---|---:|---|
| Performance and responsiveness | NFR-1, NFR-2, NFR-9 | 3 | notice within one hour; journey within ten minutes; actionable errors |
| Reliability and data integrity | NFR-4, NFR-5, NFR-7 | 3 | idempotent handover; one parcel per location; single-use code |
| Security, privacy and audit | NFR-3, NFR-6, NFR-8, NFR-11 | 4 | role checks; operator from session; point separation; audit and masking |
| Usability and accessibility | NFR-10 | 1 | 375 px viewport |
| Maintainability and portability | NFR-12, NFR-13, NFR-14 | 3 | fee accuracy to the cent; green CI; one-command startup |
| **Total** |  | **14** |  |

The IDs are stable identifiers, not rank. The numbering is not sequential by category because the SRS preserves numbers already cited by the test plan and contract; renumbering would break the RTM, the test plan and the report. Read them by category, not by numeric order.

Using the lecture's product/organisational/external classification: NFR-1 to NFR-12 are product requirements; NFR-13 (green CI) and NFR-14 (one-command startup and versioned migrations) are organisational/implementation requirements; there are no external requirements because courier, payment and SMS integration are out of scope. The quality-attribute table above cuts across that classification rather than replacing it.

## A.4 The counts in one sentence

47 FR + 14 NFR = **61 requirements**. 32 approved Must FRs + 14 approved NFRs = **46 Must requirements**. Of the 32 Must FRs, **11 are implemented and tested, 6 are contract-only, and 15 are deferred or partial**. “Mapped” in the RTM means a reserved test ID, not an executed test. Appendix B lists the 32 Must FRs; Appendix C lists the 14 NFRs.

# Appendix B — The 32 Must FRs and their delivery status

| ID | Role | Requirement (short) | Final status |
|---|---|---|---|
| FR-1 | Resident | Sign in to the web application | Implemented / tested |
| FR-2 | Resident | See only their own parcels | Contract only |
| FR-3 | Resident | Open one of their own parcels | Contract only |
| FR-4 | Resident | See the parcel’s current status | Contract only |
| FR-5 | Resident | See the parcel’s storage location | Contract only |
| FR-6 | Resident | Receive an arrival notification | Not built |
| FR-7 | Resident | View their notifications | Not built |
| FR-8 | Resident | Retrieve their pickup code | Contract only |
| FR-11 | Staff | List parcels at their collection point | Contract only |
| FR-12 | Staff | Register one arriving parcel | Implemented / tested |
| FR-13 | Staff | View a parcel’s handling history | Not built |
| FR-14 | Staff | Record the storage location when shelving | Implemented / tested |
| FR-15 | Staff | See location availability | Implemented / tested |
| FR-16 | Staff | Select a storage location manually | Implemented / tested |
| FR-17 | Staff | Reject a duplicate waybill | Implemented / tested |
| FR-18 | Staff | Register a batch of 1–50 | Implemented / tested |
| FR-21 | Staff | Verify an active pickup code | Implemented / tested |
| FR-22 | Staff | Record the operator who confirmed the handover | Implemented / tested |
| FR-25 | Staff | Audit a confirmed handover | Implemented / tested |
| FR-26 | Owner | View a daily parcel summary | Not built |
| FR-27 | Owner | View parcels from owned points | Not built |
| FR-28 | Owner | Filter parcels by owned point | Not built |
| FR-29 | Owner | View an overdue report | Not built |
| FR-32 | Owner | List staff at owned points | Not built |
| FR-34 | Owner | Limit parcel queries to owned points | Partial |
| FR-35 | Owner | View audit logs for owned points | Not built |
| FR-40 | Administrator | List user accounts | Not built |
| FR-42 | Administrator | Disable a user account | Not built |
| FR-43 | Administrator | Create a collection point | Not built |
| FR-45 | Administrator | Enforce role-based access | Implemented / tested |
| FR-46 | Cross-cutting data | Record the collection point on scoped records | Partial |
| FR-47 | Administrator | View audit logs across all points | Not built |

**How to read the status.** “Implemented / tested” means code exists and at least one current test or browser observation covers it. “Contract only” means the OpenAPI operation exists but there is no controller mapping. “Partial” means only a schema-level or single-role part exists. FR-42 has a unit-level service operation but no admin endpoint or UI, so it is not counted as delivered. FR-46 is a cross-cutting data requirement, not an administrator screen; its “Partial” status means the schema and writes exist, while owner/admin point scoping is still missing.

The six contract-only operations are `GET /parcels`, `PATCH /parcels/{id}/status`, `GET /my-parcels`, `GET /my-parcels/{id}`, `GET /my-parcels/{id}/pickup-code` and `POST /locations/recommend`. Four serve the Must resident/staff read paths, one is superseded for shelving by `PATCH /parcels/{id}/location`, and one is the deferred recommendation (CR-023).

# Appendix C — The 14 NFRs and their verification status

| ID | Quality target | Status | Evidence or gap |
|---|---|---|---|
| NFR-1 | Arrival notice within one hour | Not verified | Notification is not implemented |
| NFR-2 | Resident collection journey within ten minutes | Not verified | Resident pages are not built |
| NFR-9 | Error message names what failed and what to do | Partial | API handler and `ErrorState` exist; not every path is audited |
| NFR-4 | One handover per pickup code under concurrency | Verified | Concurrent confirmation test |
| NFR-5 | One active parcel per storage location | Verified | Partial unique index and concurrency test |
| NFR-7 | Pickup code is single-use and time-limited | Verified | Verification tests for used and expired codes |
| NFR-3 | Every protected endpoint authorises server-side by role | Verified | Endpoint role matrix |
| NFR-6 | Operator comes from the session, not the request | Verified | Handover test; no `operatorId` field |
| NFR-8 | Collection-point data separation | Partial | Schema and staff queries; owner/admin join table missing |
| NFR-11 | Parcel, location and handover changes audited; phones masked | Verified | Audit aspect, masking and handover tests |
| NFR-10 | Usable at 375 px | Partial | Manual 375 × 812 registration and pickup checks passed with no observed horizontal overflow; no exhaustive all-page or cross-browser test |
| NFR-12 | Overdue fee accurate to the cent | Not verified | Fee engine is not implemented; 20-case recalculation is the planned check |
| NFR-13 | Test suite green on every `develop` merge | Partial | CI at evidence commit 43009104923 passed; historical every-merge compliance is supported by branch protection but not exhaustively re-audited |
| NFR-14 | One-command startup and versioned schema | Verified | Compose smoke test and Flyway migrations |

**Result:** 7 verified, 4 partial, 3 not verified. The three open NFRs (NFR-1, NFR-2, NFR-12) depend on features outside the delivered slice; NFR-8, NFR-9, NFR-10 and NFR-13 are partial. The report states this instead of claiming that a mapped test is a pass.

# Appendix D — Process, architecture, testing and evolution evidence

*Supporting material. This appendix is excluded from the 1,000-word body.*

## D.1 Process and sprint evidence

| Sprint | Weeks | Goal | Output |
|---|---|---|---|
| Sprint 0 | 1 | topic, repository, user research | `v0.0.1`; four questionnaires; team charter |
| Sprint 1 | 2 | requirements and design baseline | SRS, four ADRs, twelve UML sources, ERD |
| Sprint 2 | 3–4 | core vertical slice | intake → handover path; `v0.2.0`; first integration tests |
| Sprint 3 | 5–6 | progress review and P0 recovery | review pack; `CR-034–036`; QA evidence |
| Sprint 4 | 7–8 | test pass, report, presentation | 39 CRs; six defects closed; this report |

The plan uses one task ID, one owner and one folder per task (`PLAN.md`); the cadence is a Wednesday checkpoint, Sunday logbook deadline, non-author PR review and protected `main`/`develop` branches. Five CI jobs run on pull requests: commitlint, repository sanity, backend verify, frontend lint/test/build and a Compose smoke test. A red job blocks the merge.

## D.2 Models, architecture and implementation

Twelve PlantUML sources cover context, use case, interaction, class, activity and state views; the ERD has nine tables and eighteen foreign keys. Tracing the models against the contract exposed two defects (`operatorId` and a missing `409`), both fixed before the report.

| ADR | Decision | Reason |
|---|---|---|
| ADR-002 | Layered monolith | one transaction across parcel, location and audit; four developers in eight weeks |
| ADR-003 | Vue 3 SPA | parallel frontend work; one router and role guard |
| ADR-004 | Recommendation deferred | 0 of 7 staff asked for it; manual selection is the delivered path |
| ADR-005 | Spring Boot 3 / PostgreSQL | team familiarity; transactions, JPA and Flyway |
| ADR-006 | Row locks + constraints + audit aspect | idempotent handover and traceable state changes |

The OpenAPI contract has 15 operations; 9 are implemented and 6 remain contract-only across five path templates. Ten application routes are still placeholders. The backend keeps state changes in services, uses Flyway for every schema change, and writes audit rows in the same transaction through one aspect. Row locks, unique constraints and optimistic locking protect the handover and shelving invariants.

## D.3 Testing and quality evidence

| Level | Evidence | Result |
|---|---|---|
| Component / slice | 90 backend tests (JUnit 5, Mockito, MockMvc) | pass |
| Integration | 35 Testcontainers tests in seven classes against PostgreSQL 16 | pass |
| Frontend | 68 Vitest tests in 11 files | pass |
| System | three scripted API cases (register → shelve → verify → confirm; duplicate; used code) | pass |
| Acceptance | three first-time-user observations | pass; times estimated, not measured |
| CI | five jobs at run `43009104923` | green at the evidence commit; no exhaustive every-merge audit |
| Coverage | 88.8% line / 64.6% branch | reported; not a gate |
| Defects | six defects, including three P0 | closed with evidence |
| Gaps | no public-API E2E, performance test or exhaustive 375 px check; owner/admin scope, notification and fee engine not built | open |

The most important testing insight is the fixture blind spot: the old handover tests inserted `shelved` directly, so they passed while the UI could not reach that state. That is why the report separates component evidence from system evidence.

## D.4 Evolution and limitations

The change log has 39 records: 24 implemented, 15 approved, plus three rejected requests. By type they are 15 design, 9 requirement, 8 scope and 7 process records.

| Case | Maintenance intent | What changed |
|---|---|---|
| `CR-001` | Adaptive | Express/MySQL → Spring Boot/PostgreSQL |
| `CR-013` | Adaptive | resident read path added to the contract, not built |
| `CR-028` → `CR-029` | Corrective design | `PENDING` slot → parcel may be registered without a location |
| `CR-033` | Perfective | repeated handover returns the recorded result |
| `CR-034–036` | Corrective | P0 reachability: shelving, pickup code, Compose proxy, security matcher |
| `CR-038–039` | Preventive | Lecture 4 requirements compliance; NFR approval and FR-46 label |

Releases are tagged `v0.1.0` and `v0.2.0`; there is no post-`v0.2` release. Remaining gaps are the public-API E2E, performance and exhaustive 375 px checks, owner/admin collection-point scope, notifications and the fee engine. The report is a group artefact; individual contribution is recorded in the ten logbooks under `docs/06-logbook/`.
