"""A configuration gate must fail on source drift, even without missing values."""
from pathlib import Path
import os
import subprocess
import sys


def test_undocumented_source_read_is_a_failing_release_gate(tmp_path):
    contract = tmp_path/'example'
    contract.write_text('# OPTIONAL: local flag\nKNOWN=\n', encoding='utf-8')
    source = tmp_path/'src'
    source.mkdir()
    # Assemble only the fixture's lookup, so the real-repository lexical scanner
    # does not misclassify this generated test source as a real config read.
    lookup = 'get' + 'env'
    (source/'feature.py').write_text(f'import os\nos.{lookup}("FORGOTTEN_CONFIG")\n', encoding='utf-8')
    checker = Path(__file__).resolve().parents[2]/'code/check_config.py'
    result = subprocess.run([sys.executable, str(checker), str(contract), '--scan', str(source)],
                            capture_output=True, text=True, encoding='utf-8',
                            env={**os.environ, 'PYTHONUTF8': '1'})
    assert result.returncode == 1
    assert '0 required missing' in result.stdout
    assert 'FORGOTTEN_CONFIG' in result.stdout and '1 undocumented' in result.stdout
