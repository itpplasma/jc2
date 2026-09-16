# R9-05: the m=3 tied-tail coefficients are nonzero for every admissible n

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF.** This closes the explicit `n<400` coefficient gap in the T9 leading-pole cascade; it is not by itself universal H10 emptiness.

Base main: `2eee20e8262c66033c8242ba76061f175d71436d`.
Worker branch: `worker/r9-05-h10-universal-20260915`.

## 1. The exact T9 gap

In the collapsed `m=3` cascade, the tied leading Tschirnhausen data satisfy

    1+D_1 X^2+D_0 X^3=(1-phi X)^2(1+2 phi X).

For the pure `n/3` mode the leading tail constants are the coefficients

    g_k=[X^k](1-X)^(2n/3)(1+2X)^(n/3).                  (1)

T9 derives the recurrence

    (k+1) g_(k+1)=-k g_k+(2k-2-2n)g_(k-1),              (2)

and uses `g_(n+1),g_(n+2) !=0` to start the pole cascade.  The committed note checked this only for `n<400`, with a proof for all `n` left open.  In the application `gcd(3,n)=1`, so `3` does not divide `n`.

## 2. Lagrange coordinate

Put

    X=Z/(1+Z),   equivalently Z=X/(1-X).                 (3)

Then

    1-X=1/(1+Z),
    1+2X=(1+3Z)/(1+Z),

so the algebraic function in (1) becomes

    Phi(Z)=(1+3Z)^(n/3)(1+Z)^(-n).                       (4)

The inverse relation is

    Z=X(1+Z).                                             (5)

For `k>=1`, Lagrange inversion gives

    g_k=(1/k)[Z^(k-1)] Phi'(Z)(1+Z)^k.                   (6)

Direct logarithmic differentiation of (4) yields

    Phi'/Phi
      = n/(1+3Z)-n/(1+Z)
      = -2n Z/((1+3Z)(1+Z)).                             (7)

Therefore

    g_k=-(2n/k)[Z^(k-2)]
         (1+3Z)^(n/3-1)(1+Z)^(k-n-1).                   (8)

This identity is formal over `Q`; no convergence or root choice is involved.

## 3. Closed formulas at the two required indices

Set

    alpha=n/3-1.                                         (9)

For `k=n+1`, the second factor in (8) is one, hence

    g_(n+1)
      = -(2n/(n+1))*3^(n-1)*binom(alpha,n-1).             (10)

For `k=n+2`, the second factor is `1+Z`, so

    g_(n+2)
      = -(2n/(n+2))*
        [3^n binom(alpha,n)+3^(n-1)binom(alpha,n-1)].     (11)

Use

    binom(alpha,n)
      = binom(alpha,n-1)*(alpha-n+1)/n
      = -(2/3) binom(alpha,n-1).                          (12)

Then

    g_(n+2)
      = (2n/(n+2))*3^(n-1)*binom(alpha,n-1),              (13)

and in particular

    g_(n+2)/g_(n+1)=-(n+1)/(n+2).                         (14)

## 4. Nonvanishing for every 3 not dividing n

The generalized binomial coefficient

    binom(alpha,n-1)
      = alpha(alpha-1)...(alpha-n+2)/(n-1)!               (15)

vanishes exactly when one factor `alpha-j` is zero for an integer
`j in {0,...,n-2}`.  Here `alpha=n/3-1`.  If `3` does not divide `n`, `alpha` is not an integer, so no factor can vanish.  Hence

    g_(n+1) !=0,
    g_(n+2) !=0                                           (16)

for every positive integer `n` with `3` not dividing `n`.

The signs and magnitudes are irrelevant to the cascade; only nonvanishing is used.  Formula (14) is an additional exact check.

## 5. Consequence for T9

Every T9 step whose only non-universal premise was the checked statement
`g_(n+1),g_(n+2) !=0 for n<400` is now valid for **all** coprime `(3,n)`.
In particular the tied regime `rho<=4` has genuinely nonzero leading pure-mode coefficients at both tail indices and the lower modes have strictly smaller pole order, exactly as in the T9 pole comparison.

This does not yet prove the later `(z,r1)` resultant step for arbitrary `n`, nor the final collision with the source for `n=4`.  Those are the next symbolic targets.

## 6. Persistence decision

**FOLLOW THROUGH.**  The next step is to derive the two binary forms at the universal `(z,r1)` stage as functions of `n`, and compute their resultant symbolically.  T9's fixed samples strongly suggest that for `n>=5`, `3 not | n`, the resultant is a nonzero scalar times a pure power of `z`; a proof would make the resultant pivot universal in `n` and leave only the exceptional source-collision case `n=4`.
