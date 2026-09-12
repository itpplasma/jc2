# Scalar-coincidence Sigma transport forces the missing divisibility

12 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This repairs one precise part of the two-ended Sigma lane. At the scalar
coincidence

    k=5delta-3rho=rho,
    equivalently rho=5delta/4,                         (1)

the pre-scalar transport equation forces both `G|[x^rho]L_H(Z)` and
`G|[x^rho]K`. It does not require the opposite endpoint: the conclusion is
stronger than the proposed two-ended implication. It is not valid at general
non-scalar orders.

## 1. Polynomial setup

Work in `A=C[x,w]`. Let `H,N,Q,R` be polynomial normalized data and put

    Sigma=N^2-HQ,
    Z=NQ-6HR.

Let

    H=G+O(x),  G=H(0,w),
    Sigma in x^rho A,
    Z(0,w)=0.                                           (2)

Assume the exact transport identity

    3H B=L_H(Z)+K,

with

    L_H(Y)=(xH_x-delta H)Y_w-H_w*xY_x+kH_wY,             (3)

and the pre-scalar vanishing `B in x^rho A`. Since every term of the
fraction-field correction contains `Sigma`, the identity after substituting
`Sigma=N^2-HQ` shows that `K` is in `x^rho A` as well. No localization is
being promoted to plane descent here.

Finally assume that `G` is primitive, meaning that it is not a proper power,
and that the leading saturation has already supplied `Z(0,w)=0`. These are
the only endpoint data used by the lemma.

## 2. Indicial lemma

Suppose the first nonzero coefficient below order `rho` is

    Z=x^m z_m(w)+O(x^(m+1)),   1<=m<rho.                 (4)

From `B,K in x^rho A` and the transport identity, the order-`m` equation is

    -delta G z_m'+(k-m)G'z_m=0.                         (5)

At the scalar coincidence `k=rho`, every nonzero solution in `C(w)` is

    z_m=c G^((rho-m)/delta).                             (6)

If the exponent in (6) is nonintegral, unique factorization says that its
denominator divides every irreducible multiplicity of `G`; primitivity makes
that impossible. Since

    rho/delta=5/4,

the only integral exponent for `1<=m<rho` is exponent one, occurring at

    m=rho-delta=delta/4.                                (7)

Therefore the complete sub-`rho` solution is the single tangent mode

    Z=lambda*x^(rho-delta)H  (mod x^rho).               (8)

Indeed, direct substitution gives the exact kernel identity

    L_H(x^(rho-delta)H)=0.                               (9)

Subtracting this mode and repeating (5) removes all remaining orders below
`rho`. This argument retains repeated roots and zero-resultant factors; it
uses only the gcd of the multiplicities, not squarefreeness.

## 3. Divisibility at the scalar row

Write after subtracting (8)

    Z=lambda*x^(rho-delta)H+x^rho z_rho(w)+O(x^(rho+1)). (10)

The exact kernel (9) and `k=rho` give

    [x^rho]L_H(Z)=-delta*G*z_rho'.                      (11)

Hence

    **G | [x^rho]L_H(Z).**                              (12)

At the same order, `[x^rho](3HB)=3G B_rho` is visibly divisible by `G`.
Using the transport identity gives

    **G | [x^rho]K.**                                   (13)

This is the first valid implication sought in the Sigma lane. It feeds the
existing saturated factor valuation criterion without assuming its missing
premise.

At the saturated scalar coincidence, the earlier exact formula then gives

    G|K  iff  T|D,                                      (14)

with `gcd(T,S)=1`, including repeated factors and zero-resultant components.
Thus the scalar branch receives the unconditional factor cut `T|D` before
any opposite-end argument. A separate degree argument is still needed to
turn that cut into a contradiction.

## 4. Why this does not extend to non-scalar orders

For `k!=rho`, the order-`rho` residual term is

    -delta G z_rho'+(k-rho)G'z_rho,                    (15)

which need not be divisible by `G`. The leading saturated family gives exact
controls:

* non-scalar nonresonant: with `delta=4,rho=6`,
  `D=w(w-1)`, `T=w^3`, `G=DT^3`, `r=D`, one has a source-invariant
  zero-resultant leading family and

      K/G=5*gamma^2*(5w-4)/(3w^3),

  so `G` does not divide `K`;

* non-scalar resonant: with `delta=28,rho=36`,
  `D=w^4(1+w^29)`, `T=w^8`, one has `T` not dividing `D` but

      K/G=(580/3)*gamma^2*w^24,

  so resonance can hide the factor pole.

Both are source-compatible in their natural charts, retain a nonconstant
`gcd(G,r)`, and have a pure-monomial proper-power infinity head. They are
leading controls, not full Keller branches; they refute only an attempted
non-scalar extension of the scalar implication.

## 5. Scope

The lemma still assumes the pre-scalar bracket rows `B in x^rho A`, the exact
leading saturation, and primitive `G`. It does not prove those hypotheses for
arbitrary `p,q`, does not close the non-scalar balance orders, and does not
identify the spectral normalization with the original plane. The opposite
endpoint remains necessary for those branches.

Replay: `check_scalar_coincidence_sigma_divisibility.py`.
