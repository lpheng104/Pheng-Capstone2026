# Milestone 14 review and outstanding approvals

> **Published status, 2026-11-29:** v0.9.1 is published at source 9e41d13 and is the final restored Render source. Exact-source CI passed; a timed real-deploy rollback/rebuild and release restoration were executed. See [release execution](m14-release-execution.md) for identifiers/timestamps, the native rollback failure and fallback, and all remaining evidence limits. Earlier draft/planned statements below describe preparation before publication. Outside-machine owner execution remains deliberately omitted.


Owner: Liam Pheng. Instructor: Dr. Litman. Prepared November 29, 2026. Review branch: `codex/milestone-14-review` in the isolated `.runtime/m14-review` checkout. Initial preparation was uncommitted; the dated owner approval below authorized publication. Current source/evidence is summarized above and in the execution record.

## What to review

| Review | Concrete files / decision | Current status |
|---|---|---|
| Configuration and setup | .env.example; src/configuration.py; src/app.py; script/manage.py; script/record_iteration1.cjs; README §§3–7 | Prepared; Liam Pheng must review, explain and run the final source outside this development machine |
| Handoff and operations | docs/handoff.md, docs/deployment.md, docs/runbook.md §8 | Prepared; actual account transfer, billing/backup/secret inspection and rollback are not certified |
| Version and release prose | VERSION=0.9.1, CHANGELOG.md, docs/release-notes.md | Lower version proposed under the incomplete-specification provision; owner decision and human-written release notes required |
| Legal and notices | LICENSE (unchanged), README SPDX identifier, THIRD-PARTY-NOTICES.md, third_party/licenses | Locked Python inventory prepared; owner must confirm institution IP policy and broader course-template redistribution permission with Dr. Litman |
| Publish / deploy | release-checklist.md and deployment §§3–4 | No commit, merge, tag, release or Render change performed; owner authorization needed after the assignment's pre-commit gate |

## Regular-tier deliverable status

| Deliverable | Evidence / limit |
|---|---|
| Configuration contract and named failures | Implemented in this draft; regression-tested locally; final outside-machine verification absent |
| Secrets | Full fetched-history and public-source Gitleaks scan recorded in validation; ignored private stores excluded; no exposure/rotation claim invented |
| One reproducible setup path | script/setup with native pinned MongoDB; repeatability and local guards checked; no Docker/Compose app installer shipped |
| Outside-machine proof | Not performed for these changes. Liam Pheng cannot do a new run today; earlier reports do not verify this candidate |
| Deployment from release tag | Existing public demo reachable if recorded in hosted observation; current SHA unverified and candidate not deployed |
| Timed real rollback | Numbered procedure prepared; no real-deploy rehearsal or elapsed time recorded |
| Annotated tag and release | Not created/published; 0.9.1 proposed instead of falsely declaring complete 1.0.0 |
| License and inventory | Full Python dependency notices copied; institution/template permissions require owner verification |
| Handoff and bus factor | All template sections filled; seven knowledge items closed by documentation/guards, nine landmines; transfer remains future work |
| Top five issues | Existing #28, #29, #32, #35 and #54 groomed on GitHub; #54 labeled good-first-issue, unassigned; see backlog-handoff.md |
| AI usage | This week's assistance and verification boundaries disclosed; no student signature invented |
| Hours | Not modified; Liam Pheng maintains the log |

## Commit gate and release gate

The assignment's explicit rule is: “Nothing generated may be committed until you have executed it end to end in an environment that is not your development machine, and can explain every line.” That condition is unmet. This package can be reviewed now, but is **not ready for commit under the supplied assignment rules**. Review approval alone is not an execution transcript.

After that run and the review above, Liam Pheng can authorize committing/pushing the review branch. Then exact-source CI and PR review precede merge. Release/tag publication, deployment of the tag SHA, an actual external visitor check, and a timed real-deploy rollback must be evidenced separately. Do not mark the normal tier complete while these remain absent.

This draft does not approve a feature-scope cut or Dr. Litman's acceptance of substituted evidence. It does not change the hours log, deploy/roll back Render, modify Atlas data, rotate a secret or make a paid purchase.


## Owner approval and accepted submission omission — 2026-11-29

Liam Pheng stated that he reviewed everything, approved it and confirmed the reviewed materials, and chose to submit without the outside-machine execution. This records his authorization to proceed with the reviewed changes and his acceptance of that submission omission. The outside-machine execution was not performed and remains an unmet assignment condition; Dr. Litman's acceptance is not asserted. No test result, transcript, rehearsal, historical fact, ownership transfer or human authorship is inferred from general approval. The proposed 0.9.1 version and disclosed limits were included in the reviewed package. Hours remain untouched.


## Publication progress after approval

The reviewed source was committed as c4a15bf7b8dd5a29d1514aa89884bb8d2361b155 in PR #56. Exact-source push CI [46339014018](https://github.com/lpheng104/Pheng-Capstone2026/actions/runs/46339014018) and PR CI [46339055270](https://github.com/lpheng104/Pheng-Capstone2026/actions/runs/46339055270) passed. Later release-record updates supersede the initial draft's “uncommitted” and “no commit authorized” status, without changing the missing outside-machine evidence.

Liam Pheng signed in to Render on November 29. The dashboard showed the actual current successful deploy dep-dbkka2t9fdbs73bir28g at source 8c51504cf5a63d63c29b862b6789a9241bf35796, on Free compute. That observed baseline is separate from the iteration-1 tag. The migration manifest and migration runner have no diff between that source and this candidate. The baseline will receive a newly created dated rollback-identification tag; this does not claim a historical tag existed.
