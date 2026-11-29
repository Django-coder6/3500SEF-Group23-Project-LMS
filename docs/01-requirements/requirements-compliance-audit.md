# Requirements Compliance Audit — Lecture 4

| Item | Detail |
|---|---|
| Version | v1.0 |
| Date | 2026-11-29 |
| Auditor | R1 |
| Scope | SRS v0.12, FR-1–FR-47, NFR-1–NFR-14, Lecture 4 |
| Status | Findings addressed editorially; two decisions remain with R2 |

## 1. Verdict

The SRS is **broadly aligned** with Lecture 4's definitions and process, but it is **not a textbook-complete IEEE-style SRS**. Before this pass it had four kinds of mismatch:

1. ten Should requirements used `shall` instead of `should`;
2. FR-22 and FR-46 mixed design/data concerns into functional statements;
3. NFR-3, NFR-8, NFR-11 and NFR-12 described a mechanism or a test oracle rather than a measurable quality outcome;
4. the report called all 46 Must-priority items “Must requirements” although the 14 NFRs are still proposed.

The first, second and third are now corrected editorially in SRS v0.12. The fourth is corrected in the report. The SRS structure is still deliberately lighter than the full Lecture 4 template; section 1.8 now maps every lecture section to the artefact that holds it.

**Conclusion: not “fully compliant” in the textbook sense; compliant with a documented, defensible tailoring for an incremental course project, with two decisions for R2.**

## 2. Findings against Lecture 4

| # | Lecture 4 expectation | Finding in the SRS | Severity | Disposition |
|---|---|---|---|---|
| F1 | Use `shall` for mandatory and `should` for desirable requirements (slide 54) | Ten Should statements (FR-23, FR-24, FR-31, FR-33, FR-36, FR-37, FR-38, FR-39, FR-41, FR-44) used `shall`; FR-30 used `should`. The document's own 3.0 rule said the same thing, so it contradicted itself | High for writing quality | **Closed in v0.12:** the ten statements now use `should`; FR-30 already did. No priority changed |
| F2 | Requirements state what, design states how (slide 52) | FR-22 said the operator identity is “obtained from the authenticated session” — a design mechanism | Medium | **Closed in v0.12:** FR-22 now says “record … the staff operator who confirmed it”; NFR-6 keeps the session constraint |
| F3 | Functional requirements describe services; data requirements are a separate concern (slides 14, 68–69) | FR-46 was a data requirement (“associate each scoped record with a point id”) listed among administrator functions | Medium | **Mitigated:** FR-46 is now a record-and-reject data behaviour; SRS 1.8 states it is cross-cutting, not an admin screen. R2/R3 should decide whether it moves to a data-requirements section in a future revision |
| F4 | NFRs state measurable system properties, not test procedures (slides 19–26) | NFR-12 said the fee “agrees with an independent recalculation for every prepared case” — that is the test oracle, not the quality requirement | High for classification | **Closed in v0.12:** NFR-12 now requires the fee to be accurate to the cent; the 20-case recalculation remains the verification method |
| F5 | NFRs must be verifiable and unambiguous (slides 24–26, 72) | NFR-11 said “every sensitive operation” without defining the set | Medium | **Closed in v0.12:** the set is now “parcel, storage location or handover” state changes; user-account auditing remains future work with FR-40/FR-42 |
| F6 | NFRs should state the required property, not prescribe one implementation (slides 19–22) | NFR-8 said “by associating every scoped record with an identifier” — a mechanism | Medium | **Closed in v0.12:** NFR-8 now states the outcome (no cross-point read/write); FR-46 records the identifier |
| F7 | NFRs are product, organisational or external (slide 22) | The SRS grouped by quality attribute (performance, reliability, security, usability, maintainability) but never mapped to the lecture's three types | Medium | **Mitigated:** SRS 4.0 and Appendix A.3 state that NFR-1–12 are product, NFR-13/14 organisational/implementation, and there are no external requirements. The quality-attribute grouping is retained because it is more useful for verification |
| F8 | A requirements document has preface, introduction, glossary, user requirements, architecture, system requirements, models, evolution, appendices and index (slides 68–69) | The SRS has Chapters 1–4 only; architecture, models, evolution and detailed interfaces live in linked artefacts | Medium | **Mitigated, not removed:** SRS 1.8 maps every section to its artefact. This is deliberate lightweight tailoring, not a claim of full IEEE structure. If the lecturer requires the full template in one document, the linked artefacts must be appended |
| F9 | A requirement's priority must be unambiguous | The report said “46 Must requirements”, but SRS labels the 14 NFRs `Must (proposed)`; only the 32 FR Musts are approved | High for accuracy | **Closed in the report:** now “32 approved Must FRs + 14 Must-priority NFRs (proposed)”; Appendix A.4 explains it. R2 still has to approve the NFR priorities |
| F10 | A security NFR may generate functional requirements (slide 21) | FR-45 (role-based access) and NFR-3 (endpoint authorisation) overlapped almost word for word | Low–medium | **Mitigated:** FR-45 remains the functional access-control service; NFR-3 now requires **server-side** enforcement on every protected endpoint and explicitly rejects a UI-only control |
| F11 | NFR targets and sources must be stated accurately (slides 23–26) | SRS 4.0 said “seven of the fourteen” targets came from the survey but listed eleven IDs; the “other seven” therefore could not be right | Medium for numerical accuracy | **Closed in v0.12:** the survey-derived targets are six (NFR-1, NFR-2, NFR-3, NFR-8, NFR-10, NFR-11); the other eight are explicitly listed with their sources |

