# AI Usage Log — Acountabilibuddy

**Owner:** Liam Pheng · **Policy set:** <2026-08-30> · **Last entry:** 2026-12-06

## Integrity Statement
This repository is my own work. I wrote or directly supervised, reviewed, and understand every line in it, and I can explain any part of it on request. All assistance I received - from AI tools, documentation, tutorials, libraries, classmates, or anyone else - is disclosed in docs/ai-usage.md. Third-party code and content are attriguted and used within their licenses. No requirement, test result, measurement, or log entry in this repository is fabricated.

Liam Pheng, 10December2026

## Policy

**Spine rule.** The human stays in the loop where the judgment lives. AI accelerates;
I decide, I verify, and I am accountable for everything in this repository.

**The line I do not cross.** I will not delegate a judgment I cannot defend. If I
cannot explain a decision in this repository in my own words, under questions,
without the tool in front of me, it does not go in.

### Tools I have decided to use

| Tool / product | Model or version, as best I can name it | What I will use it for | What I will never use it for |
|---|---|---|---|
| ChatGPT | 5.6-Luna | Debugging Code and Proofreading documentation | Completely Writing my code or completely writing my documentation |
| GitHub CoPilot | 1.388.x Visual Studio Extension | Assist in Code generation | Completely write my code or documentation |

### Zones

| Zone | Covers | What I owe |
|---|---|---|
| Green (assistive) | error-message explanation, reformatting, grammar, boilerplate I fully understand, rubber-ducking a design I already drafted | nothing; work normally |
| Amber (generative) | drafted requirements, scaffolded code I keep, generated tests, proposed architecture, documentation prose | one row in the table below, the day it happens |
| Red (prohibited) | generated decision records, memos, or reflections submitted as mine; a choice I cannot defend; another person's private data or a classmate's unsubmitted work; code I cannot explain line by line | do not |

### Disclosure

Every Amber-zone use appears below. Generated code that survives into `src/` carries a
comment naming the date of the log entry that covers it. Nothing in `docs/adr/`, the
memos, or the reflections is generated text.

## Entries

