# Exact all-but-four checker replay

Date: 2026-09-21.

The GitHub checker blob `6e025ba8618bda0dc7f58e8c364b187873058e39`
has SHA-256

```text
78b98b4b314418af9d42d7586fe22f74f0b8d8400d8cd2eb265fa5b79dc18748
```

and byte length 7255. A byte-identical local reconstruction was executed with

```text
python3 check_all_but_four.py --output all-but-four-checks.json
```

under Python 3.13.5 / SymPy 1.14.0.

Result:

```text
PASS: 47 exact all-but-four algebraic checks.
Python 3.13.5; SymPy 1.14.0.
Topology and source applicability are NOT certified.
```

The output JSON SHA-256 was

```text
36312dc3ae97fa99263a627c1b07b03ec19f779d29a559fd8884c0dc41b400e6
```

All 47 recorded assertions passed. The checker and receipt do not certify
ambient isotopy, disk-bundle topology, endpoint-cap geometry, van Kampen, the
actual-source imports, or universal special-infinity coverage.
