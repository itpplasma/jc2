# Luna review: Astra conductor/primitive candidate

20 September 2026. **FAIL WITH SCOPE.** Frozen against
`origin/main@d69c99c8b6b85108a1229e0cdc7c8dc0715ee36`; candidate digest
`61fe7a9d99168e69886596783d6c92db072c10c8d79466ffa9dd2aacfad4f7ca`.

## Passed scope

- The parity decomposition `J(P,Q)=E+yO`, including signs, replays exactly.
- The central normalization is
  `R_C=C[z^2,z(1+z^4)]`, with conductor `(1+z^4)C[z]`.
- The displayed primitive `R0` and
  `alpha|_C=(24/5)z^2 dz` are correct.
- On the reviewed smooth surface `Y`, if `P,Q in S` have `J=1`, then
  `P dQ=alpha+dR` descends with `R in S`: regularity of `P dQ` and `alpha`
  makes a negative valuation of `R` impossible because `dR` has an
  uncancellable characteristic-zero pole.
- Restriction gives the two conductor action identities and the node tangent
  determinant `16a`.
- The explicit pair `P_c,Q_c` has the claimed actions and tangents,
  `v(J(P_c,Q_c)-1)=1`, and `H^2 | J(P_c,Q_c)`; it is a genuine non-Keller
  control.

## Failed bridge

The finite source equations, conductor actions, tangent identities, and
nonconstant boundary image do **not** yet imply that no `P,Q in S` can have
`J(P,Q)=1`, or that a coordinate must acquire negative valuation. This is the
first unsupported implication and remains the live gap. The finite controls
therefore do not close the endpoint problem.

## Scope and nonclaims

The `e>=4` extension is conditional on the corresponding chart and surface
regularity; it is not a full arbitrary-endpoint adapter. Formal lifts,
localized coordinates, and `P_c,Q_c` are not Keller counterexamples. No JC2
closure, arbitrary-source coverage, or promotion is justified.

## Finite follow-up

Compute the full conormal recurrences retaining both node identifications and
the disjoint `C_H` curve; either exclude or explicitly solve a single global
`P,Q in S` with `J=1` and nonconstant `E` image. Preserve any exact survivor.
