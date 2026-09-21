# Execution record

## Environment and actual commands

Python 3.13.5; SymPy 1.14.0; git 2.47.3. No numerical root calculations,
OCR, external CAS, Lean run or topology oracle was used. Container DNS was
unavailable. GitHub reads used the connected read-only tools, not a local
clone. The discovered GitHub tool set has no commit/ref-update/contents-write
action; plugin discovery supplied no alternate writer. Repository write
status is NOT PUSHED.

Commands actually run during final validation, from the packet directory:

```sh
python check_branchwise.py --write > checks.txt 2>&1
python check_branchwise.py > replay.txt 2>&1
python -m py_compile check_branchwise.py
```

The final run has 79 passing assertions and `CERTIFICATE MATCH` on replay.
`checks.txt` and `replay.txt` are the actual captured outputs. Temporary
`__pycache__` was removed from the delivery; no source file was removed.

## Falsification and implementation repairs

The first two exploratory scripts used exact SymPy subresultants on the
ordinary and mixed degree-(6,9) examples. On the mixed example the
penultimate subresultant has common factor x^2(x+1). Applying its cancelled
partner at x=0 or -1 is invalid. This was detected before the final checker;
the final certificate isolates x^4(x+1)^2 and solves the actual exceptional
fibre separately. Residual-node transversality is certified only where the
common factor is a unit.

An initial certificate replay compared integer dictionary keys in memory
with their JSON string encodings. It failed despite identical mathematics.
The comparator now compares normalized JSON values, and replay succeeds.

When adding the degree-(6,15) control, a bounded coefficient vector silently
discarded the degree-15 leading term of the conductor-square direction.
This was caught by a failing membership assertion. Finite membership is now
checked in the full two-branch jet algebra, while the fixed-degree matrix
explicitly rejects degrees >=s. A regression asserts BOTH the finite-ring
membership and the degree-guard rejection. No failed run is reported as a
successful validation of that earlier checker revision.

The parent G1 deletion was also tested: H=t^2-1, p=H^2,
q=H^3+tH remains primitive but retains a tangent pair at t=+/-1 under every
C(H) deformation. This refutes the generic-node shortcut without G1. The
new theorem retains G1 and does not use that shortcut.

## Primary literature inspected

Oka--Sakamoto, JMSJ 30(4) (1978), 599--602, DOI
10.2969/jmsj/03040599: original J-STAGE PDF theorem p.599 and presentation
p.601, including screenshots. The PDF text extraction misreads its printed
1978 header as 1973; the page image and journal record give 1978.

Stacks Project 0BVH and 0C3Q: full relevant trace-discriminant definition,
normalization-quotient delta and completion lemmas read directly. These are
algebraic definitions/imports; no external source is credited with the new
marked branchwise geometry.

## Review boundary

No fresh independent reviewer was invoked: none is available in this tool
set. This execution is the author's verification, not independent review.
The frozen review request identifies the new high-risk geometry separately
from the reused reviewed source-action quotient.
