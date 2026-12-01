# Scope and Delivery Reconciliation

| Item | Detail |
|---|---|
| Purpose | Reconcile the SRS Must baseline with what the repository actually implements |
| Code baseline | `develop` `3321f04` (2026-11-20) |
| SRS baseline | SRS v0.13: 32 approved Must FRs and 14 approved NFRs |
| Owner | R1, for R2/R8 review |
| Status | Final-report supporting evidence, 2026-11-29 |

This is the table the report refers to. It exists because "mapped in the RTM"
is not the same claim as "implemented and tested". The report must not imply
that all 32 Must FRs are delivered.

## 1. Why the increment is a vertical slice

The team chose one end-to-end staff journey as the assessed increment:

```text
login -> register a parcel -> shelve it and issue a pickup code
      -> verify the code -> confirm handover -> audit the handover
```

This slice crosses authentication, authorisation, validation, persistence,
transaction boundaries, concurrency control, audit and the UI. It is small
enough to finish and deep enough to demonstrate the software-engineering
decisions the report discusses. The remaining Must FRs are specified and
traceable, but most are not built. That is a scope decision, not a claim of
completion.

## 2. Summary

| Category | Count | Meaning |
|---|---:|---|
| Must FRs in SRS v0.13 | 32 | The approved product baseline |
| Implemented / tested | 11 | Code exists and at least one current test or browser verification covers it |
| Contract-only | 6 | OpenAPI operation exists, no controller mapping; four serve Must read paths, one is the superseded status path, one is deferred |
| Partial | 2 | FR-34 and FR-46: only a schema-level or single-role part exists |
| Not built | 13 | No controller or UI |
| **Total** | **32** | 11 + 6 + 2 + 13 = 32 |

The 11 implemented FRs are FR-1, FR-12, FR-14, FR-15, FR-16, FR-17, FR-18,
FR-21, FR-22, FR-25 and FR-45. The RTM previously marked only seven as
`implemented`; FR-15, FR-16, FR-17 and FR-18 were reconciled on 2026-11-29.

## 3. Must FR reconciliation

| FR | Short requirement | Final status | Evidence |
|---|---|---|---|
| FR-1 | Resident signs in | Implemented / tested | `AuthServiceTest`, `AuthSecurityIntegrationTest`, `login-view.spec.js` |
| FR-2 | Resident sees only own parcels | Contract-only | `GET /my-parcels` in OpenAPI; no controller |
| FR-3 | Resident opens own parcel detail | Contract-only | `GET /my-parcels/{id}`; no controller |
| FR-4 | Resident sees current parcel status | Contract-only | Depends on FR-2/FR-3; no resident page |
| FR-5 | Resident sees storage location | Contract-only | Depends on FR-3; no resident page |
| FR-6 | Arrival notification on shelving | Not built | No Notification entity or endpoint |
| FR-7 | Resident views notifications | Not built | No notification route or page |
| FR-8 | Resident retrieves pickup code | Contract-only | `GET /my-parcels/{id}/pickup-code`; no controller |
| FR-11 | Staff list parcels at their point | Contract-only | `GET /parcels`; no controller; `/parcels` page placeholder |
| FR-12 | Register one parcel | Implemented / tested | `ParcelRegistrationIntegrationTest` (6 tests), `parcel-create.spec.js` |
| FR-13 | Staff view handling history | Not built | Audit rows exist; no history endpoint or detail page |
| FR-14 | Record storage location when shelving | Implemented / tested | `ParcelRegistrationIntegrationTest.registersAndShelvesWithPickupCodeInOneRequest` |
| FR-15 | Display location availability | Implemented / tested | `LocationManagementIntegrationTest`, `location-board.spec.js` |
| FR-16 | Staff manually select a location | Implemented / tested | Manual selection in `ParcelCreateView`; `ParcelShelvingIntegrationTest` |
| FR-17 | Reject duplicate waybill | Implemented / tested | `ParcelRegistrationIntegrationTest.databaseUniqueConstraintRejectsADuplicateTrackingNo` |
| FR-18 | Register a batch of 1-50 | Implemented / tested | `ParcelBatchServiceTest`, `ParcelRegistrationIntegrationTest` batch cases, `parcel-create.spec.js` |
| FR-21 | Verify active pickup code | Implemented / tested | `PickupVerificationServiceTest`, `PickupHandoverIntegrationTest` |
| FR-22 | Record handover with the operator who confirmed it | Implemented / tested | `PickupHandoverIntegrationTest.confirmationUpdatesTheShelfSafelyAndWritesOneMaskedAuditEntry` |
| FR-25 | Audit one handover | Implemented / tested | `PickupHandoverIntegrationTest.repeatConfirmation...`, `AuditLogPersistenceIntegrationTest` |
| FR-26 | Owner daily summary | Not built | `/dashboard` placeholder; no report endpoint |
| FR-27 | Owner views parcels | Not built | `GET /parcels` missing; owner scoping missing |
| FR-28 | Owner filters by point | Not built | No `collectionPointId` query field |
| FR-29 | Owner overdue report | Not built | `/reports` placeholder; no endpoint |
| FR-32 | Owner lists staff | Not built | No owner/staff join table or endpoint |
| FR-34 | Owner query limited to managed points | Not built / partial | `collectionPointId` exists; no owner scope check |
| FR-35 | Owner audit log for managed points | Not built | `/audit` placeholder; no query endpoint |
| FR-40 | Admin lists accounts | Not built | `/users` placeholder; no endpoint |
| FR-42 | Admin disables account | Not built | `UserService` has a unit-level operation; no admin endpoint/UI |
| FR-43 | Admin creates collection point | Not built | Table exists; no endpoint/UI |
| FR-45 | Role-based access control | Implemented / tested | `AuthSecurityIntegrationTest` complete role matrix |
| FR-46 | Record the collection point on scoped records | Partial | `collection_point_id` on five tables; owner/admin join table missing |
| FR-47 | Admin audit across all points | Not built | No query endpoint; `/audit` placeholder |

