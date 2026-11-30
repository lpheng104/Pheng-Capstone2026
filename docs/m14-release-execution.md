# Milestone 14 published release and rollback execution

Owner: Liam Pheng. Instructor: Dr. Litman. Client date: November 29, 2026 (America/Chicago). Operator: OpenAI Codex assistant with Liam Pheng's authorization and Render sign-in. This is actual deployment engineering evidence, not a student-run clean-machine transcript.

## Release identity and exact-source checks

- [Published demo prerelease v0.9.1](https://github.com/lpheng104/Pheng-Capstone2026/releases/tag/v0.9.1), annotated tag at 9e41d13a2abc0b28960b4d5eb4ff47cfbe696303; source merged in PR #56. The lower version retains all requirements and discloses incomplete Must criteria/S2 defects.
- [Main CI 46339512749](https://github.com/lpheng104/Pheng-Capstone2026/actions/runs/46339512749) passed on the release SHA. [Final PR CI 46339312730](https://github.com/lpheng104/Pheng-Capstone2026/actions/runs/46339312730) recorded **86 passed, four strict expected failures, 2662 warnings, 28.75 seconds**, with all real MongoDB integration checks enabled.
- The application ZIP was built from the release source and published as an asset. Source tag is immutable; these later factual execution records are committed separately and attached to the release. They do not move the tag or change the served application source.
- Known-good tag render-baseline-2026-11-29 was created on November 29 to identify the actual formerly live Render SHA 8c51504cf5a63d63c29b862b6789a9241bf35796. It is not a claim that a historical release tag existed.

## Actual deploy, rollback and restoration

| Phase | Render deploy ID | Source | Start | Public verification completed | Total wall clock |
|---|---|---|---|---|---|
| release-deploy | dep-dc6dnom1egvs73eq2acg | 9e41d13 | 2026-11-29 20:13:54 CST | 2026-11-29 20:15:01 CST | 67.81 s |
| rollback-rebuild | dep-dc6dosk9v7es73dihcng | 8c51504 | 2026-11-29 20:15:28 CST | 2026-11-29 20:17:27 CST | 118.5 s |
| restore-release | dep-dc6dpl0u01pc73c2e5f0 | 9e41d13 | 2026-11-29 20:17:56 CST | 2026-11-29 20:20:18 CST | 142.48 s |

Wall-clock totals include dashboard interaction/waiting plus the final read-only health/login verification, not just Render's build duration. Original deployment's dashboard duration was 46.5 seconds; fallback rebuild's was 47.7 seconds. Structured timestamps and HTTP observations are in [m14-release-execution.json](m14-release-execution.json).

1. In Render Manual Deploy → Deploy a specific commit, selected release SHA 9e41d13. Build logs showed Python 3.12.14, the hash-locked install and successful Gunicorn startup. Dashboard source matched the annotated tag and showed Live. Public /health returned 200 with status=ok and /login returned 200.
2. Selected the older successful baseline deploy's Rollback link. Confirmation showed “No configuration changes since this deploy.” Clicked Rollback to this deploy at 20:15:28 CST. Render returned “Error: could not roll back to deploy dep-dbkka2t9fdbs73bir28g.” Its cause was not provided; no artifact-retention cause is asserted as fact.
3. Used the runbook fallback: Manual Deploy → Deploy a specific commit → baseline SHA 8c51504. The new baseline deploy became Live; both public checks returned 200. The measured rollback total includes the failed native attempt and fallback navigation/build/verification.
4. Restored the release via the recent release deploy's Rollback link. The resulting deploy has source 9e41d13, became Live and passed the same public checks. This native rollback reuses the recent release artifact and is the forward restoration in this rehearsal. It does not undo the Git merge or move the release tag.
5. Auto-deploy was disabled when the specific commit was deployed; the dashboard showed its disabled notice. It remains pinned to the approved release rather than following later documentation merges.

## Database and secret boundary

Neither the migration manifest nor migration runner differs between the baseline and release source. This rehearsal applied no migration, ran no seed, rotated no credential and made no authenticated data mutation. Atlas state was not rewound: existing writes remain through code rollback/restore. This is compatibility reasoning plus startup/health evidence, not a backup restoration test or a guarantee about arbitrary future migrations. No authenticated account/chat read or data-export comparison was performed; /health confirms current database connectivity.

## Explicit missing evidence and submission decision

Liam Pheng reviewed/approved the package and explicitly chose to submit without this candidate's outside-development-machine execution. That required condition remains unmet; assistant-run CI/deployment is not recast as his execution or an instructor-approved substitute. The release notes remain disclosed as AI-drafted and owner-reviewed, not independently human-written. No new independent human visitor report, measured account bill, institution-policy citation or broader course-template license permission was supplied. Hours were left entirely to Liam Pheng.

The local/initial-readiness documents retain their dated pre-publication observations. This execution record supersedes their earlier “not committed/tagged/deployed/rehearsed” status. It does not supersede their accurately reported missing human execution.
