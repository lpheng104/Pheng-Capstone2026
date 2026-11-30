# Handoff Guide — Accountabilibuddy

> **Published status, 2026-11-29:** v0.9.1 is published at source 9e41d13 and is the final restored Render source. Exact-source CI passed; a timed real-deploy rollback/rebuild and release restoration were executed. See [release execution](m14-release-execution.md) for identifiers/timestamps, the native rollback failure and fallback, and all remaining evidence limits. Earlier draft/planned statements below describe preparation before publication. Outside-machine owner execution remains deliberately omitted.


Owner: Liam Pheng. Instructor: Dr. Litman. Prepared 2026-11-29 from the assignment's code/handoff-template.md. Audience: the engineer inheriting the project without access to its original owner. This is a review candidate, not a completed operational transfer.

## 0. Thirty-second orientation

- **What it is:** Flask/MongoDB web demo for fictional unit messaging, events and attendance intentions.
- **Who uses it:** course reviewers and demo participants; not operational units or sensitive personnel data.
- **Status as of November 29, 2026:** incomplete prototype; demo prerelease 0.9.1 published and deployed at tag source 9e41d13. 1.0.0 is withheld because SRS Must criteria and S2 defects remain unmet.
- **Deployed at:** https://accountabilibuddy-demo.onrender.com (now serving v0.9.1; see release-execution record).
- **Start here:** README.md for the sole script/setup path, docs/architecture.md §0 for implemented boundaries, docs/deployment.md for evidence and publication gates.

## 1. Day one — get it running (target under 30 minutes, not measured)

Native MongoDB 8.0.17, Python 3.12.14 and Git are prerequisites; follow README §3 to start the isolated local server. Do not point this workflow at Atlas.

| Step | Command | Expected result | If it fails |
|---|---|---|---|
| 1 | `git clone https://github.com/lpheng104/Pheng-Capstone2026.git` then `cd Pheng-Capstone2026` | Clone succeeds; verify the published tag before using this candidate | This draft is not in main yet; use the review bundle for the required pre-commit run |
| 2 | `python script/setup` | Ends `SETUP COMPLETE. Next:`; migration and synthetic rows exist | Exact Python/MongoDB pin, loopback server reachable, writable checkout; read the named prerequisite/configuration error |
| 3 | Open `.env` privately and review `.env.example`; `python script/setup` again | Local secrets preserved, `ALREADY APPLIED 0001`, same fixture identities | Missing settings are generated locally; remote URI refused; never paste secrets into support |
| 4 | `.\.venv\Scripts\python.exe script/start` | http://127.0.0.1:5000; keep terminal open | Runbook failure catalogue; do not expose Flask publicly |
| 5 | In second terminal: `.\.venv\Scripts\python.exe script/smoke --mutation-proof` | `SMOKE PASS: direct MongoDB update appeared in rendered HTML; original row restored.` and HTTP-path success | Only local disposable data; confirm the server/DB target and private generated fixture password |

Read the generated SKELETON_PASSWORD privately to sign in as skeleton_member. Complete README's attendance/refresh/logout action. Tests additionally require `$env:M11_MONGO_PORT='27017'` then `.\.venv\Scripts\python.exe -m pytest -q -rx`. Expected counts and actual engineering observations belong in milestone-14-validation.md; strict xfails are open defects, not passed requirements.

## 2. Week one — a ramp that ends in a merged change

