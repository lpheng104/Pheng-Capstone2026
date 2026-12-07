# Application data inventory

Owner: Liam Pheng. Instructor: Dr. Litman. Prepared December 6, 2026.

Status: Liam Pheng explicitly approved the proposed inventory and additions on December 6, 2026. The end-to-end field comparison passed in the 204-test release preflight. This approval covers the inventory; it does not claim personal test execution or authorize merging to main.

The machine-readable allowlist is [data-inventory.json](data-inventory.json). The comparison includes every application collection, rejects undocumented collections and fields, and exercises registration, login, membership, reporting lines, named/private and unit messaging, calendars, events and attendance. Database IDs are references, not additional personal identifiers such as SSNs.

| Collection | Purpose and collected information |
|---|---|
| users | Username, display name, password hash; passwords are never stored as plaintext. |
| units | Unit name, echelon and creator account reference. |
| memberships | Unit/account references, role, Army rank and optional supervisor membership reference. |
| messages | Unit reference, author account/username, message text and creation time. |
| events | Unit/calendar references, title, scheduled time, location, uniform, instructions, creator and optional authorized membership references. |
| responses | Event/account references and stated attendance intention. |
| sessions | Revocable session token, account reference and expiry. Treat tokens as credentials; never publish records. |
| login_attempts | Username as record key, attempt count and expiry; no client IP address is stored here. |
| group_chats | Unit reference, name and normalized name, participant membership references, creator and creation time. |
| group_messages | Unit/group references, author account/username, message text and creation time. |
| calendars | Unit reference, creator account reference and creation time. |
| schema_migrations | Migration version, manifest checksum and application time. |

Every collection also uses MongoDB's `_id` record identifier. Optional references authorize a particular membership instance, so removal and rejoining do not automatically restore private access.

## Additions requiring review

Migrations 0002/0003 introduce named-group records, explicit calendars, supervisor membership references and event audience membership references. The information supports the requested communication/command features; it adds no email, telephone, GPS, medical or government-identifier fields. Message and event free text can still contain sensitive content if a user enters it: the demo must use fictional data, and this inventory is not a content-filtering guarantee.

Hosting access logs, environment secrets, operator backups and provider backups are separate operational data. They are not application document fields and must remain private. This comparison does not claim that Render or Atlas logs/backups are deleted, nor that a recovery exercise has erased provider copies.

## Approval record

Approved by Liam Pheng on December 6, 2026, in response to the specific inventory-review question. The declared additions and exact allowlist were available for review.
