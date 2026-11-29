# Software Requirements Specification (SRS)

## Community Parcel Collection Point Management System

| Item | Detail |
|---|---|
| Document ID | SRS |
| Task | T-10-05, T-10-06, T-10-07 |
| Version | v0.13 (Chapters 1 to 4) |
| Author | R2 |
| Status | Approved — product requirements baseline |
| Related documents | [personas.md](../elicitation/Personas.md), [user-journey-maps.md](../elicitation/user-journey-maps.md) |

## Table of Contents

- [1. Introduction](#1-introduction)
- [2. Overall Description](#2-overall-description)
- [3. Functional Requirements](#3-functional-requirements)
- [4. Non-Functional Requirements](#4-non-functional-requirements)
---

## 1. Introduction

### 1.1 Purpose

This document specifies the software requirements for the Community Parcel Collection Point Management System. It is intended for the project team, the course instructor, and future testers. Chapters 1 and 2 define the background, problem, goals, scope, and overall context. Later chapters (functional requirements, non-functional requirements, and so on) will be added in later weeks.

### 1.2 Background

Online shopping has made parcel delivery a daily activity in residential communities. Couriers often deliver parcels in bulk to a nearby **collection point** (for example, a convenience store or a community service room), where staff keep the parcels until residents pick them up. Requirements were elicited through four questionnaires, one per user role; the elicitation method and its limits are recorded in `docs/01-requirements/elicitation/survey-results.md`.

Many small collection points still rely on manual registration, paper notebooks, and informal communication. As parcel volume grows, this causes errors, delays, and disputes.

### 1.3 Problem Statement

| # | Problem | Affected role |
|---|---|---|
| P1 | Residents do not receive timely or clear notification of arrival and cannot tell where their parcel is. | Resident |
| P2 | Queues and long waits at the collection point during peak hours. | Resident, Staff |
| P3 | Manual registration and shelving of large batches is slow and error-prone. | Staff |
| P4 | Searching for a parcel on crowded shelves wastes time. | Staff, Resident |
| P5 | Wrong-person handovers and unprovable lost-parcel claims, because there is no reliable handling record. | All roles |
| P6 | The owner has no real-time statistics on volume, overdue parcels, or staff activity. | Owner |

### 1.4 Goals

| ID | Goal |
|---|---|
| G1 | Give residents timely visibility of their parcels, including status, storage location, and pickup code. |
| G2 | Reduce the time staff need for **shelving** and **handover** compared with the manual process. |
| G3 | Keep an accurate, traceable record of every parcel from arrival to handover. |
| G4 | Provide the owner with simple statistics and overdue-parcel monitoring. |
| G5 | Provide role-based access so each user only sees what they need. |
| G6 | Deliver a usable web system within the eight-week project schedule (week 1 to week 8). |

> Quantified targets (for example, handover time and notification delay) are derived from the questionnaire and recorded in `survey-results.md` section 7; they are specified in the non-functional requirements chapter.

### 1.5 Scope

#### 1.5.1 Important clarification

> **This system is a pure-software web system and does not involve any hardware device control.**

#### 1.5.2 In Scope

| ID | Item |
|---|---|
| IS-1 | User registration, login, and role-based access control for four roles. |
| IS-2 | Registration of incoming parcels (single and batch) at a collection point. |
| IS-3 | **Shelving** workflow: assigning each parcel to a **storage location** and recording it. |
| IS-4 | Management of storage locations (create, edit, disable). |
| IS-5 | Notification to residents when a parcel is shelved (in-system notification). |
| IS-6 | Parcel query and status tracking for residents and staff. |
| IS-7 | **Handover** workflow: verifying a pickup code or identity and confirming handover. |
| IS-8 | Handling of exceptions: overdue, damaged, wrong-recipient, refused or lost parcels. |
| IS-9 | Operation log for every parcel and staff action. |
| IS-10 | Statistics and overdue-parcel reports for owners. |
| IS-11 | Collection point and staff account management. |
| IS-12 | System administration (users, collection points, basic configuration). |

#### 1.5.3 Out of Scope

| ID | Item | Reason |
|---|---|---|
| OS-1 | Control of any hardware device, including scanners, printers, door access, or any other physical equipment. | The system is software only. |
| OS-2 | Courier and logistics functions such as route planning, dispatching, and delivery tracking before arrival at the collection point. | Handled by courier companies. |
| OS-3 | Online payment and settlement of handling fees through the system. Overdue fee *calculation* is in scope (see the retention period and overdue fee definitions in the glossary); taking payment is not. | Beyond the course timeline. |
| OS-4 | Native mobile apps for iOS or Android. | The system is a web application only (responsive browser access). |
| OS-5 | Integration with real third-party courier or e-commerce systems. | Only simulated or manually entered data is used. |
| OS-6 | Real SMS or telecom gateway integration. | Notifications are in-system only in this version. |
| OS-7 | Advanced analytics and AI-based forecasting. The storage location *suggestion* remains in scope as a deterministic rule set that staff may ignore; it is not predictive and never applied automatically. | Beyond the course timeline. |

### 1.6 Definitions, Acronyms, and Terminology

The following project terms must be used consistently in all documents and code.

| Term | Definition |
|---|---|
| Collection point | A physical place where parcels are received, kept, and handed over to residents. |
| Storage location | A specific shelf position at a collection point where a parcel is placed. |
| Shelving | The process of receiving a parcel, registering it, and placing it at a storage location. |
| Handover | The process of confirming that a parcel has been delivered to the correct resident. |
| Parcel | An item sent to a resident that is held at a collection point. |
| Pickup code | A code given to the resident, used to verify the handover. |
| SRS | Software Requirements Specification. |

### 1.7 References

| Ref | Document |
|---|---|
| [R1] | Course brief and Week 1 announcements, 3500SEF Group 23 |
| [R2] | Personas (`docs/01-requirements/elicitation/Personas.md`) |
| [R3] | User Journey Maps (`docs/01-requirements/elicitation/user-journey-maps.md`) |
| [R4] | Requirements elicitation records: questionnaires and analysis (`docs/01-requirements/elicitation/survey-results.md`, by R2 and R3) |
| [R5] | IEEE Std 830 / ISO/IEC/IEEE 29148, used as SRS structure guidance |

### 1.8 How this document fits the course's requirements-document structure

This is a lightweight SRS for an incremental course project. Lecture 4 notes that the detail in a requirements document varies with the system and the development process. This project keeps the customer-facing requirements in the elicitation artefacts, the system requirements in this document, and the architecture and models in linked design artefacts rather than duplicating them.

| Lecture 4 section | Where it lives in this project |
|---|---|
| Preface and version history | SRS header and revision history |
| Introduction | SRS 1.1–1.4: purpose, background, problem and goals |
| Glossary | SRS 1.6 and `docs/glossary.md` |
| User requirements definition | `Personas.md`, `survey-results.md`, `user-journey-maps.md` |
| System architecture | `ADR-002`, `ADR-003`, `ADR-005`, `ERD.md`, `frontend-page-map.md` |
| System requirements specification | SRS Chapters 3 and 4 |
| System models | `docs/02-design/uml/` and `ERD.md` |
| System evolution | `change-log.md` and `risk-register.md` |
| Appendices | `openapi.yaml` and `ERD.md` |
| Index | `RTM.md`, the glossary and `figures/table-list.md` |

The user requirements are not restated here: the personas, journey maps and questionnaire analysis are the customer-facing view, while this document is the system requirements specification. FR-46 is a cross-cutting data requirement retained under the administrator group because its approved ID is already cited across the RTM and ERD; it is not an administrator screen. Domain rules such as the retention period and pickup-code validity are recorded in the glossary and in SRS 3.0/4.0.

---

## 2. Overall Description

### 2.1 Product Perspective

The system is a new, standalone web application. It does not replace any existing system and does not depend on external platforms in this version. Users access it through a modern web browser on desktop or mobile.

### 2.2 Product Functions (Summary)

| Function area | Summary |
|---|---|
| Account and access | Registration, login, role-based permissions |
| Parcel registration | Single and batch registration of incoming parcels |
| Shelving | Assign parcels to storage locations and update status |
| Notification | Notify residents when parcels are ready |
| Search and tracking | Find parcels by code, phone number, or status |
| Handover | Verify code or identity and confirm handover |
| Exception handling | Manage overdue, damaged, wrong-recipient, refused and lost parcels |
| Reporting | Volume statistics and overdue-parcel lists |
| Audit | Operation log of all parcel-related actions |
| Administration | Manage collection points, staff, and configuration |

Detailed functional requirements will be written in Chapter 3.

### 2.3 User Roles

The system has four user roles.

| Role | Description | Persona | Main permissions |
|---|---|---|---|
| Resident | A person living near a collection point who receives parcels. | Resident persona | View own parcels, status, storage location, and pickup code; receive notifications. |
| Staff | An employee who handles parcels at a collection point. | Staff persona | Register parcels, perform shelving, search parcels, confirm handover, handle exceptions. |
| Owner | The person responsible for one or more collection points. | Owner persona | View statistics and overdue parcels, review operation logs, manage staff accounts for own collection points. |
| System Administrator | A technical user who maintains the system. | System administrator persona | Manage all users, collection points, and system configuration; review the operation log for all points. |

> The personas are **illustrative composites built from the four role questionnaires, not real
> individuals**. They carry no personal name: the questionnaire did not ask for one, and the
> ethics statement requires that no respondent be named in any project document. Each persona
> combines the answer patterns of its role group. The actor names used in the use case and
> sequence diagrams are these same four role identifiers. See
> `docs/01-requirements/elicitation/Personas.md`.

### 2.4 System Boundary

```mermaid
flowchart LR
    R["Resident"] --> S
    ST["Staff"] --> S
    O["Owner"] --> S
    A["System Administrator"] --> S
    subgraph S["Community Parcel Collection Point Management System (web, software only)"]
        direction TB
        F1["Parcel registration and shelving"]
        F2["Storage location management"]
        F3["Notification and parcel query"]
        F4["Handover confirmation"]
        F5["Statistics and operation log"]
        F6["User and collection point administration"]
    end
    S --> DB[("Database")]
    S -. "not included" .-> X["Hardware devices, courier systems, payment, SMS gateway"]
```

| Boundary element | Inside the system | Outside the system |
|---|---|---|
| Users | The four roles above interact via a web browser | Couriers have no direct system role in this version |
| Data | Parcel, storage location, user, and log data stored in the system database | Data in courier or e-commerce platforms |
| Devices | Standard user devices running a web browser | **Any hardware device control** (the system is pure software) |
| Services | In-system notifications | Payment, SMS, and third-party integrations |

### 2.5 Operating Environment

| Item | Description |
|---|---|
| Client | Current versions of Chrome, Edge, Firefox, and Safari on desktop and mobile |
| Server | Web server and relational database (final technology stack to be decided by the team) |
| Network | Internet or local network access is required |
| Repository | GitHub, with CI pipeline set up by R10 |

### 2.6 Design and Implementation Constraints

- The project runs for eight weeks (week 1 to week 8) and is delivered in five sprints. The course itself runs for sixteen weeks; the in-class progress review falls in weeks 10 to 12 and the final report and logbook deadline is 2026-12-08.
- The system is a web application only; no hardware device control is allowed.
- All documents and code must follow the project terminology in Section 1.6.
- All work must follow the team's GitHub workflow in `CONTRIBUTING.md` (feature branches, pull requests into `develop`, review before merge).
- User data must be handled according to basic privacy practices, for example by not storing unnecessary personal information.

### 2.7 Assumptions and Dependencies

| ID | Assumption or dependency |
|---|---|
| A1 | Staff enter or import parcel data manually because no real courier integration exists. |
| A2 | Each resident has a phone number or account that can be used to identify them. |
| A3 | Staff and residents have access to a device with a web browser and an internet connection. |
| A4 | The personas are composites built from the four role questionnaires, and the journey maps are derived from them. Both trace to `survey-results.md`; neither is a real individual. |
| A5 | The technology stack and deployment environment will be agreed by the team in a later week. |

### 2.8 Open Issues (To Be Resolved with R3)

| ID | Issue |
|---|---|
| OI-1 | Confirm the most common identification method for handover (pickup code, phone number, or both), using the prototype confirmation session (T-10-13); the questionnaires did not ask. |
| OI-2 | Confirm whether owners also need to act as staff in small collection points. |
| OI-3 | Confirm overdue-parcel rules (number of days, handling method) with real collection point owners. |

## 3. Functional Requirements

**Task:** T-10-06 · **Related issue:** #76 · **Status:** Approved by R2 — 2026-11-08 · **Contribution:** R3

**Approval scope:** R2 approved the Must priorities as the product requirements baseline on 2026-11-08. The Sprint 3 release baseline is defined by `docs/01-requirements/scope_table-re_baseline.md` and the gaps recorded in `RTM.md`; not every Must is delivered in Sprint 3.

This draft identifies **47 functional requirements** grouped by the four agreed login roles. Each row records a stable proposed requirement identifier, one verifiable statement, rationale, source evidence or change record, MoSCoW priority and a proposed verification method. Where survey evidence does not independently support a behavior, the supporting SRS scope, design artifact, test-plan reference or CR is named instead. No synthetic interview or simulated dataset is used as empirical evidence.

### 3.0 Requirement conventions and numbering

The planned 47 functional requirements are grouped as follows: Resident `FR-1–FR-10`, Staff `FR-11–FR-25`, Owner `FR-26–FR-39`, and System administrator `FR-40–FR-47`. **Route A (approved)** preserves known meanings for `FR-6`, `FR-9`, `FR-10`, `FR-17`, `FR-18`, `FR-19`, `FR-20`, and `FR-39` because they are already referenced in the test plan or change log. The numbering allocation was approved by R2 on 2026-11-08 and is frozen.

Requirement statements use *shall* for testable required behavior and *should* for lower-priority proposals. The MoSCoW column uses a consistent format: `Must (approved)`, `Should (proposed)`, `Must (approved — CR-003)`, `Should (approved — CR-004)`, and `Should not have (deferred — CR-005)`. All proposed priorities require R2 confirmation; approvals and deferrals refer to the cited change records. FR-8, FR-33, and FR-39 require specific scope or API confirmation as noted in their sources and verification methods.

Only the role-based persona identifiers are used: **Resident persona**, **Staff persona**, **Owner persona**, **System administrator persona**. Parcel lifecycle values are `registered`, `shelved`, and `collected`. The approved exception types are `overdue`, `damaged`, `wrong_recipient`, `refused`, and `lost`; exception records have a separate `open → processing → resolved` lifecycle. See `docs/glossary.md`.

**Scope boundaries:** No hardware control, courier login, online fee payment/settlement or genuine courier integration. Any storage suggestion must be optional, ignorable by staff and never applied automatically. The administrator can view logs from all collection points, whereas an owner is restricted to points they manage.

### 3.1 Resident persona — 10 requirements

| ID | Requirement statement | Rationale | Source | MoSCoW | Verification method |
|---|---|---|---|---|---|
| FR-1 | The system shall allow a registered resident to sign in through the web application. | Provides the resident with authenticated access to personal parcel information. | SRS IS-1; frontend-page-map `/login` | Must (approved) | Authentication test: resident can sign in with valid credentials. |
| FR-2 | The system shall display only parcels associated with the authenticated resident in the resident parcel list. | Prevents residents from seeing other people's parcel records. | R5: parcel status 3/11; CR-013; SRS IS-6 | Must (approved) | Access-control test: no other resident’s parcel appears in list. |
| FR-3 | The system shall allow a resident to open a detail view for one of their own parcels. | Supports self-service lookup of a single delivery. | R5: status 3/11; frontend-page-map `/my-parcels/:id` | Must (approved) | UI/API test: own parcel detail accessible; other resident’s denied. |
| FR-4 | The system shall display the current approved lifecycle status for each parcel shown to its resident. | Provides visibility without introducing courier-only statuses. | R5: status 3/11; CR-006 | Must (approved) | Status test: displayed value matches persisted parcel state. |
| FR-5 | The system shall display the assigned storage location of a shelved parcel to its resident. | Helps locate parcels; visibility was a recurring concern. | R3: location-related problems 5/11; R5: location 2/11 | Must (approved) | Integration test: displayed shelf matches assigned location. |
| FR-6 | The system shall create an in-system arrival notification when a parcel is shelved. | Aligns with existing notification tests and primary resident need. | R3: late notification 4/11; R4: 9/11 within 1 hour; test-plan §6 | Must (approved) | Integration test: shelving triggers one in-system arrival notification. |
| FR-7 | The system shall allow a resident to view their own in-system arrival notifications. | Makes notifications accessible without a telecom integration. | R5: notification 4/11; SRS IS-5; OS-6 | Must (approved) | UI test: signed-in resident can access only own notifications. |
| FR-8 | The system shall allow a resident to retrieve the pickup code for one of their own parcels through an authenticated detail action. | Limits exposure of a sensitive pickup credential. | R5: pickup code 2/11; CR-013 (proposed; confirm R2/R6) | Must (approved) | Authorization test: pickup code returned only to owning resident. |
| FR-9 | [Future work] The system should allow a resident to issue a time-limited delegated collection authorization. | Documents a considered feature without committing it to the current release. | R5: delegated code 0/11; CR-005 | Should not have (deferred — CR-005) | Deferred: no current-release acceptance test (CR-005). |
| FR-10 | [Future work] The system should allow a resident to revoke an unused delegated collection authorization. | Describes a potential safety mechanism for later implementation. | R5: delegated code 0/11; CR-005 | Should not have (deferred — CR-005) | Deferred: no current-release acceptance test (CR-005). |

### 3.2 Staff persona — 15 requirements

| ID | Requirement statement | Rationale | Source | MoSCoW | Verification method |
|---|---|---|---|---|---|
| FR-11 | The system shall allow an authenticated staff member to view a list of parcels belonging to their assigned collection point. | Enables the operational parcel workspace without cross-point exposure. | SRS §2.3; frontend-page-map `/parcels`; A5 (3/4), directional | Must (approved) | Role-scope query test: staff list contains assigned-point parcels only. |
| FR-12 | The system shall allow an authenticated staff member to register a single arriving parcel at their assigned collection point. | Supports basic manual intake without courier integration. | S2 (3/7 spreadsheets, 2/7 software); SRS IS-2 | Must (approved) | API integration test: staff can register one valid parcel. |
| FR-13 | The system shall allow an authenticated staff member to view the handling history of a parcel belonging to their assigned collection point. | Provides a traceable record for operational disputes. | S4 (3/7 handover confirmation); CR-007; frontend-page-map `/parcels/:id` | Must (approved) | Parcel history integration test: events displayed for eligible parcel. |
| FR-14 | The system shall allow staff to record a parcel's assigned storage location when shelving the parcel. | Supports accurate shelf placement. | SRS IS-3; CR-006; frontend-page-map `/locations` | Must (approved) | Shelving test: saved parcel location matches staff selection. |
| FR-15 | The system shall display the current availability status of storage locations at a staff member's assigned collection point. | Allows manual selection of an appropriate location. | S5 (4/7 preferred manual/no suggestion); frontend-page-map `/locations` | Must (approved) | UI test: current location availability is displayed accurately. |
| FR-16 | The system shall allow a staff member to select a storage location manually for a parcel. | Preserves staff control over shelving. | S5 (4/7 preferred manual/no suggestion); CR-004 | Must (approved) | Workflow test: manually chosen location persists after shelving. |
| FR-17 | The system shall reject registration of a parcel when its waybill number already exists as a parcel record. | Prevents duplicate intake records. | `test-plan.md` §6 (FR-17); SRS IS-2 | Must (approved) | Duplicate-waybill API test: second registration rejected. |
| FR-18 | The system shall allow an authenticated staff member to register a batch of 1 to 50 arriving parcels in one intake operation. A request containing more than 50 entries shall be rejected with HTTP `400` without creating any parcels; staff shall split the batch and resubmit. No overflow queue is provided in Sprint 2. | Supports efficient batch intake while maintaining the approved hard limit. | S3 (4/7); CR-003; CR-025 | Must (approved — CR-003, CR-025) | Submit 1 and 50 valid parcels and verify successful registration; submit 51 parcels and verify HTTP `400` and zero created records; split and resubmit to verify successful processing. |
| FR-19 | If the optional recommendation is implemented in a future release, the system could display an optional storage location suggestion for a parcel. The suggestion shall never be applied automatically. The recommendation panel is deferred from Sprint 2. | Retains a possible future aid without delaying the manual shelving workflow. | S4 (0/7 selected recommendation); CR-004 superseded by CR-023 | Could (approved — CR-023) | Future UI test: the suggestion is optional and never changes the stored allocation automatically. Sprint 2 test: manual selection works without a recommendation panel. |
| FR-20 | The system could allow staff to ignore an optional storage location suggestion and manually select a location if the recommendation feature is implemented in a future release. | Preserves staff control while keeping recommendations outside Sprint 2 scope. | S5 (4/7 preferred manual/no suggestion); CR-004 superseded by CR-023 | Could (approved — CR-023) | Future workflow test: a suggestion can be ignored and manual shelving completed without automatic assignment. |
| FR-21 | The system shall allow staff to verify an active pickup code before a parcel handover. | Code verification is a top staff priority. | **S4: 3/7**; frontend-page-map `/pickup` | Must (approved) | Verification test: valid active code accepted; invalid/used code rejected. |
| FR-22 | The system shall record a confirmed parcel handover together with the staff operator who confirmed it. | Creates a reliable, attributable handover record. | **S4: 3/7**; **CR-007** | Must (approved) | Handover integration test: operator matches authenticated session. |
| FR-23 | The system should allow staff to register a parcel exception using exactly one of the approved types: `overdue`, `damaged`, `wrong_recipient`, `refused`, or `lost`. | Keeps exception recording deterministic and aligned with design. | **CR-010; CR-011**; SRS IS-8 | Should (proposed) | Validation test: five supported exception types accepted; unsupported type rejected. |
| FR-24 | The system should allow staff to update an exception record only through the lifecycle `open` → `processing` → `resolved`. | Makes exception processing traceable and testable. | **CR-006; CR-010**; backend-state-machines.md | Should (proposed) | State-transition test: only permitted exception transitions are accepted. |
| FR-25 | The system shall record an audit entry whenever a staff member confirms a parcel handover. | Supports traceability of sensitive operations. | **CR-007** (operator from security context); S4 (3/7 handover record); SRS IS-9 | Must (approved) | Audit test: confirmed handover creates a traceable operation entry. |

### 3.3 Owner persona — 14 requirements

| ID | Requirement statement | Rationale | Source | MoSCoW | Verification method |
|---|---|---|---|---|---|
| FR-26 | The system shall allow an owner to view the daily parcel summary for collection points under that owner's management. | Owner needs operational visibility across their sites. | O1: 6/7 manage multiple points; O5: reports 4/7 | Must (approved) | Authorization test: owner dashboard covers managed points only. |
| FR-27 | The system shall allow an owner to view parcel records from collection points under that owner's management. | Provides site-scoped oversight without platform-wide privilege. | O1: 6/7 multiple points; SRS §2.3 | Must (approved) | API test: owner cannot retrieve parcels from unowned point. |
| FR-28 | The system shall allow an owner to filter parcel records by a collection point under that owner's management. | Supports multi-point operations. | O1: 6/7 multiple points; SRS IS-10 | Must (approved) | Filter test: selecting managed point limits parcel results. |
| FR-29 | The system shall display an overdue parcel report for collection points under the owner's management. | The overdue report is the most requested owner report. | O3: 6/7 selected overdue reports | Must (approved) | Reporting test: only overdue parcels in owned points appear. |
| FR-30 | The system should allow an owner to compare parcel volume between collection points under that owner's management. | Responds to cross-point reporting interest. | O4: 6/7 must-have or nice-to-have | Should (proposed) | Cross-point report test: compares only managed points. |
| FR-31 | The system should allow an owner to view the number of parcels collected at a collection point under that owner's management. | Supports routine parcel throughput monitoring. | O3: collected report 1/7; SRS IS-10 | Should (proposed) | Report test: collected count matches prepared dataset. |
| FR-32 | The system shall allow an owner to list staff accounts assigned to the owner's collection points. | Supports personnel administration without global account access. | O2: staff volume by owner; O5: staff management 2/7 | Must (approved) | Account-list test: staff list restricted to owner-managed points. |
| FR-33 | The system should allow an owner to assign an existing staff account to one of the owner's collection points. | Supports authorized staffing for each managed point. | O2; SRS IS-11; role boundary SRS §2.3 (API scope pending R6 review) | Should (proposed) | Authorization test: owner cannot assign staff outside managed points. |
| FR-34 | The system shall restrict an owner's parcel query results to collection points managed by that owner. | Prevents leakage across independently owned sites. | O1: 6/7 multi-point; A5: 3/4; SRS §2.3 | Must (approved) | Negative access-control test: unowned point query denied. |
| FR-35 | The system shall allow an owner to view operation logs for collection points under that owner's management only. | Keeps owner audit access distinct from administrator access across all points. | O5: audit log 1/7; O6: 4/7 grouped by parcel/location; CR-008 | Must (approved) | Audit access test: other owners’ point logs are excluded. |
| FR-36 | The system should allow an owner to filter accessible operation log entries by parcel identifier. | Supports parcel-specific dispute tracing. | O6: 4/7 prefer grouping by parcel or location | Should (proposed) | Audit filter test: parcel ID returns matching authorized entries. |
| FR-37 | The system should allow an owner to filter accessible operation log entries by storage location identifier. | Supports shelf-location-based investigation. | O6: 4/7 prefer grouping by parcel or location | Should (proposed) | Audit filter test: location ID returns matching authorized entries. |
| FR-38 | The system should allow an owner to view the retention period applied to a collection point under that owner's management. | Allows interpretation of overdue calculations without owner-wide configuration authority. | O3: overdue 6/7; A6: retention setting 2/4 | Should (proposed) | Read-only UI test: owner sees configured retention value. |
| FR-39 | The system should calculate an overdue fee for an eligible parcel using the configured retention period and fee rule without taking payment. | Preserves the already referenced fee-engine requirement and the online-payment exclusion. | test-plan §6 FR-39; SRS OS-3; team Week 2 task brief (fee rule pending R2/R6 review) | Should (proposed) | Fee-calculation test: compare 20 agreed boundary and rounding cases; no payment is initiated. |

### 3.4 System administrator persona and cross-cutting data — 8 requirements

FR-46 is a cross-cutting data requirement, not an administrator screen. It is grouped here only to preserve the approved identifier that the RTM and ERD already cite.

| ID | Requirement statement | Rationale | Source | MoSCoW | Verification method |
|---|---|---|---|---|---|
| FR-40 | The system shall allow a system administrator to list user accounts across all collection points. | Supports platform-wide account management. | **A3: 2/4** chose user management; SRS IS-12 | Must (approved) | Admin account-list test: records across two points are visible. |
| FR-41 | The system should allow a system administrator to approve a pending user registration. | Reflects the preferred account-creation approach, subject to design confirmation. | **A2: 3/4** chose self-registration with approval | Should (proposed) | Registration approval workflow test: pending account can be approved. |
| FR-42 | The system shall allow a system administrator to disable a user account. | Enables platform-wide access administration. | **A3: 2/4** chose user management; SRS IS-12 | Must (approved) | Account-management test: disabled user loses access. |
| FR-43 | The system shall allow a system administrator to create a collection point record. | Supports centralized multi-point administration. | **A3: 2/4** chose collection point management; SRS IS-12 | Must (approved) | Point-management test: new point is persisted and retrievable. |
| FR-44 | The system should allow a system administrator to update the basic configuration of a collection point. | Enables administrative maintenance without giving this power to owners. | **A6:** retention period 2/4; notification rules 1/4; SRS IS-12 | Should (proposed) | Configuration update test: saved admin settings are retrieved unchanged. |
| FR-45 | The system shall restrict an authenticated user to operations permitted by that user's assigned role. | Protects role boundaries throughout the platform. | **A4: 2/4** RBAC; SRS IS-1; CR-009 | Must (approved) | Role matrix test: forbidden actions are rejected for all four roles. |
| FR-46 | The system shall record the collection point that owns each parcel, storage location, audit entry and setting, and shall reject a record whose collection point is missing. | Supports tenant scoping in a shared database. | **A5: 3/4** shared database with site ID; ADR-002 | Must (approved) | Data-integrity test: scoped records store a valid collection point ID, and a missing one is refused. |
| FR-47 | The system shall allow a system administrator to view operation log records across **all** collection points. | Implements the platform-wide audit use case, distinct from an Owner persona's logs for **their own** collection points only. | **CR-008** (UC_AdminAudit); SRS §2.3; frontend-page-map `/audit` | Must (approved) | All-point audit test: administrator sees logs across two or more points. |


### 3.5 Numbering and approval handoff

**Selected route:** Route A — retain every FR identifier already cited by the repository and align its new definition to that citation. Identifiers preserved: `FR-6`, `FR-9`, `FR-10`, `FR-17`, `FR-18`, `FR-19`, `FR-20`, `FR-39`. The role-grouped IDs were confirmed by R2 on 2026-11-08. The referenced NFR IDs (`NFR-1`, `NFR-4`, `NFR-5`, `NFR-6`, `NFR-7`, `NFR-10`, `NFR-12`) are reserved for Chapter 4 and are not silently renumbered here.

**Approval note:** R2 confirmed the MoSCoW priorities and the identifier meanings on 2026-11-08, so the Must baseline is approved. The implementation checks remain open with the owners they were assigned to: R6 to confirm endpoint and data-model feasibility (especially the `CR-013` resident pickup-code access), R8 to map each Must-have to a concrete test case and confirm the `FR-39` fee calculation rules, and R4 to confirm `FR-47` matches `UC_AdminAudit`, while Owner audit remains limited to managed points via `FR-35`.

**No current implementation promise for deferred items:** `FR-9` and `FR-10` remain future work under `CR-005`. Staff location suggestions `FR-19` and `FR-20` are optional only, may be ignored, and are **never automatically applied** (`CR-004`). Exception types follow the five approved glossary values (`CR-010` / `CR-011`); parcel lifecycle is `registered`, `shelved`, `collected` (`CR-006`). The system can calculate overdue fees (`FR-39`) but does not take online payments (`SRS OS-3`).

**Sprint 2 shelving scope (CR-024, CR-028, CR-029):** The `shelve later` workflow remains deferred from Sprint 2. Under the approved full-shelf fallback, a parcel may be registered without an assigned storage location when no suitable location is available. Its `locationId` remains `null` and its status remains `registered` until a valid storage location is assigned. No temporary `PENDING` storage slot or new location status is introduced. This supersedes the temporary holding-slot interpretation of CR-028 in accordance with CR-029. The contract gap was recorded in `#98` gap 1. `FR-14` and `FR-15` remain unchanged.

### 3.6 Verification approach

Verification entries indicate **proposed tests**, not tests that have already been created or executed. R8 owns final test-case ID allocation and execution status. Time and coverage targets are defined separately in Chapter 4 and the existing test plan; this chapter does not claim those tests have passed.

### 3.7 Acceptance criteria and failure behaviour for FR-18

`FR-18` is the only must-have requirement whose request carries more than one record, so it needs more than the one-line statement: a reader has to be able to tell from this document alone what a correct batch does and what a partly bad batch does. The criteria below restate the `/parcels/batch` description in `openapi.yaml` in the vocabulary of a requirement, so that the two documents say one thing rather than two.

**A correct batch**

- **Given** an authenticated staff member assigned to a collection point,
- **when** they submit between 1 and 50 parcels in one request and every entry carries a waybill number not already recorded, a carrier the waybill prefix identifies, a recipient name, a recipient phone number and a size in `small`, `medium` or `large`,
- **then** every entry is created with status `registered`, each carrying that member's collection point identifier and that member as `registeredBy`,
- **and** the response is `201`, with every parcel in `created` and `rejected` empty.

**A partly bad batch**

- **Given** an authenticated staff member and a batch in which some entries are valid,
- **when** they submit it,
- **then** the valid entries are created and the invalid ones are not,
- **and** one bad entry does not discard the rest of the batch,
- **and** the response is `201`, with the created parcels in `created` and one `rejected` object per refused entry, holding that entry's zero-based `index`, its `trackingNo` where one was supplied, and a `reason` naming the field that failed,
- **and** a refused entry leaves no partial record behind.

**A batch that is invalid as a whole**

- **Given** a request whose `parcels` array holds fewer than 1 or more than 50 entries,
- **when** it is submitted,
- **then** it is refused with `400` before any entry is examined,
- **and** no parcel is created.

**Overflow handling (CR-025):** A batch containing more than 50 parcels is rejected as a whole with HTTP `400`, and no parcels from that request are registered. Staff must manually split the parcels into separate requests of at most 50 entries and resubmit them. The system does not automatically accept the first 50 entries, queue the remainder, or provide an overflow mechanism in Sprint 2.

**Why per-entry rather than all-or-nothing**

The contract already chose per-entry validation: "Each entry is validated on its own so one bad row does not discard the rest of the batch." The operating situation the survey describes explains why. Staff unload a delivery and record what is in front of them, so a single mistyped phone number should not send forty correct parcels back to the van. All-or-nothing would also make the endpoint's `201` response meaningless, because it could never report a partial result and would have to answer `400` for a batch that was mostly accepted.

**One case this does not decide**

`FR-17` requires that a repeated waybill number be rejected, and the contract validates each entry on its own. That implies the first occurrence in a batch is created and the later ones are rejected. **This is not yet ruled**: the alternative, refusing the whole batch, would contradict the per-entry rule, so the implication is the consistent reading, but R6 should confirm it when the endpoint is implemented and a change record should capture whichever answer is chosen.

**What this section does not change**

No requirement is added, removed or renumbered. `FR-17`'s duplicate rejection applies unchanged inside a batch, `CR-003`'s limit of 50 is restated and not changed, and `openapi.yaml` needs no edit because this section follows it rather than leading it.


## 4. Non-Functional Requirements

### 4.0 How these targets were derived and how they are stated

Fourteen non-functional requirements are defined. **Seven of the identifiers were
already reserved for this chapter by section 3.5.** `docs/04-testing/test-plan.md`
section 6 fixes what six of them mean by naming each one beside the high priority test
area that checks it, and two other documents fix the seventh. Every reserved
identifier therefore keeps the meaning another document already assumes. The remaining
seven are new and are numbered here for the first time.

| Reserved identifier | Where its meaning was fixed |
|---|---|
| `NFR-1` | `test-plan.md` section 6 — notification delay |
| `NFR-4` | `test-plan.md` section 6 — handover idempotency under concurrency |
| `NFR-5` | `test-plan.md` section 6 — one storage location cannot hold two parcels |
| `NFR-6` | `openapi.yaml` line 14 and line 426, and the Reason column of `CR-007`: the handover operator is read from the authenticated session so the operation log stays reliable |
| `NFR-7` | `test-plan.md` section 6 — pickup code single use and expiry |
| `NFR-10` | `test-plan.md` section 6 — mobile viewport usability |
| `NFR-12` | `test-plan.md` section 6 — overdue fee calculation |

**Lecture classification and approval status.** In the product/organisational/external scheme from Lecture 4, NFR-1 to NFR-12 are product requirements; NFR-13 (green CI) and NFR-14 (one-command startup and versioned migrations) are organisational/implementation requirements; there are no external requirements because courier, payment and SMS integration are outside the system boundary. The sections below group the same fourteen requirements by quality attribute, which cuts across that classification. All fourteen NFRs are `Must (approved)` as of 2026-11-29; R2 approved the priorities and the only open items are the technical feasibility check with R6 and the test mapping with R8.

**These are design targets supported by a convenience sample, not population values.**
Six of the fourteen take their target from `survey-results.md` section 7, which
records the answers of 11 residents, 7 staff members and 4 administrators:
`NFR-1`, `NFR-2`, `NFR-3`, `NFR-8`, `NFR-10` and `NFR-11`. That sample is small and
self-selected, so a target states what the design must achieve to satisfy these
respondents, and not what every user in the population requires. The other eight
come from `test-plan.md` section 6 (`NFR-4`, `NFR-5`, `NFR-7`, `NFR-12`),
`openapi.yaml`/`CR-007` (`NFR-6`), the scope boundaries (`NFR-9`),
`CONTRIBUTING.md` (`NFR-13`) and `ADR-005`/`PLAN.md` (`NFR-14`); the Source column
marks which is which.

Every target is numeric or binary, so it can be checked without a judgement call, and
every row names the method used to measure it. Verification entries name the **proposed**
approach, in the same sense as section 3.6: R8 owns final test-case identifier
allocation, and `docs/04-testing/test-cases/README.md` defines the naming convention.

### 4.1 Performance and responsiveness — 3 requirements

| ID | Requirement statement | Target | Source | Verification method |
|---|---|---|---|---|
| NFR-1 | The system shall notify a resident that a parcel has arrived within a bounded delay of the parcel being shelved. | **Within 5 minutes** as the design target; **within 60 minutes** as the acceptable limit | `survey-results.md` section 7, row 1 (Resident R4, 6 of 11) | Record the shelving timestamp and the timestamp the notification first becomes readable; compare the difference over a sample of arrivals. `test-plan.md` section 6, notification delay. |
| NFR-2 | The system shall let a resident complete the collection journey, from opening the parcel list to confirming that a pickup code exists, within a bounded time. | **3 to 5 minutes** as the design target; **10 minutes** as the acceptable limit | `survey-results.md` section 7, row 2 (Resident R6) | Time a scripted journey on a 375 px viewport with a prepared resident account, from the list view to the detail view showing the code. |
| NFR-9 | The system shall state every error in terms a resident or staff member can act on, naming what failed and what to do next, and shall not surface a bare status code or a stack trace. | **Binary** — every error message names an action, and no response exposes an internal detail | Scope boundaries in section 3.0; `survey-results.md` section 8, which records that residents were not asked about failure handling | Trigger each documented failure response and read the message; assert that it names an action and contains no status code, no exception name and no file path. |

### 4.2 Reliability and data integrity — 3 requirements

| ID | Requirement statement | Target | Source | Verification method |
|---|---|---|---|---|
| NFR-4 | The system shall make handover confirmation idempotent: confirming the same pickup code more than once shall create exactly one handover record, and a repeat confirmation shall return the same successful answer rather than a conflict. | **Binary** — one handover record per pickup code, under concurrent requests | `test-plan.md` section 6, handover idempotency under concurrency; `CR-007` | Submit two confirmations for one code concurrently and assert that exactly one handover row exists and that both callers receive the same answer. `test-plan.md` section 6. |
| NFR-5 | The system shall not allow one storage location to hold more than one active parcel at a time. | **Binary** — at most one active parcel per location | `test-plan.md` section 6, one storage location cannot hold two parcels | Attempt the violation deliberately: shelve a second parcel into an occupied location and assert that the write is rejected by the database constraint, not only by application code. |
| NFR-7 | The system shall treat a pickup code as single use and time limited: a code that has been used or has expired shall not confirm a second handover. | **Binary** — a used or expired code is refused | `test-plan.md` section 6, pickup code single use and expiry; `FR-21` | Replay a used code and assert refusal; advance past the expiry and assert refusal; assert that the parcel state is unchanged in both cases. |

### 4.3 Security, privacy and auditability — 4 requirements

| ID | Requirement statement | Target | Source | Verification method |
|---|---|---|---|---|
| NFR-3 | The system shall authorise every protected endpoint server-side by the role of the authenticated session; a hidden interface control shall not be treated as a security control. | **Binary** — every protected endpoint enforces its permitted roles and refuses others | `survey-results.md` section 7, row 4 (Administrator A4); `FR-45` | Call every protected endpoint with each of the four roles and assert the permitted and refused sets; assert that a refused call changes no data. |
| NFR-6 | The system shall take the handover operator identity from the authenticated session and never from the request, and shall record it with the handover so the operation log is reliable. | **Binary** — no request carries an operator identity, and every handover records the actor from the session | `openapi.yaml` line 14 and line 426; `change-log.md` `CR-007`, whose Reason column names this requirement; `FR-22`, `FR-25` | Send `POST /pickup/confirm` with an `operatorId` field and assert that it is ignored; confirm a handover as one staff account and assert that the recorded actor is that account and that one audit entry names it. |
| NFR-8 | The system shall prevent a user from reading or changing records that belong to a collection point they do not manage, within one shared database. | **Binary** — no cross-point read or write; every scoped record carries a collection point identifier | `survey-results.md` section 7, row 5 (Administrator A5), consistent with `ADR-002`; `FR-46` | Inspect the schema for the identifier on every scoped table, then query as one collection point and assert that no row from another is returned. Depends on `FR-46`. |
| NFR-11 | The system shall record one audit entry for every successful state-changing operation on a parcel, storage location or handover, holding the actor, the action, the target and the time, and shall mask a resident's phone number wherever it is displayed. | **Binary** — one audit row per listed mutation; no unmasked phone number in any response | `FR-25`, `FR-47`; `survey-results.md` section 7, row 4 (phone masking) | Perform each listed mutation and assert one audit row; scan every response body for an unmasked phone number. |

### 4.4 Usability and accessibility — 1 requirement

| ID | Requirement statement | Target | Source | Verification method |
|---|---|---|---|---|
| NFR-10 | The system shall be usable on a 375 px viewport, with a single column layout, no horizontal scrolling of the page, and every control reachable. | **Binary** — no horizontal scroll at 375 px, and every control reachable | `survey-results.md` section 7, row 6 (Resident R2, 9 of 11) | Render each page at 375 px and assert that the document width does not exceed the viewport; walk the keyboard focus order and assert that no control is skipped. |

### 4.5 Maintainability and portability — 3 requirements

| ID | Requirement statement | Target | Source | Verification method |
|---|---|---|---|---|
| NFR-12 | The system shall calculate the overdue fee accurately to the cent under the configured retention and fee rules. | **At least 20 prepared cases**, all agreeing to the cent with an independent recalculation | `test-plan.md` section 6, overdue fee calculation; `FR-39` | Recalculate each case by hand or in a separate script and compare; a single disagreement fails the target. The rule table is `docs/02-design/overdue-fee-rules.md`. |
| NFR-13 | The system shall keep the automated test suite passing on every commit to `develop`, and shall treat a red suite as blocking rather than waived. | **Binary** — the pipeline is green on every merge into `develop` | `CONTRIBUTING.md`, the review rule; issue #73 | The continuous integration pipeline runs lint, unit tests and the build for the frontend on every pull request; a red result blocks the merge. |
| NFR-14 | The system shall start from a clean checkout with one command, and every schema change shall be applied by a versioned migration rather than by hand. | **Binary** — one command starts the stack; no manual schema step | `ADR-005`; `PLAN.md` Sprint 2 | Run the compose command on a clean checkout and assert that all services report healthy; assert that the schema is created only by the migrations under `backend/src/main/resources`. |

### 4.6 Identifier note and open dependencies

**Three identifiers do not sit in numeric order, and the reason is the same each time: another document already cited them, so their meaning was kept.**

- `NFR-6` carries the audit requirement because `CR-007` and `openapi.yaml` already cite it there.
- `NFR-10` carries mobile viewport usability because `test-plan.md` section 6 already cites it there.
- `NFR-3` carries endpoint authorisation, and `NFR-9` the error message requirement, because neither identifier was cited anywhere else, so both were free.

A reader who needs the audit requirement should look for `NFR-6`, and a reader who needs the mobile viewport target should look for `NFR-10`.

**Two of the fourteen cannot be verified until another task lands.**

- **`NFR-8`** depends on `FR-46`, which records the collection point on scoped records. The schema side is implemented; the missing part is the owner/admin User–CollectionPoint join table, tracked as GAP 12.
- **`NFR-12`** depends on `docs/02-design/overdue-fee-rules.md`, which exists, and on the
  twenty prepared cases, which R8 owns.

**Approval and remaining technical checks.** R2 approved the MoSCoW-style priority of all
fourteen targets on 2026-11-29; no target was reduced to a Should. R6 still has to confirm
that `NFR-3`, `NFR-5`, `NFR-6`, `NFR-8` and `NFR-11` are achievable in the data model as
designed, in particular that the single-active-parcel-per-location rule is enforceable by
a database constraint rather than only in application code, and that the owner/admin
collection-point scope can be added without changing the delivered tables. R8 still has to
confirm that each of the fourteen can be mapped to at least one test case identifier,
which is the input the traceability matrix needs.

**Two targets are deliberately not survey results.** `NFR-13` and `NFR-14` come from
`CONTRIBUTING.md` and `ADR-005` rather than from `survey-results.md`, and the Source
column says so. They are included because the report's testing and evolution sections
cite them, and a requirement that is never stated cannot be verified.

---

## Revision history

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | Week 2 | Chapters 1 and 2: background, problem, goals and scope | R2 |
| v0.2 | Week 2 | Chapter 3: 47 functional requirements grouped by role, with MoSCoW and proposed verification | R3 |
| v0.3 | Week 2 | Added chapter 4, the 14 non-functional requirements. Seven identifiers were reserved by section 3.5 and six of their meanings were fixed by `test-plan.md` section 6; those are kept. Seven targets come from `survey-results.md` section 7 and are stated as design targets supported by a convenience sample | R3, R1 |
| v0.4 | Week 2 | Corrected `NFR-6` to the audit requirement that the handover operator identity comes from the authenticated session. Raised by R3, who spotted that `CR-007`, `openapi.yaml` line 14 and `openapi.yaml` line 426 all cite `NFR-6` for that meaning, which the first draft of chapter 4 had assigned to collection point data separation instead | R1 |
| v0.5 | Week 2 | Kept the NFR identifiers that other documents already cite: mobile viewport usability returns to `NFR-10` because `test-plan.md` section 6 cites it there, the error message requirement takes `NFR-9`, endpoint authorisation takes `NFR-3`, and the audit entry and phone masking take `NFR-11`. An audit of every requirement citation in the repository found this as the only mismatch | R1 |
| v0.6 | Week 3 | Added section 3.7, the acceptance criteria and failure behaviour for `FR-18`: the correct batch, the partly bad batch, the batch invalid as a whole, why per-entry rather than all-or-nothing, and the duplicate-waybill case left for R6 to rule. Added by `#168`, which did not bump the version; this row records it | R3 |
| v0.7 | Week 3 | Status changed from draft to complete for Sprint 1, and the word "draft" removed from the version. The chapter range is unchanged at chapters 1 to 4, which is what this document was scoped to; `PLAN.md` asked for 1 to 7 and has been corrected to match, so the two documents now agree | R1 |
| v0.8 | Week 3 | Updated FR-19 and FR-20 from Should to Could and deferred the recommendation panel (CR-023); confirmed that `shelve later` is outside Sprint 2 (CR-024); clarified FR-18's 50-parcel hard limit, HTTP 400 rejection and manual splitting in section 3.7 (CR-025). | R3 |
| v0.9 | Week 4 | Section 3.5 now states the `CR-028` default fallback instead of saying that no defined fallback exists, and names `CR-028` rather than `CR-027` | R2 |
| v0.10 | Week 4 | Corrected section 3.5 to align with approved CR-029: parcels may remain `registered` with a null `locationId` when no storage location is available. Removed the temporary `PENDING` holding-slot interpretation of CR-028, preserved the deferral of `shelve later`, and retained FR-14 and FR-15 unchanged. | R3 |
| v0.11 | Week 5 | Approved the Must priorities as the product requirements baseline, aligned the header, chapter 3 status and the section 3.0/3.5 approval wording, and recorded that the Sprint 3 release baseline is set by the scope table and the RTM gaps rather than by this approval. No FR priority changed. | R2 |
| v0.12 | 2026-11-29 | Requirements-compliance pass against Lecture 4: aligned ten Should statements with the `should` modal; made FR-19's optional feature conditional; moved the session mechanism out of FR-22 into NFR-6; reframed FR-46 as a cross-cutting data behaviour; reframed NFR-3, NFR-8, NFR-11 and NFR-12 as measurable outcomes; added the lecture's product/organisational/external classification and the document map; corrected the NFR source count. No priority changed; NFR priorities remain proposed. | R1, for R2/R3 review |
| v0.13 | 2026-11-29 | R2 approved all fourteen NFR priorities as Must; the status line and section 4.0/4.6 now record that approval. FR-46 remains a cross-cutting data requirement under the administrator group, explicitly labelled so it is not read as an admin screen. No requirement statement or priority changed beyond the NFR approval. | R1, approved by R2 |
