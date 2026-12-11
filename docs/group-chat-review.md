# Group-chat requirements — combined implementation review

Owner: Liam Pheng. Instructor: Dr. Litman. Client date: November 29, 2026. Branch: codex/remaining-requirements, isolated checkout .runtime/requirements-review. **Uncommitted, not merged, not deployed. Hours unchanged.**

## Requirements implemented in this review

| Requirement | Written criteria verified | Behavior |
|---|---|---|
| FR-CHAT-01 (Must) | 5 of 5 | Named chats, explicit unit-member selection, duplicate-name cancellation, atomic rejection of invalid participants, leader-only creation |
| FR-CHAT-02 (Should) | 6 of 6 | Add existing unit users; exact unknown/nonunit/duplicate feedback; reject ordinary members |
| FR-CHAT-03 (Should) | 5 of 5 | Remove participants, revoke old-session history/post access, exact feedback, administrator-only control |
| FR-CHAT-04 (Must) | 5 of 5 | Persist private messages with username/time; reject blank/oversize text and nonparticipants |
| FR-CHAT-05 (Must) | 5 of 5 | Stored history, authorized views, revocation, explicit new-user history access, pagination beyond 100 messages |

The prior FR-UNIT-03 increment remains included and green. DEF-M11-06 is fixed in the review candidate; it and issue #29 are not closed as merged/deployed. Existing unit-wide messaging is retained, and old history is not reclassified or moved into private chats.

## Isolation model and policies to review

Group messages live in group_messages, separate from legacy messages. Every group read/post requires both current unit membership and that membership record's identifier in the chat's membership_ids. Knowing a URL, retaining an old login cookie, or being the configured global admin is insufficient. Unit leaders can manage the unit's group names/participant metadata but cannot read message bodies unless selected. The creator is not automatically added; the form defaults to selecting the creator, who can uncheck it when creating a group for others. These policies are explicit for owner review.

```mermaid
flowchart LR
  A[Authenticated request] --> B[Current unit membership]
  B --> C[Membership instance selected in this group]
  C --> D[Messages scoped by unit and group]
  E[Unit removal deletes membership] --> F[Old group assignment becomes inactive]
  F --> G[Unit re-add gets a new membership ID]
  G --> H[Explicit group invitation required]
```

Removing a user from a group retains their account, unit access and authored messages. Removing them from the unit invalidates all old group assignments without requiring a second cross-collection cleanup write. Re-adding them to the unit does not restore private-group access. Old inactive membership IDs may remain in arrays and are ignored; a future cleanup can prune them without granting access. There is no new transaction guarantee: requests already authorized/in flight before revocation are not retroactively cancelled.

Chat names are trimmed, whitespace-collapsed and case-folded for uniqueness within a unit; another unit may use the same name. Initial selection is limited to 1–50 valid current unit users, consistent with the SRS scale assumption. Group management does not alter unit roles/ranks. Messages are limited to 2000 characters and HTML-escaped. Each history page shows up to 100 messages with an Older messages link; stored messages are not truncated. Refresh remains manual.

## Schema 0002 and deployment approval

**This review build requires the new additive migration before startup. Nothing has been applied to Atlas.** New files: migrations/0002_group_chats.json and migrations/group_chats.py. They create strict validators/indexes for group_chats and group_messages, including a unique normalized name per unit. Migration 0001 and its checksum are unchanged; no old users, memberships, messages, events or responses are rewritten.

Local setup now applies 0001 and 0002, then the existing guarded synthetic seed. Repeat setup and the migration CLI report ALREADY APPLIED for both versions. Application startup verifies both ledgers and refuses a missing/changed 0002 rather than silently auto-creating unvalidated collections. A database with preexisting nonempty unversioned group collections is refused before adoption/erasure. Stop writes and use one migration operator; a failed partial application has no ledger completion and must be inspected before retrying.

For a future approved hosted rollout:

