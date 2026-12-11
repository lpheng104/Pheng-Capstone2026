"""Measure a pre-created fictional unit over real authenticated HTTP requests.

This command only reads the unit page. Prepare/verify its dataset separately;
never substitute a small unit or local results for the deployed requirement.
"""
import argparse
from datetime import datetime, timezone
import getpass
import http.cookiejar
import json
import math
import os
from pathlib import Path
import re
import statistics
import time
from urllib.parse import urlencode, urlsplit
from urllib.request import build_opener, HTTPCookieProcessor, Request


def measure(url, path, username, password, requests=20):
    parsed = urlsplit(url)
    if (parsed.username or parsed.password or parsed.query or parsed.fragment
            or parsed.scheme not in ('http', 'https')
            or (parsed.scheme != 'https' and parsed.hostname not in ('127.0.0.1', 'localhost'))):
        raise ValueError('Use an HTTPS app origin or a loopback HTTP origin, without embedded credentials.')
    if not re.fullmatch(r'/units/[a-f0-9]{24}', path) or not 20 <= requests <= 100:
        raise ValueError('Provide the fictional unit path and 20–100 requests.')
    url = url.rstrip('/')
    client = build_opener(HTTPCookieProcessor(http.cookiejar.CookieJar()))

    def csrf(html):
        match = re.search(r'name="csrf" value="([^"]+)"', html)
        if not match:
            raise ValueError('CSRF form not found.')
        return match[1]

    with client.open(url+'/login', timeout=120) as response:
        token = csrf(response.read().decode())
    body = urlencode({'csrf': token, 'username': username, 'password': password}).encode()
    with client.open(Request(url+'/login', data=body), timeout=120) as response:
        if urlsplit(response.url).path == '/login':
            raise ValueError('Login failed; do not benchmark an error/login page.')
        response.read()
    samples, lengths = [], []
    try:
        # One complete authenticated warm-up is intentionally excluded.
        with client.open(url+path, timeout=120) as response:
            page = response.read()
            if response.status != 200 or urlsplit(response.url).path != path:
                raise ValueError('Unit request was redirected or denied.')
        for _ in range(requests):
            began = time.perf_counter()
            with client.open(url+path, timeout=120) as response:
                page = response.read()
                if response.status != 200 or urlsplit(response.url).path != path:
                    raise ValueError('Unexpected benchmark response.')
            samples.append(round((time.perf_counter()-began)*1000, 3))
            lengths.append(len(page))
        ordered = sorted(samples)
        return {'recorded_utc': datetime.now(timezone.utc).isoformat(), 'origin': url,
                'unit_path': path, 'requests': requests, 'discarded_warmups': 1,
                'method': 'sequential authenticated full HTTP responses; p95 nearest rank',
                'samples_ms': samples, 'body_lengths_bytes': lengths,
                'p50_ms': round(statistics.median(samples), 3),
                'p95_ms': ordered[math.ceil(.95*requests)-1],
                'latency_threshold_ms': 1500, 'body_threshold_bytes': 512000,
                'latency_passed': ordered[math.ceil(.95*requests)-1] <= 1500,
                'body_size_passed': max(lengths) <= 512000,
                'fixture_verification': 'Must be paired with the dataset manifest; not inferred from HTTP 200.'}
    finally:
        try:
            with client.open(url+'/', timeout=30) as response:
                token = csrf(response.read().decode())
            with client.open(Request(url+'/logout', data=urlencode({'csrf': token}).encode()), timeout=30):
                pass
        except Exception:
            # Do not hide the benchmark result if logout fails; operator removes
            # the isolated fixture account/sessions using its private manifest.
            pass


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--url', required=True)
    parser.add_argument('--unit-path', required=True)
    parser.add_argument('--username', required=True)
    parser.add_argument('--requests', type=int, default=20)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    password = os.environ.get('MEASURE_PASSWORD') or getpass.getpass('Fictional benchmark account password: ')
    result = measure(args.url, args.unit_path, args.username, password, args.requests)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print(f"n={result['requests']} p95={result['p95_ms']}ms; threshold passed={result['latency_passed']}")
    return 0 if result['latency_passed'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