## 3. What already matches Lecture 4

| Lecture 4 topic | Evidence in the project |
|---|---|
| Functional requirements as services/reactions/behaviour | FR-1–FR-47 use “the system shall/should/could …” and name an actor, action and result |
| Non-functional requirements as constraints/properties | NFR-1–NFR-14 cover performance, reliability, security, usability and maintainability, with targets |
| Goals vs requirements | SRS 1.4 has goals G1–G6; the FR/NFR tables turn them into testable statements |
| Requirements imprecision | Most FRs are specific; FR-18's multi-row behaviour has a dedicated acceptance-criteria section (3.7) |
| Completeness and consistency | The project does not claim theoretical completeness; the RTM and change log record gaps and corrections |
| Elicitation | Four role questionnaires, personas, journey maps and prototype confirmation |
| Specification | Natural language plus tables, use cases, sequence/activity/state models |
| Validation | Requirements walkthrough, three-respondent prototype confirmation, RTM/test mapping |
| Change management | 38 CRs with before/reason/after/impact, including rejected requests |
| Rationale and traceability | Every FR row has rationale, source, priority and verification method; the RTM maps requirements to design/code/test |

## 4. Deliberate tailoring (state it, do not hide it)

- The SRS is **lightweight and linked**. Lecture 4 itself says requirements-document detail varies with the system and process (slide 67). For an eight-week incremental project, duplicating the architecture, UML and change log inside the SRS would create four copies that drift.
- The **user requirements definition** is the personas, survey results and journey maps; the SRS is the **system requirements specification**. SRS 1.8 says this explicitly.
- There are **no external requirements** in the lecture's sense because courier, payment and SMS integration are outside the system boundary. This is a scope decision, not an omission.
- The **quality-attribute grouping** of NFRs is retained because it is easier to verify; the lecture's product/organisational/external mapping is stated alongside it.

## 5. Two decisions still owned by R2

1. **NFR priorities.** The 14 NFRs are still `Must (proposed)`. Either R2 approves them (then the report can say “46 approved Must requirements”) or they stay proposed (then the report must keep “32 approved FR Musts + 14 proposed NFRs”). Do not quietly upgrade the label.
2. **FR-46 placement.** It is a cross-cutting data requirement, not an administrator service. It can stay where it is with the SRS 1.8 note, or move to a future data-requirements section. Moving it changes the role counts and the 32-FR baseline, so it needs a CR and an RTM update.

## 6. How to answer the professor in one minute

> “FR means a service the system must provide; NFR means a constraint on how well it provides it. We have 47 FRs because they are 10 resident + 15 staff + 14 owner + 8 administrator statements, not 47 screens. We have 14 NFRs because they are five quality categories, not 14 features. The 32 FR Musts are approved; the 14 NFRs are still Must-priority proposals. Of the 32 Must FRs, 11 are implemented and tested, 6 are contract-only, and 15 are deferred or partial. The SRS is deliberately lightweight: architecture, models and evolution are linked artefacts, mapped in SRS section 1.8.”

## 7. References

- Lecture 4, slides 6, 14–26, 52–55, 68–75 (PDF pages 6, 14–26, 52–55, 68–75).
- `docs/01-requirements/specification/SRS.md` v0.12.
- `docs/04-testing/test-plan.md`.
- `docs/05-management/change-log.md` CR-038.

## Revision history

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-29 | First audit against Lecture 4; records the ten modal fixes, FR-22/FR-46 reframing, NFR-3/8/11/12 reframing, the document map and the two open R2 decisions | R1 |
