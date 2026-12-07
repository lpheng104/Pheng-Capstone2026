# Demo Script Template

Copy into your repository as `docs/presentation/demo-script.md`.
A demo without a written script is a demo you are improvising in front of a grade.

## Header — fill this before you write a single step

```
Demo target:      [ local | staging | production ]  ->  URL: ____________________
Account used:     demo@example.invalid  /  password from the seed script (never a real one)
Seed command:     ____________________________________________
Reset command:    ____________________________________________
Network needed:   [ yes / no ]   Third-party calls during demo: ______________
Time budget:      ____ minutes    Fallback recording: docs/presentation/demo-fallback.mp4
```

Rules that are not optional:
- **Seeded, deterministic data.** No typing a paragraph into a form on stage.
- **Placeholder credentials only.** `demo@example.invalid` and a seed-script password. Never a real key.
- **Every step names the requirement it satisfies.** That is the whole point of demoing.
- **A reset command** that puts the system back so you can run the demo twice.
- **A recorded fallback** that plays with the wifi off.

---

## Step table

| # | Do exactly this | Expect exactly this | Sec | Satisfies | If it fails |
|---|---|---|---:|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |
| 6 | | | | | |

---

## Worked example — PantryPilot (the book's running example; yours will differ)

| # | Do exactly this | Expect exactly this | Sec | Satisfies | If it fails |
|---|---|---|---:|---|---|
| 1 | Load the deployed URL, already open in tab 2 | Pantry list with 12 seeded items | 20 | FR-01 | Switch to tab 3 (local instance, same seed) |
| 2 | Click **Expiring soon** | Three items, yogurt highlighted red (expires tomorrow) | 40 | FR-07, NFR-02 | Say the number, cut to step 4 |
| 3 | Scan the printed barcode card taped to the laptop | "Cannellini Beans, 15 oz" resolves in under 2 s | 60 | FR-04 | Cached lookup is pre-seeded — click **Add from cache** |
| 4 | Click **Cook tonight** | Two recipes, each using only pantry items | 60 | FR-09 | Play fallback 2:10–3:05 |
| 5 | Toggle **AI suggestions** on, click again | Third suggestion appears, labeled "AI-generated — verify" | 50 | FR-12, NFR-08 | Say: "the label is the point"; skip |
| 6 | Open the item that failed a lookup | Error banner: "Product not found. Add manually." | 30 | FR-05 (error path) | Skip; it is on slide 16 |
| 7 | Run the reset command in the pinned terminal | Seeded state restored, 12 items | 20 | — | Do not retry on stage |

**Total: 4:40 of a 7:00 budget.** The 2:20 of slack is not waste — it is the only thing standing
between one slow page load and a talk that runs over.

---

## The failure protocol

Decide these now, in writing, while you are calm.

1. **One retry, maximum.** If a step fails twice, you are done improvising.
2. **Say the sentence out loud:** "That's a defect — DEF-041 in my log. Here's the recording."
3. **Cut to the fallback** at the timestamp written next to that step. Keep talking over it.
4. **Never debug on stage.** Never open a terminal to "just check something."
5. **Never apologize twice.** Name it once, show the evidence, move.

A demo that fails and is recovered in fifteen seconds costs you almost nothing.
A demo that fails and is debugged for four minutes costs you the rest of the talk.
