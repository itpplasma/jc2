# Cusp exclusion on the exact (K) boundary carrier

**Status:** AUTHOR-PROOF; independent source-adapter review pending.
**Base:** `bc53d25a` (24 September 2026).
**Carrier:** the original plane Keller source and its smooth SNC completion,
under exactly the `(K)` contract of
`../bn3-adm-step-e-embedded-a1-fibre/proof.md` section 1.

## Claim

Let `F=(P,Q)` have nonzero constant Jacobian on the original affine plane.
Suppose an SNC completion has the `(K)` leaf `M`: it is a smooth `(-1)`
boundary component meeting only `E`, the rational volume form `dx∧dy`
has order two on `M`, and `P,Q` have nonnegative valuations on `M`.
Assume the image of `M°=M\E` is a cuspidal cubic and that its polynomial
parametrization induced by `F|M°` is, after invertible affine changes of
the parameter and target coordinates, `(w²,w³)` at its cusp point.
Then this configuration is impossible. In particular, the cuspidal
subclass of the literal `(K)+Keller` carrier described by Proposition D
of the bn3 packet is excluded, provided its stated parametrization
normalization is valid at the cusp point.

## Original-source calculation

The cusp preimage is a finite point `p` of `M°`. Since `M` meets no other
boundary component there, choose smooth coordinates `(t,w)` at `p` with
`M={t=0}` and `w=0` at `p`. The polar divisors of the original polynomials
are boundary supported. They have no component through `p`, so `P,Q` are
regular in the completed local ring at `p`. After the invertible affine
changes in the claim, write them as `U,V` with
`U(0,w)=w², V(0,w)=w³`.

The divisor of the pullback of the original source volume form has
coefficient exactly two on `M` and no other component through `p`.
Consequently `dx∧dy=t² h(t,w)dt∧dw` with `h(0,0)≠0` (up to a harmless
choice of the sign/order of local coordinates). The Keller identity and
the nonzero determinant of the target affine change give
`dU∧dV=c t² h(t,w)dt∧dw` for `c≠0`. Thus the Jacobian of `U,V` is divisible
by `t²`, and its quotient by `t²` is nonzero at `(0,0)`.

But the independently reviewed formal cusp theorem
`C_20260924_ROW8C_FORMAL_CUSP_ORDER_TWO_OBSTRUCTION` proves that for
regular formal `U,V` with these restrictions, divisibility by `t²`
forces `(J(U,V)/t²)(0,0)=0`. Contradiction.

## Scope and first gap

This is a conditional exclusion **inside `(K)`**. It does not produce a
`(K)` leaf from an arbitrary row-8c source, exclude the nodal case, or
prove JC2. The decisive review checks are (i) whether bn3 Proposition D
really gives the stated primitive cusp parametrization on `M°`, rather
than a nonprimitive cover or a parametrization whose cusp preimage lies
at `M∩E`; (ii) regularity of both outputs at that same finite point; and
(iii) exact order two of the source volume form there. The closest local
control in bn3 section 4 fails Keller and has volume order four, so it
does not contradict this application. The three-dimensional normalization
control lacks this two-dimensional boundary contract.
