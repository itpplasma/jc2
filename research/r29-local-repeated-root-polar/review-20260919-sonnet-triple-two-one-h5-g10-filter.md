# Cross-model independent review — R29_Q3_TRIPLE_TWO_ONE_SIMPLE_H5_G10_FILTER

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

19 September 2026.

## Frozen inputs

```text
research/r29-local-repeated-root-polar/31-triple-two-one-simple-zero-h5-g10-filter.md
  sha256: cd80d7e8857acb11567137612073039a7ea59379f14e94993c172653ab34d402
research/r29-local-repeated-root-polar/check_triple_root_3_2_1_simple_zero_h5_g10_filter.py
  sha256: bec190f0be9773288c3f88bda4942c2468db568ca6b28deb8eeb60b6d083b673
```

Both match the Luna review's frozen digests exactly; no drift.

## Replay

`timeout 300 python3 check_triple_root_3_2_1_simple_zero_h5_g10_filter.py`
→ **PASS** in 52.6s, output identical to the recorded transcript (`P5/P6/P9/
P10` degrees `0 2 3 4`, `S610` degree/terms `127 3903`, shared `S610` degree/
terms `101 978`, both gcds against `J5` units).

## Independent derivation (`review_20260919_sonnet_triple_two_one_h5_g10_filter.py`)

**1. Cross-engine gcd confirmation.** Extracted the checker's own `S610`,
`J5`, `S610_shared`, `J5_shared` and recomputed both gcds in SageMath
(Singular/FLINT): `gcd(S610,J5)` and `gcd(S610_shared,J5_shared)` both have
total degree 0, confirming the units claim on a different CAS engine.

**2. Independent derivation by a genuinely different algebraic method.**
The note constructs `S610` as the quadratic norm of the linear remainder of
`P10` divided by `P6` (`a6*r0^2-b6*r0*r1+c6*r1^2`). Instead of replaying
that construction, I computed the **full classical resultant**
`Res_C2(P6,P10)` directly in Sage (a structurally different elimination
method — no polynomial division or explicit norm, just the Sylvester
resultant) from the checker's own `P6`, `P10`. Result: `Res_C2(P6,P10)` is a
nonzero polynomial of total degree 187 with 3903 terms, and

```text
Res_C2(P6,P10) / (a6^3 * S610) = 144 * h^10 * q^6 / m^4   (exact, symbolic)
```

This is exactly the classical pseudo-division identity `Res(f,g) =
lc(f)^(deg g - deg r) * Res(f,r)` for `r` the remainder of `g` divided by
`f` (here `deg g - deg r = 4-1 = 3`), combined with the standard closed form
`Res(a6*C2^2+b6*C2+c6, r1*C2+r0) = a6*r0^2-b6*r0*r1+c6*r1^2`. The scalar
`144` and the exact `h^10*q^6/m^4` factor match the note's own reported
"denominator `m^8`, primitive content `144`, legal factor `h^10*q^6*m^4`"
bookkeeping exactly. This confirms, via an independent elimination method
that never divides `P10` by `P6`, that `S610` is (up to the stated legal
monomial and the constant 144) literally the resultant `Res_C2(P6,P10)`,
giving the same necessary-filter object two different ways.

**Bonus cross-check with the sibling checkpoint node.** The same `P6`,
`P10` (up to the `H5=0` substitution retained here) also appear in
`R29_Q3_TRIPLE_TWO_ONE_SIMPLE_G10_CHECKPOINT`. That node's own note reports
its `Res_C2(P6,P10)` attempt "did not finish" in SymPy; my Sage resultant
there (see that node's review) factors as
`589824*m^2*q^18*h^40*R127` with `R127` an irreducible degree-127,
3903-term polynomial — the identical degree/term-count fingerprint as this
node's `S610`. This is strong independent corroboration that this note's
quadratic-norm route and a raw resultant are the same underlying object,
computed two different ways in two different notes.

## Verdict: PASS

Full agreement with the Luna review. Both coprimality claims are confirmed
on an independent CAS engine, and the `S610` construction itself is
independently re-derived via the classical resultant identity rather than
replaying the note's own division-and-norm steps. No omitted chart, illegal
division, or unsupported bridge found: only `4*h^4*q^2` (solving for `C1`)
and `m^8` then `h^10*q^6*m^4` (clearing/reducing the norm) are divided;
`h+q` and `lambda` are never divided, matching both notes.

## Exact scope

Unchanged: fixed packet-13 `q=3, ell=0, r=2` `[3,2,1]` cell, `H5=0`
exceptional branch, contacts through `g10`. The norm is a necessary
condition for a common `C2` root of `P6,P10`, not an emptiness or
saturation certificate; the complementary `m!=b*h` allocation is retained
as a separate chart from the shared `m=b*h` specialization throughout, and
the `H5!=0` branch is a different node. The inherited 24-unit opposite-face
polar budget (`R27_Q3_SMALLEST_POLAR_BUDGET`, **CONDITIONAL**) is a listed
dependency but does not enter this node's own gcd/resultant algebra.

## Comparison with the Luna review

No disagreement. Luna independently rebuilt the same branch from the
note-19 source and confirmed the same fingerprints and legal-division
audit. My review adds an independent method (full resultant rather than
remainder+norm, on a different CAS engine) that neither the note nor the
Luna review performs, and it reproduces `S610` exactly up to the accounted
scalar and legal factors — a stronger form of independent confirmation than
re-running the same construction.

## Lean scope comparison

Not directly formalized (the Lean `GenusDeltaBudget.lean` and
`TripleTwoOneH5G11Filter.lean` files named for this batch cover the genus/
delta node and the sibling `g11` filter, not this `g10` node). No scope
comparison issue arises here.
