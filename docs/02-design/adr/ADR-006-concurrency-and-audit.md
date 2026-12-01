# ADR-006: Concurrency Control and Auditing

| Item | Detail |
|---|---|
| Status | Accepted |
| Date | 2026-11-29 |
| Owners | R6 Backend Lead, R1 project lead |
| Related | ADR-002, ERD.md, NFR-4, NFR-5, NFR-6, NFR-11, CR-007, CR-033, CR-034 |

## Context

The handover path changes four records at once: the pickup code becomes `used`,
the parcel becomes `collected`, the storage location becomes `available`, and a
handover plus an audit row are written. Two staff members can submit the same
code at the same moment, and two staff members can try to shelve different
parcels into the same location. A half-completed handover loses a parcel or
creates an unauditable second collection.

The system also has to answer "who did this?" from the authenticated session,
not from a client-supplied `operatorId`. The audit row must be in the same
transaction as the change it describes; otherwise a successful change can exist
without its evidence.

## Decision

Use four cooperating mechanisms rather than one "clever" lock.

### 1. One transaction boundary per business action

`PickupConfirmationService.confirm` is `@Transactional`. It locks the pickup
code, validates the parcel and shelf, then calls `HandoverMutationService`,
which applies the state changes and writes the handover. The audit aspect joins
the same transaction through a `TransactionTemplate`; the audit row, handover
row and state changes either all commit or all roll back.

Registration with a location follows the same rule: `ParcelRegistrationService`
calls `ParcelShelvingService` in one transaction, so a failed shelving rolls
back the parcel and the issued pickup code.

### 2. Row locks on the contended records

The repository methods used by the write paths take a `PESSIMISTIC_WRITE` lock:

- `PickupCodeRepository.findForUpdateByCode`
- `ParcelRepository.findForUpdateById`
- `LocationRepository.findForUpdateByIdAndCollectionPointId`

Shelving locks the parcel before the location, so two requests cannot both
observe the same location as `available`. The transaction is deliberately short:
validation that does not need a lock happens before it.

### 3. Database constraints as the final guard

Application checks are necessary but not sufficient; a second application
instance or a future code path can bypass them. The schema therefore enforces:

- `parcels.tracking_no` unique (duplicate waybill);
- `pickup_codes.code` unique (one code, one parcel);
- `pickup_codes.parcel_id` unique (one code per parcel);
- `handovers.pickup_code_id` unique (one handover per code);
- a partial unique index on `locations.parcel_id` where it is not null (one
  active parcel per location);
- check constraints that an occupied location has a parcel and an available or
  disabled location does not.

The integration tests deliberately attempt the violation against PostgreSQL,
not only against a mock.

### 4. Optimistic version on the parcel

`Parcel.expectedVersion` is a JPA `@Version` column. A stale update is rejected
instead of silently overwriting a newer state. Pessimistic locks cover the
short critical section; the version column covers the longer-lived "I read this
parcel earlier" case.

### 5. Audit as a cross-cutting concern

`@Audited` marks a public service method. `AuditLogAspect`:

- takes the actor from `SecurityContextHolder`, never from the request body;
- captures a sanitized before/after snapshot;
- masks phone numbers and redacts passwords, tokens and pickup codes;
- writes exactly one `audit_logs` row in the same transaction;
- records only successful returns, so a rolled-back call leaves no audit row.

The aspect is deliberately not applied to login, read-only endpoints or failed
calls: there is no authenticated actor or no state change to audit.

## Alternatives Considered

### Database triggers only

Rejected. A trigger can enforce the state transition, but it cannot reliably
see the authenticated principal, cannot apply the project's masking rules, and
would duplicate business rules in SQL. Triggers are a good second line of
defence, not the audit design.

### Application-level "check then write" without locks

Rejected. Two concurrent requests can both read `available` and both write
`occupied`; the check is not atomic. The same race exists for a repeated
handover. This was the class of bug that `CR-034` and the concurrency tests were
added to catch.

### Distributed lock / Redis lock

Rejected for this release. The system is a single service with one PostgreSQL
primary; a database row lock is simpler and already transactional. A Redis lock
would add a second consistency domain and a new failure mode for no current
benefit.

### Per-service manual audit calls

Rejected. Every new mutation would have to remember to write the audit row, and
the actor/masking logic would be copied. The aspect makes the rule structural:
if a mutation is sensitive, it is annotated once.

## Consequences

- The database is the final authority for one-code/one-handover and
  one-parcel/one-location; application code cannot silently weaken it.
- The audit trail and the business change commit together, so "no change
  without evidence" is enforceable.
- Integration tests must run against PostgreSQL, not only mocks. That is why
  Testcontainers is part of the backend job and why skipped Testcontainers tests
  fail CI.
- Row locks reduce throughput on the same parcel or location. At the expected
  volume (tens of parcels per day per point) this is the right trade-off.
- The aspect only intercepts public methods called through a Spring proxy. A
  private helper or a self-invocation is not audited; code review must catch it.
- Failed calls are not audited. That is a deliberate scope choice: the audit log
  records successful state changes, not every rejected request. Security
  logging for rejected requests is a separate concern.

## Verification

| Claim | Evidence |
|---|---|
| Repeat confirmation returns the recorded handover and writes no second row | `PickupHandoverIntegrationTest.repeatConfirmationReturnsTheSameHandoverWithoutWritingMoreRows` |
| Two concurrent confirmations write one handover and one audit row | `PickupHandoverIntegrationTest.concurrentConfirmationCreatesExactlyOneHandoverAndAuditEntry` |
| One location cannot hold two parcels under concurrency | `ParcelShelvingIntegrationTest.concurrentShelvingToTheSameLocationAllowsOnlyOneParcel` |
| One parcel cannot be shelved twice under concurrency | `ParcelShelvingIntegrationTest.concurrentShelvingOfTheSameParcelAllowsOnlyOneLocation` |
| Actor comes from the session and phone numbers are masked | `AuthSecurityIntegrationTest`, `AuditLogAspectTest`, `AuditPayloadSanitizerTest` |
| Failed shelving leaves no orphan pickup code | `ParcelShelvingIntegrationTest.rollingBackTheShelvingTransactionAlsoRemovesTheIssuedPickupCode` |

## Revision history

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-29 | First version, extracted from the implemented concurrency and audit design and the 2026-11 CI evidence | R1, for R6 review |
