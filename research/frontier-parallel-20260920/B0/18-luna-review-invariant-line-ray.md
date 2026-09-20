# Luna review: B0-17 invariant-line and nonlinear-ray exclusions

20 September 2026. **PASS WITH SCOPE.** Fresh review of
`17-invariant-line-and-nonlinear-ray-exclusion.md` at current main
`139136ab`.

The invariant-line consumer is correct at its stated source scope: restriction
of `X(P)=rP`, `X(Q)=sQ` to an actual affine invariant line gives
`Dp'=rp`, `Dq'=sq`; degree comparison and the immersion condition force one
component to be linear, so the cited injectivity-on-one-line theorem applies.
The polynomial source-coordinate transport and the RNS northeast-corner
non-automorphism check have the correct direction. Theorem 22 also checks out:
the quadratic linearization condition, full `theta` field, rank-one
determinant identity, repeated-root exclusion, and both partial-fraction sums
give the contradiction `2d=-1`. The monomial, axis and quadratic controls are
properly scoped.

## First unsupported bridge

No argument supplies an invariant affine source line, or forces every centered
RNS potential into the one-ray form `S_2+Phi(M)`. The first non-certified step
is therefore the packet-13 claim used in its RNS application that the full
centered RNS top part has only that monomial ray. Even granting it, Theorem 22
leaves independent nonlinear directions and resonant higher rows. B0 and JC2
remain open.

**Status:** independent pass with scope; a valid consumer and family exclusion,
not an arbitrary-source RNS closure.
