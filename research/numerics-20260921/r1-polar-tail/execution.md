# Execution receipt

Date: 2026-09-21. Base: `293d91bc84f6cf8a10592d9e493cdcf877dadc5e`.

Environment: Python 3.14.6, SymPy 1.14.0.

Commands and observed results:

```text
python3 enumerate.py > /tmp/r1-polar-tail-replay.json
cmp /tmp/r1-polar-tail-replay.json certificates.json
# exit 0

python3 verify.py certificates.json
PASS: 25 recurrence rows, 15 full eliminations, and 3 controls verified
```

SHA-256 before adding this receipt:

```text
9b5447af9e72fcaa82fdc7aa3062d0fd39852685a609de0c67e0debbac09701a  README.md
83670dee62c1b41d1f2e182c6dfc75226760231fcad84c1bdb0c75a0f41f7b2c  enumerate.py
dbf6d692513f626314d2428f237f8fa824e7e639fb7f3407a0c17c2ae12950d0  verify.py
9ef353cbe80b78d31cf535b09a7df42f167873d40751a66584e886b34db966b4  certificates.json
```

This receipt establishes execution only.  It is not mathematical review and
does not certify applicability to an actual Keller source.