| Date | Tool / model | What I asked | What I kept | What I changed | How I verified |
|---|---|---|---|---|---|
| 08-31-2026 | ChatGPT 5.6-Luna | "Can you check my spelling and punctuation to ensure grammatical correctness. Do not change my original wording and only fix punctuation and grammar" + Copied and Pasted first candidate idea into ChatGPT (it gave me a proofread version of what I wrote, but it changed my wording and completely rewrote some of my sentences) I then resubmitted my original text and said "Only proofread punctuation issues"  (it gave me a proofread version of my original text) | I kept the version of my original text only proofread with corrected punctuation and grammar | I replaced my unproofread candidate idea with the proofread one| Compared side by side the proofread version and the originally written version to ensure my wording is the same and ChatGPT only changed the puncutation |
| 09-06-2026 | ChatGPT 5.6-Luna | "What is wrong with this table format" + copied and pasted by incorrect formatted dependency table into chat. (it gave me a corrected format that formed a table in a .md file) | I looked through the data to ensure that none of my wording or data was changed by chat. All of my written words were the same it just added an extra line where I didn't put one originally | I copied and pasted the correctly formatted table data into my dependency-checks.md to fix the broken table | I looked through each box and compared word for word what I originally wrote in the data to ensure nothing was changed without my knowing |
| 09-20-2026 | ChatGPT 5.6-Luna | "Can you reformat and enhance my non-functional requirements to meet the expectations of my professor" + inserted instructions on Non-functional requirements from Milestone 4 assignment as well as my already written 16 non-functional requirements. ChatGPT gave me an updated list chart format with more indepth methods and parameters as well as an additional 7 non-funcitonal requirements. I noticed that my wording was changed in a couple of the non-functional requirements so I read through to determine if they still met the standard of what I was trying to say. | I kept the updated and enhanced version that Chat GPT wrote because it sounded more technical and professional. | I reread everything that ChatGPT enhanced to ensure that it still met the standard that I needed it to | I looked at the before and after to ensure that the points were still being made and the requirements were fundamentally the same |
| 10-04-2026 | ChatGPT 5.6-Luna | "Can you troubleshoot why my check-spec.yml workflow keeps failing?" + Copied and pasted my yml file into chatGPT. Chat Responded that it was an issue with format of Architecture.md file and I copied and pasted it in with my requirements file to see if there was a mismatch. ChatGPT returned that the format was different which was why it kept failing. chatGPT gave me a copyable list of section 10 of architecture that would be able to be read by the check-spec.yml. I reran and it passed | I kept the new list formatted to work with my workflow | I changed section 10 of architecture.md to work properly. | I ran the check-speck.yml to ensure the new list worked and it passed |
| 10-11-2026 | ChatGPT 5.6-Luna | "Can you calculate what value E is given this table" + gave my workdown and estimate inputs. This included my own personal decided OMP numbers based on the 31 tasks. ChatGPT Gave me an updated list that calculated E based off of my OMP. | I kept the values for E and input them into my table | I kept all of my original OMP values the same and I just had ChatGPT calculate E | I compared both tables to ensure only the values for E had been changed and I was correct |
| 10-25-2026 | ChatGPT 5.6-Luna | Help scaffold, integrate, test, and publish the Week 9 walking skeleton and CI pipeline. | AI-generated component services, source and test structure, dependency lock and runtime pin, setup/lint/test/build/start/smoke/audit scripts, CI workflow, supporting documentation, and eight requirement-linked GitHub issues. | The integration preserved the existing repository history and coursework. A deliberately failing test was added to demonstrate red CI, then removed in a separate fix commit. Hours were reconciled with the totals Liam Pheng supplied without changing recorded session timestamps. | Automated checks included lint, tests, build, credential scans, and a real HTTP request through MongoDB. Deliberate red CI: run 40232422421. Final green CI: run 40233469999. PR #45 was merged and tag v0.1.0-skeleton was pushed. These checks do not replace Liam Pheng's personal code review or establish full product acceptance. |
| 11-02-2026 | OpenAI Codex; exact model deployment version not recorded | Connect the local demo to Atlas, troubleshoot the private connection string, and prepare a public working demo on Render. | Local ignored configuration fixes, verified Atlas migration/demo setup, render.yaml, deployment instructions and hosting validation records. Newly added deployment configuration and prose were drafted by the assistant. | URL-encoded credentials privately without disclosing them; kept public YAML free of secrets; chose free compute, HTTPS-only session cookies, Gunicorn bound to Render PORT, health checks and deploy-after-CI. Kept migration/seeding outside automatic deployment. | Real local HTTP/Atlas mutation smoke passed and restored the synthetic row. Liam Pheng signed in, entered the required secrets privately in Render and added its exact outbound ranges to Atlas. Render deployment succeeded; public HTTPS health, fictional-member login and persisted unit/events passed, as did Secure/HttpOnly/SameSite cookie, missing-CSRF and anonymous-access checks. Personal code-review completion is not claimed. |
| 11-08-2026 | OpenAI Codex; exact model version not recorded | Draft Milestone 11 plan, criterion cases, fixtures, coverage and defect evidence; leave hours and main unchanged pending review. | Assistant drafted the new tests, generators, matrix, reports, CI configuration, shared validator extraction and five narrowly scoped feedback corrections. | Rejected treating unit-wide chat as full group-chat acceptance, counting unrun manual procedures as verified, disguising known failures or signing on behalf of Liam Pheng. Four feature gaps remain open. | Captured ten failures on the exact baseline, reran the candidate including three real disposable MongoDB tests, calculated criterion-based coverage and checked fixture reproducibility. Liam Pheng’s assertion review and signature remain pending. |
| 11-22-2026 | OpenAI Codex; exact deployment model not recorded | Draft README eleven sections for Milestone 13 review. | Canonical local instructions, expected signals and explicit version/revision limits. | Removed obsolete Week 9 status and a deleted submission link; distinguished default 5000 from old 5010 override. | Source/static review only. Liam Pheng personal command execution and independent human clean-machine run remain pending. |
| 11-22-2026 | OpenAI Codex; exact deployment model not recorded | Draft architecture section 0 for Milestone 13 review. | Seven-box diagram, five paragraphs and as-built contract table; historical Week 6 content retained. | Found historical requirement IDs and a target-design narrative that differ from the implemented main branch. | Source/static review only. Liam Pheng personal command execution and independent human clean-machine run remain pending. |
| 11-22-2026 | OpenAI Codex; exact deployment model not recorded | Draft runbook for Milestone 13 review. | Operations, health/degraded states, defect-linked failure catalogue and destructive-command prohibitions. | Replaced the week-13 placeholder; distinguished setup tokens, passwords, local processes and provider deployments. | Source/static review only. Liam Pheng personal command execution and independent human clean-machine run remain pending. |
| 11-22-2026 | OpenAI Codex; exact deployment model not recorded | Draft onboarding for Milestone 13 review. | Vocabulary, five-feature map and an unclaimed successor issue. | Mapped actual source folders instead of treating the component layout as fully extracted microservices. | Source/static review only. Liam Pheng personal command execution and independent human clean-machine run remain pending. |
| 11-22-2026 | OpenAI Codex; exact deployment model not recorded | Draft ADR index and retrospective ADR 0005 for Milestone 13 review. | Inventory of four legacy records plus the implemented admin bootstrap boundary. | Fixed new index links to actual extensionless filenames; original proposed statuses preserved. ADR 0005 is explicitly assistant-drafted, not an invented personal decision. | Source/static review only. Liam Pheng personal command execution and independent human clean-machine run remain pending. |
| 11-22-2026 | OpenAI Codex; exact deployment model not recorded | Draft successor dependency section for Milestone 13 review. | Six operational fields for managed Render hosting, including unknown cost evidence. | No inference model or prompt exists; did not invent a provider version or measured bill. | Source/static review only. Liam Pheng personal command execution and independent human clean-machine run remain pending. |
| 11-22-2026 | OpenAI Codex; exact deployment model not recorded | Draft clean-machine form and fictional format example for Milestone 13 review. | Blank human-run tables plus one explicitly fictional formatting row. | Rejected invented human results. No real tester, stopwatch output, quote, fix or rerun has been supplied. | Source/static review only. Liam Pheng personal command execution and independent human clean-machine run remain pending. |
| 11-22-2026 | OpenAI Codex; exact deployment model not recorded | Draft command ledger and static documentation checker for Milestone 13 review. | Personal verification checklist and mechanical structure/link checks. | No assistant or CI check is counted as Liam Pheng executing commands; correction rate remains unavailable. | Source/static review only. Liam Pheng personal command execution and independent human clean-machine run remain pending. |
| 11-22-2026 | OpenAI Codex; exact deployment model not recorded | Record Liam Pheng’s clarified November 20 repository check. | Owner-reported solo fallback, dependency installation, Atlas access configuration and existing account/chat access. | Kept Nikita’s hosted check separate. Did not invent commands, versions, time zone, acceptance timing, fixes or a rerun; revised-document verification remains pending. | Compared the record to Liam Pheng’s supplied account and ran static document checks only; no assistant test was represented as a human run. |
| 11-29-2026 | OpenAI Codex; exact deployment model not recorded | Prepare regular-tier Milestone 14 without hours-log edits or commits. | Configuration contract/guards, local setup safety, quoted dotenv compatibility, build packaging and regression tests. | Kept required runtime values default-free; refused remote seeded setup; kept M12 separate; chose a proposed lower version rather than declaring unmet Must criteria complete. | Assistant-only local engineering run: 85 passed, four strict expected failures, three real MongoDB integrations; repeat setup, HTTP smoke, build and lint passed. Owner outside-machine execution not performed. |
| 11-29-2026 | OpenAI Codex; exact deployment model not recorded | Prepare deployment, rollback and successor documents from the supplied templates. | Handoff, bus-factor register, deployment plan/transcript guide, runbook rollback plan, changelog, release checklist, readiness auditor and draft notes. | Kept first-attempt failure and missing evidence explicit; no rollback timing, owner signature, human-written final notes, tag or deployment was fabricated. | Static source/link review and read-only public health/login checks; deployed source unknown. Liam Pheng said a new outside-machine run is not possible today; assignment commit gate remains unmet. |
| 11-29-2026 | OpenAI Codex; exact deployment model not recorded | Inventory dependency licenses and groom the successor backlog. | All 21 locked distribution notices copied with a regenerating script; existing issues #28/#29/#32/#35/#54 updated with criteria/files; #54 labeled good-first-issue. | No issue closed or assigned; preserved requirement status and original issue history. Upstream template license endpoint returned 404; no license or institutional permission invented. | Versions/texts checked against installed locked metadata; Gitleaks 8.30.1 scanned 322 fetched commits and public source with no findings. No credential rotation claimed; owner reviews/billing evidence pending. |
| 11-29-2026 | OpenAI Codex; exact deployment model not recorded | Start the remaining SRS requirements on a review branch without hours-log edits. | Drafted FR-UNIT-03 member removal, roster form, five criterion cases, security tests, real HTTP/MongoDB regression and separate traceability evidence. | Retained accounts/history/other memberships, protected the owner, restricted leader removal to owners, preserved historical Milestone 11 results and left other requirements open. | Baseline four failures/one existing denial pass; candidate 103 passes and 3 known xfails with four real integrations. Assistant engineering checks only; no owner signature, commit, merge or deployment claimed. |
| 11-29-2026 | OpenAI Codex; exact deployment model not recorded | Continue remaining requirements with named-group chat workflows. | Drafted FR-CHAT-01..05 routes/templates/service, additive migration 0002, participant isolation, paginated history and criterion/security/integration evidence. | Preserved migration 0001/legacy data; bound private access to current membership instances; no creator/global-admin read bypass; retained manual refresh and other open requirements. | 148 passed, 2 known xfails; 26 group criteria, 13 security cases and nine real MongoDB integrations. Local setup/CLI/startup checks passed. No human approval, commit, merge, Atlas migration or deployment claimed. |
| 2026-12-06 | OpenAI Codex | Complete remaining Must workflows and deploy the approved review branch | Calendar, membership, Army-rank/command features; patched dependency lock; tests, inventory and release evidence | AI-drafted implementation. Liam Pheng approved review-branch publication and the inventory; main remains unchanged. Hours untouched | Engineering checks: 204 tests, ten clean local runs under 60 seconds, real MongoDB recovery, Chrome axe/keyboard automation and clean audits. Hosted performance and visible manual observations recorded separately; no personal execution is invented |

