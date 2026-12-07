# Accountabilibuddy — Presentation Demo Script

**Presenter:** Liam Pheng  
**Instructor:** Dr. Litman

## Header

Demo target:      Hosted review demo
URL:              https://accountabilibuddy-demo.onrender.com/login
Account used:     <fictional-demo-admin> / password stored privately
Seed command:     No presentation-specific hosted seed command exists.
Reset command:    No presentation-specific hosted reset command exists.
Network needed:   Yes
Third-party services: Render hosting and MongoDB Atlas
Time budget:      7 minutes

## Preparation — Complete Before Presenting

- Create a fictional presentation administrator account.
- Prepare a fictional unit named Presentation Demo.
- Add two fictional members to the unit.
- Ensure the unit has a calendar.
- Reserve Demo Coordination as an unused group name.
- Reserve Presentation Formation as an unused event title.
- Copy this message: "Formation confirmed for 0900."
- Open the application and wake Render beforehand.
- Record and test the fallback with Wi-Fi disabled.
- Never run local setup or seed commands against Atlas.

Use fictional records only; do not display real credentials,
private conversations, or database connection settings.

## Step Table

| # | Do exactly this | Expect exactly this | Sec | Satisfies | If it fails |
|---|---|---|---:|---|---|
| 1 | Open the prepared login tab and sign in using the fictional administrator account. | The authenticated dashboard appears. | 30 | FR-ACCT-04 | Retry once, then switch to the recorded login segment. |
| 2 | Open Presentation Demo and show its roster. | The prepared fictional members and their assigned ranks are visible. | 30 | FR-RANK-02 — demonstrates stored rank assignments | Switch to the recorded roster segment. |
| 3 | Create Demo Coordination and select the two prepared members. | The named group opens with the selected participants. | 60 | FR-CHAT-01, FR-CHAT-02 | Show the prepared group in the recording. |
| 4 | Paste and send "Formation confirmed for 0900." Refresh the group page. | The message appears and remains after refreshing. | 45 | FR-CHAT-04, FR-CHAT-05 | Switch to the recorded messaging segment. |
| 5 | Return to the unit calendar and create Presentation Formation using the prepared date, time, location, uniform, and details. | The new event appears with the entered information. | 75 | FR-CLNDR-02 | Switch to the recorded event-creation segment. |
| 6 | Sign out, then attempt to reopen the protected unit page. | The application requires authentication again. | 30 | FR-ACCT-05 | Switch to the recorded logout segment. |

**Planned actions: 4 minutes 30 seconds.**  
**Remaining buffer: 2 minutes 30 seconds.**

Showing a workflow supports its requirement; this demonstration
does not replace the full acceptance-test evidence.

## Rehearsal and Reset

Before a second run:

1. Remove only the fictional group and event created during rehearsal.
2. Confirm the original unit and fictional members remain available.
3. Sign out and return to the login page.
4. Confirm the reserved group name and event title are available again.

The manual checklist is a temporary rehearsal procedure.
A repeatable hosted seed/reset command is still needed to satisfy
the template's automated reset requirement.

## Fallback Recording

Record the same six steps before presenting.

Save the recording as:
docs/presentation/demo-fallback.mp4

After recording, note the actual starting timestamp of each step.
Do not invent timestamps or assume an older recording matches
the current application.

## Failure Protocol

1. Retry a failed action only once.
2. Say: "The live demo hit a problem; here is the recorded workflow."
3. Switch to the matching recorded segment.
4. Continue explaining the expected behavior.
5. Do not debug or reveal configuration settings on stage.
6. Record any new failure in the defect log afterward.

## References

- docs/requirements.md
- docs/must-deployment-2026-12-06.md
- docs/defect-log.md
