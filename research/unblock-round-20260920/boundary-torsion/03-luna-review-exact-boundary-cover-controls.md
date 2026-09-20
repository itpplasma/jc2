# Luna review: exact boundary-cover controls

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.**

Reviewed `check_boundary_torsion.py` and `exact-receipt.json` at
`d20450fe429e9a385318f75c40cb6a193d855013`.

## Replay

Command:

```text
python3 research/unblock-round-20260920/boundary-torsion/check_boundary_torsion.py \
  --max-degree 12 --monodromy-degree 6 --output /tmp/check-boundary-receipt.json
```

The replay exited `0`, with status `EXACT-COMPUTATION-SCOPED`. The local
environment is Python `3.14.7` / SymPy `1.14.0`; the receipt records Python
`3.13.5` / SymPy `1.14.0`. The script SHA-256 and Git blob match the receipt.
Substantive outputs agree; the JSON differs only in execution metadata and the
receipt's more detailed enumeration-scope prose.

The exact outputs are:

- Cyclic-cover checks for degrees `1..12`: ranks
  `2,2,2,2,2,4,2,2,2,2,2,4`, with the recorded nonzero torsion in every
  degree greater than one.
- Fox/SNF certificate: `Lambda/(t-1)^2 + Lambda/(t^2-t+1)`, four Laurent-unit
  pivots, all divisibility checks and the displayed Bézout identity passing.
- Trefoil retained-filling checks for degrees `2..6`: action counts
  `1,3,8,6,36`; every action has at least one unfilled peripheral orbit and
  the computed rank is at least that number.
- Normalization controls pass for
  `D_(d,k): y^2=x^d(x-1)^(2dk)` with `d=3,5,7` and `k=1,2`.
- Mutation controls reject invalid permutations, intransitive actions, wrong
  relators, nonclosed filling slopes, omitted graph cycles, incorrect torsion,
  and illegal branched filling. The legal/illegal `S_3` filling control gives
  ranks `1` and `0`, respectively.

## Scope

The lifted-presentation routine is an exact integral abelianization check for
the encoded finite actions. The Fox calculation checks the stated Laurent
module reductions over `Z[t,t^-1]`; it is not a proof of the plane-boundary
theorem. The trefoil enumeration is finite (`degree <=6`; first-generator
representatives with centralizer duplicates retained), not an all-degree
classification. The `D_(d,k)` checks verify parametrization/normalization
identities, not their full van Kampen adapter.

The controls support PB/LF only at their stated finite or model scopes. They do
not establish that an arbitrary Keller nonproper divisor has a
meridian-preserving link-group or peripheral representation.

**First unsupported adapter:**

```text
arbitrary Keller nonproper divisor
  => meridian-preserving identification with a link complement
     (or an equivalent source-labelled peripheral model).
```

No universal nonabelian closure, polynomial counterexample, or JC2 conclusion
follows. The receipt itself records `independent_review: false`,
`repository_gate_executed: false`, and `unrestricted_JC2_certificate: false`.
