# Must-requirement release review

Owner: Liam Pheng. Instructor: Dr. Litman. Prepared December 6, 2026.

## Build to review

This local candidate combines the earlier unit-removal/private-group increment with initial unit-member selection, explicit calendars, username-driven role/rank assignment, an Army rank selector and live reporting-line authorization. It also batches unit-page reads and updates dnspython to 2.9.2, PyMongo to 4.18.3 and Werkzeug to 3.1.9 after the December 6 advisory scan.

No requirement priorities or acceptance thresholds were reduced. The final frozen application/test-source preflight passed 204 tests in each of ten consecutive runs (roughly 28–31 seconds each), with all real MongoDB cases enabled and no skips/expected failures. These are engineering checks, not personal execution by Liam Pheng. See [local verification](must-local-verification.json), [browser automation](must-browser-verification.json) and the [matrix](traceability.csv). Following authorized review-branch deployment, the matrix records 28/28 Must requirements verified. Hosted p95 was 586.146 ms, visible markup inspection passed, and Liam Pheng reported the manual Chrome keyboard checklist successful. The final record distinguishes that owner report from assistant-run checks. See [actual deployment](must-deployment-2026-12-06.md). The hours log is unchanged.

## Permission behavior

Owners assign leadership roles and reporting lines. Rank by itself never appoints a leader. A leader with an explicitly assigned junior non-NCO rank loses management permission on the next request. Existing blank-rank leaders retain legacy role-based access until their rank is explicitly assigned. Corporal is an NCO option; the catalog follows the [Army rank reference](https://www.army.mil/ranks/), checked December 6, 2026.

Explicit reporting lines constrain leaders to their descendants. Legacy ordinary members without a reporting line remain in the flat unit leadership scope. Removed or broken membership links fail closed for leaders and require owner reassignment. Unit-wide chat and roster remain shared unit information; private group participation is explicit and does not follow rank. New leader-created events have membership-instance audiences and current-chain checks; existing unit-wide events retain their prior visibility.

## Data review

Review [the inventory](data-inventory.md) and its [exact field allowlist](data-inventory.json). Added information consists of group/calendar records, supervisor membership references and optional event audience membership references. No telephone, email, GPS, medical or government-identifier field is added. Liam Pheng approved this inventory on December 6; the end-to-end comparison passed. This does not assert personal execution by Liam Pheng.

## Deployment and compatibility

1. Keep the existing Render service and private configuration. Record the current live SHA/deploy ID and retain its rollback path. The dashboard still showed release source `9e41d13a2abc0b28960b4d5eb4ff47cfbe696303` when checked December 6.
2. Snapshot the configured Atlas application database into a private ignored backup and verify the snapshot before applying migrations. Never publish that backup, credentials or session tokens.
3. Apply checksum-verified migrations 0002 and 0003 using the reviewed source. Do not run local setup or seed against Atlas. 0002 adds private-group collections. 0003 adds calendar records for units with existing events and permits optional command/calendar fields; it preserves existing event/account/message documents.
4. Deploy the exact approved Git commit after its CI passes. Startup refuses missing or altered migration ledgers. A branch deployment may leave main unchanged; no branch or commit is published without resolving Liam Pheng's earlier no-GitHub-commit instruction.
5. Verify health, authenticated fictional workflows and the hosted benchmark. Record actual SHA/deploy ID, dataset counts and measurements. A health response alone is insufficient evidence.

Code rollback to v0.9.1 ignores the new collections/fields and does not rewind Atlas data. Do not delete new collections or ledger records as a rollback shortcut. This is schema compatibility reasoning; it does not substitute for a tested restore of a private backup.

## Last four Must requirements

| Requirement | Remaining evidence |
|---|---|
| NFR-PERF-01 | Exact deployed candidate; fictional 50-member/100-message/25-event dataset; one excluded warm-up and 20 authenticated GETs; p95 at most 1,500 ms. |
| NFR-SEC-04 | Escaping regressions plus visible inspection of every affected view, including group names/messages, with no alert or injected element. |
| NFR-PRIV-01 | End-to-end document-key comparison with zero outside-inventory fields and actual owner approval of additions before merge. |
| NFR-ACCSS-02 | Five core tasks in Chrome at 100% zoom using only the keyboard, starting at the address bar; visible focus and logical order. Automated headless results are supplemental. |

## Publication authorization

Liam Pheng requested updating Render and completing the last four requirements on December 6. An earlier instruction prohibited GitHub commits. Liam Pheng explicitly superseded it on December 6 by authorizing “Push and deploy a review branch” and approving the proposed inventory. Main must remain unchanged. This authorizes publication/deployment of this candidate, not a claim that every pending observation has passed or that Liam Pheng personally performed the engineering checks.
