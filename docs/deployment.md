# Deployment and reproduction — 0.9.1 review candidate

> **Published status, 2026-11-29:** v0.9.1 is published at source 9e41d13 and is the final restored Render source. Exact-source CI passed; a timed real-deploy rollback/rebuild and release restoration were executed. See [release execution](m14-release-execution.md) for identifiers/timestamps, the native rollback failure and fallback, and all remaining evidence limits. Earlier draft/planned statements below describe preparation before publication. Outside-machine owner execution remains deliberately omitted.


Owner: Liam Pheng. Instructor: Dr. Litman. Prepared 2026-11-29 (America/Chicago). **Published demo release v0.9.1; current execution record linked above. Initial preparation details below retain their dated evidence limits.**

## 1. Target and configuration

The public course demo is https://accountabilibuddy-demo.onrender.com on Render service `accountabilibuddy-demo` (`srv-dbkk7umi0phs73agshig`). Persistent data lives in MongoDB Atlas, not the Render filesystem or Liam Pheng's laptop. The existing deployment predates this candidate. A successful health request does not prove which Git SHA is deployed; obtain that from Render Events/Deploys.

One reproducible application setup is supported: `python script/setup` with native MongoDB 8.0.17 on loopback, Git and Python 3.12.14. No Docker/Compose application installer is provided. Render's hash-locked dependency build is the hosting step for the same source; it does not seed or migrate the shared database.

The complete configuration contract is `.env.example`; five startup values are required with no runtime fallback: SECRET_KEY, MONGODB_URI, MONGODB_DATABASE, ADMIN_USERNAME, ADMIN_SETUP_TOKEN. COOKIE_SECURE defaults false locally and must be true on public HTTPS. SKELETON_PASSWORD is only for disposable seed/smoke tools; M11_MONGO_PORT is a test input; PORT is a host input to Gunicorn. Setup generates local credentials, preserves existing settings, rejects remote/credential-bearing seed URIs, checks the server version and applies the checksum-verified migration. Never run local setup/seed against the shared Atlas database.

## 2. Required outside-machine run before commit

**Not performed for this candidate.** On November 29 Liam Pheng said he cannot perform a new outside-machine run today. The assignment says: “Nothing generated may be committed until you have executed it end to end in an environment that is not your development machine, and can explain every line.” Local assistant checks, old CI runs and the November 20 owner report do not meet that condition for these changed files. At initial preparation no candidate commit, push, tag, release or deployment had been made. Liam Pheng subsequently approved publication despite the omission; the actual execution record above supersedes that initial status.

A review ZIP can transfer these uncommitted public source files to the alternate PC. It contains no `.git`, `.env`, `.venv`, credentials, database, raw transcript or runtime files. Its SHA-256 and source manifest identify the actual draft; it is not a Git release. Extract it to a new directory, install the pinned prerequisites, and execute the README literally. A future version of the bundle must be reidentified if the files change.

PowerShell transcript capture on that other machine:

```powershell
New-Item -ItemType Directory -Force .runtime
Start-Transcript -Path .runtime/m14-outside-machine.txt
Get-Date -Format o
git --version
python --version
mongod --version
```

In a separate terminal start native MongoDB as in README §3. Back in the transcript terminal:

```powershell
python script/setup
python script/setup
.\.venv\Scripts\python.exe code/check_config.py .env.example .env
.\.venv\Scripts\python.exe code/check_config.py .env.example .env --scan src
$env:M11_MONGO_PORT='27017'
.\.venv\Scripts\python.exe -m pytest -q -rx
.\.venv\Scripts\python.exe script/build
.\.venv\Scripts\python.exe script/start
```

Expected: both setup calls finish `SETUP COMPLETE`; second migration reports `ALREADY APPLIED 0001`; no duplicate fixture rows; configuration scan reports `0 required missing` and `0 undocumented`; tests have only the four explicitly documented expected failures; build prints SHA-256; app stays running at localhost:5000. In another terminal, run `.\.venv\Scripts\python.exe script/smoke --mutation-proof`; perform the README acceptance action with the private local password. Stop the app, then capture `Get-Date -Format o` and `Stop-Transcript`. Record environment identity, operator, start/end/elapsed, first failure or explicitly “no failure observed,” actual commands, output and source-bundle hash. Redact secrets before copying sanitized output into this section. Never display `.env` in the transcript.

**Outside-machine transcript:** absent. **First-run result:** not claimed. **Elapsed time:** not measured. **Line-by-line explanation/review:** Liam Pheng must confirm for the final source. Earlier human evidence stays in its original dated documents and is not repurposed here.

## 3. Freeze and publish (after the evidence and owner approvals)

