# Test Plan

## COMP 3500SEF Group 23

### Community Parcel Collection Point Management System

| Item | Detail |
|---|---|
| Task | T-50-19 |
| Owner | R8 |
| Version | v0.11 |
| Status | Active, final reporting baseline |

## 1. Purpose and scope

This plan describes how the system will be tested, at which levels, and what
counts as evidence that a requirement has been met.

The plan follows the three levels used in the course material: component
testing, system testing, and customer or acceptance testing. Integration
testing sits between the first two, because the intake to handover path crosses
several components.

### 1.1 In scope

All must-have and should-have functional requirements, and the measurable
targets in the non-functional requirements.

### 1.2 Out of scope

Hardware behaviour, because the system controls no hardware. Courier platform
integration and payment, because both are outside the system boundary.

## 2. Test levels

| Level | What it covers | Tool | Owner | Evidence |
|---|---|---|---|---|
| Component | One class or one service method in isolation, with dependencies mocked | JUnit 5, Mockito | The developer who wrote it | `backend/src/test/java/` |
| Slice | One controller with its request and response mapping, without a running server | MockMvc | The developer, reviewed by R8 | `backend/src/test/java/` |
| Integration | Several components together, against a real PostgreSQL instance | JUnit 5 with Testcontainers or a Docker database | R8 | `docs/04-testing/reports/` |
| System | A complete business flow through the running application | Manual scripted cases; an automated Playwright E2E is not yet wired | R8 | `docs/04-testing/test-cases/` |
| Performance | Response time and throughput targets under load | A load tool against the deployed build | R8 | `docs/04-testing/reports/` |
| Acceptance | A person who has not used the system completes a task unaided | Manual, observed and timed | R8 | `docs/04-testing/reports/` |

## 3. Coverage targets

These come from the non-functional requirements. They are targets, not
aspirations: the build reports them, and a shortfall is recorded as a defect.

**Coverage measurement (post-merge).** On `develop` `b336754`, CI run
`41977146617` measured **88.78%** line coverage (807 of 909 lines) and **64.64%**
branch coverage (170 of 263 branches). The run included 90 backend tests with
0 skipped, 35 Testcontainers tests in seven classes, and the new concurrency
cases in `ParcelShelvingIntegrationTest`. The POM generates a JaCoCo report but
does **not** run `jacoco:check`, so 60% is a target, not an enforced gate. Full
results are in `reports/Coverage-Report3.md`.

| Area | Target | Current Status |
|---|---|---|
| Line coverage overall | At least 60 per cent | **88.78%** (post-merge, `b336754`) |
| Branch coverage overall | (Not originally specified) | **64.64%** (post-merge, `b336754`) |
| Handover service | At least 80 per cent | Implemented; covered by `PickupHandoverIntegrationTest` |
| Storage location recommender | At least 80 per cent | Deferred under `CR-023` |
| Overdue fee engine | At least 80 per cent | Not yet implemented |
| Must-have requirements with at least one test case | 100 per cent | In progress |
| Checkstyle errors | Zero | Pass |

## 4. What must be tested in every case

Every test case records the following, so that a result can be reproduced:

| Field | Meaning |
|---|---|
| Case ID | `TC-<MODULE>-nnn`, for example `TC-PICK-007` |
| Requirement | The FR or NFR identifier it verifies |
| Level | Component, slice, integration, system, performance or acceptance |
| Preconditions | The state the system must be in before the steps |
| Steps | Numbered actions |
| Test data | The exact values used |
| Expected result | What the system must do |
| Actual result | What it did |
| Verdict | Pass or fail |
| Defect | The defect ID if it failed |
| Executed by | Who ran it |
| Date | When it ran |

## 5. Test scope dimensions

Testing is organised around five dimensions. This framing comes from the review
of a previous cohort's project and is used here because it covers more than a
list of features would.

| # | Dimension | What it means here |
|---|---|---|
| 1 | Correctness of functional modules | Each module does what its requirement says |
| 2 | Completeness of functional workflows | A whole flow completes, not just each step in isolation |
| 3 | Accuracy of input and output | Values in equal values out, including formatting and rounding of fees |
| 4 | Handling of abnormal input | Missing fields, wrong types, duplicate waybill numbers, expired pickup codes |
| 5 | Implementation of business rules | The recommender, the retention period and the overdue fee follow the stated rules |

## 6. High priority test areas

These are the areas where a defect would damage the demonstration or a
requirement target. They are tested first and re-tested after every change.

| Area | Why it is high priority | Requirement |
|---|---|---|
| Handover idempotency under concurrency | A double handover loses a parcel and cannot be undone | NFR-4 |
| One storage location cannot hold two parcels | Enforced by a database constraint, so the test must attempt the violation | NFR-5 |
| Overdue fee calculation | Must agree with an independent recalculation for at least 20 prepared cases | FR-39, NFR-12 |
| Pickup code single use and expiry | Replay of a used code would allow a second handover | NFR-7 |
| Duplicate waybill rejection | Two records for one parcel cause a dispute that cannot be settled | FR-17 |
| Notification delay | The resident requirement states notice within one hour | FR-6, NFR-1 |
| Mobile viewport usability | 9 of 11 residents use a phone | NFR-10 |

## 7. Defect management

| Severity | Meaning | Response |
|---|---|---|
| P0 | The system cannot be demonstrated, or data is corrupted | Fixed before any other work, same day |
| P1 | A must-have requirement does not work | Fixed within the sprint |
| P2 | A should-have requirement does not work, or the workaround is awkward | Scheduled into the next sprint |
| P3 | Cosmetic or a minor inconvenience | Recorded, fixed if time allows |