<!--
  A BAD entry (do not imitate):
    | Week 3 | ChatGPT | requirements | most of it | some | looked fine |

  A GOOD entry:
    | 2026-09-22 | <assistant + the model version you actually used>
    | "Interview me about a household food-tracking app and list functional requirements."
    | 6 of 19 proposed requirements, as raw material only.
    | Rewrote all 6 into FR form with actor + condition; deleted 13 as out of scope
      (it invented multi-household sharing and a mobile app I never mentioned).
    | Checked each against my Week-2 scoping decision; confirmed FR-004's "3 days"
      threshold with my actual user instead of accepting the model's default.

  The good entry takes ninety seconds and is evidence of judgment.
  The bad one is evidence of nothing.
-->


## Successor-facing dependency: Render hosting

### Supplement: hosted user report recorded on 2026-11-22

Codex organized Liam Pheng's supplied November 18, 08:30–09:00 account of Nikita Adamov's hosted registration, administrator-assisted unit membership, messaging, attendance response and login/logout. It preserved the relayed chat-refresh feedback as an indirect report, left unspecified versions/time zone/commit unfilled, and did not convert the session into a clean-machine installation test or invent a rerun. Source: Liam Pheng's account in this conversation; personal review of the resulting record is pending.

There is no AI inference feature or model API in Accountabilibuddy. The most volatile operational dependency described here is Render's managed web service; Atlas remains its separate persistent datastore. Draft recorded 2026-11-22; personal verification pending.

