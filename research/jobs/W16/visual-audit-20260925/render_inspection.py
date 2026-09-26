#!/usr/bin/env python3
"""Reproduce documented lossless pixel crops for dense-label inspection."""
import hashlib
import json
from pathlib import Path
from PIL import Image

here=Path(__file__).resolve().parent
for record in json.loads((here/'inspection/manifest.json').read_text())['crops']:
    source=here/record['source']
    assert hashlib.sha256(source.read_bytes()).hexdigest()==record['source_sha256']
    target=here/record['output']
    with Image.open(source) as image:
        image.crop(record['pixel_box']).save(target)
    assert hashlib.sha256(target.read_bytes()).hexdigest()==record['output_sha256']
print('Two exact inspection crops reproduced.')