1. Identify the actual hosted source, database and owner; verify a recovery/backup plan, retain the existing secrets privately, stop writes and prevent automatic deploys.
2. Use the approved new source with the host-managed MongoDB environment. Run `python -m migrations.run --plan`; expect 0001 plus 0002 and no connection. Review the plan before applying it.
3. Run `python -m migrations.run --apply` from that source with the correct private environment. Expect ALREADY APPLIED 0001 and APPLIED 0002 (or ALREADY APPLIED 0002 on repeat). Never run script/setup or seed against Atlas.
4. Start/deploy the reviewed source only after migration succeeds. Verify health and an authorized fictional two-account group creation/send/remove/re-add flow; record the actual source/deploy and checks. These are future steps, not a claimed deployment.
5. Code rollback to v0.9.1 retains 0001 and ignores the additive group collections; it cannot expose them through legacy unit chat. Group data stays in the database but is unavailable in that old UI. There is no down migration or tested backup restoration; do not delete new collections/ledger rows to roll back code. No new release tag is created by this review.

The ignored review .env is temporary loopback test configuration, not hosted credentials. Owned test servers are stopped. A normal new local checkout should use README's pinned prerequisites and python script/setup; the recorded setup checks here used existing pinned dependencies with --no-install, not a fresh-machine run.

## Actual evidence

- Before implementation: all five FR-CHAT-01 cases failed on the missing workflow.
- Targeted candidate: 26 written group criteria and 13 extra security cases passed.
- Combined full suite: **148 passed, 2 strict expected failures, zero unexpected failures and zero other skips**. All **nine** real MongoDB integration cases ran. The two expected failures are the separate calendar lifecycle and approved-rank selector; they are not counted as passed.
- Real upgrade tests exercised a populated 0001 database, unchanged legacy rows/password hashes, repeatability, unique names across/within units, strict message validation, checksum mismatch rejection and refusal of unversioned group data.
- Real HTTP/MongoDB tests exercised private message persistence, existing-cookie revocation, explicit re-invitation, and unit removal/re-addition without automatic private access. A separate HTTP test retained the earlier unit-removal verification.
- Local setup composition, migration CLI repeat, and real startup/health all passed. All owned temporary database/server resources were stopped; no Atlas or Render actions occurred.

Structured results and source hashes: [requirements-increment-run.json](requirements-increment-run.json). The first member-removal-only run is preserved separately in [member-removal-run.json](member-removal-run.json); original milestone-11-run.json is untouched. These are assistant engineering checks, not Liam Pheng's personal execution or review approval. No remote CI run is claimed for uncommitted work.

## Current written-criterion coverage

Final engineering gates also passed: Ruff, deterministic fixture/matrix checks, specification checks, local Markdown links, configuration drift checking (zero missing required values/zero undocumented reads), two matching builds, and Gitleaks 8.30.1 over 325 fetched-history commits plus public source. The first public-source scan flagged three SHA-256 entries next to auth/password filenames in the evidence manifest; formatting the manifest as explicit path/sha256 records removed that ambiguity without changing digests or disabling scan rules. The final scan had no findings. No real credential exposure or rotation is claimed.

```text
Total requirements: 43
Verified requirements: 14
Verified-requirement coverage: 14/43 (32.6%)
Verified-Must coverage: 10/28 (35.7%)
```

This is evidence coverage, not percentage of code/project complete. The matrix now uses actual selectable-group tests for FR-CHAT-04/05 rather than upgrading old unit-wide tests by inference. No SRS text, priority or scope is cut to increase the count.

## Review files and next gaps

Review src/group_chats, new app routes, three templates/style changes, the migration/initialization changes, acceptance/security/integration cases and traceability overlay. Before any merge/deploy approve the participant/management policy and the explicit migration/rollback plan. No commits or live migrations have been made.

Next known feature gaps remain FR-CLNDR-01 / DEF-M11-07 (distinct calendar creation) and FR-RANK-02 / DEF-M11-09 (an approved rank catalog). Other unmapped requirements/NFRs are still visible in the matrix and are not claimed complete here.
