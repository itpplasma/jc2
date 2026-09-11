# Constant-tail resonance is absorbed into balance or the scalar equality

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This consumes `constant-tail-next-order-quantization.md`. The exceptional leading remainder

    a=4delta,  r_0 in C*

does not create a genuinely separate infinite endpoint branch. Away from the single equality `3rho=5delta`, it either becomes an ordinary balance at its first nonconstant next jet or is impossible at the scalar order.

## 1. Setup

Keep a primitive lambda=0 constant-tail endpoint

    Rhat=c*x^(4delta)+x^b r_b(w)+...,
    c in C*,                                             (1)

where b is the first later nonzero remainder order. The previous theorem gives

    4delta/3<rho<=2delta.                                (2)

If `rho<5delta/3`, then

    b=3rho.                                              (3)

If `rho>5delta/3`, then

    b=5delta.                                            (4)

At equality `3rho=5delta`, only `b>=5delta` is forced.

## 2. The early branch is exactly an ordinary balance

Assume

    rho<5delta/3.                                        (5)

Then `2rho<4delta`, so the leading square equation is

    n^2=Gq.                                              (6)

At order `b=3rho`, the N,Q bracket contributes its usual leading coefficient.

We check that the earlier scalar remainder term `c*x^(4delta)` contributes nothing at this order. In the hatted weighted bracket, a pair

    x^i h_i(w),  x^j r_j(w)

from Hhat,Rhat contributes

    (i-delta) h_i r_j' +(4delta-j)h_i' r_j.              (7)

For the leading constant-tail term `j=4delta`, `r_j=c`, both factors vanish:

    r_j'=0,
    4delta-j=0.                                          (8)

There are no intermediate R coefficients by minimality of b. Hence at x-order b the complete pre-scalar bracket equation is precisely

    **(rho-2delta)nq' +(3delta-2rho)n'q
      +2delta G r_b' -2(4delta-3rho)G'r_b=0,**           (9)

with (6).

Equations (6),(9) are exactly the ordinary balance system with

    a=b=3rho.                                            (10)

Therefore every constant-tail branch with `rho<5delta/3` is absorbed into the existing balance frontier at its first nonconstant remainder jet. The earlier scalar coefficient c is invisible to the leading balance equations.

## 3. The late branch is impossible at scalar order

Assume

    rho>5delta/3.                                        (11)

Then the N,Q bracket starts strictly after scalar order `5delta`, while `b=5delta` by the next-order theorem.

As in Section 2, the leading constant-tail coefficient contributes zero with every Hhat correction. There are no intermediate remainder coefficients. Thus the ONLY bracket contribution at scalar order comes from G and the coefficient r_b at `b=5delta`.

Its H,R coefficient is

    -delta G r_b' +(4delta-5delta)G'r_b
      =-delta (G r_b)'.                                  (12)

The scalar-bracket equation requires this to equal a nonzero complex constant:

    **(G r_b)'=C in C*.**                                (13)

But G is a monic polynomial of degree `g>=2` and r_b is a nonzero polynomial by definition of b. Hence `deg(G r_b)>=g>=2`, so its derivative cannot be a nonzero constant. Contradiction.

Therefore

    **no constant-tail branch with rho>5delta/3 exists.** (14)

## 4. The sole genuine constant-tail resonance

The only case not consumed by Sections 2-3 is

    **3rho=5delta.**                                     (15)

Here the N,Q bracket reaches the prescribed scalar order itself. The first later remainder coefficient may also occur there or later, so scalar cancellation is not forced into the impossible form (13).

Thus the constant-tail mechanism contributes no new endpoint type beyond:

1. the ordinary balance frontier; and
2. the already existing scalar equality `3rho=5delta`.

## 5. Beta5 consequence

For beta5,s14,

    delta=4.

The constant-tail order is `a=16`. The earlier theorem allowed

    rho in {6,7,8}.

The equality `3rho=20` is not integral. Hence:

- `rho=6<20/3`: the branch is absorbed at `b=18` into the ordinary balance `a=18,rho=6`;
- `rho=7,8>20/3`: impossible by Section 3.

Therefore:

**The beta5 `a=16` constant-tail branch is no longer a separate frontier.**

The only remaining narrow endpoint problem at that normal order is the existing balance/scalar-resonance analysis around `a=18,rho=6`.

## 6. Frontier consequence

The primitive endpoint-order classification can now be stated more economically:

- pre-scalar balance orders `a=3rho`;
- the scalar equality `3rho=5delta` when integral;
- delayed branches already reduce to the same scalar equality;
- constant-tail branches either join a balance or die.

This removes the constant-tail next-jet lane as an independent mechanism and further concentrates the universal higher-band problem on balance plus the scalar equality.
