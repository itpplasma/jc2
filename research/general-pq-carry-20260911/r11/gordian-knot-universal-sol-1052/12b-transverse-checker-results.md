# Transverse-derivation exact regression result

2026-09-16.

The first checker execution exposed an implementation-only exactness bug: the
Wronskian comparison used Python `/` on integers and produced `-12.0` rather
than an exact rational. No mathematical identity failed. Commit
`34f34b0db40c59fad562ec0da2dd6fbd5bb2ffac` replaced it by
`sp.Rational(-H*kap,D)` before rerunning.

The corrected committed checker `check_transverse_derivation.py` was then
executed with exact SymPy arithmetic.

Result:

    PASS: 15 exact transverse-derivation controls

The PASS covers two independent polynomial Keller automorphism fixtures,
Bezout-coordinate identities, `[V,W]=0`, exact defect transversality, the
(2,3) constant-Wronskian contact, `W0(psi)=psi`, and the logarithmic derivative
of `R0`.

This is regression evidence only. The universal theorem in note 12 remains
AUTHOR PROOF pending independent review.