## 4. NFR reconciliation

| NFR | Target | Status | Evidence / gap |
|---|---|---|---|
| NFR-1 | Arrival notice within 1 hour | Not verified | No notification implementation |
| NFR-2 | Resident journey within 10 minutes | Not verified | Resident pages not built |
| NFR-3 | Every endpoint authorised by role | Verified | `AuthSecurityIntegrationTest` endpoint matrix |
| NFR-4 | Idempotent handover | Verified | `PickupHandoverIntegrationTest.concurrentConfirmationCreatesExactlyOneHandoverAndAuditEntry` |
| NFR-5 | One active parcel per location | Verified | DB partial unique index; `ParcelShelvingIntegrationTest` concurrency cases |
| NFR-6 | Operator from session | Verified | `PickupHandoverIntegrationTest`; `openapi.yaml` has no `operatorId` field |
| NFR-7 | Pickup code single use / expiring | Verified | `PickupVerificationServiceTest`, `PickupHandoverIntegrationTest` |
| NFR-8 | Collection-point data separation | Partial | Schema and staff queries; owner/admin scoping incomplete |
| NFR-9 | Actionable error messages | Partial | `ApiExceptionHandler` + `ErrorState`; not every error path audited |
| NFR-10 | Usable at 375 px | Partial | Manual 375 × 812 registration/pickup checks, no observed horizontal overflow; no exhaustive all-page/cross-browser test |
| NFR-11 | Audit parcel/location/handover changes and mask phones | Verified | `AuditLogAspectTest`, `AuditPayloadSanitizerTest`, handover integration test |
| NFR-12 | Overdue fee accurate to the cent | Not verified | Fee engine not implemented |
| NFR-13 | Tests green on every develop merge | Partial | CI at evidence commit `43009104923`; historical every-merge compliance supported by branch protection, not exhaustively re-audited |
| NFR-14 | One-command startup / versioned schema | Verified | `docker-smoke`; `V1`-`V4` Flyway migrations |

Summary: **7 verified, 4 partial, 3 not verified** out of 14 NFRs.

## 5. The six contract-only operations

The OpenAPI file has 15 operations; the application exposes 9 controller
operations (including `/health` and `/auth/login`). The six contract-only
operations are:

| Operation | Related FR | Note |
|---|---|---|
| `GET /parcels` | FR-11, FR-27, FR-28, FR-34 | Staff/owner parcel list |
| `PATCH /parcels/{id}/status` | FR-4, FR-16 | Superseded for shelving by `PATCH /parcels/{id}/location` |
| `GET /my-parcels` | FR-2, FR-4 | Resident list |
| `GET /my-parcels/{id}` | FR-3, FR-5 | Resident detail |
| `GET /my-parcels/{id}/pickup-code` | FR-8 | Resident code retrieval |
| `POST /locations/recommend` | FR-19, FR-20 | Deferred under CR-023 |

Saying "six operations across six path templates" is the precise version:
`/parcels/{id}/status` and `/parcels/{id}/location` are separate operations,
and the resident list/detail are two operations on two templates.

## 6. What the report should claim

Use this sentence or its equivalent:

> Thirty-two Must FRs were specified; eleven are implemented and tested, six
> are contract-only, and fifteen are deferred or partial. The assessed
> increment is the staff intake-to-handover vertical slice.

Do not write "all Must requirements are implemented". Do not write "the system
is complete". The honest scope statement is stronger than a claim a reviewer
can disprove in one minute.
