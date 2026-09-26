#!/usr/bin/env python3
"""Restore one exact archived payload into a separate replay directory."""
import argparse
import gzip
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile


def materialize_storage(repo, stored, scratch):
    source = repo / stored['path']
    if source.is_file():
        return source
    archive = json.loads((repo / 'research/coord-20260926/main-repair/removed-artifacts.json').read_text())
    matches = [r for r in archive['records'] if r['path'] == stored['path']]
    if len(matches) != 1 or matches[0]['sha256'] != stored['sha256']:
        raise ValueError('payload is not pinned by the exact file archive')
    commit = archive['archive_commit']
    if len(commit) != 40 or any(c not in '0123456789abcdef' for c in commit):
        raise ValueError('archive revision must be an immutable commit')
    source = Path(scratch) / 'payload.gz'
    with source.open('wb') as output:
        subprocess.run(['git', '-C', str(repo), 'show', commit + ':' + stored['path']],
                       stdout=output, check=True)
    return source


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--path', required=True, help='Original repository-relative path')
    parser.add_argument('--destination', required=True, type=Path)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    repo = here.parents[2]
    data = json.loads((here / 'payload-manifest.json').read_text())
    matches = [r for r in data['records'] if r['original_path'] == args.path]
    if len(matches) != 1:
        parser.error('path is not a unique manifest entry')
    record = matches[0]
    relative = Path(record['original_path'])
    if relative.is_absolute() or '..' in relative.parts:
        parser.error('unsafe manifest path')
    if record['split'] or len(record['storage']) != 1:
        parser.error('this snapshot requires exactly one gzip payload')
    stored = record['storage'][0]
    destination = args.destination.resolve()
    if destination == repo or repo in destination.parents:
        parser.error('use a replay directory outside the shared repository')
    target = destination / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() or target.is_symlink():
        raise FileExistsError(target)
    name = None
    try:
        with tempfile.TemporaryDirectory(prefix='jc2-archive-payload-') as scratch:
            source = materialize_storage(repo, stored, scratch)
            with source.open('rb') as stream:
                digest = hashlib.file_digest(stream, 'sha256').hexdigest()
            if digest != stored['sha256'] or source.stat().st_size != stored['bytes']:
                raise ValueError('stored payload does not match the manifest')
            with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as output:
                name = Path(output.name)
                checksum, count = hashlib.sha256(), 0
                with gzip.open(source, 'rb') as stream:
                    while block := stream.read(1024 * 1024):
                        checksum.update(block)
                        count += len(block)
                        output.write(block)
        if count != record['original_bytes'] or checksum.hexdigest() != record['original_sha256']:
            raise ValueError('restored bytes do not match the original')
        os.link(name, target)  # Atomic creation; an existing target is never replaced.
        print(target)
    finally:
        if name is not None:
            name.unlink(missing_ok=True)


if __name__ == '__main__':
    main()
