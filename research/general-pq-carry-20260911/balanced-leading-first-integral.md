# Exact first integral of every primitive balanced leading endpoint

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This solves the primitive BALANCED LEADING equation completely. The universal saturation family is not merely a countercontrol or a beta5 accident: every primitive pre-scalar balance lies on it, except that at the single order `rho=4delta/3` the leading remainder is shifted by one complex constant.

Thus there is no remaining leading-balance classification problem. The hard core begins strictly at the next x-jet / opposite endpoint.

## 1. Balanced leading system

Keep a primitive lambda=0 pre-scalar balance

    a=3rho<5delta,

with

    n^2=Gq                                                (1)

and

    (rho-2delta)nq' +(3delta-2rho)n'q
      +2delta G r' -2(4delta-3rho)G'r=0.                 (2)

Here G is monic, primitive, `deg G=g`, and

    deg n<g,
    deg q<g,
    deg r<g.                                              (3)

## 2. Logarithmic reduction

From (1),

    q'/q=2n'/n-G'/G.                                    (4)

Put

    **y=nq/(Gr).**                                       (5)

Its logarithmic derivative is

    y'/y=3n'/n-2G'/G-r'/r.                              (6)

Divide (2) by `Gr` and use (4)-(6). A direct simplification gives

    **y'=(y-6)
      [ (4-3rho/delta) G'/G - r'/r ].**                 (7)

This is an exact first-order separable equation; no coefficient has been divided out except in the rational function field, and the final polynomial identity below also includes the solution `y=6`.

Integrating (7),

    y-6=C G^(4-3rho/delta)/r,

so after multiplying by `Gr`,

    **nq-6Gr=C G^mu,**                                   (8)

where

    **mu=5-3rho/delta >0**                               (9)

and `C in C`.

## 3. Primitivity kills every nonintegral exponent

Suppose `C!=0` and mu is not an integer. Write `mu=a/b` in lowest terms with `b>1`.

The left side of (8) is a polynomial. Hence `G^(a/b)` is a polynomial up to a nonzero scalar. Unique factorization then forces every irreducible multiplicity of G to be divisible by b, so G is a proper b-th power. This contradicts primitivity.

Therefore

    **C=0 whenever mu is nonintegral.**                   (10)

## 4. Degree kills every integer mu>=2

Because `deg n,deg q,deg r<g`,

    deg(nq-6Gr)<2g.                                      (11)

If `C!=0` and `mu>=2` is an integer, the right side of (8) has degree at least `2g`, contradicting (11).

Thus

    **C=0 for every integer mu>=2.**                     (12)

Since `0<rho<5delta/3`, the only remaining positive integer exponent is

    mu=1,

which is equivalent to

    **rho=4delta/3.**                                    (13)

This order exists only when the x-order is integral.

## 5. Generic balance saturation

For every balance with

    rho != 4delta/3,

one has `C=0` in (8), hence

    **nq=6Gr.**                                          (14)

Together with (1), squaring (14) gives

    G q^3=36 G^2 r^2,

so

    **q^3=36 G r^2.**                                    (15)

Then (1),(14) give

    **n=q^2/(6r).**                                      (16)

Thus the exact universal saturation family is FORCED at every nonexceptional primitive balance.

## 6. The sole resonance is only a constant shift

At

    rho=4delta/3,

identity (8) reads

    nq-6Gr=C G.                                          (17)

Define

    **r_tilde=r+C/6.**                                   (18)

Then (17) becomes

    nq=6G r_tilde.                                       (19)

Exactly as above,

    **q^3=36 G r_tilde^2,**                              (20)
    **n=q^2/(6 r_tilde).**                               (21)

Therefore even the unique leading resonance has the SAME saturation form after adding one complex constant to the leading remainder polynomial.

The shift is in the leading endpoint coefficient only; it does not assert a target/source transformation of the full branch.

## 7. Unified primitive balance theorem

Every primitive pre-scalar balance has a polynomial `r_eff` such that

    **nq=6G r_eff,
      q^3=36 G r_eff^2,
      n=q^2/(6 r_eff),**                                 (22)

where

    r_eff=r

except possibly at `rho=4delta/3`, where

    r_eff=r+C/6.

Consequently the leading endpoint root is a cube away from the zero set of `r_eff`, and all remaining failure of cubicity is supported on that bounded defect.

This subsumes the role of the earlier saturation control at the level of classification: the control showed saturation was possible; the present theorem shows it is forced.

## 8. Relation to beta5 work

For beta5,s14, `delta=4`.

- rho=1,2,3,5,6 have nonintegral mu or mu<1 and therefore `C=0` whenever they are pre-scalar balances;
- rho=4 is the sole `rho=4delta/3` order, and its only extra leading freedom is the constant shift `r -> r+C/6`.

The exact beta5 low-balance saturation theorem remains useful because it also proves the sharp degrees `(deg r,deg q,deg n)=(2,8,14)` there. But no separate leading ODE classification is needed for any primitive balance.

## 9. Frontier consequence

The universal primitive endpoint problem is now strictly a HIGHER-ORDER/GLOBAL problem:

1. next square/bracket jets of the forced saturation family (22);
2. the opposite proper-power endpoint / two-ended support;
3. the spectral Kummer divisor condition;
4. global polynomial descent / boundary geometry.

Do not spend further cycles classifying solutions of the leading balanced equation. Equation (22) is the complete classification.
