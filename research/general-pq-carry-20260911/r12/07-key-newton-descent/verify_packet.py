#!/usr/bin/env python3
"""Verify R12-07 frozen bytes and replay its checker; NOT the repository gate."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo-root', type=Path, required=True)
    args = parser.parse_args()
    root = args.repo_root.resolve()
    packet = Path(__file__).resolve().parent
    manifest = json.loads((packet/'manifest.json').read_text(encoding='utf-8'))
    for path, expected in manifest['files'].items():
        target = (root/path).resolve()
        if not target.is_relative_to(root):
            raise ValueError(f'Path escapes repository root: {path}')
        data = target.read_bytes()
        sha256 = hashlib.sha256(data).hexdigest()
        git_blob = hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
        if sha256 != expected['sha256'] or git_blob != expected['git_blob_sha1']:
            raise ValueError(f'Digest mismatch: {path}')
    run = subprocess.run([sys.executable, str(packet/'check_key_newton_descent.py')],
                         check=True, text=True, capture_output=True, timeout=180)
    got = json.loads(run.stdout)
    expected = json.loads((packet/'results.json').read_text(encoding='utf-8'))
    for key in ('status','assertions','groups'):
        if got[key] != expected[key]:
            raise ValueError(f'Checker replay differs at {key}')
    if got['status'] != 'PASS':
        raise ValueError('Checker did not pass')
    print(json.dumps({'status':'PASS','hashed_files':len(manifest['files']),
                      'assertions':got['assertions'],
                      'scope':'Packet bytes and checker replay only; independent mathematical review and full repository gate pending.'},indent=2))
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError,ValueError,KeyError,subprocess.SubprocessError) as exc:
        print(f'FAIL: {exc}',file=sys.stderr)
        raise SystemExit(1) from exc
