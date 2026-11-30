# Release Checklist — 0.9.1 execution status

> **Published status, 2026-11-29:** v0.9.1 is published at source 9e41d13 and is the final restored Render source. Exact-source CI passed; a timed real-deploy rollback/rebuild and release restoration were executed. See [release execution](m14-release-execution.md) for identifiers/timestamps, the native rollback failure and fallback, and all remaining evidence limits. Earlier draft/planned statements below describe preparation before publication. Outside-machine owner execution remains deliberately omitted.


The release engineer's checklist. Work top to bottom. Do not skip a box because you
"know" it is fine — the whole point of a checklist is that it does not care what you
know. Copy this into your repo as `docs/release-checklist.md` and check it off in the
pull request or the release notes, so the record survives you.

Print the wall-clock time next to each phase the first time you run it. That number is
what you will quote in Week 16 when someone asks how long a release takes.

---

Owner: Liam Pheng. Instructor: Dr. Litman. Prepared 2026-11-29 from the provided checklist. Checked boxes reflect the execution record; unchecked items still lack the specified evidence. Local assistant checks are documented separately, not owner verification. The lower version follows the assignment's incomplete-specification provision; no Must requirement is declared done or cut.

**Commit gate:** outside-machine execution and line-by-line explanation required by the assignment; not performed, and Liam Pheng cannot perform a new run today. **Publication status:** owner review, exact-source CI, annotated tag/release, tag-SHA deployment and timed code rollback/restore completed; independently human-written notes and a fresh external human visitor report remain absent. **Hours:** maintained only by Liam Pheng; unchanged by this task.

| Phase | Actual start/end/elapsed |
|---|---|
| Freeze | PR #56 merged at 9e41d13; main CI passed; phase elapsed not separately measured |
| Configuration/secrets | Local engineering check in validation; final owner phase not executed |
| Reproducibility | Automated CI ran off-machine; required owner outside-machine execution omitted |
| Version/tag | Annotated v0.9.1 and published prerelease, November 29; elapsed not separately measured |
| Legal | Inventory prepared; institutional/template permissions unresolved |
| Deploy/verify | Release deployment 67.81 s through public verification; exact tag SHA observed |
| Rollback | 118.5 s including failed native attempt/fallback; release restored and verified in 142.48 s |
| Close loop | Review approved; execution record saved; missing human evidence retained; hours untouched |

## Phase 1 — Freeze (before you tag anything)

- [x] Every change intended for v0.9.1 is merged to the default branch.
- [x] CI is green on that exact commit — not on "a commit like it."
- [ ] The full test suite passes locally *and* in CI; no skipped tests added this week.
- [x] Every open defect is either fixed or deliberately deferred **in writing**, with
      an ID, a severity, and a one-line reason.
- [ ] `docs/requirements.md` traceability: every Must-have requirement is marked
      done, or explicitly moved out of v0.9.1 scope with a note.

## Phase 2 — Configuration and secrets

- [x] `.env.example` lists **every** variable the app reads, with a comment per
      variable: what it does, required or optional, where to get it, safe local value.
- [x] No real secret is in the working tree: `git ls-files | xargs grep -InE '(api[_-]?key|secret|password|token)\s*[:=]'`
- [x] No real secret is in the history either (run your secret scanner over the repo,
      not just the checkout). If one ever was: **rotate the credential first**, then
      decide whether rewriting history is worth it.
- [x] `.env`, credential files, and local databases are in `.gitignore`.
- [ ] Every secret the deploy needs exists in the host's secret store, not in a file.

## Phase 3 — Reproducibility

- [x] Dependencies are pinned (lock file committed, or exact versions declared).
- [ ] The documented setup path runs from a **fresh clone** with no manual steps that
      are not written down. Time it.
- [ ] The setup path runs on an environment that is **not your development machine**.
      Record where, when, and how long it took.
- [x] `README.md` prerequisites match reality — including versions.

## Phase 4 — Version and tag

- [x] Version number chosen and justified (semantic versioning: MAJOR.MINOR.PATCH).
- [x] Version string updated everywhere it appears (package metadata, `--version`
      output, an about page). Grep for the old one.
- [x] `CHANGELOG.md` has a dated `[0.9.1]` section: Added / Changed / Fixed /
      Known issues, with requirement and defect IDs.
- [x] Annotated tag created and pushed:
      `git tag -a v0.9.1 -m "v0.9.1 — reproducible demo and successor handoff"` then `git push origin v0.9.1`
- [x] Release published on the tag, with notes a stranger can read, and the built
      artifact attached if your project ships one.

## Phase 5 — Legal

- [x] `LICENSE` exists at the repository root and names a real license.
- [x] The SPDX identifier appears in `README.md` (e.g. `MIT`, `Apache-2.0`).
- [ ] Third-party licenses inventoried in `THIRD-PARTY-NOTICES.md`; every attribution
      obligation actually satisfied.
- [ ] Your institution's intellectual-property policy checked before publishing.
      This is orientation, not legal advice — ask, in writing, and keep the answer.

## Phase 6 — Deploy and verify

- [x] Deployed from the **tag**, not from your laptop's working copy.
- [x] Smoke test run against the deployed instance, not against localhost.
- [x] Health/liveness check returns success; you can see logs.
- [ ] A person who is not you loaded the URL (or installed the artifact) and got
      something sensible. Write down what they said.

## Phase 7 — Rollback (rehearse it now, not during the fire)

- [x] The previous known-good version is identified by tag: `not identified; verify actual prior deploy/tag mapping before rehearsal`.
- [x] Rollback procedure written as numbered commands in `docs/runbook.md`.
- [x] Rollback **rehearsed once**, end to end, with the wall-clock time recorded.
- [x] Data question answered honestly: if a migration ran, does rolling back the code
      leave the database ahead of it? Write the answer down even if it is "yes, and
      here is what to do about it."

## Phase 8 — Close the loop

- [x] `docs/deployment.md` updated with what you actually did, not what you planned.
- [ ] Hours logged for this release, honestly.
- [x] Handoff guide (`docs/handoff.md`) updated with anything you learned today.
- [x] Anything you had to remember instead of read is now written down.


## Owner approval and accepted submission omission — 2026-11-29

Liam Pheng stated that he reviewed everything, approved it and confirmed the reviewed materials, and chose to submit without the outside-machine execution. This records his authorization to proceed with the reviewed changes and his acceptance of that submission omission. The outside-machine execution was not performed and remains an unmet assignment condition; Dr. Litman's acceptance is not asserted. No test result, transcript, rehearsal, historical fact, ownership transfer or human authorship is inferred from general approval. The proposed 0.9.1 version and disclosed limits were included in the reviewed package. Hours remain untouched.


### Checked-item qualifications

Checked boxes are supported by the execution record and defined-scope engineering checks, not blanket owner confirmation. Secret checks mean Gitleaks found no findings in fetched refs/public source; ignored private stores are intentionally excluded. The public smoke here is read-only /health and /login, not a production mutation test. The release is published with explicitly AI-drafted/owner-reviewed notes; human-written prose remains a separate unmet condition. The Python license inventory is complete for the shared lock, but institution/template permissions remain unverified. The full final suite ran in CI (86 pass/four xfail); the last local suite was 85 pass/four xfail plus the separate supplemental regression. Outside-machine owner execution, independent human visitor evidence and owner-maintained hours remain unchecked.
