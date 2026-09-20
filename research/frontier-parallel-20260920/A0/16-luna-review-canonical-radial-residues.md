# Luna review: A0-15 canonical radial residues and integral brackets

20 September 2026. **PASS WITH SCOPE.** Fresh review of
`15-canonical-radial-residues-and-integral-bracket-annihilation.md` at main
`d9947832`.

The radial primitive and Keller-frame signs are correct. Assuming the reviewed
A0-13 trace-image theorem, the residue map on `K0` has the stated criterion
and gives `K0/(D_U K0+D_V K0) ~= C^r`. The tame codifferent input and the
primitive for centered brackets of integral normalization elements correctly
place those brackets in `Hsat_0` and annihilate that subspace in its `H^2`.
The localized, non-Keller and automorphism controls are properly scoped.

## First invalid bridge

The finite-frame curvature is not shown to decompose into centered brackets
plus restricted boundaries:

```text
c_full = sum of centered integral brackets + Hsat_0-boundary.
```

One frame factor lies only in the trace dual, so `S*S^vee subset S^vee` does
not make both factors integral; the local reciprocal control retains nonzero
logarithmic residues. Source Euler differentiation also does not preserve
`K0` automatically. Thus A0-15 supplies a valid residue evaluator and
integral-bracket annihilation theorem, not annihilation of the canonical
frame class, A0 closure, or JC2.
