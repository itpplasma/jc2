# Independent Luna review: literal Jacobian-one cuspidal control

20 September 2026.  Review scope is the E-SPECIAL packet
`05-literal-jacobian-one-cuspidal-control.md`, not the universal Keller
problem.  No PLAN, proof-graph, or route-ledger file was changed.

## Frozen inputs

- Base: `main@cd5f900c897b6cef6f141f30bc6d51fce6ee6e7f`.
- Packet SHA256:
  `c0017eb3486b0003fab2ac96191fc51db735d983a607aa243be2a7537ec1d5b6`.
- Imported affine-exhaustion note SHA256:
  `d45920adaee5cf8e0b1afba5b27dd2e5de4cdca344b831e316faaff73f73b6de`.

## Verdict

**PASS WITH SCOPE.**  The literal localized construction and its stated
negative-control conclusion are correct.  I found no algebraic gap in the
normalization, Jacobian, fiber, nonproper-locus, retained/missing-sheet, or
coefficient-obstruction calculations.

The normalization is exact: with
`p0=u+w^2`, `q0=uw+(2/3)w^3`, one has
`w^3-3p0w+3q0=0`, `u=p0-w^2`, and the finite normal algebra is the rank-three
extension `C[p0,q0][w]`.  On `U={u!=0}`, `x=u`, `y=uw` give
`dx^dy=u du^dw=dp0^dq0`; the target shear `P=p0+q0^k`, `Q=q0` therefore
has literal `J_(x,y)(P,Q)=1`.  The resulting functions have genuine poles on
the omitted line `x=0`, so this is not a polynomial-plane Keller pair.

For every `t` and `k>=3`, the fiber equation
`w^3+3(q^k-t)w+3q=0` is irreducible: a polynomial root must divide `3q`,
so it is a nonzero constant or `a q`, and both possibilities contradict the
displayed equation.  Removing the finite intersection with `E` leaves a
nonempty irreducible fiber, and the exact source Jacobian makes it smooth on
`U`.

The complete nonproper locus is exactly the image of `E`, because the finite
normalization is `Y` and `U=Y-E`.  Its equation
`Delta=(q^k-t)^3+(9/4)q^2` is the sheared irreducible cusp.  At a generic
`E`-point `w=a!=0`, the normalization fiber factors as
`(w-a)^2(w+2a)`: the double point is missing and the third point has
`u=-3a^2!=0` and is retained.  The cusp point is the stated triple missing
point.  The generic discriminant, infinity branches, and
`2g-2=-6+3k+epsilon` give the stated boundary count and
`chi_c=3-6k`; the finite retained point is correctly not counted as a
puncture.

Finally, the full constant-jet obstruction is not merely a guessed
two-dimensional subspace test.  The imported affine-exhaustion lemma applies
because all zeros of `dq` and all poles of `q` are included: for a candidate
`h`, `dh/dq` is regular at marked points, unmarked points, and poles, hence is
constant on the projective smooth fiber and `h=a q+b`.  Thus the polynomial
criterion
`Delta_t+(a q+b)Delta_q=(3k)a Delta` is exact.  The absent `q^(3k-1)` term
forces `b=0`; the centered coefficients `c_k=-3t` and
`c_(3k-2)=9/4` force respectively `a=1/(kt)` and `a=0`, a contradiction.

## First unsupported bridge and non-claims

The first unsupported bridge for the intended whole-plane route remains:

> a polynomial-plane Keller source (with its actual finite normalization and
> omitted affine lines) forces the common affine-velocity/zero-obstruction
> equation used by E-GENERIC, equivalently the source adapter from the actual
> Keller equations to (SV)/(11).

This packet only falsifies the analogous implication after localization to
`Spec C[x,x^{-1},y]`; it does not supply a polynomial Keller counterexample,
does not prove a universal source obstruction, and does not close or refute
E-SPECIAL, Keller, or JC2.