1. Verify the hours log separately (Liam Pheng owns it); run the official `code/check_config.py` against the private local `.env`, plus source scanning, secret scanning, tests, build and document audit. Do not commit private outputs. Follow `docs/release-checklist.md`.
2. Commit to `codex/milestone-14-review`, push, obtain green CI on the exact SHA and review its changes. Merge only with Liam Pheng's approval.
3. The chosen draft version is **0.9.1**, not 1.0.0: the SRS still has unmet Must criteria and S2 defects. This follows the assignment's explicit lower-version provision; it is not an approved scope cut. Liam Pheng must review/edit `docs/release-notes.md` into his human-written release notes.
4. After merge, in a clean checkout of main:

```powershell
git pull --ff-only origin main
git tag -a v0.9.1 -m "Accountabilibuddy 0.9.1: reproducible demo and successor handoff"
git push origin v0.9.1
gh release create v0.9.1 --verify-tag --prerelease --title "Accountabilibuddy 0.9.1" --notes-file docs/release-notes.md dist/accountabilibuddy-skeleton.zip
git rev-parse 'v0.9.1^{commit}'
```

Expected: an annotated tag, published prerelease URL and a full commit SHA matching green CI. Never move/reuse an existing release tag. These are planned commands, not an execution transcript; `gh` is the optional release-management tool, not a second setup path.

## 4. Deploy the tag's exact commit to Render

After publication, sign in privately at https://dashboard.render.com/web/srv-dbkk7umi0phs73agshig. First record the current successful deploy ID/SHA and secret version identifiers privately, confirm it can be rolled back, and retain a backup/recovery plan for Atlas. Do not rotate secrets during a code rollback rehearsal.

In Settings, turn automatic deploys Off while pinning the release (blueprint currently says checksPass on main, so branch updates would otherwise change the served source). In Manual Deploy choose **Deploy a specific commit** and paste the SHA resolved from `v0.9.1^{commit}`. Keep the build command `pip install --require-hashes -r requirements.lock` and the existing Gunicorn start command in render.yaml. Python is pinned to 3.12.14. In Environment confirm all required names exist, COOKIE_SECURE=true, and private Atlas connectivity settings are unchanged. Never copy `.env` wholesale or screenshot secret values.

This release changes no migration manifest. The existing Atlas schema must already match `migrations/0001_initial.json`; startup checks that ledger. For a genuinely new hosted database, an authorized operator must apply `python -m migrations.run --apply` once with host-managed variables set, with writes stopped and target identity verified. That is a database operation, not the local seeded setup; do not seed hosted data. Never run this merely to get past a schema mismatch on an existing live database.

Record Render's successful deploy ID, tag SHA, start/end times, log confirmation and reachable URL. Events/Deploys show the source SHA; Logs show application/build output. Read-only checks from PowerShell:

```powershell
Invoke-RestMethod https://accountabilibuddy-demo.onrender.com/health -TimeoutSec 90
(Invoke-WebRequest https://accountabilibuddy-demo.onrender.com/login -TimeoutSec 90).StatusCode
```

Expected after wake-up: health object status=ok (200) and login 200. Have another person load the demo using fictional data; save their real feedback/date. Do not run `script/smoke --mutation-proof` against public/shared data. The local smoke deliberately writes synthetic rows; public checks here are read-only. Repeat an authorized UI login/unit read and logout manually without publishing credentials.

**Candidate deploy ID/tag SHA/elapsed:** not available; not deployed. **Outside visitor check for this candidate:** not reported. **Rollback rehearsal:** not performed; see runbook §8.

## 5. Operational sources and costs

Vendor documentation checked November 29, 2026: [Render manual deploys](https://render.com/docs/deploys#manual-deploys), [rollbacks](https://render.com/docs/rollbacks), [free compute](https://render.com/docs/free). Current documentation describes idle spin-down and limited retained rollback builds; verify actual workspace settings. Native rollback may restore the target deploy's environment-variable values, so inspect secret/config compatibility rather than assuming only source changes.

No budget exception is claimed: the existing demo is hosted. Last recorded Render plan is Free; today's actual bill and Atlas tier were not accessed. There is no measured zero-cost claim. Account transfer, backup ownership and current bills need Liam Pheng's dashboard review; see handoff §3.


## Owner approval and accepted submission omission — 2026-11-29

Liam Pheng stated that he reviewed everything, approved it and confirmed the reviewed materials, and chose to submit without the outside-machine execution. This records his authorization to proceed with the reviewed changes and his acceptance of that submission omission. The outside-machine execution was not performed and remains an unmet assignment condition; Dr. Litman's acceptance is not asserted. No test result, transcript, rehearsal, historical fact, ownership transfer or human authorship is inferred from general approval. The proposed 0.9.1 version and disclosed limits were included in the reviewed package. Hours remain untouched.