A defect is closed only when a test case that failed now passes, and the test
case is referenced in the closing comment.

## 8. Entry and exit criteria

### Entry to system testing

- The build compiles and the continuous integration pipeline is green.
- All must-have features for the sprint are present.
- Component and slice tests pass.
- The test data set is loaded.

### Exit from system testing, before the progress review

- Every must-have requirement has at least one test case, and all pass.
- No P0 or P1 defect is open.
- The concurrency test for handover passes.
- The performance targets have been measured and recorded, whether met or not.

## 9. Test environment

| Item | Value |
|---|---|
| Backend | Java 17, Spring Boot 3.3, built with the Maven wrapper |
| Database | PostgreSQL 16, populated from the Flyway migration and the seed script |
| Frontend | Vue 3 build served by the development server |
| Environment | Docker Compose, so the same environment is reproducible on any machine |
| Browsers | Current Chrome, Edge and Firefox, plus a 375 px viewport |
| Test data | Generated. No real personal data is used |

## 10. Schedule

| Sprint | Testing activity |
|---|---|
| Sprint 1 | This plan. Test case templates prepared. No execution yet |
| Sprint 2 | Component and slice tests with each module. First integration pass on the intake to handover path |
| Sprint 3 | Second integration pass. Test cases for notifications, exceptions and stocktake. Overdue fee cases |
| Sprint 4 | Full system testing across the five dimensions, performance, security and acceptance testing. Test report |

**Status at the 2026-12-01 baseline:** three scripted system cases and three acceptance observations are recorded in `reports/`. Manual 375 × 812 registration and pickup checks exist in `evidence/W05-R4/` with no observed horizontal overflow. An automated public-API E2E, a performance test, a cross-browser pass and an exhaustive all-page 375 px check remain open; the report states this limitation rather than treating component coverage as release evidence.

## 11. Reporting

Progress is reported in `docs/04-testing/reports/`, in three forms:

1. A defect list, updated continuously, with severity and status.

2. A coverage report. JaCoCo is bound to `verify` and writes `jacoco.xml` and an HTML rendering
   to `backend/target/site/jacoco/`, which the `backend` CI job uploads as the `jacoco-report`
   artefact. The post-merge run `41977146617` on `b336754` measured **88.78% line** and
   **64.64% branch** coverage with 90 tests and 0 skipped. The 60% target is not a CI gate because
   the POM has no `jacoco:check`; the detailed breakdown is in
   `docs/04-testing/reports/Coverage-Report3.md`.

3. A test report at the end of Sprint 4, containing the results, the defects
   found and closed, the coverage figures, and an insight and recommendation
   entry for each significant finding.

  - Raw Surefire reports (XML and text): 'backend/target/surefire-reports/'
  - HTML summary: 'backend/target/site/surefire-report.html'
  - CI artifact (published every build): ‘surefire-reports’
  - Raw report reviewers: R8 and the owning developer

- Sprint 4 consolidated report: ‘docs/04-testing/reports/’
- Sprint 4 report readers: the team and the progress reviewer

## Revision history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | Week 2 | Initial draft from the plan and the survey findings | R8 |
| v0.2 | Week 2 | Section 11 states where each report is generated, the format (Surefire XML and text, plus an HTML summary), the CI artefact name, and who reads each one | R8 |
| v0.3 | Week 3 | Status changed from draft to active. The SRS is frozen for Sprint 2, so the condition this document was waiting on is met; the remaining work is the Sprint 2 test cases, not the plan itself | R1 |
| v0.4 | Week 4 | Corrected the coverage-report paragraph in section 11. It still said the report was "not yet produced" and that no JaCoCo plugin was bound to `verify`, while section 3 already recorded the opposite: JaCoCo is bound to `verify` and the `backend` job uploads the `jacoco-report` artefact. The 60 per cent target is still unmeasured against a figure, and that is now the only claim the document makes about coverage | R8 |
| v0.5 | Week 4 | Replaced the "unmeasured" status in sections 3 and 11 with the first measured coverage figures (87.75% line, 62% branch), confirming the 60 per cent target is met. Added a note that the current small denominator (400 lines) will change when core modules are implemented. | R8 |
| v0.6 | Week 4 | Updated the coverage figures in sections 3 and 11 to reflect the inclusion of the `parcel` module (#250). Total denominator increased to 547 lines, overall line coverage adjusted to 85.92%. | R8 |
| v0.7 | Week 5 | Corrected the coverage claim: the 85.92/87.14 figures are historical and exclude pickup; the POM has no `jacoco:check`, so 60% is a target rather than a gate. Marked handover and location as implemented with coverage pending. | R1 |
| v0.8 | Week 5 | Recorded the post-merge run `41658317363`: 87 tests, 0 skipped, 88.78% line and 64.64% branch coverage; added `Coverage-Report2.md`. | R1 |
| v0.9 | Week 5 | Recorded the 90-test run `41977146617` on `b336754`: 35 Testcontainers tests in seven classes, coverage unchanged at 88.78% line / 64.64% branch; added `Coverage-Report3.md`. | R1 |
| v0.10 | 2026-11-29 | Corrected the System-test tool column: Playwright is not wired, so the evidence is manual scripted cases. Added the final status of the incomplete system/performance/375 px checks and pointed the report at the limitation. | R1 |
| v0.11 | 2026-12-01 | Recorded the manual 375 × 812 registration/pickup evidence in `evidence/W05-R4/`; narrowed the open gap to an exhaustive all-page/cross-browser check. NFR-10 and NFR-13 are now reported as partial, not verified. | R1 |
