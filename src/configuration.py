"""Validate the deployment contract without echoing configuration values."""
import re


class ConfigurationError(ValueError):
    """Safe, variable-name-only configuration feedback."""


def require(name, value):
    if not isinstance(value, str) or not value.strip():
        raise ConfigurationError(f'Set {name} in your environment or .env file.')
    if '\n' in value or '\r' in value:
        raise ConfigurationError(f'{name} must be a single-line value.')
    return value


def database_settings(environ):
    uri = require('MONGODB_URI', environ.get('MONGODB_URI'))
    name = require('MONGODB_DATABASE', environ.get('MONGODB_DATABASE'))
    if not uri.startswith(('mongodb://', 'mongodb+srv://')):
        raise ConfigurationError('MONGODB_URI must use mongodb:// or mongodb+srv://.')
    if not re.fullmatch(r'[A-Za-z0-9_-]{1,38}', name) or name in {'admin', 'local', 'config'}:
        raise ConfigurationError('MONGODB_DATABASE must be a non-system name, 1–38 letters/digits/_/-.')
    return uri, name


def cookie_secure(value):
    if value.lower() not in {'true', 'false'}:
        raise ConfigurationError('COOKIE_SECURE must be true or false.')
    return value.lower() == 'true'
