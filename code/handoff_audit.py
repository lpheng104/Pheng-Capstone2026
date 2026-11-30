"""Transparent static readiness audit; not the course grader or human verification."""
import argparse
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def audit(ref=None):
    def read(name):
        if ref:
            result = subprocess.run(['git', 'show', f'{ref}:{name}'], cwd=ROOT,
                                    capture_output=True, text=True, encoding='utf-8')
            return result.stdout if result.returncode == 0 else ''
        path = ROOT/name
        return path.read_text(encoding='utf-8') if path.exists() else ''
    contract = read('.env.example')
    readme = read('README.md')
    handoff = read('docs/handoff.md')
    checks = {
        'annotated_configuration_contract': all(name+'=' in contract for name in (
            'SECRET_KEY', 'MONGODB_URI', 'MONGODB_DATABASE', 'ADMIN_USERNAME', 'ADMIN_SETUP_TOKEN'))
            and contract.count('# REQUIRED:') >= 5,
        'required_values_have_no_contract_defaults': all(re.search(r'^'+name+r'=\s*$', contract, re.M)
            for name in ('SECRET_KEY', 'MONGODB_URI', 'MONGODB_DATABASE', 'ADMIN_USERNAME', 'ADMIN_SETUP_TOKEN')),
        'one_documented_script_path': bool(read('script/setup')) and not read('Dockerfile')
            and 'Docker alternative' not in readme and 'docker run' not in readme,
        'named_startup_configuration_guard': 'database_settings' in read('src/configuration.py')
            and 'require(name, app.config[name])' in read('src/app.py'),
        'setup_safety_and_next_command': all(signal in read('script/manage.py') for signal in (
            'parsed.hostname', 'server_info', 'SETUP COMPLETE')),
        'dependency_notices_present': '| pymongo |' in read('THIRD-PARTY-NOTICES.md'),
        'license_spdx_in_readme': 'SPDX-License-Identifier:' in readme and bool(read('LICENSE')),
        'handoff_all_template_sections': all(f'## {i}.' in handoff for i in range(9)),
        'rollback_and_data_question_documented': 'code rollback does not roll Atlas data back' in read('docs/runbook.md'),
        'release_checklist_and_changelog': bool(read('docs/release-checklist.md')) and '### Known issues' in read('CHANGELOG.md'),
    }
    blockers = [
        'Liam Pheng outside-development-machine end-to-end execution and explanation before commit',
        'Owner review and human-written final release notes; institution/template permission review',
        'Final exact-commit CI and complete regression checks after commit authorization',
        'Annotated lower-version tag and published prerelease after approval',
        'Deploy exact release tag SHA, record deploy provenance and fresh visitor evidence',
        'Actually rehearse and time a real-deploy rollback; record database compatibility',
        'Liam Pheng hours-log update and dashboard billing/transfer/secret review',
    ]
    return {'source': ref or 'uncommitted review working tree', 'date': '2026-11-29',
            'kind': 'static structure only; not a rubric score or release approval',
            'passed': sum(bool(v) for v in checks.values()), 'total': len(checks),
            'checks': {k: bool(v) for k,v in checks.items()},
            'structural_remediation': [k for k,v in checks.items() if not v],
            'release_blockers_not_automatically_verified': blockers}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ref')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = audit(args.ref)
    output = json.dumps(result, indent=2)+'\n'
    if args.output:
        args.output.write_text(output, encoding='utf-8')
    print(output)
