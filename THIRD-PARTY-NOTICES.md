# Third-party notices — Accountabilibuddy

Generated from the exact requirements.lock distributions on 2026-11-29. Includes runtime and development dependencies because this lock installs both. These copied texts preserve upstream copyright and license notices; project MIT licensing does not replace them.

Regenerate after installing the lock: `.venv/bin/python code/license_inventory.py` (Windows: `.\.venv\Scripts\python.exe code/license_inventory.py`). This verifies every installed version against the lock and fails if a distribution has no notice. License identifiers below are transcribed from distribution metadata/texts; the full texts are authoritative.

| Distribution | Locked version | License | Preserved upstream notices |
|---|---|---|---|
| blinker | 1.9.0 | MIT | [LICENSE.txt](third_party/licenses/blinker-1.9.0-LICENSE.txt) |
| click | 8.5.0 | BSD-3-Clause | [LICENSE.txt](third_party/licenses/click-8.5.0-LICENSE.txt) |
| colorama | 0.4.6 | BSD-3-Clause | [LICENSE.txt](third_party/licenses/colorama-0.4.6-LICENSE.txt) |
| dnspython | 2.8.0 | ISC | [LICENSE](third_party/licenses/dnspython-2.8.0-LICENSE) |
| Flask | 3.1.3 | BSD-3-Clause | [LICENSE.txt](third_party/licenses/flask-3.1.3-LICENSE.txt) |
| gunicorn | 23.0.0 | MIT | [LICENSE](third_party/licenses/gunicorn-23.0.0-LICENSE) |
| iniconfig | 2.3.0 | MIT | [LICENSE](third_party/licenses/iniconfig-2.3.0-LICENSE) |
| itsdangerous | 2.2.0 | BSD-3-Clause | [LICENSE.txt](third_party/licenses/itsdangerous-2.2.0-LICENSE.txt) |
| Jinja2 | 3.1.6 | BSD-3-Clause | [LICENSE.txt](third_party/licenses/jinja2-3.1.6-LICENSE.txt) |
| MarkupSafe | 3.0.3 | BSD-3-Clause | [LICENSE.txt](third_party/licenses/markupsafe-3.0.3-LICENSE.txt) |
| mongomock | 4.3.0 | ISC | [LICENSE](third_party/licenses/mongomock-4.3.0-LICENSE) |
| packaging | 26.3 | Apache-2.0 OR BSD-2-Clause | [LICENSE](third_party/licenses/packaging-26.3-LICENSE), [LICENSE.APACHE](third_party/licenses/packaging-26.3-LICENSE.APACHE), [LICENSE.BSD](third_party/licenses/packaging-26.3-LICENSE.BSD) |
| pluggy | 1.6.0 | MIT | [LICENSE](third_party/licenses/pluggy-1.6.0-LICENSE) |
| Pygments | 2.21.0 | BSD-2-Clause | [AUTHORS](third_party/licenses/pygments-2.21.0-AUTHORS), [LICENSE](third_party/licenses/pygments-2.21.0-LICENSE) |
| pymongo | 4.18.1 | Apache-2.0 | [LICENSE](third_party/licenses/pymongo-4.18.1-LICENSE) |
| pytest | 9.1.1 | MIT | [LICENSE](third_party/licenses/pytest-9.1.1-LICENSE) |
| python-dotenv | 1.2.3 | BSD-3-Clause | [LICENSE](third_party/licenses/python-dotenv-1.2.3-LICENSE) |
| pytz | 2026.3.post1 | MIT | [LICENSE.txt](third_party/licenses/pytz-2026.3.post1-LICENSE.txt) |
| ruff | 0.14.2 | MIT | [LICENSE](third_party/licenses/ruff-0.14.2-LICENSE) |
| sentinels | 1.1.1 | BSD-3-Clause | [LICENSE](third_party/licenses/sentinels-1.1.1-LICENSE) |
| Werkzeug | 3.1.8 | BSD-3-Clause | [LICENSE.txt](third_party/licenses/werkzeug-3.1.8-LICENSE.txt) |

## Redistribution obligations

- MIT and ISC: retain the copyright, permission and warranty-disclaimer notices in copies/substantial portions, as each included text specifies.
- BSD-2-Clause and BSD-3-Clause: preserve copyright, conditions and disclaimer in source; reproduce them in the documentation/materials for binary distributions. BSD-3-Clause also prohibits endorsement using contributor names without permission.
- Apache-2.0 (PyMongo): provide the license; retain applicable copyright/attribution notices and any upstream NOTICE; identify modified upstream files. We do not modify upstream dependency files. No separate NOTICE was present in this installed PyMongo distribution; do not infer that for other versions. Packaging offers Apache-2.0 OR BSD-2-Clause; both alternatives and upstream texts are preserved, and redistribution can use the BSD option.
- Include this file AND third_party/licenses with the release artifact, in addition to the project's LICENSE. script/build packages them. Review newly added dependencies rather than assuming this inventory covers future locks or vendored additions.

## Separately installed tools and services

MongoDB Server 8.0.17 is a separately installed prerequisite (SSPL-1.0), not a bundled executable. Atlas and Render are hosted services subject to their own terms; the project MIT license grants no service or data rights. Python (PSF), Git (GPL-2.0), GitHub CLI (MIT), and Gitleaks 8.30.1 (MIT) are separately obtained tools and are not bundled in the application ZIP. Gitleaks is checksum-verified by script/audit.py. Review their notices if redistributing their binaries. Python package licenses above do not license the MongoDB server.

The assignment supplied code/check_config.py, code/handoff-template.md and code/release-checklist.md for course reuse, from [Dr. Litman's starter repository](https://github.com/litman-books/capstone-project-code/tree/main/14-deployment-reproducibility-and-the-handoff/code). Their provenance is retained. The upstream repository license endpoint returned 404 on 2026-11-29; no SPDX license is asserted for that material. Liam Pheng must confirm broader redistribution permission with Dr. Litman before treating these course templates as generally MIT-licensed. The project LICENSE does not relabel them.
