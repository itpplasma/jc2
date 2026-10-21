#!/usr/bin/env python3
"""Fetch two previously identified primary sources in memory; save text only."""
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request

HERE = Path(__file__).resolve().parent
SOURCES = {
    'domrina-1999': 'https://link.springer.com/content/pdf/10.1007/BF02675082.pdf',
    'ggv-2017': 'https://ri.conicet.gov.ar/bitstream/handle/11336/38635/CONICET_Digital_Nro.5361919d-1a91-4d1e-bf2a-cd79712aa9a2_A.pdf?isAllowed=n&sequence=2',
}
records = {}
for name, url in SOURCES.items():
    try:
        request = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(request, timeout=20) as response:
            raw = response.read()
            record = {'url': url, 'final_url': response.url,
                      'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}
        if not raw.startswith(b'%PDF'):
            raise ValueError('Response is not a PDF')
        args = ['pdftotext', '-layout']
        if name == 'ggv-2017':
            args += ['-f', '3', '-l', '3']
        text = subprocess.run(args+['-', '-'], input=raw, capture_output=True,
                              check=True).stdout.decode()
        (HERE/(name+'.txt')).write_text(text)
        record['text_pages'] = '15' if name == 'ggv-2017' else '386-389'
        records[name] = record
    except Exception as exc:
        records[name] = {'url': url, 'failure': str(exc),
                         'failure_location': 'read_sources.py: source-fetch/extract try block'}
(HERE/'source-reads.json').write_text(json.dumps(records, indent=2)+'\n')
print(json.dumps(records, indent=2))