1. Read architecture §0 and the ADR index; distinguish implemented behavior from historical Proposed records.
2. Trace an authenticated unit-page GET: `src/app.py` → `src/identity` (session) → `src/unit_access` (membership) → `src/web` → `src/messaging` and `src/scheduling` → `src/persistence` → `src/templates/unit.html`. Mutating form routes still live in app.py.
3. Fix starter issue [DOC-13-01, #54](https://github.com/lpheng104/Pheng-Capstone2026/issues/54), labeled good-first-issue: replace missing-.venv traceback with actionable setup guidance. Likely files: script/start, script/test, script/smoke and a small shared launcher, subprocess regressions, README troubleshooting. Do not silently install dependencies or connect to Atlas. The issue carries acceptance criteria and remains open/unclaimed.
4. Branch `codex/doc-13-01-launcher`, reproduce the missing-environment case in a disposable checkout, make the change, check both missing and existing environments/exit propagation, run full CI and open a PR. Obtain the new maintainer's review and merge only after passing checks. The first merged change is the goal, not a claimed completed handoff.

## 3. Accounts, keys, and who pays for what

| Thing | Where it lives | Currently owned by | Cost | Rotation / transfer step |
|---|---|---|---|---|
| Source repository | GitHub lpheng104/Pheng-Capstone2026 | Liam Pheng | Actual billing not reviewed; no paid feature required by this package | Settings → Collaborators for successor access; if transferring ownership, verify links, protection, Actions and Render authorization before removing old access |
| Deploy target | Render accountabilibuddy-demo; service srv-dbkk7umi0phs73agshig | Liam Pheng; successor not appointed | Free compute observed in Render on November 29; actual bill unmeasured | Invite successor to workspace and verify least-privilege Logs/Deploy/Environment access; confirm plan/billing privately before removing owner |
| Database | MongoDB Atlas project/cluster shown in Liam Pheng's account, exact names kept private | Liam Pheng; successor not appointed | Current tier/bill unverified; do not assume free | Invite successor, identify cluster/database/backup policy privately, create scoped DB user, test new URI, then revoke old user and unneeded IP entries |
| SECRET_KEY | Render Environment; separate ignored local .env | Liam Pheng | No model/API usage charge | Generate new private signing value, set/redeploy, confirm old cookies fail and fresh login works; all sessions/cookies may need renewed login |
| ADMIN_SETUP_TOKEN / ADMIN_USERNAME | Render Environment; separate local .env | Liam Pheng | No separate fee | Rotate bootstrap token and redeploy; keep reserved username unless deliberately changing global-admin identity; token does not reset a registered password |
| Atlas DB-user password / MONGODB_URI | Atlas Database Access + Render Environment | Liam Pheng | Database tier above | Prefer a new scoped user: add it, verify health/login reads with new URI, revoke old user only after verification, record date privately and sanitized confirmation here |
| SKELETON_PASSWORD | Ignored local .env only | Local operator | None separately | Regenerate only against disposable loopback fixture data, rerun setup; never use a real password |
| Runtime model/API keys | None | Not applicable | No runtime AI inference service | No model keys exist; assistant use is development assistance recorded in ai-usage.md |

Account-transfer completion, current billing and backup restore capability have **not** been verified. No successor has been appointed. Native Render rollback can restore old environment values: keep valid credential versions in mind; do not immediately revoke a credential needed by the rollback target. Choose an explicit migration/secret plan first.

No exposed credential has been confirmed by this candidate's scans; see validation for the actual scope/results. A scanner cannot prove that a secret was never exposed. No credential rotation date or rehearsal is invented. If a real finding occurs, rotate/revoke first, then evaluate history cleanup and record the actual date/owner without copying the credential.

## 4. Landmines — things that will bite you

1. **Setup appears to overwrite demo login.** It reconciles skeleton_member's password hash from the stable generated SKELETON_PASSWORD. Use only loopback disposable fixtures; never seed shared Atlas. Setup now rejects remote URIs before writes.
2. **Closing the laptop does not stop the demo.** Render hosts Flask/Gunicorn and Atlas stores data independently. Stop the intended service in its own provider console; never kill an unidentified local process.
3. **New account has an empty dashboard.** Registration does not auto-enroll it; a unit owner/leader adds the exact username. Do not bypass membership checks or treat a setup token as a login password.
4. **There is only one global admin.** ADMIN_USERNAME determines it; giving out ADMIN_SETUP_TOKEN does not create a list of admins. Unit owner/leader is a different privilege boundary; see ADR 0005.
5. **Chat looks stale.** Page refresh is needed; no automatic update channel exists. Nikita Adamov's November 18 hosted feedback is recorded, not claimed fixed. Do not use the unit-wide feed for subgroup-only discussion (DEF-M11-06).
6. **Migration rollback is not a database restore.** Version 0001 is forward-only and checksum-verified. Do not edit an applied manifest, delete its ledger or drop the database to clear a startup error. See runbook §8.
7. **A green test run can hide missing integration coverage.** Set M11_MONGO_PORT to a loopback disposable server. Four strict xfails document real missing features, not accepted Must criteria.
8. **A later merge can change the served source.** Existing Render blueprint auto-deploys main after checks. Pin the release SHA with auto-deploys off and record the actual deployed commit.
9. **Missing .venv still produces poor launcher guidance.** Run `python script/setup` first; DOC-13-01/#54 is a deliberately unclaimed starter fix, not part of this patch.

10. **An old native rollback can fail.** On November 29 Render rejected the old baseline deploy. Use the specific-commit rebuild fallback; identify/timestamp the real source and verify health, then restore the release. See m14-release-execution.md; do not assume a retained build exists.

## 5. Known defects and deferred work

Snapshot November 29. Source of truth: requirements.md, traceability.csv, defect-log.md and live issues. This release does not drop or declare complete any requirement. Deferral below is packaging disclosure; feature-scope changes still need Liam Pheng's approval.

| ID | Severity | Summary | Why it is still open |
|---|---|---|---|
| DEF-M11-05 / FR-UNIT-03 / #28 | S2 | No supported unit-member removal | Not implemented; needs authorized revocation and security regressions before sensitive use |
| DEF-M11-06 / FR-CHAT-01 / #29 | S2 | No independent named subgroup chats | Needs a separate membership/authorization model; unit-wide chat is not equivalent |
| DEF-M11-07 / FR-CLNDR-01 / #32 | S3 | No distinct calendar creation lifecycle | Existing event list is usable; owner must resolve separate lifecycle before change |
| DEF-M11-09 / FR-RANK-02 / #35 | S3 | Rank remains free text, not approved selection list | Approved catalog and server validation absent; do not invent policy |
| DEF-I1-01 / #49 | Previously tracked; not re-triaged this week | Interrupted event cleanup may leave orphan responses | Requires reconciliation/failure injection, no database transaction claim |
| DOC-13-01 / #54 | Documentation/launcher usability | Missing .venv gives traceback | Bounded successor task; setup first is the workaround |

Milestone 12's v0.9.0-rc.1 is a separate unmerged candidate; do not claim its batching, dependency patches or retry-header changes are in this release. New candidate configuration hardening does not implement those fixes.

## 6. AI dependencies

No system feature calls a model; no model pin, prompt store, model key, inference budget, or retirement fallback applies. Development used OpenAI Codex as disclosed in ai-usage.md; this is not a runtime dependency. The volatile runtime services are Render and Atlas: if unavailable, requests fail or app database operations return sanitized 503; recover the service/connection rather than fabricating data. Current cost owner is Liam Pheng, with no verified billing alert recipient or threshold. Before transfer, the successor must set an actual budget notification in both accounts and confirm delivery. No alert is claimed operational.

## 7. What only I know (bus-factor register)

These are observed operational traps, not a claim that Liam Pheng personally supplied each fact. “Closed” means the knowledge is documented or guarded, not that every related feature is implemented.

| Knowledge | Consequence if lost | Now written down at / closure |
|---|---|---|
| Default local app port is 5000; 5010 was an override | Wrong URL looks like outage | README §§3–6; closed by canonical commands |
| Local setup must not write Atlas | Fixture passwords/data could change shared records | script/manage.py loopback + database-name guards; closed by guard and §4.1 |
| Setup token differs from account password | Users rotate wrong secret and remain locked out | ADR 0005, runbook, §3; closed by documentation |
| One configured global admin differs from unit roles | Privilege reassignment could be accidental | §4.4 and ADR 0005; closed by documentation |
| Render deploy provenance differs from reachable health | Old code falsely reported as new release | deployment §4 and §4.8; closed by explicit SHA check |
| Code rollback retains shared database writes | Destructive “restore” could discard valid user changes | runbook §8; closed by no-delete recovery policy |
| Local test variables control skipped real DB tests | Fake confidence from a partial suite | README §7 and §4.7; closed by required coverage check |

## 8. If nobody picks this up

Proposed plan for Liam Pheng to approve: review by May 29, 2027 (six months after this draft). If no successor accepts ownership, stop new registrations, notify demo users, decide whether any lawful data retention is needed with Dr. Litman, export only authorized data privately, revoke service credentials, and delete hosted demo resources only after explicit approval and recovery checks. Archive the GitHub repository after retaining public source/release notices; never place account exports in Git. No deletion or provider shutdown is authorized by this draft.

Proposed README notice: “Accountabilibuddy is archived and unsupported. The public demo is retired. Source remains available under MIT with separate third-party notices. Do not use it for sensitive personnel data; see the known defects and handoff record before restarting.”

## 9. License defense and verification status

MIT permits a successor to reuse and modify this small educational application with minimal source-redistribution friction while retaining attribution and warranty disclaimers. It fits the intended source handoff, but does not grant rights to user data, hosted services, dependencies or course templates under different terms.

LICENSE remains the existing project license; README identifies MIT via SPDX. THIRD-PARTY-NOTICES.md and third_party/licenses preserve all 21 locked Python distribution licenses, including test tools installed by the shared lock. Upstream course-template redistribution permission and institution IP policy have not been verified; Liam Pheng must resolve those with Dr. Litman. Broader license clearance is not asserted.

**Maintainer of record:** Liam Pheng. **Handoff draft date:** 2026-11-29. **Last verified against an outside-machine run of this candidate:** not performed. **Actual ownership transfer:** not performed. Owner review was confirmed on November 29; outside-machine execution and independently human-written notes remain absent; see release-checklist.md.
