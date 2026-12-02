# Project Logbook

Guo Yuhui  
Student ID: 14294174  
COMP 3500SEF Group 23, Member 9 (R9)  
GitHub: @RavenG7  
Period: W01 to W08

Task IDs (T-00-07) come from the group plan. PR means a pull request on GitHub. CR means a change record in the change log.

## 1. Weekly log

| Week | Date | Task | Description | Time | Hours | Status | Evidence | With | Problem and fix | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| W01 | 2026-10-07 | T-00-07 | Read the CONTRIBUTING.md file and completed the first commit using the pull request workflow. | 22:00-22:30 | 0.5 | done | PR #24 | - | - | First time using the PR workflow. |
| W01 | 2026-10-08 | T-00-07 | Complete README Team table (10 names + GitHub IDs), create `docs/glossary.md` with Chinese-English terms, and add naming/diagram numbering rules to `CONTRIBUTING.md`. | 14:00-16:00 | 2.0 | done | PR #26, PR #47 | R1 | Markdown table alignment issues; fixed by checking GitHub Preview. | First time managing project glossary and naming conventions. |
| W02 | 2026-10-11 | T-00-06 | Corrected the R7 GitHub account in the README and the team charter, and fixed three broken relative links in the charter. | 20:00-20:45 | 0.75 | done | README.md, docs/05-management/team-charter.md, PR #47 | R1, R7 | @Momoka17 belongs to an unrelated user; R7's own account is @Allen06914, whose display name is Momoka17, so the two were confused. | Action A2 from the week 1 review; committed by R1 on 13 October. |
| W02 | 2026-10-14 | T-00-07 | Updated `docs/glossary.md` to v1.2, adding the parcel statuses, the storage location statuses (available/reserved/occupied/disabled), and the five exception types (no `other`). Added LinYi to the retired terms list with the correct PR references. | 14:00-15:00 | 1.0 | done | docs/glossary.md, PR #132 | R2, R4 | The exception types were previously described in prose inside one entry; moving them into their own table makes the glossary the single source of truth (CR-012). The storage location statuses were initially wrong and were corrected against the ERD and state machine. | Marked as the single-source list for both the state machine and the ERD. |
| W02 | 2026-10-15 | T-20-10 | Reviewed the UI prototype in docs/02-design/ui-prototype.md against the ten Nielsen heuristics and raised seven substantive findings, each converted into a Sprint 2 task. Added a dedicated 375 px mobile assessment. | 20:00-23:00 | 3.0 | done | docs/02-design/usability-review.md, PR #143 | R4, R5 | The prototype only showed the happy path, so the review had to ask for the exception states before it could judge them; also confirmed R4's known limitation that the 375 px viewport has not been verified in the high-fidelity stage. Revised U-03 and U-05 wording after R1's review. | Mobile viewport checked at 375 px; references survey section 7 (9 of 11 residents use a phone). |
| W02 | 2026-10-15 | T-00-08 | Created the repository-wide consistency checklist with 7 sections and 24 checkboxes. | 20:00-22:00 | 2.0 | done | docs/05-management/consistency-checklist.md, PR #134 | R1, R6 | The LinYi codename had been "removed" twice and was still present in six files; the checklist's cross-document section now catches this class of problem before the PR opens. Fixed the "six exception types" wording to five, corrected the branch name rule, and fixed the self-contradiction in section 2 about underscores. | The checklist turns the "P0 pages versus contract" check into a reusable step. |
| W02 | 2026-10-15 | T-00-06 | Reviewed and approved peer pull requests #108 and #110, and updated a teammate logbook filename reference in my own logbook as requested. | 15:00-15:30 | 0.5 | done | PR #108, PR #110 | R7 | The teammate changed their logbook filename, which broke the reference in my file; updated to match the new naming convention. | Chat request from R7. |
| W03 | 2026-10-25 | T-50-11 | Trimmed the report outline from 1125 to 796 body words while keeping all fifteen sections, after a first attempt reached the limit by deleting eight of them. | 09:00-10:00 | 1.0 | done | [PR #213](https://github.com/Django-coder6/3500SEF-Group23-Project-LMS/pull/213) | R1 | The first attempt (`#204`) cut 451 words when 125 were needed, and what it cut was whole sections. It was closed rather than merged. | The outline now records that both drafted chapters still need trimming, so the gap is visible rather than hidden. |
| W03 | 2026-10-25 | T-50-11 | Wrote chapter 1 from the survey findings rather than from assertion: three of seven staff use spreadsheets, two use existing software and two use chat histories; among eleven residents the most cited problem is late or missing notification (4 of 11), among seven staff it is batch registration (4 of 7). | 10:00-12:00 | 2.0 | done | [PR #214](https://github.com/Django-coder6/3500SEF-Group23-Project-LMS/pull/214) | R1, R4 | The first draft cited "lost or mis-filed parcels" as the top problem, which the survey does not support. Both claims came from a suggestion rather than from reading `survey-results.md`. | Every figure in the chapter traces to a row in `survey-results.md`. |
| W03 | 2026-10-25 | T-50-11 | Wrote chapter 2 on the process, and rebuilt the figure list against the actual repository: twelve PlantUML sources, two high-fidelity screenshots, the ERD, the API contract and the test plan — seventeen paths, every one of which exists. | 13:00-15:00 | 2.0 | done | [PR #215](https://github.com/Django-coder6/3500SEF-Group23-Project-LMS/pull/215), [PR #216](https://github.com/Django-coder6/3500SEF-Group23-Project-LMS/pull/216) | R1 | The first figure list named seven paths of which five did not exist. The rebuild was checked with `git ls-tree` before the pull request opened, because a list whose source column is guessed is worthless. | The list's whole value is the source column. |
| W04 | 2026-10-30 | T-50-11 | Wrote chapter 3 (Requirements Engineering) focusing on how the 29 survey responses shaped the product scope, referencing CR-004 and CR-005. Ensured all 47 FR and 14 NFR in SRS are accounted for. | 10:00-12:00 | 2.0 | done | [PR #257](https://github.com/Django-coder6/3500SEF-Group23-Project-LMS/pull/257) | R1 | Word count budget was strictly reduced to 105 words. Had to carefully select only the most critical scope decisions to avoid exceeding the limit. | Verified all survey numbers and CRs against the actual repository files. |
| W04 | 2026-10-30 | T-50-11 | Wrote chapter 4 (System Modeling) focusing on the parcel lifecycle state machine. Explained the reduction from seven states to three (CR-006) and how exceptions are handled separately. | 13:00-15:00 | 2.0 | done | [PR #258](https://github.com/Django-coder6/3500SEF-Group23-Project-LMS/pull/258) | R1 | The 80-word limit meant omitting the other 11 UML diagrams. Focused exclusively on the most critical state machine to keep the section concise and impactful. | Cross-checked state transitions against backend-state-machines.md. |
| W04 | 2026-10-30 | T-50-11 | Updated the drafting status table in `00-outline.md` to reflect that Chapters 1 to 4 are now drafted and within their respective word budgets. | 15:00-15:30 | 0.5 | done | [PR #259](https://github.com/Django-coder6/3500SEF-Group23-Project-LMS/pull/259) | R1 | The original table format had an empty third column. Adjusted the rows to match the exact markdown structure expected by the team. | Ready for PR review. |
| W05 | 2026-11-08 | T-50-11 | Assembled the final report draft (chapters 1-9), achieving a word count of 947 / 1000. Included GitHub URL on the first line, title block, and 3 figure captions. | 09:00-13:00 | 4.0 | done | [PR #314](https://github.com/Django-coder6/3500SEF-Group23-Project-LMS/pull/314), [Issue #292](https://github.com/Django-coder6/3500SEF-Group23-Project-LMS/issues/292) | R1 | The initial word count was 958, which was inconsistent with the final draft. Corrected to the verified 947 words. | Final PDF uploaded to #292. |
| W05 | 2026-11-08 | T-50-11 | Resolved PR CI failures by configuring local Git identity, amending the commit message, and force-pushing. Also audited 3 team logbooks. | 14:00-17:00 | 3.0 | done | [PR #314](https://github.com/Django-coder6/3500SEF-Group23-Project-LMS/pull/314) | R1 | commitlint failed because the commit message started with an invisible whitespace. Fixed via `git commit --amend`. | Found missing logs in R8, missing Task ID in R7, and TBD in R10. Notified R1. |
| W06 | 2026-11-09 | T-50-11 | Replied in the week 5 asynchronous decision thread on issue #284 and took the action to attach the report PDF and close #292. | 19:37-20:08 | 0.5 | done | [Issue #284](https://github.com/Django-coder6/3500SEF-Group23-Project-LMS/issues/284), [Issue #292](https://github.com/Django-coder6/3500SEF-Group23-Project-LMS/issues/292) | R1 | The group had no time left for a meeting, so the vote ran inside the issue; silence would not have counted, so I replied inside the 31-minute window. | 9 AGREE, 0 OBJECT. My action was due 10 November. |
| W06 | 2026-11-11 | T-60-09 | First pass on the final report PDF: fixed the names and student IDs on page 1, kept Figure 2 on the same page as its caption, rewrote the testing paragraph and recounted the body from 947 to 949 words. | - | 4.0 (est.) | done | `docs/07-report/report.pdf`, [Issue #330](https://github.com/Django-coder6/3500SEF-Group23-Project-LMS/issues/330) | R1 | The paragraph said the tests "adequately validated" the system while branch coverage was 64.6%, so I stated which paths are covered and which are gaps. R3's student ID was written as "NA" and was replaced with 14320368 from the team charter. | Four of the five items on the review list; Figure 3 was still open after this pass. |
| W06 | 2026-11-13 | T-60-09 | Set the slide layout with R1, R2 and R3 from their speaker notes and checked every number on the slides against the report of record. | - | 3.0 (est.) | done | `docs/07-report/presentation/`, [Issue #330](https://github.com/Django-coder6/3500SEF-Group23-Project-LMS/issues/330) | R1, R2, R3 | An old coverage figure of 85.9% was still circulating in the speaker notes and was kept off the slides because it is not current. | One layout for four speakers: title, one claim, the file that proves it, one figure. I did not speak in the video. |

33.75 hours across weeks 1 to 6, of which 7.0 are estimates. Rows W01 to W05 follow the repository logbook (`docs/06-logbook/20261011_GuoYuhui_Logbook.md`) row for row, with two placeholders filled in: `PR #<n>` became PR #26 and PR #47, and the first row cites PR #24 rather than PR #23, which belongs to another member. The three W06 rows are new; that file stops at week 5, and the work is evidenced by issue #330.

## 2. Meeting log

### 10-02 Topic selection, 20:00-21:30

- Agenda: choose the topic, give out the 10 roles, agree how to work.
- Plans: topic in by 5 October, team rules written, repository created.
- Who came: all 10. R1 chaired.
- Summary: We chose the parcel collection point system. Everyone knows the problem, and it needs no hardware, so the demo runs on any laptop. The team agreed the system controls no machine, and staff type the records into the web page. Roles went out as written in the charter. Five decisions and three jobs came out of it.
- My part: Took R9, documents. Nothing to write yet. My first document was the glossary a week later.
- Proof: `docs/05-management/minutes/20261002_topic-selection.md`

### 10-05 Week 1 stand-up, 20:00-20:30

- Agenda: check everyone can use the repository, agree week 1 work, agree the rules.
- Plans: `CONTRIBUTING.md` accepted, Monday 20:00 meetings, logbook within 48 hours and pushed before Sunday 21:00, project words fixed, four questionnaires out.
- Who came: all 10. R10 said the automatic checks were green. R3 said classmates cannot reach staff, so we went to the shops.
- Summary: Most of the time went on the rules, because the repository already worked. Two rules mattered to me. Logbook entries are written within 48 hours and pushed before Sunday 21:00. Project words are fixed, and old words are listed with their replacements instead of being deleted. We also agreed daily work goes to `develop`, `main` holds working versions, and nothing merges without one review.
- My part: I took the word list. The old locker words needed the words that replaced them, and the table needed a Chinese column.
- Proof: `docs/05-management/minutes/20261005_week1-standup.md`, `docs/glossary.md`

### 10-11 Week 1 review, 21:00-22:00

- Agenda: show the week 1 work, compare plan with real work, agree what to change.
- Plans: write the task list before a sprint starts. Turn on branch protection before the first commit.
- Who came: all 10. R4 raised the missing task numbers, R6 the status words, R3 fifteen files on a side branch, R1 direct commits to `main`.
- Summary: The plan against real work table was the useful part. 11 issues planned, 11 made. 10 practice pull requests planned, 10 made. 10 logbooks planned, 10 made. We planned 20 resident answers and got 11, and wrote that down instead of hiding it. One finding was two documents disagreeing: the database design had 7 parcel statuses, the requirements document had a different set, and nobody saw it for a week.
- My part: Joined as R9. Documents not agreeing is my job, so I wrote the check list four days later. I also fixed my own logbook, which still had the old period from the template (PR #111).
- Proof: `docs/05-management/minutes/20261011_week1-review.md`, PR #111

### 10-12 Week 1 summary review, 20:00-20:18

- Agenda: each member reports week 1, then the problems, then week 2.
- Plans: week 2 is requirements and the first design, requirements chapters 3 to 7, database design fixed, API endpoints added.
- Who came: R1, R2, R4, R5, R6, R7, R8 and me. R3 and R10 were away, so their parts were not reported.
- Summary: The leader put his own mistake on the record first. The plan had task lists for later weeks but not for weeks 1 and 2, so only 6 of 10 members had planned work. R4's 544 lines of diagrams had no task number. Four problems followed. The plan gap was fixed by PR #60. A side branch had made up survey data. The README pointed at a stranger's account. And the parcel had 7 states while the handover API took the staff name from the browser instead of the login.
- My part: R1 asked me about the R7 link and I took the job. The commits that landed it on 13 October were made by R1, so I do not count the fix as my work.
- Proof: `docs/05-management/minutes/20261012_week1-summary-review.md`

### 10-12 Week 2 stand-up, 20:00-20:30

- Agenda: give out week 2 task numbers, confirm each person's tasks, collect blockers.
- Plans: 27 tasks with numbers. API document work moved to R10. The location suggestion became a two person task. Half the requirements to tests table moved to R8.
- Who came: R2 to R10. R1 was five minutes late. R6 said the backend lead had too much for one week.
- Summary: This meeting unblocked the design work, because R4's diagrams had been waiting for task numbers since week 1. Three of the five decisions moved work away from the two busiest people. The parcel state decisions were announced here, so the problems they fixed had already been raised in the week 1 review. Every blocker became a decision or a job with a date.
- My part: I got two tasks, the usability check and the check list, and finished both on 15 October. The glossary update went in the same day (PR #132).
- Proof: `docs/05-management/minutes/20261012_week2-standup.md`, PR #132, #134, #143

### 10-15 Design review, written, no meeting

- Agenda: review the structure, the database, the API and the screens, and give every problem an owner and a date.
- Plans: accept the four design documents as the base for week 3, add the resident parcel list to the API document, keep the location suggestion a suggestion.
- Who came: R6 led. R1, R2, R3, R4, R5, R6, R7, R8 and R10 reviewed. I was not one of them, and no meeting took place.
- Summary: The review checked 11 things and all passed, including the parcel states, the exception types and the rules that stop two staff booking the same shelf. It then listed 6 problems. Two were fixed while the review was being written and stayed in the table so the record shows what changed. Two were left open. A parcel could be registered but not given a shelf, and a resident who lost the pickup code had no way to get it again.
- My part: Not a reviewer here. Three of the review's screen findings are the same issues as three in my usability check that day: the missing resident parcel list, the old sidebar colours, and the unchecked 375 px view.
- Proof: `docs/05-management/minutes/20261015_design-review.md`, `docs/02-design/usability-review.md`

### 10-16 Requirements walkthrough, 19:00-20:00

- Agenda: check four changed requirements against five tests, valid, consistent, complete, realistic and testable.
- Plans: R3 edits the requirements document, R8 updates the requirements to tests table and adds cases, R2 raises more change records.
- Who came: R2 led. R1, R3, R4, R5, R6 and R8 came. I did not.
- Summary: Each requirement was read out and checked. A problem only counted as closed if a document, a change record, a pull request or a test case proved it. The clearest case was the batch upload. The API document already said each row is checked on its own, so one bad row does not throw away the file, but the requirements document said nothing about it and had no test conditions. The gap was in the document, not the code, and it stayed open with an owner.
- My part: I was away, so nothing to claim. The status words the meeting checked are the ones I put into the glossary the day before. What I took from the minutes: the API saying it is not the requirement saying it.
- Proof: `docs/05-management/minutes/20261016_requirements-walkthrough.md`

### 10-21 Priority review, written, no meeting

- Agenda: compare what each user group asked for with what it costs another group.
- Plans: batch registration becomes a must and the first staff feature. The location suggestion drops to a should and stays a suggestion staff can ignore.
- Who came: R2 decided, R1 wrote it. I was not involved.
- Summary: The record exists because two earlier decisions had no written reason. Staff put batch registration first, 4 of 7 named it as their main problem. Residents put late or missing notices first, 4 of 11. Those are not the same request, and one of them costs staff time. Each group got one thing and lost one thing. The location suggestion was not cut because a resident can ignore it, and 0 of 7 staff had asked for it.
- My part: Not part of this. It matters to me later, because both decisions changed what the report says about scope, and chapter 3 names them with the survey numbers (PR #257).
- Proof: `docs/05-management/minutes/20261021_priority-review.md`, CR-003 and CR-004

### 10-22 Week 2 review, written, no meeting

- Agenda: review weeks 1 and 2, close what did not finish.
- Plans: answer the open questions in writing. Question 8 asked what to do with a report task that wanted chapters the 1,000 word limit cannot hold.
- Who came: R1 wrote it from the repository. I read it.
- Summary: Week 2 delivered the design documents and the requirements. The review is a table of files with size and location, so a reader can open them instead of trusting them. Question 8 changed my work. That task wanted two chapters with captions before anyone measured the limit. At 1,000 words those chapters cannot exist, so the task was replaced rather than quietly made smaller. The replacement became my job for the rest of the project.
- My part: My answer was to plan the report as 9 chapters with a budget for each. The first step was cutting the outline from 1,125 to 796 words with all 15 sections kept (PR #213). I also wrote down that my first try (PR #204) failed by deleting sections.
- Proof: `docs/05-management/minutes/20261022_sprint1-review.md`, PR #204, #213

### 11-02 Week 3 and 4 review, written, no meeting

- Agenda: review weeks 3 and 4 against release v0.2.0.
- Plans: bring the report into week 5 with chapters 1 to 4 written, and check every number against the repository before writing it down.
- Who came: R1 wrote it from the repository, tracked in issue #185. I read it.
- Summary: Weeks 3 and 4 are where the plan met the code. All 11 tasks in week 3 closed and all 5 in week 4. The release was tagged, not just described. For documents, the useful part is that a task can close on a pull request that brings in a chapter still too long. So I used the same rule: a chapter is done when its word count is measured, not when it reads well.
- My part: Four report chapters were mine in this period. I wrote chapters 3 and 4 on 30 October (PR #257, #258) and updated the outline table so the group could see each word count (PR #259). Chapter 4 explains why the parcel has 3 states instead of 7, and I checked every arrow against the backend state machine.
- Proof: `docs/05-management/minutes/20261102_sprint2-review.md`, PR #257, #258, #259

### 11-09 Week 5 chat vote, 19:37-20:08

- Agenda: decide on release v0.3.0 and what to finish before the week 5 deadline.
- Plans: each member writes AGREE or OBJECT and names the issue for their own work. The report PDF goes into #292.
- Who came: 9 agreed, nobody objected, in a 31 minute window. I replied.
- Summary: The group had no time left for a meeting. A decision that only lives in a chat does not count, so the vote ran inside issue #284, and the issue records the time, the channel and each reply. Each member had to write AGREE, because saying nothing is not agreeing. Most of it was about v0.3.0 and about a serious bug found by opening the whole system on port 80, not by a test.
- My part: I replied inside the window. My job was the report PDF and closing #292 by 10 November. I did the checks myself: GitHub link on the first line, word count measured, every number read again from the repository.
- Proof: `docs/05-management/minutes/20261109_week5-async-decision.md`, issue #284, #292

### 11-29 Requirements approval, note, no meeting

- Agenda: record that the product owner approved the 14 non functional requirement priorities, and the label for FR-46.
- Plans: the approved list becomes the report's scope statement.
- Who came: R2 decided, R1 wrote it. I was not involved, and the note says no meeting happened.
- Summary: A one page note, here because it changes a number the report quotes. The 14 requirements were "Must (proposed)" before it and "Must (approved)" after, so the report's line about 46 approved must-have requirements is accurate. FR-46 needed a label instead of a priority, because no single feature delivers it.
- My part: Did not take part. It was written after I stopped working in the repository, so it is the last document my check list should have caught and did not.
- Proof: `docs/05-management/minutes/20261129_requirements-approval.md`

## 3. What I did for the project

- Kept the glossary as the one place where project words are defined. My v1.2 update added the parcel statuses, the four location statuses, the five exception types and the old words with their replacements (PR #132, CR-012).
- Wrote a check list of 7 parts and 24 checks to run before opening a pull request (PR #134).
- Reviewed the prototype against ten usability rules, found 7 problems and turned each into a task. Also checked the phone view at 375 px (PR #143).
- Added file naming and diagram numbering rules to `CONTRIBUTING.md` (PR #26).
- Read and approved two teammates' pull requests (PR #108, #110).

## 4. What I did for the report

The report has a 1,000 word limit, so each chapter had a budget.

- Cut the outline from 1,125 words to 796 and kept all 15 sections (PR #213).
- Chapter 1, written from the survey numbers: 3 of 7 staff use spreadsheets, 2 use software, 2 use chat, and 4 of 11 residents say late or missing notices (PR #214).
- Chapter 2 on the process, plus a figure list rebuilt from real files, 17 paths in all (PR #215, #216).
- Chapter 3 on requirements, built on the two scope decisions from the survey (PR #257).
- Chapter 4 on system modeling, built on the parcel state diagram (PR #258).
- Kept the word count of each chapter up to date in the outline (PR #259).
- Put chapters 1 to 9 together at 947 words (PR #314). Then one pass on the final PDF: fixed the names and student IDs on page 1, put Figure 2 on the same page as its caption, rewrote the testing paragraph and recounted to 949 words (issue #330).

## 5. What I did for the presentation

- Set the slide layout with R1, R2 and R3 on 13 November, working from their speaker notes.
- One layout for all four speakers: title, one claim, the file that proves it, one figure.
- Checked every number on the slides against the report. An old 85.9% coverage figure was left out because it is not current.
- I did not speak in the video. R1, R2 and R3 presented.

## 6. What I learned

To me software engineering is teamwork, not one person showing off code. Scrum mattered here: five sprints, a Monday stand-up, a retrospective after each one, and ours did change how we worked. The week 1 retrospective is why the task table was written before a sprint started and why branch protection went on before the first commit.

I also learned the work is not for ourselves. The SRS has 47 FRs and 14 NFRs from the users, and each one has to reach design and tests, not just please us. Our own report says plainly that 11 of the 32 Must requirements were implemented and tested, 6 are contract only, 2 are partial and 13 were not built. Writing that down was harder than claiming everything was done.

Two of my own mistakes are worth keeping. I deleted eight sections to fit the word limit instead of planning a budget, and I let a sentence about the top resident problem through without checking the survey. Both were fixed, but only after I read the source again.

## 7. Use of AI

I used AI for wording only, not for facts. ChatGPT and Claude for phrasing, and a DeepSeek chat in week 1 for Markdown table syntax.

In week 3 my draft of chapter 1 said "lost parcels" was the top resident problem. That sentence came from an AI suggestion, not from the survey file, and the survey does not say that. I found it by reading the survey again and rewrote the chapter with the real numbers. It is in the week 3 row above.

No AI wrote a finding, a word count or a survey number for me. Every number in my chapters and in this logbook was read from the repository, and the word counts were counted from the files.
