# Independent Luna review: quadratic/odd-degree elimination

Date: 2026-10-01. Consumer: `B0_NEW_GLOBAL_INPUT`. Review only; no graph
promotion.

## Frozen input and claim

Reviewed the author proof in `astra-ultra-wave-20260926/result.md`, its
`review-freeze.json`, and its provenance. Frozen review base:
`ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`; worker-patch SHA-256:
`08e68d6cd78e5ba2ed3bb2e0d8b761e204fa70ac42b673f8dd4f1dd745317f59`.
The claim is that no polynomial pair over `C` has
`deg_y(P)=2`, `deg_y(Q)=2n+1` for `n>=1`, and nonzero constant Jacobian,
with arbitrary `x`-degrees and unrestricted lower coefficients.

## Audit result

No invalid bridge was found.

The leading `y^(2n+2)` coefficient gives
`2n+1` times `a' d` minus `2a d'` equal to zero, hence
`d^2/a^(2n+1)` is constant. Valuations at every finite root give
`a=A h^2`, `d=B h^(2n+1)`; target rescaling preserves a nonzero constant
Jacobian. With `w=b/(2h)`, `z=hy+w`, and `D=c-w^2`, the chain rule gives
`J=h(D' Q_z-2z Q_x)`, where `x` differentiation fixes `z`.

The identities `L(P)=0` and `L(R_k)=c_k D^k D'`, with
`L=D' partial_z-2z partial_x`, support the stated degree induction:
every `Q` with `L(Q)` independent of `z` has the form
`E(P)+sum t_k R_k`, with constant coefficients `t_k`. At `y=0`, a pole of
`w` of order `ell` contributes a nonzero leading pole of order
`(2n+1)ell` through `R_n`; its coefficient is
`(-1)^n (2n)!/(4^n(n!)^2)`. Lower `R_k` and `E(c)` cannot cancel it.
Polynomiality therefore forces `w,D` to be polynomials. The scalar identity
`h D' F(D)=kappa` is then impossible: constant `D` forces zero left side,
and nonconstant `D` gives degree `deg(h)+(n+1)deg(D)-1>=1`.

## Quantified consequence and residual

This removes the literal RNS subfamily with `r=2`, `v=1`, odd `s>=3`, and
arbitrary `u>=1`, together with the `x,y`-swapped `r=2`, `u=1` subfamily.
The argument in fact allows arbitrary lower coefficients, so the prescribed
rectangular support is covered. This is a genuine source-family narrowing.

It proves no B0 marked-sign or conductor inequality. Cases with `v>1`,
`r>2`, and the remaining unrestricted source degrees are outside the theorem.
The first structural residual is a corresponding common-output normal form
and noncancelling pole argument beginning at `deg_y(P)=4`,
`deg_y(Q)=5`. The full B0 producer remains
`sum_{p in B_fin} c_p >= (d-3) sum_{p in B_fin} ell_p` at the complete
literal polynomial RNS source.

No checker was run for this review. No proof-graph or queue status was changed.
