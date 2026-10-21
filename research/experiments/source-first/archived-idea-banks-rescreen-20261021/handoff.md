# Handoff: archived idea-bank rescreen

Read base: 6e8a7e5ecdbdf45956d9a2a689fa23077ff9eff3

VERDICT (VERIFIED screen): zero admission cards; surviving Keller class unchanged.

Owned directory: research/experiments/source-first/archived-idea-banks-rescreen-20261021/

VERIFIED coverage: all 84 BP23 and 84 external proposals, 19 BP21/BP22
entries, 15 U21 index formulations; 202 formulations in 47 deduplicated groups.
The restored synthesis and intake were read; 16 immutable Git snapshots pinned.
The separately linked U21 predecessor ledger was not independently screened.

VERIFIED: 75 exact controls pass, including positive, negative and mutated
controls. The (72,108), 4<=mu<=50 frontier receives no new exclusion.
Scoped falsifiers cover semigroup arithmetic, pole-time residues, the bare
connection/torsion implication, contact-matrix arithmetic and orbit/block confusion.
These controls are not Keller sources. No fresh independent review is claimed.

VERIFIED scope findings: the actual joint-boundary discriminant problem remains
open beyond its finite caps and omitted one-section sector. Two-writings still
requires an actual common-frame line passport. A splice tree supplies no
common-boundary maps. The full two-gradient coefficient system adds no producer.

Files and SHA-256 (relative to the owned directory):

```text
result.md aaadf9bc991772ef31230b60df59c78666663cdd2294ebc358c8524b86efab4e
check.py e845cb35f757a00a6563a68ec835c29bd1dd23521baba2abb569511eeb63aae0
build_screen.py 642515b034b510287fb95ac3c0c6a02f26e475c2026ecdaf885ab25cdfd3c4be
checks.json 289510efcf22be5e8bff0d27f4249f93a5bd63d7ddf5572c9ef88afea8712dfb
screen.json 9d1fb4b066cc57239ea0f0697b0062f36a6bba7ebb40289a1824f2fd16352822
sources.json c6c10c125878334c213335d165f47a0d91a62b99d9af785b0d1552ae8131e3f4
freeze.json a2987668778eefa7defb0ffda4a9247123c28daec5acbb4664e0200e9127e2a7
```

freeze.json also pins all input snapshots and nine live source files.
It and this handoff avoid self-hash cycles.

Re-run from repository root:

```sh
task_dir=research/experiments/source-first/archived-idea-banks-rescreen-20261021
/Users/ert/proj/jc2/.venv/bin/python "$task_dir/check.py"
/Users/ert/proj/jc2/.venv/bin/python "$task_dir/build_screen.py"
/Users/ert/proj/jc2/.venv/bin/python - <<'PY'
from pathlib import Path
import hashlib, json
p = Path('research/experiments/source-first/archived-idea-banks-rescreen-20261021')
f = json.loads((p/'freeze.json').read_text())
for name, expected in (f['artifact_sha256'] | f['archived_input_sha256']).items():
    assert hashlib.sha256((p/name).read_bytes()).hexdigest() == expected, name
print('PASS: frozen artifacts and archived inputs')
PY
```

First unproved implication (HYPOTHESIS): the SAME polynomial outputs, constant
Jacobian and full normalization force an extra relation on an actual missing
prime or labelled boundary excluding a specified surviving class.

Recommended next step: bank the screen; reopen one entry only with that concrete
relation or a changed hypothesis, including possible leverage at (72,108).
Do not enlarge a boundary/permutation search without its missing source adapter.

No agents/models invoked, shared files edited, refs changed, commits or pushes.
