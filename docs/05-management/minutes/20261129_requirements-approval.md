# Requirements approval — NFR priorities and FR-46

| Item | Detail |
|---|---|
| Type | Approval note (R2 decision, recorded by R1) |
| Date | 2026-11-29 |
| Decision owner | R2, Product Owner |
| Recorder | R1, Project Lead |
| Participants | R2, R1 |
| Source | R2's explicit approval relayed to R1; no synchronous meeting or chat window is claimed |
| Status | Recorded |

## Decisions

1. **NFR priorities.** R2 approved all fourteen non-functional requirements as
   `Must`. They are no longer `Must (proposed)`. SRS v0.13, RTM v1.3, the report
   and change record CR-039 record the approval.
2. **FR-46 classification.** R2 delegated the placement decision to R1. R1
   decided to keep the approved `FR-46` identifier but label it a
   **cross-cutting data requirement**, not an administrator screen. Creating a
   new `DR-` identifier would change the 32-FR baseline, the role counts and the
   RTM for no additional clarity in the report. SRS 3.4 and report Appendix B
   carry the label.

## Effect

- SRS v0.13: NFR priorities approved; FR-46 labelled cross-cutting data.
- RTM v1.3: the fourteen NFR priority cells are `Must (approved)`; NFR-10 and
  NFR-13 are partial, not verified.
- Report: “46 approved Must requirements” is now accurate.
- Change log: CR-039 records the approval and the FR-46 decision.

## Limits

This is an approval note, not a formal asynchronous thread under
`minutes/README.md`. It records R2's explicit approval and R1's classification
decision; it does not claim a chat window, attendance list or votes. If a formal
thread is required, R2 should confirm in the group chat and R1 should record the
window, responders and outcome in a new decision record.
