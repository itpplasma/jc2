# Sub-scalar endpoint orders in the beta=5,s=14 higher band

11 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

This note applies the signed-strip weighted bracket to the first live
higher-band slice

    (alpha,beta,p,q)=(4,5,8,12),  g=20,  s=14.             (1)

It does not close the slice. It reduces every nonexceptional remainder order
below the scalar order to six explicit balance orders and one exceptional
constant-tail jet.

## 1. Hatted setup

Put `x=z^5`, `w=zt`, and use

    Hhat=x^4 H,
    Nhat=x^8 N,
    Qhat=x^12 Q,
    Rhat=x^16 R.                                         (2)

The endpoint data have

    Hhat=G(w)+O(x),  deg G=20,

with `G` primitive and monic. The higher-band variable-tail theorem gives

    R=c15 t^15+c10 t^10+c5 t^5+r2(z)t^2+r1(z)t+r0(z).    (3)

Thus fixed `t^15,t^10,t^5` terms enter `Rhat` at orders `13,14,15`, while
the variable tail contributes only polynomials of `w`-degree at most two at
each order. The scalar bracket has hatted order `5*4=20`.

Let

    a=ord_x Rhat,
    rho=ord_x Nhat.

If `2rho<a`, the square identity gives

    Nhat=x^rho n+...,
    Qhat=x^(2rho)q+...,
    n^2=Gq.                                               (4)

If `2rho>=a`, the `Hhat,Rhat` bracket is at order `a`, strictly earlier
than the `Nhat,Qhat` bracket at order at least `3rho`, unless its leading
coefficient vanishes. All leading orders below 20 must vanish because the
right side is the nonzero scalar bracket at order 20.

## 2. Leading weighted brackets

For a term `x^b f(w)`, the hatted weighted bracket contributes the factor
`b f` in the Euler part. At order `a` the `H,R` leading polynomial is,
up to the fixed nonzero normalization,

    -4G r' +(16-a)G' r,                                 (5)

where `r(w)` is the leading coefficient of `Rhat`. If `r` is nonconstant,
vanishing of (5) gives

    4 r'/r=(16-a)G'/G.                                  (6)

For the fixed modes at `a=13,14,15`, this would make `G` a proper power
(`G^3` proportional to `r^4`, `G^2` proportional to `r^4`, or `G`
proportional to `r^4`, respectively). For a variable leading polynomial of
degree at most two, degree comparison makes (6) impossible. A constant `r`
also gives a nonzero expression in (5), except at `a=16`. Hence the only
possible leading `H,R` cancellation below order 20 is

    a=16 and r in C*.                                   (7)

This is an exceptional next-jet problem, not an exclusion.

When `2rho<a`, the leading `N,Q` bracket is

    (rho-8)nq' +(12-2rho)n'q.                            (8)

If `3rho<a`, its vanishing together with `n^2=Gq` gives

    deg n=40-5rho,  deg q=2 deg n-20.                   (9)

The only possible values with `deg n<20` are `rho=5,6`. At `rho=5`, the
resulting logarithmic relation makes `G` a square; at `rho=6`, it forces
`q` constant and (4) again makes `G` a square. Both contradict primitive
endpoint data.

Therefore, apart from (7), a surviving sub-scalar order must balance the two
brackets:

    **a=3rho.**                                          (10)

Since `a<20` and `rho` is positive, the only orders are

    **a in {3,6,9,12,15,18}.**                           (11)

At `a=3,6,9,12,18` the leading remainder coefficient comes only from the
degree-at-most-two variable tail. The raw `a=15` slice can display the fixed
`c5 w^5` mode, but balance-degree quantization forces the actual leading
remainder degree to two, hence excludes `c5` for a surviving balance. In each
balance case, (4) and the leading scalar equation are

    n^2=Gq,
    (rho-8)nq' +(12-2rho)n'q
      +8G r' -2(16-3rho)G' r=0.                         (12)

## 3. Frontier reduction

The exact arithmetic replay `check_beta5_s14_endpoint_orders.py` verifies the
scales, the two possible `N,Q` leading-cancellation values, the six balance
orders and the exceptional `(a=16, degree(r)=0)` case. This is a finite
endpoint reduction, not an independent review.

The beta5 `s=14` attack is therefore split into:

1. six boundary equations (12), retaining all coefficient-zero strata;
2. the `a=16` constant-leading-tail next jet;
3. the delayed case `a>=20`.

The fixed modes at orders 13,14,15 cannot themselves be a unique
sub-scalar leading obstruction without forcing a proper-power endpoint. The
degree equation removes the raw `c5` candidate at `a=15`; later canonical
tail columns remain retained, and no coefficient is discarded without an
equation.

## 4. Non-claims

This reduction does not prove that the six boundary equations are empty, does
not remove the exceptional `a=16` case, and does not control `a>=20`. It does
not identify source-root and Keller-sheet covers or promote any
coefficient-field statement to original-plane descent.
