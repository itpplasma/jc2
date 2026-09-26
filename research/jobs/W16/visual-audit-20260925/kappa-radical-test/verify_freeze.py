#!/usr/bin/env python3
"""Verify the sidecar's frozen base, source quartet, and output inventory."""
import hashlib,json,pathlib
H=pathlib.Path(__file__).resolve().parent
f=json.loads((H/'freeze.json').read_text())
assert f['base_commit']=='7e1db32b30944d129a72fed76bbfc66fb66c661d'
mp=H/f['source_manifest']
assert hashlib.sha256(mp.read_bytes()).hexdigest()==f['source_manifest_sha256']
m=json.loads(mp.read_text())
assert m['base']==f['base_commit']
records={r['path']:r for r in m['sources']}
for x in f['sources']:
 d=(H/x['frozen_copy']).read_bytes();r=records[x['source_path']]
 h=hashlib.sha256(d).hexdigest()
 assert len(d)==x['bytes']==r['bytes'] and h==x['sha256']==r['sha256']
 assert r['raw']==x['raw_manifest_path']
for x in f['artifacts']:
 d=(H/x['path']).read_bytes()
 assert len(d)==x['bytes'] and hashlib.sha256(d).hexdigest()==x['sha256'],x['path']
print('BASE_AND_MANIFEST=PASS')
print('SOURCE_QUARTET=PASS count=%d'%len(f['sources']))
print('OUTPUT_ARTIFACTS=PASS count=%d'%len(f['artifacts']))