| Field | What a successor needs |
|---|---|
| Behavior and failure behavior | Render runs Gunicorn and routes public HTTPS traffic. The previously observed free instance can sleep when idle and delay the first request. If the host is unavailable there may be no Flask response; if the database fails after startup, Flask returns a sanitized 503. Provider failure is not evidence that a database write was rolled back. |
| Exact identifiers and dated pins | Service accountabilibuddy-demo, ID srv-dbkk7umi0phs73agshig; last hosted evidence 2026-11-02, source 8c51504cf5a63d63c29b862b6789a9241bf35796. The source blueprint pins Python 3.12.14 and the main lock pins Gunicorn 23.0.0. Render's managed platform has no repository-pinned model/version. Inspect the active deploy SHA before relying on behavior. |
| Prompt location | Not applicable: no AI prompt, model identifier or generation call. Deployment behavior is described in render.yaml, docs/render-demo.md and docs/render-demo-verification.md. |
| Parameters | Source blueprint: one free Python service in Ohio, one Gunicorn worker, four threads, 60-second worker timeout, host-provided PORT, /health, secure cookies. Private environment supplies database URI/name and admin settings; never put their values here. Actual dashboard settings must be verified separately from the blueprint. |
| Dated cost evidence | The November 2 deployment record identified Free compute. No November 22 measured bill/usage sample has been supplied; cost is not certified as zero. Liam Pheng must record measured cost/usage and date from the actual account. Provider pricing, included usage and limits can change. |
| What must not be assumed stable | Wake time, region egress ranges, quotas, pricing, default runtime, plan features, automatic deploy behavior and Atlas network permission are external configuration. Recheck them when moving services or accepting provider changes; keep TLS and credentials intact. Source main, an immutable tag and the active deployment need not be identical. |

