"""Acquire only the two frozen primary PDFs, inside this owned directory."""
from pathlib import Path
import hashlib
import subprocess
import urllib.request

HERE = Path(__file__).resolve().parent
SOURCES = HERE / 'sources'
SOURCES.mkdir(exist_ok=True)
ref = 'refs/rescue/c63b7036'
old = 'research/autonomous-20260923/d8-g16-gghv-bound-low/sources/2204.14178v1.pdf'
gg = subprocess.run(['git', 'show', f'{ref}:{old}'], check=True, capture_output=True).stdout
hp = SOURCES / 'helali-c530fe4.pdf'
if not hp.exists():
    url = ('https://raw.githubusercontent.com/bilLkarkariy/jc2-72-108-exact-certificates/'
           'c530fe44e5f53b17840110931803e7c7c5a24cde/paper/jc2_72_108_exact_exclusion.pdf')
    with urllib.request.urlopen(url, timeout=45) as response:
        hp.write_bytes(response.read())
(SOURCES / '2204.14178v1.pdf').write_bytes(gg)
for name in ['2204.14178v1', 'helali-c530fe4']:
    path = SOURCES / (name + '.pdf')
    assert path.read_bytes().startswith(b'%PDF'), path
    extracted = subprocess.run(['pdftotext', '-layout', str(path), '-'],
                               capture_output=True, check=True).stdout
    (SOURCES / (name + '.txt')).write_bytes(extracted)
    print(name, hashlib.sha256(path.read_bytes()).hexdigest(),
          'pages', len(extracted.split(b'\x0c')) - 1)
