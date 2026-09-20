# Luna Max independent review: path E high-genus packets

Nomenclature note: this file was renamed from the former high-genus label to **E** after review; the mathematical content and verdict are unchanged.

Review base: `0cc74ee1`. The four E inputs were unchanged in the merged
head `395baa8b`, which adds only the terminal handoff packet. Reviewed inputs:

* `01-logarithmic-lift-obstruction.md`
* `02-value-motion-and-controls.md`
* `03-terminal-consumer-and-handoff.md`
* `e_exact.py` and `e-author-controls.json`

## Verdict

**PASS for the stated conditional theorem/control scope; FAIL WITH SCOPE for
any universal Keller or JC2 conclusion.** No repair is required in the local
theorem. The first unsupported implication is

```text
actual polynomial Keller source => o_log(C,Q,S,delta)=0.
```

The later implication

```text
generic logarithmic lift => regular extension over every finite parameter
```

is independently open and is falsified by the localized special-value
control unless a new same-compactification theorem is supplied.

## Claims that pass at scope

The semilinear lift `V=D0+h Dq`, including
`V(z)=(h-delta_0(q))/q_z`, passes. The `e=1` case is correctly included and
requires divisibility by `z^e`. The infinity condition `h in L(E)` is exactly
the regularity/tangency condition. The divisor and degree identities pass:

```text
div(dq) = sum_b (e_b-1)b - sum_a (m_a+1)a
deg Z = mu + 2g - 2 + s
deg(E-Z) = 2 - 2g - s
dim coker(ev) = 3g - 3 + s - h^1(O(E)).
```

Split-field descent is valid only when the full descended system and every
conjugate marked point are retained. The polynomial-in-`q` test is correctly
labelled as a subspace test, not a replacement for the full `L(E)` evaluation
matrix.

The localized hyperelliptic family with nonzero obstruction, the isotrivial
family with generic solution but an unavoidable `1/r` special-value pole, and
the symplectic transvection calculation all pass in their stated control
scopes. The transvection calculation refutes only the bare inference that
vanishing cycles force a common invariant class.

## Replay and evidence boundary

```text
python3 research/r30-general-polar-rules/path-e-high-genus-20260920/e_exact.py --self-test
```

The replay exits successfully with script hash
`6d2c5b4609ce46311ee3cd518892910af519ee86eefaa8ef42a8f73b8078e01c` and
Python 3.14.6/SymPy 1.14.0. It returns exact obstructions for `n=5,7`, unique
generic solutions `1/(n*r)` in the isotrivial controls, zero common
symplectic invariants, and mutation rejection. The committed receipt is
author provenance (Python 3.13.5); no full gate is inferred.

The universal source bridge (`E-GENERIC`) and exceptional-value extension
(`E-SPECIAL`) remain OPEN. E is conditional mathematics and negative
controls, not unrestricted JC2 coverage.
