# Changelog

## [1.0.0] — 2026-12-10

- Merge the verified Final-release application and evidence into main while retaining the presentation, retrospective PDF, signed integrity statement and owner-maintained hours records.
- Release includes unit membership removal, private named groups, explicit calendars, Army rank selection and reporting-line authorization; database migrations 0002/0003 are required.
- December 6 evidence records 204 passing tests, 28/28 Must requirements verified and hosted p95 response time of 586 ms. These dated results do not substitute for an independent clean-machine run of this final tag.
- Known gaps: interrupted event cleanup (#49), manual chat refresh, ten requirements not fully verified, missing individual change-request records and final-tag independent human installation evidence. Older milestone documents retain their historical results.
- Final packaging and merge checks are recorded by GitHub Actions on the submitted commit. This release does not claim the normal-tier audit is complete or submit anything to Canvas.

## [Unreleased] — requirement implementation review

### Added
- Initial unit-member selection, explicit calendars, username-driven roles/ranks, Army rank options, reporting lines and scoped leader events; migrations 0002/0003 required. Publication/final observations pending.
- Request-local read batching and security-patched dnspython 2.9.2 / PyMongo 4.18.3 / Werkzeug 3.1.9.
- FR-CHAT-01..05: selectable named groups, participant management, isolated attributed messages and paginated history. All 26 written criteria verified in review; no implicit admin/creator content access.
- Additive migration 0002 for group collections/validators/indexes, required at startup. Existing 0001/legacy data unchanged; review the hosted migration and code-rollback plan before any deployment.
- FR-UNIT-03: username-based authorized unit-member removal; all five acceptance criteria, retained-session denial, other-unit/history preservation, owner/leader safeguards and real HTTP/MongoDB regression coverage.

### Fixed
- DEF-M11-06 in review: distinct private group chats; no tag/deployment change.
- DEF-M11-05 in review: supported member access revocation. Not merged, deployed or included in v0.9.1 yet. Calendar and rank-selector fixes are also present in the December 6 candidate; exact-source verification and deployment are recorded separately.


## [0.9.1] — 2026-11-29

### Added
- Complete configuration contract, dependency license notices, release checklist, deployment guide and successor handoff (Milestone 14 enabling work).
- Required-variable and invalid-configuration regression cases; no claim of new functional requirement acceptance.

### Changed
- Required startup settings no longer silently default the database/admin identity. COOKIE_SECURE rejects typos. Local setup preserves quoted values, validates runtime and server pins, and reports the next command.
- Local seeded setup refuses remote/credential-bearing database URIs and preserves dedicated database-name guards. Build includes license/notice materials and version.

### Fixed
- Packaging/configuration omissions identified during Milestone 14 preparation; these are enabling corrections, not new fixes for the open DEF-M11 defects.

### Known issues
- FR-UNIT-03 / DEF-M11-05 (S2): member removal absent.
- FR-CHAT-01 / DEF-M11-06 (S2): named subgroup chats absent; unit-wide feed is not equivalent.
- FR-CLNDR-01 / DEF-M11-07 (S3): no separate calendar creation action.
- FR-RANK-02 / DEF-M11-09 (S3): free-text rank instead of approved list.
- DEF-I1-01 (#49): event deletion/response cleanup is not atomic; DOC-13-01 (#54): poor missing-.venv guidance; chat requires manual refresh.
- Outside-machine verification, measured rollback, human-written notes and final release/deployment remain incomplete. Version held below 1.0.0; requirements are retained.

## [Milestone 13 documentation] — 2026-11-22

### Added
- README, architecture overview, runbook, onboarding, ADR index and disclosed test evidence; merged by PR #55 at 317e9c0. Documentation did not complete additional FR criteria.

## [Milestone 11 test/feedback increment] — 2026-11-08

### Added
- Criterion matrix, synthetic fixtures, real MongoDB integration checks and defect log.

### Fixed
- Feedback for FR-ACCT-01/06 (DEF-M11-01), FR-ACCT-02 (DEF-M11-02), FR-UNIT-01 (DEF-M11-03), FR-UNIT-02 (DEF-M11-04), FR-CLNDR-02 (DEF-M11-08). Historical CI: 70 passed, four strict known-defect xfails.

## [iteration-1] — 2026-11-02

### Added
- Authenticated password change (FR-ACCT-03), persistent attributed unit messages (partial FR-CHAT-04), event deletion (partial FR-CLNDR-03), recorded demo and subsequent Render/Atlas hosting evidence. Partial traces do not equal full SRS acceptance.

### Known issues
- DEF-I1-01 interrupted cleanup; later Milestone 11 findings above remain open.

## [v0.1.0-skeleton] — 2026-10-25

### Added
- One real browser-to-MongoDB path, hash-locked setup, initial schema/seed, health and HTTP smoke checks, deliberate red and successful green CI evidence.

Historical dates above describe recorded source/release evidence. Standalone v0.9.0-rc.1 is not an ancestor of main and its changes are not incorporated here.
