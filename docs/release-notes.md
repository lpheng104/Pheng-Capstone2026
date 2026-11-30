# Accountabilibuddy 0.9.1 — owner-reviewed demo prerelease

**AI-drafted and reviewed/approved by Liam Pheng on 2026-11-29. Not independently human-written; this authorship limitation remains disclosed. Prepared for publication as an incomplete demo prerelease.**

This candidate packages the existing fictional-data web demo and documents how a successor can set it up, operate it and identify its limits. It strengthens configuration validation and local seeding safety; it does not complete the specification.

Added: complete configuration contract, 21-distribution license inventory with preserved texts, deployment/rollback procedures, handoff and bus-factor register.

Changed: missing required settings fail at startup with the variable name; unsafe cookie flags fail rather than silently disabling secure cookies; local setup checks pinned runtime/server and rejects remote seed targets. The deterministic build includes licensing and configuration documents.

Known issues: FR-UNIT-03 (DEF-M11-05) member removal, FR-CHAT-01 (DEF-M11-06) separate group chats, FR-CLNDR-01 (DEF-M11-07) distinct calendar creation, and FR-RANK-02 (DEF-M11-09) approved rank selection remain incomplete. Event-delete cleanup risk DEF-I1-01 remains open. Messaging requires refresh. This is a demo for fictional data, not a production personnel system.

Version 0.9.1 is deliberately below 1.0.0 because Must-have criteria and S2 defects remain unmet. No requirement is cut by publishing a lower version. Outside-machine reproduction, timed real-deploy rollback, tag publication and tag-specific deployment remain release gates, not completed achievements.

Liam Pheng elected to submit without this candidate’s outside-machine execution. That evidence remains absent; instructor acceptance of the omission is not asserted.
