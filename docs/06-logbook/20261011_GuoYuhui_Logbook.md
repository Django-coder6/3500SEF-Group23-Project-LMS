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
| W01 | 2026-10-07 | T-00-07 | Read `CONTRIBUTING.md` and opened my first pull request | 22:00-22:30 | 0.5 | done | PR #24 | - | - | First pull request |
| W01 | 2026-10-08 | T-00-07 | README team table, glossary terms, naming and diagram rules in `CONTRIBUTING.md` | 14:00-16:00 | 2.0 | done | PR #26, PR #47 | R1 | Table alignment broke in GitHub; checked the preview | First glossary work |
| W02 | 2026-10-11 | T-00-06 | Fixed R7's GitHub account in the README and charter, plus three broken links | 20:00-20:45 | 0.75 | done | PR #47 | R1, R7 | `@Momoka17` is a stranger; R7 is `@Allen06914` | A2 from week 1; committed by R1 |
| W02 | 2026-10-14 | T-00-07 | Glossary v1.2: parcel and location statuses, five exception types, retired terms | 14:00-15:00 | 1.0 | done | PR #132 | R2, R4 | Exception types were prose; moved into a table. Location statuses were wrong, fixed from the ERD | CR-012 |
| W02 | 2026-10-15 | T-20-10 | Prototype review against ten heuristics, 7 findings, 375 px check | 20:00-23:00 | 3.0 | done | PR #143 | R4, R5 | Only the happy path was shown; asked for the error screens | 9 of 11 residents use a phone |
| W02 | 2026-10-15 | T-00-08 | Consistency checklist, 7 sections, 24 checks | 20:00-22:00 | 2.0 | done | PR #134 | R1, R6 | Retired term still in six files; added a cross-document check | From four repeat failures |
| W02 | 2026-10-15 | T-00-06 | Approved PR #108 and #110, fixed a logbook link in my own file | 15:00-15:30 | 0.5 | done | PR #108, PR #110 | R7 | A teammate renamed his logbook and the link broke | Asked by R7 |
| W03 | 2026-10-25 | T-50-11 | Outline cut from 1,125 to 796 words, all 15 sections kept | 09:00-10:00 | 1.0 | done | PR #213 | R1 | First try (PR #204) deleted 8 sections; closed | - |
| W03 | 2026-10-25 | T-50-11 | Chapter 1, written from the survey findings | 10:00-12:00 | 2.0 | done | PR #214 | R1, R4 | Draft said "lost parcels"; the survey says late notice | Every number traced to the survey |
| W03 | 2026-10-25 | T-50-11 | Chapter 2 on process, figure list rebuilt from the repository | 13:00-15:00 | 2.0 | done | PR #215, PR #216 | R1 | 7 paths listed, 5 did not exist | 17 paths, checked with `git ls-tree` |
| W04 | 2026-10-30 | T-50-11 | Chapter 3 on requirements engineering | 10:00-12:00 | 2.0 | done | PR #257 | R1 | 105-word budget, so only the scope decisions | Covers 47 FR and 14 NFR |
| W04 | 2026-10-30 | T-50-11 | Chapter 4 on system modeling, parcel state machine | 13:00-15:00 | 2.0 | done | PR #258 | R1 | 80-word budget, so 11 other diagrams left out | 7 states to 3 (CR-006) |
| W04 | 2026-10-30 | T-50-11 | Drafting status table in the outline | 15:00-15:30 | 0.5 | done | PR #259 | R1 | Third column was empty | - |
| W05 | 2026-11-08 | T-50-11 | Assembled chapters 1 to 9 at 947 of 1,000 words, link on line 1 | 09:00-13:00 | 4.0 | done | PR #314, issue #292 | R1 | Counted 958 first; the file was 947 | PDF on #292 |
| W05 | 2026-11-08 | T-50-11 | CI fixes, five numbers checked, three logbooks audited | 14:00-17:00 | 3.0 | done | PR #314 | R1 | commitlint failed on an invisible space | R8, R7, R10 gaps reported to R1 |
| W06 | 2026-11-09 | T-50-11 | Replied in the week 5 vote, took the report PDF and #292 | 19:37-20:08 | 0.5 | done | issue #284, issue #292 | R1 | No time for a meeting; the vote ran on the issue | 9 AGREE, 0 OBJECT |
| W06 | 2026-11-11 | T-60-09 | Final PDF: page 1 names, Figure 2 with caption, testing paragraph, word count | - | 4.0 (est.) | done | `docs/07-report/report.pdf`, issue #330 | R1 | "Adequately validated" at 64.6% branch coverage; recounted 947 to 949 | Four of five review items |
| W06 | 2026-11-13 | T-60-09 | Slide layout with R1, R2 and R3, every number checked | - | 3.0 (est.) | done | `docs/07-report/presentation/`, issue #330 | R1, R2, R3 | An old 85.9% figure was still in the notes | I did not speak in the video |

33.75 hours across weeks 1 to 6, of which 7.0 are estimates. Rows W01 to W05 record the same work as the repository logbook (`docs/06-logbook/20261011_GuoYuhui_Logbook.md`), written shorter, with two placeholders filled in and the first row citing PR #24 rather than PR #23, which belongs to another member. The three W06 rows are new: that file stops at week 5, and the work is evidenced by issue #330.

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

I used AI as a checking tool, not as a writer. Four things.

Word count. The report has a 1,000-word limit, so I pasted a chapter in and asked where the budget was going. It counts faster than I do, but the number that went into the logbook was counted from the file.

Shortening. When a chapter was over budget, I asked which sentences could go and then decided myself. In one case the answer was "delete eight sections", which was wrong, so I ignored it and cut section by section instead.

Reading my own text back. A paragraph that looked fine to me sometimes did not say what I meant, and having it restated made that obvious.

Checking the repository against my checklist. I gave it the checklist and a set of files and asked which ones had a version header that disagreed with the revision history, links that no longer resolved, or a retired term still in place. It found candidates quickly, but every hit had to be opened and confirmed, because some were false.

No AI wrote a finding, a word count or a survey number in my name. One sentence in my week 3 draft of chapter 1 said "lost parcels" was the top resident problem. That came from a suggestion, not from the survey, and I removed it after reading `survey-results.md`. It is still in the week 3 row above.

