# Run Sheet — 30-Minute Accountabilibuddy Talk

**Presenter:** Liam Pheng  
**Instructor:** Dr. Litman  
**Total:** 30 minutes, including 3 minutes for questions

## Presentation Schedule

| # | Section | Min | Cum | Slides | Key line (say this even if behind) | Behind? |
|---|---|---:|---:|---|---|---|
| 1 | Hook + what it is | 1.5 | 1:30 | 1–2 | "Accountabilibuddy brings unit communication, scheduling, and attendance reporting into one application." | KEEP |
| 2 | Problem + user | 2.0 | 3:30 | 3–4 | "Unit leaders need a clear place to communicate plans and see member responses." | KEEP |
| 3 | Scope: committed vs. cut | 2.0 | 5:30 | 5–6 | "The deployed review version verifies all 28 Must requirements; lower-priority features were deferred." | KEEP |
| 4 | Architecture picture | 2.5 | 8:00 | 7–8 | "The browser reaches Flask on Render, and the application stores shared data in MongoDB Atlas." | KEEP |
| 5 | The two decisions that mattered | 3.0 | 11:00 | 9–11 | "Hosted deployment removed dependence on my laptop, but connecting Render and Atlas required careful configuration." | CUT |
| 6 | Live demo | 7.0 | 18:00 | 12–13 | "I will demonstrate authenticated access, group messaging, event creation, and logout using fictional data." | KEEP |
| 7 | Evidence: tests, defects, hours | 5.0 | 23:00 | 14–16, 18 | "The review candidate passed 204 tests, met the response-time target, and still has one tracked open defect." | KEEP |
| 8 | What did not get done | 2.0 | 25:00 | 17 | "Administrator promotion, demotion, and backbrief tasks were deferred because existing workflows meet the current needs." | KEEP |
| 9 | Lessons / next 240 hours | 2.0 | 27:00 | 19 | "My next priorities are reliable deletion cleanup, automatic chat updates, and the remaining requirements." | CUT |
| 10 | Questions | 3.0 | 30:00 | 20 | "I welcome questions about the implementation, evidence, and trade-offs." | KEEP |
| | **Total** | **30.0** | **30:00** | **20 slides** | | |

## Timing Notes

- Slide 18 follows slide 16 so hours stay with the evidence.
- Return to slide 17 for deferred work.
- Use the actual hours log figures on slide 18.
- Section 5 includes the hardest-part slide.
- If behind, shorten section 5 to its key line.
- Next, shorten section 9 to its key line.
- Preserve at least three minutes for questions.
- Do not use demo buffer for extra explanation.

## Demo Timing

The seven-minute demo allocation includes:
- 4 minutes 30 seconds of planned actions.
- 2 minutes 30 seconds for navigation and recovery.

Follow docs/presentation/demo-script.md.
If a step fails twice, switch to the fallback recording.
Do not troubleshoot on stage.

## Rehearsal Log

Save as docs/presentation/rehearsal-log.csv.

Leave actual_min blank until each section has been timed.
Use a new pass number for every complete rehearsal.

~~~csv
pass,section,planned_min,actual_min,note
1,Hook + what it is,1.5,,
1,Problem + user,2.0,,
1,Scope: committed vs. cut,2.0,,
1,Architecture picture,2.5,,
1,The two decisions that mattered,3.0,,
1,Live demo,7.0,,
1,Evidence: tests defects and hours,5.0,,
1,What did not get done,2.0,,
1,Lessons / next 240 hours,2.0,,
1,Questions,3.0,,
~~~

## References

- docs/requirements.md
- docs/architecture.md
- docs/adr/
- docs/must-deployment-2026-12-06.md
- docs/defect-log.md
- docs/hours-log.csv
- docs/presentation/demo-script.md
