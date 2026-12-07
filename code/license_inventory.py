"""Copy license texts from the exact lock-installed distributions; no network."""
from importlib.metadata import distribution
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SPDX = {
    'blinker': 'MIT', 'click': 'BSD-3-Clause', 'colorama': 'BSD-3-Clause',
    'dnspython': 'ISC', 'flask': 'BSD-3-Clause', 'gunicorn': 'MIT',
    'iniconfig': 'MIT', 'itsdangerous': 'BSD-3-Clause', 'jinja2': 'BSD-3-Clause',
    'markupsafe': 'BSD-3-Clause', 'mongomock': 'ISC',
    'packaging': 'Apache-2.0 OR BSD-2-Clause', 'pluggy': 'MIT',
    'pygments': 'BSD-2-Clause', 'pymongo': 'Apache-2.0', 'pytest': 'MIT',
    'python-dotenv': 'BSD-3-Clause', 'pytz': 'MIT', 'ruff': 'MIT',
    'sentinels': 'BSD-3-Clause', 'werkzeug': 'BSD-3-Clause',
}


def generate():
    pins = re.findall(r'^([\w-]+)==([^\s\\]+)', (ROOT/'requirements.lock').read_text(), re.M)
    rows = []
    for name, version in pins:
        package = distribution(name)
        if package.version != version:
            raise RuntimeError(f'Install the lock first: {name} version differs.')
        normalized = name.lower().replace('_', '-')
        license_id = SPDX[normalized]
        links = []
        for file in sorted(package.files or [], key=str):
            if '.dist-info/' not in str(file):
                continue
            if not any(term in file.name.upper() for term in ('LICENSE', 'COPYING', 'NOTICE', 'AUTHORS')):
                continue
            target = Path('third_party/licenses') / (normalized+'-'+version+'-'+file.name)
            (ROOT/target).parent.mkdir(parents=True, exist_ok=True)
            (ROOT/target).write_bytes(Path(package.locate_file(file)).read_bytes())
            links.append(f'[{file.name}]({target.as_posix()})')
        if not links:
            raise RuntimeError(f'No license text found for {name}; inventory manually before release.')
        rows.append(f'| {name} | {version} | {license_id} | '+', '.join(links)+' |')
    header = '''# Third-party notices — Accountabilibuddy

Generated from the exact requirements.lock distributions on 2026-12-06. Includes runtime and development dependencies because this lock installs both. These copied texts preserve upstream copyright and license notices; project MIT licensing does not replace them.

Regenerate after installing the lock: `.venv/bin/python code/license_inventory.py` (Windows: `.\\.venv\\Scripts\\python.exe code/license_inventory.py`). This verifies every installed version against the lock and fails if a distribution has no notice. License identifiers below are transcribed from distribution metadata/texts; the full texts are authoritative.

| Distribution | Locked version | License | Preserved upstream notices |
|---|---|---|---|
'''
    footer = '''
## Redistribution obligations

- MIT and ISC: retain the copyright, permission and warranty-disclaimer notices in copies/substantial portions, as each included text specifies.
- BSD-2-Clause and BSD-3-Clause: preserve copyright, conditions and disclaimer in source; reproduce them in the documentation/materials for binary distributions. BSD-3-Clause also prohibits endorsement using contributor names without permission.
- Apache-2.0 (PyMongo): provide the license; retain applicable copyright/attribution notices and any upstream NOTICE; identify modified upstream files. We do not modify upstream dependency files. No separate NOTICE was present in this installed PyMongo distribution; do not infer that for other versions. Packaging offers Apache-2.0 OR BSD-2-Clause; both alternatives and upstream texts are preserved, and redistribution can use the BSD option.
- Include this file AND third_party/licenses with the release artifact, in addition to the project's LICENSE. script/build packages them. Review newly added dependencies rather than assuming this inventory covers future locks or vendored additions.

## Separately installed tools and services

MongoDB Server 8.0.17 is a separately installed prerequisite (SSPL-1.0), not a bundled executable. Atlas and Render are hosted services subject to their own terms; the project MIT license grants no service or data rights. Python (PSF), Git (GPL-2.0), GitHub CLI (MIT), and Gitleaks 8.30.1 (MIT) are separately obtained tools and are not bundled in the application ZIP. Gitleaks is checksum-verified by script/audit.py. Review their notices if redistributing their binaries. Python package licenses above do not license the MongoDB server.

The assignment supplied code/check_config.py, code/handoff-template.md and code/release-checklist.md for course reuse, from [Dr. Litman's starter repository](https://github.com/litman-books/capstone-project-code/tree/main/14-deployment-reproducibility-and-the-handoff/code). Their provenance is retained. The upstream repository license endpoint returned 404 on 2026-12-06; no SPDX license is asserted for that material. Liam Pheng must confirm broader redistribution permission with Dr. Litman before treating these course templates as generally MIT-licensed. The project LICENSE does not relabel them.
'''
    (ROOT/'THIRD-PARTY-NOTICES.md').write_text(header+'\n'.join(rows)+'\n'+footer, encoding='utf-8')
    print(f'LICENSE INVENTORY: {len(rows)} pinned distributions; full notices copied.')


if __name__ == '__main__':
    try:
        generate()
    except Exception as error:
        print('LICENSE INVENTORY FAILED: '+str(error), file=sys.stderr)
        raise SystemExit(1)
