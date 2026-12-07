# Requirement implementation review — member removal

Owner: Liam Pheng. Instructor: Dr. Litman. Client date: November 29, 2026. Branch: codex/remaining-requirements. **Uncommitted review work; main, the v0.9.1 tag and Render are unchanged. Hours were not edited.**

## Completed review increment

FR-UNIT-03 (Must), all five written acceptance criteria, implemented in the review candidate. DEF-M11-05 is fixed in this candidate; issue #28 stays open until owner review/merge. The current deployed demo still has the previous behavior.

Owners/leaders see a username removal form in the unit roster. POST /units/UNIT_ID/members/remove validates CSRF, session, current membership and management permission before resolving/deleting the target's membership in that unit only. Input is trimmed/lowercased. Unknown users get exactly “Invalid user, remove user request cancelled.” Existing nonmembers get exactly “User is not a member of this unit, remove user request cancelled.” Replay is safe.

Removal retains the account, login sessions, other-unit memberships, authored messages and existing attendance records. Subsequent protected requests using the old session must re-check membership and are denied. Existing downloads or already authorized in-flight requests are not retroactively erased/cancelled; no transaction/concurrency guarantee across authorization and deletion is asserted.

## Management policy to review

The sole unit owner cannot be removed, including by the owner. Leaders can remove ordinary members; only the owner can remove another leader. This preserves the existing owner-only management of leadership roles. No owner-transfer workflow or global-administrator bypass was added. A role change racing the delete does not produce a false success: the delete condition includes the observed target role and reports a changed-membership retry if nothing was removed. Review this policy before merge rather than treating it as a newly approved requirement change.

## Actual verification

- Baseline: four new/expanded acceptance cases failed; AC5's nonadministrator denial already passed through the existing guarded dynamic route. The absent workflow was not misreported as five new failures.
- Candidate: all five FR-UNIT-03 criteria passed; eleven security regressions passed for retained sessions, other units/history, leader rules, owner protection, outsider permissions, CSRF, nonmutating GET, replay and input validation.
- Full suite: **103 passed, 3 strict known expected failures, zero unexpected failures and zero other skips**. All four real MongoDB tests executed, including a new real HTTP server/cookie-session removal check against a disposable MongoDB database.
- The real HTTP check seeded only a unique test_m11_* database on dedicated loopback MongoDB 8.0.17. It verified an actual membership deletion and subsequent HTTP 403 from the guest's already authenticated cookie, with account/session/history still present. All server threads and the owned MongoDB process were stopped. No Atlas access or public-account actions occurred.
- Ruff, fixture/matrix checks and document/secret checks are separate engineering gates. There is no CI run for an uncommitted branch and no claim of Liam Pheng's personal test execution.

Observed structured evidence and source hashes: [member-removal-run.json](member-removal-run.json). The original milestone-11-run.json remains unchanged. The criterion matrix reads this new evidence as a separate overlay, so later work does not rewrite the old milestone history.

## Requirement coverage after the increment

```text
Total requirements: 43
Verified requirements: 9
Verified-requirement coverage: 9/43 (20.9%)
Verified-Must coverage: 7/28 (25.0%)
```

These are verified written-criterion counts, not a percentage of code complete or a claim that every unmapped requirement is absent.

## Files to review

- src/app.py: removal route and permission checks.
- src/templates/unit.html: roster form and explanatory text.
- tests/acceptance/test_m11_criteria.py and test_member_removal.py: five written criteria and security regressions.
- tests/integration/test_mongodb_m11.py: real HTTP/MongoDB persistence and stale-session denial.
- tools/milestone11_matrix.py, docs/traceability.csv and this separate evidence record: current coverage without modifying historical run data.

## Remaining priority

The next S2 feature gap is FR-CHAT-01 / DEF-M11-06: separate named subgroup chats with participant isolation. FR-CLNDR-01's calendar lifecycle and FR-RANK-02's approved rank catalog still need their own implementation/owner decisions. None was silently marked complete here. Review and approve this increment before committing/merging or deploying it.


The later combined [group-chat increment](group-chat-review.md) retains this work and supplies the current full-suite/coverage figures. Counts above describe the first member-removal-only snapshot.
