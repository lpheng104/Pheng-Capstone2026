# Must-feature deployment and verification — December 6, 2026

Owner: Liam Pheng. Instructor: Dr. Litman. Operator: OpenAI Codex assistant, with explicit authorization to push/deploy a review branch and export private deployment configuration. Main and the hours log are unchanged.

## Actual deployed source

Review branch `codex/must-release-2026-12-06`; commit `8a208ddbeab33bfc7b75e1b857e78f41bf08aae1`. [Exact-source CI](https://github.com/lpheng104/Pheng-Capstone2026/actions/runs/47730372798) passed. Render deploy `dep-dcb0teavcj2c73bk3n5g` became Live after a reported 50.5-second deployment starting December 6 at 19:41:13 CST. The specific-commit deployment can use the review branch without merging main. [Updated demo](https://accountabilibuddy-demo.onrender.com).

## Database preparation

A private ordered BSON export and collection metadata were verified before applying additive migrations 0002 and 0003. The existing initial manifest checksum matched. Both new migrations reported APPLIED. A follow-up checked all 26 baseline records: every original field value remained present and unchanged; one existing membership also had the permitted supervisor_id field. That optional addition is reported separately, not represented as an identical byte-for-byte snapshot. No local setup/seed command was used against Atlas. Private configuration and backup contents remain ignored and unpublished. This is not a provider snapshot or a claimed restore rehearsal.

## Hosted performance

The isolated fictional unit contained exactly 50 members, 100 messages, 25 events and 625 responses. After one excluded warm-up, 20 sequential authenticated full HTTP unit-page responses measured p50 380.412 ms and p95 **586.146 ms**, below the 1,500 ms target. Maximum HTML size was **204,688 bytes**, below 512,000 bytes. These are warm sequential observations, not cold-start, concurrency or broader availability guarantees. [Raw samples and fixture counts](evidence/hosted-performance-2026-12-06.json).

## Visible markup inspection

Codex opened and visually inspected the affected views with the harmless script probe in fictional profile/unit/group/message/event fields. Dashboard, unit feed/roster/event/attendance, private group, participants, event confirmation and account/rank forms displayed literal text with no script/handler elements or alert dialogs. The event confirmation was cancelled; no password change was submitted. Existing real units/accounts were not used for this probe. The account was signed out after inspection. This is assistant engineering inspection, not personal execution by Liam Pheng.

## Remaining observation

Visible Chrome keyboard-only verification of register, sign in, message, attendance and sign out is still pending. Automated Chrome completed all five tasks, but that is not substituted for the required visible address-bar/100%-zoom observation. Temporary fictional records will be removed after that check using their exact-ID manifest; cleanup is not yet claimed.

Structured evidence and criterion overrides: [must-hosted-verification.json](must-hosted-verification.json). Earlier local evidence and historical milestone records remain dated and distinct.
