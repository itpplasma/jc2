# Cross-model independent review — R29_Q3_TRIPLE_TWO_ONE_SIMPLE_H5_G11_FILTER

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

19 September 2026.

## Frozen inputs

```text
research/r29-local-repeated-root-polar/34-triple-two-one-simple-zero-h5-g11-filter.md
  sha256: 0c5c358b460a7358d6539e3763a1ea9c58aef67199fbb1a824555b04f04b943a
research/r29-local-repeated-root-polar/check_triple_root_3_2_1_simple_zero_h5_g11_filter.py
  sha256: 725e116057a14e42aa226b94433fed96fc55e80286784bff392127e6244ebe81
```

Both match the Luna review's frozen digests exactly; no drift.

## Replay

`timeout 300 python3 check_triple_root_3_2_1_simple_zero_h5_g11_filter.py`
→ **PASS** in 1m47s, output identical to the recorded transcript (`P6/P10/
P11` degrees `2 4 4`, `S611` degree/terms `133 6424`, shared `S611` degree/
terms `103 1339`, both gcds against `J5` units).

## Independent derivation (`review_20260919_sonnet_triple_two_one_h5_g11_filter.py`)

**1. Cross-engine gcd confirmation.** Recomputed `gcd(S611,J5)` and
`gcd(S611_shared,J5_shared)` in SageMath from the checker's own polynomials:
both total degree 0, confirming the units claim on a different engine.

**2. Independent derivation by the classical resultant.** As for the
sibling `g10` node, I computed `Res_C2(P6,P11)` directly in Sage (full
Sylvester resultant, no division) instead of replaying the note's
divide-`P11`-by-`P6`-then-take-the-norm construction. Result: nonzero,
total degree 193, 6424 terms, and

```text
Res_C2(P6,P11) / (a6^3 * S611) = 784 * h^10 * q^6 / m^4   (exact, symbolic)
```

again matching the classical identity `Res(f,g)=lc(f)^(deg g-deg
r)*Res(f,r)` with `Res(a6*C2^2+b6*C2+c6, r1*C2+r0)=a6*r0^2-b6*r0*r1+c6*r1^2`,
and reproducing the note's own reported content `784` and legal factor
`h^10*q^6/m^4` exactly. This confirms `S611` is, up to that accounted
scalar and legal monomial, literally `Res_C2(P6,P11)`, derived by an
elimination method that never touches the note's own division step.

## Verdict: PASS

Full agreement with the Luna review. Both coprimality claims independently
confirmed on a different CAS engine, and the `S611` norm independently
re-derived via the classical resultant identity. The retained `P11` leading
factor `(b*h*q+2*h*m-6*m*q)` is never divided out in either the note, the
checker, or my replay; only `4*h^4*q^2` (solving `C1`), `m^8`, and
`h^10*q^6*m^4` (norm clearing) are divided, and on the shared allocation
`b^2*h^28` (legal since `b,h!=0` there). `h+q` and `lambda` are never
divided.

## Exact scope

Unchanged: fixed packet-13 `q=3, ell=0, r=2` `[3,2,1]` cell, `H5=0`
exceptional branch, contacts through `g11`. Necessary filter only, not an
emptiness/unit-ideal certificate; contacts from `g12` onward and the
`H5!=0` branch remain open, matching both notes. The inherited 24-unit
opposite-face polar budget (`R27_Q3_SMALLEST_POLAR_BUDGET`, **CONDITIONAL**)
is a listed dependency but does not enter this node's own gcd/resultant
algebra.

## Comparison with the Luna review

No disagreement. Luna independently rebuilt the branch through `g11` from
the note-19 source and confirmed the same fingerprints and legal-division
audit. My review adds the independent resultant-based derivation described
above, which neither the note nor the Luna review performs, and it
reproduces `S611` exactly.

## Lean scope comparison

`JC2Formal/R29/TripleTwoOneH5G11Filter.lean` records only metadata for this
node: the fixed-scope labels (`packetNumber=13`, `packetQ=3`, `packetEll=0`,
`packetR=2`, `rootMultiplicity=[3,2,1]`, `branchLabel="H5=0"`,
`contactLayer=11`), the `P11` denominator/pivot/leading-coefficient
formulas as plain `K`-valued functions with `rfl`/`unfold`-level
nonvanishing proofs conditioned on an abstract `LegalFactors h q m lambda`
hypothesis, the `S611`/shared-`S611` fingerprint tuples (degree, term
count, variable degrees, content) as data with trivial `simp` proofs, and
the `s611SharedFactor = b^2*h^28` nonvanishing lemma from `m=b*h`. I
checked every numeric constant against the note and checker: `p11Pivot`,
`legalClearingFactor = h^10*q^6*m^4`, `primitiveContent = 784`,
`s611Fingerprint` (133, 6424, `[10,16,94,38,28]`, content 1), and
`s611SharedFingerprint` (103, 1339, `[26,16,68,38]`, content 1) all match
exactly. The file's own docstring states it does **not** assert the
expanded `P11`/`S611` identities, the `gcd(S611,J5)=1` statement, a
unit-ideal statement, a local cap, partition closure, or a JC2 conclusion —
this is accurate: no theorem in the file claims more than legality of the
listed divisions and the literal fingerprint metadata. No scope inflation
relative to the research note; the Lean file is strictly narrower.
