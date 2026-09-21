#!/usr/bin/env python3
"""Check the 13 original delivery files; optionally replay both exact checkers."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--replay', action='store_true')
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    manifest_bytes = (root / 'review-freeze.json').read_bytes()
    expected_manifest_blob = 'f89922e00959c4ef1a345c682f298185ac3a4a69'
    blob = lambda b: hashlib.sha1(f'blob {len(b)}\0'.encode() + b).hexdigest()
    if blob(manifest_bytes) != expected_manifest_blob:
        raise SystemExit('FAIL: original review-freeze.json changed')
    manifest = json.loads(manifest_bytes)
    for name, spec in manifest['files'].items():
        data = (root / name).read_bytes()
        if (len(data) != spec['bytes'] or blob(data) != spec['git_blob']
                or hashlib.sha256(data).hexdigest() != spec['sha256']):
            raise SystemExit(f'FAIL: archived bytes changed: {name}')
    print('PASS: all 13 archived files match their frozen Git/SHA-256 digests.')
    if args.replay:
        with tempfile.TemporaryDirectory(prefix='t123-replay-') as tmp:
            for script, certificate in (
                ('check_all_templates.py', 'arithmetic-certificate.json'),
                ('check_germs.py', 'germ-certificate.json'),
            ):
                out = Path(tmp) / certificate
                run = subprocess.run(
                    [sys.executable, str(root / script), '--output', str(out)],
                    check=True, capture_output=True, timeout=45,
                )
                if run.stderr or out.read_bytes() != (root / certificate).read_bytes():
                    raise SystemExit(f'FAIL: exact replay differs: {script}; check environment versions')
                if run.stdout != out.read_bytes():
                    raise SystemExit(f'FAIL: stdout/certificate mismatch: {script}')
                print(f'PASS: {script} reproduces its archived certificate byte-for-byte.')
    print('No source applicability, independent proof review, or JC2 closure is certified.')


if __name__ == '__main__':
    main()
