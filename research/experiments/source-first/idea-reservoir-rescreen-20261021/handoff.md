# Handoff: idea-reservoir re-screen

Read base: 99051f12edcdfd4173782f9a3c349bbb71d68738

VERDICT (VERIFIED screen): zero admission cards; surviving Keller class unchanged.

Owned directory: `research/experiments/source-first/idea-reservoir-rescreen-20261021/`.

Assessed 36 formulations after skimming 105 records in 11 available JSONL banks.
The BP23/Grok banks and both recorded archive objects are unavailable locally;
individual missing-bank entries were not screened by proxy.

VERIFIED: 51 exact control checks pass, including positive, negative and mutated
controls. C3, RK, genuine automorphisms and whole-plane non-Keller hosts retain
their separate hypotheses; none is treated as a plane Keller counterexample.

VERIFIED scope finding: F-SURFACE has delta>=4 and decoded field degree
mu=3*delta>=12. The current gap requires decoded polynomial degree
d>=6*delta+5>=29, without supplying a conflicting upper bound. Its plane-chart
valuation pattern (1,-2) is unequal, so balanced-prime exclusion does not close it.

Files and SHA-256 (relative to the owned directory):

```text
result.md  aacdb5dee4bdb1cba7194aca788bc5b1d36cd2083faa1517cebaf05f5a84c7b8
check.py  46cb7ce17f36d72eb76128d6cd95887e800131e34d8d42124ae8747a70acb3a5
checks.json  2a35f616a570d315ad724ea6445aa717499a6690ea7d83e8fe77d643ae7997bf
freeze.json  5863ef485b1a6ed264ec28f989c51d6c3eeb1e48355ea6790f2620cb781731e2
```

`freeze.json` also pins 44 read inputs; it and this handoff avoid self-hash cycles.

Re-run from repository root (bare python3 lacks SymPy; use the existing venv):

```sh
./.venv/bin/python research/experiments/source-first/idea-reservoir-rescreen-20261021/check.py
```

Verify frozen artifact hashes from repository root:

```sh
./.venv/bin/python - <<'PY'
from pathlib import Path
import hashlib, json
p = Path('research/experiments/source-first/idea-reservoir-rescreen-20261021')
f = json.loads((p/'freeze.json').read_text())
for name, expected in f['artifact_sha256'].items():
    assert hashlib.sha256((p/name).read_bytes()).hexdigest() == expected, name
print('PASS: frozen artifacts')
PY
```

First unproved implication (HYPOTHESIS, F-specific): every bracket-one pair in B
admits a nonzero constant-pencil member that regular Poisson shears put into
a reviewed excluded class with at most two nonzero weights. No reduction or
decreasing invariant is supplied by the new degree bounds. Other screened
proposals stop at their missing source restriction, before an inverse consumer.

Recommended next step: keep these formulations banked; reopen with a concrete
same-source relation excluding a stated unequal mixed, positive-row or resonant
negative-sum profile. Do not launch another support/degree search from this screen.

No proofs attempted, shared files edited, agents invoked, commits made or pushes made.
