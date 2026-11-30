"""Configuration errors must precede database access and must not leak values."""
import mongomock
import pytest
from pathlib import Path

from script import manage
from src.app import create_app
from src.configuration import ConfigurationError, cookie_secure, database_settings


@pytest.mark.parametrize('missing', ['SECRET_KEY', 'ADMIN_USERNAME', 'ADMIN_SETUP_TOKEN',
                                     'MONGODB_URI', 'MONGODB_DATABASE'])
def test_missing_required_value_names_variable_without_connecting(monkeypatch, missing):
    monkeypatch.setattr('src.app.load_dotenv', lambda: None)
    values = {'SECRET_KEY': 'fixture-only', 'ADMIN_USERNAME': 'fixture_admin',
              'ADMIN_SETUP_TOKEN': 'fixture-only', 'MONGODB_URI': 'mongodb://127.0.0.1:1',
              'MONGODB_DATABASE': 'test_m14'}
    for name, value in values.items():
        monkeypatch.setenv(name, value)
    monkeypatch.delenv(missing)
    def forbidden(*args):
        pytest.fail('Database connection attempted before configuration validation')
    monkeypatch.setattr('src.app.connect', forbidden)
    with pytest.raises(ConfigurationError, match=missing):
        create_app()


def test_invalid_database_uri_does_not_echo_credentials():
    private = 'https://private-user:private-password@invalid'
    with pytest.raises(ConfigurationError) as failure:
        database_settings({'MONGODB_URI': private, 'MONGODB_DATABASE': 'test_m14'})
    assert 'MONGODB_URI' in str(failure.value)
    assert 'private-' not in str(failure.value)


@pytest.mark.parametrize('name', ['admin', 'local', 'config', 'bad name'])
def test_reject_system_or_invalid_database(name):
    with pytest.raises(ConfigurationError, match='MONGODB_DATABASE'):
        database_settings({'MONGODB_URI': 'mongodb://127.0.0.1', 'MONGODB_DATABASE': name})


def test_secure_cookie_typo_fails_instead_of_silently_disabling():
    with pytest.raises(ConfigurationError, match='COOKIE_SECURE'):
        cookie_secure('treu')


def test_injected_fixture_database_does_not_require_network_settings(monkeypatch):
    monkeypatch.setattr('src.app.load_dotenv', lambda: None)
    monkeypatch.delenv('MONGODB_URI', raising=False)
    monkeypatch.delenv('MONGODB_DATABASE', raising=False)
    app = create_app({'TESTING': True, 'SECRET_KEY': 'fixture-only',
                      'ADMIN_USERNAME': 'fixture_admin', 'ADMIN_SETUP_TOKEN': 'fixture-only'},
                     mongomock.MongoClient().test_m14)
    assert app.test_client().get('/health').json == {'status': 'ok'}


@pytest.mark.parametrize('uri,name', [
    ('mongodb+srv://private-user:private-password@cluster.invalid', 'test_m14'),
    ('mongodb://private-user:private-password@127.0.0.1', 'test_m14'),
    ('mongodb://127.0.0.1', 'shared_demo'),
])
def test_setup_rejects_remote_credentials_or_unscoped_database_before_writes(monkeypatch, tmp_path, uri, name):
    source = Path(__file__).resolve().parents[2]
    (tmp_path/'.env.example').write_text((source/'.env.example').read_text())
    (tmp_path/'.python-version').write_text((source/'.python-version').read_text())
    monkeypatch.setattr(manage, 'ROOT', tmp_path)
    monkeypatch.setenv('MONGODB_URI', uri)
    monkeypatch.setenv('MONGODB_DATABASE', name)
    with pytest.raises(manage.SetupError) as failure:
        manage.setup(no_install=True)
    assert not (tmp_path/'.env').exists()
    assert 'private-password' not in str(failure.value)