### Milestone 13 evidence boundary

The new documentation was assistant-drafted. Liam Pheng confirmed his review and authorized committing and merging on 2026-11-22; see [owner review](milestone-13-review.md). Earlier pending-review notes above describe the drafting stage. ADR 0005 remains disclosed as assistant-drafted; review does not establish compliance with the restriction on generated decision records. No command execution or independent human test was inferred from review approval. Actual command correction rate and provider cost remain unmeasured; see command-verification.md and clean-machine-test.md.


## Milestone 14 commit boundary — 2026-11-29

This week's assignment permits AI drafting but explicitly requires Liam Pheng's end-to-end execution outside the development machine and line-by-line explanation before generated changes are committed. Liam Pheng said he cannot perform a new run today. The Milestone 14 files therefore remain uncommitted in an isolated review branch; no assistant test, prior human report, current demo health check or review approval is represented as satisfying that execution condition. No hours-log entry, signature, tag, release, deploy, rollback or paid resource was created by this task. GitHub backlog grooming is disclosed above.


## Owner approval and accepted submission omission — 2026-11-29

Liam Pheng stated that he reviewed everything, approved it and confirmed the reviewed materials, and chose to submit without the outside-machine execution. This records his authorization to proceed with the reviewed changes and his acceptance of that submission omission. The outside-machine execution was not performed and remains an unmet assignment condition; Dr. Litman's acceptance is not asserted. No test result, transcript, rehearsal, historical fact, ownership transfer or human authorship is inferred from general approval. The proposed 0.9.1 version and disclosed limits were included in the reviewed package. Hours remain untouched.

Codex is recording Liam Pheng's actual approval and explicit decision to proceed despite the missing outside-machine evidence. This supersedes earlier statements that no commit was authorized; it does not retroactively satisfy the assignment's execution condition. Changes remain assistant-drafted and owner-reviewed. Release-note authorship is still disclosed.


## Actual Milestone 14 publication and rehearsal

After Liam Pheng's approval and Render sign-in, Codex merged PR #56, published the annotated v0.9.1 demo prerelease, deployed the tag's exact SHA, attempted a native baseline rollback (provider UI error), executed the documented specific-commit rebuild fallback and restored the release using its recent artifact. Actual identifiers, times and read-only HTTP evidence are in [release execution](m14-release-execution.md). Main CI on the release source passed with 86 tests/four strict known-defect xfails. These actions supersede earlier no-commit/no-deploy planning statements. No hours, secret rotation, migration, Atlas data mutation or paid resource was added; missing owner outside-machine execution and AI note authorship remain explicit.


## Actual review-branch deployment — December 6, 2026

After explicit authorization to push/deploy a review branch and privately export the existing Render configuration, Codex published source 8a208dd on codex/must-release-2026-12-06, obtained green exact-source CI, verified a private Atlas export, applied additive migrations 0002/0003 and deployed that exact source. Hosted fictional-data performance and visible markup observations are in [the deployment record](must-deployment-2026-12-06.md). Main and hours remained unchanged. The inventory was explicitly approved by Liam Pheng; personal execution and the outstanding visible Chrome keyboard observation are not inferred from that approval. Private configuration/backup/test credentials are ignored and unpublished.


## Final owner-reported keyboard verification

On December 6, Liam Pheng replied “everything worked” to the explicit Chrome/100%-zoom/keyboard-only five-task and visible-focus checklist. Codex recorded that actual owner report, updated the final criterion and removed only the isolated fictional test records. No independent recording, timing, broad source-review approval or personal authorship is inferred. The final matrix records 28/28 Must requirements verified; main and the hours log remain unchanged.
