# Milestone 14 local engineering validation

> **Published status, 2026-11-29:** v0.9.1 is published at source 9e41d13 and is the final restored Render source. Exact-source CI passed; a timed real-deploy rollback/rebuild and release restoration were executed. See [release execution](m14-release-execution.md) for identifiers/timestamps, the native rollback failure and fallback, and all remaining evidence limits. Earlier draft/planned statements below describe preparation before publication. Outside-machine owner execution remains deliberately omitted.


Owner: Liam Pheng. Instructor: Dr. Litman. Date: 2026-11-29. Operator: OpenAI Codex assistant. **These are development-PC engineering observations, not Liam Pheng's outside-machine execution, signature, or release approval.**

## Tested environment and boundaries

Isolated checkout based on main `8283310e1213890f78b959069ca46d7457efd684`, branch codex/milestone-14-review; changed candidate files are uncommitted. Existing Windows development PC, Python 3.12.14; new review-checkout virtual environment installed from the hash lock; native MongoDB 8.0.17 at loopback port 27029, database test_m14_skeleton; Flask HTTP at loopback port 5014. No Atlas connection or writes; no Render deploy or rollback. Review source changed during document preparation, so the final source bundle/manifest identifies the final review snapshot; this is not exact-commit CI.

Successful local check sequence: 2026-11-29T23:15:59.680262+00:00 to 2026-11-29T23:19:30.515857+00:00 UTC, elapsed 210.84 seconds. This measures the local assistant check sequence, not the external reproduction requirement. Structured observations: [local validation](m14-local-validation.json); [first failed attempt](m14-local-first-attempt.json).

## Actual first failure and correction

First attempt: setup and its repeat succeeded, but the all-source configuration checker returned exit 1 for undocumented DEMO_BASE_URL and DEMO_OUTPUT reads in the legacy Playwright recorder. Added both OPTIONAL tool variables with meanings, sources and safe local values. The checker was adapted to make undocumented reads fail rather than print a warning with exit 0. Rerun: zero required settings missing and zero undocumented reads; three advisory notes covered absent optional recording values in the previously generated .env and host-injected PORT not found as a direct source lookup. No output is asserted to be a human tester transcript.

## Successful rerun

| Check | Exit | Seconds |
|---|---|---|
| setup-first | 0 | 5.3 |
| setup-second | 0 | 4.59 |
| setup-repeat-no-install | 0 | 2.09 |
| idempotence-counts-identity-and-private-config | 0 | not timed individually |
| config-all | 0 | 0.19 |
| config-src | 0 | 0.14 |
| lint | 0 | 3.08 |
| pytest | 0 | 174.83 |
| fixture-check | 0 | 0.22 |
| matrix-check | 0 | 0.23 |
| build-first | 0 | 1.09 |
| build-second | 0 | 0.86 |
| deterministic-build | 0 | not timed individually |
| http-smoke | 0 | 2.12 |
| iteration-http | 0 | 10.27 |

Full pytest summary: **85 passed, 4 xfailed, 2662 warnings in 172.99s (0:02:52)**. All three real MongoDB integrations executed; no integration skips. Fifteen new configuration/seed-target regressions are included. The four strict expected failures remain DEF-M11-05, -06, -07 and -09; they are not requirement passes. Existing mock-library warnings remain visible and were not suppressed or represented as fixes.

Repeat setup preserved collection counts, skeleton_member identity and private configuration values; it did not recreate fixture records. Password hashes can be recomputed for the same fixture password, so byte-for-byte database equality is not claimed. Initial setup/seed was only against the dedicated local database. Both deterministic builds matched at the tested snapshot. Build output includes project license, all copied third-party texts, configuration example and successor source/documents; it excludes private runtime/configuration/cache files. A final post-documentation build check is recorded with the review bundle separately because adding documentation changes the artifact's hash.

Real HTTP smoke passed: direct MongoDB mutation appeared in rendered HTML and the original synthetic message was restored. The iteration-one HTTP check passed password-change, message and confirmed event-delete slices on its synthetic fixture; it resets that fixture in its finally block. Partial slices still do not establish complete FR acceptance.

Lint and fixture/criterion-matrix checks passed. The recording script passed Node syntax checking; its optional Playwright video flow was not run. Its private dotenv reads now use the same parser as setup to handle quoted secrets; no credentials were logged. Configuration checks were added to the existing CI workflow, but that changed workflow has not run remotely because no candidate commit was made.

## Supplemental contract-gate regression

After the full 85-pass suite, one additional regression was added to prove that an otherwise complete environment still fails the checker when a source read is undocumented. Its first local harness attempt exposed Windows child-output encoding; the test now explicitly captures UTF-8. Its generated fake source also initially triggered the lexical whole-repository scan, so the fixture lookup is assembled at test runtime rather than appearing as a literal real-source lookup. Final supplemental test: one passed; the final all-source configuration scan again reports zero required missing and zero undocumented. This extra test was run separately, not misreported as part of the earlier full-suite count. The final candidate would collect 90 tests (86 expected passes and four known xfails); that combined final count is a prediction until rerun/CI.

## Secrets scan

Gitleaks **8.30.1**, the existing checksum-verified tool, scanned **322 commits** across fetched Git refs and all Git-tracked/unignored source files on November 29: no findings. script/audit.py deliberately excludes ignored .env, credentials and runtime stores from the public-source stage. No private environment content or raw secret-bearing log is published. This is a scanner result with a defined scope, not proof that no credential was ever disclosed. No exposure or rotation date has been invented; ownership and rotation steps are in handoff §3.

## Static audit and public availability

[Before](m14-readiness-before.json) is a retrospective structural audit of origin/main; [after](m14-readiness-after.json) checks this draft. Scores are mechanical file/guard checks only, not a rubric grade or proof of deployment. The course starter directory did not supply an executable readiness auditor; code/handoff_audit.py makes its ten checks explicit and separately lists the unmet evidence gates.

Read-only public checks at 2026-11-29T23:16:47.838313+00:00: health returned 200/status=ok and login returned 200. See [hosted observation](m14-hosted-observation.json). Source SHA was not obtained from Render; this verifies the existing demo's availability, not deployment of this draft or a release tag. No authenticated public action was performed.

## Remaining evidence

Outside-machine owner execution/explanation; final review/human-written notes; institution/course-template permission verification; exact-commit CI; annotated tag/release; tag-SHA deployment, external visitor evidence and a timed real-deploy rollback remain absent. Hours were not modified. See [review and approvals](milestone-14-review.md). Local owned test processes were cleaned up; final listening-port verification is separate from the test runner's intent to stop them.
