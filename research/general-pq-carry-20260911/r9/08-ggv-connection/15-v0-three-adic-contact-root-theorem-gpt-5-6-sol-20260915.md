# R9-08 theorem: every v=0 contact root lies in one 3-adic residue disc

Status: AUTHOR PROOF / all-k structural theorem for the v=0 Laguerre contact polynomial. It does NOT yet prove `gcd(C0,O0)=1`.

Retain

`s=2k-2`, `k>=2`,
`theta^2=(3k-1)/3`,
`A(delta)=L_s^(theta-s-1)(delta)`,
`B(delta)=L_s^(theta-s)(delta)`,

and

`C0(delta)=[2delta(3k-2)+2k-theta]B+2theta A`.             (1)

Let `K=Q(theta)` and let v be the valuation at the prime above 3 normalized by `v(3)=2`. Since `3k-1` is a 3-adic unit,

`v(theta)=-1`.

Put

`pi=theta^(-1)`, so `v(pi)=1`.                                (2)

## 1. Integral scaled Laguerre polynomials

Set `delta=theta z` and define

`Btilde(z)=s! theta^(-s) B(theta z)`,
`Atilde(z)=s! theta^(-s) A(theta z)`.                          (3)

Using the finite coefficient formula from the R8 Laguerre reduction,

`B(delta)=sum_(j=0)^s (-1)^j binom(theta,s-j) delta^j/j!`,
`A(delta)=sum_(j=0)^s (-1)^j binom(theta-1,s-j) delta^j/j!`,  (4)

the coefficient of z^j in Btilde is

`(-1)^j binom(s,j) prod_(r=0)^(s-j-1) (1-r pi)`,             (5)

and the corresponding coefficient of Atilde is

`(-1)^j binom(s,j) prod_(r=1)^(s-j) (1-r pi)`.               (6)

Thus both scaled polynomials lie in the valuation ring `O_K[z]`. Reducing modulo pi,

`Btilde(z) = (1-z)^s  (mod pi)`,
`Atilde(z) = (1-z)^s  (mod pi)`.                              (7)

No denominator can introduce a negative valuation: the factor `s!` in (3) exactly clears the two factorials in (4), leaving the ordinary integer binomial coefficient in (5)-(6).

## 2. Scaled contact polynomial

Define

`Ctilde(z)=s! theta^(-(s+1)) C0(theta z)`.                    (8)

Equation (1) gives the exact integral expression

`Ctilde(z)=[2(3k-2)z-1+2k pi] Btilde(z)+2 Atilde(z)`.         (9)

Modulo pi the residue field has characteristic 3. Since

`3k-2 = 1  (mod 3)`,

(7)-(9) give

`Ctilde(z)`
` = [2z-1](1-z)^s+2(1-z)^s`
` = (1+2z)(1-z)^s`
` = (1-z)^(s+1)                     (mod pi)`.                (10)

The constant and leading coefficients of Ctilde are therefore units. In particular its Newton polygon in z is the horizontal segment from degree 0 to degree `s+1=2k-1`.

## Theorem

For every root delta of C0 in an algebraic closure of the 3-adic completion of K,

`v(delta)=-1`,                                                  (11)

and more sharply

`z=delta/theta = 1  (mod pi)`.                                 (12)

Proof: every root z of the integral polynomial Ctilde has valuation zero because both endpoint coefficients are units and all coefficients are integral. Equation (10) then forces its residue to be the unique residue root `z=1`. Multiplying by theta gives (11).

This covers every algebraic root of C0, with multiplicity. It is independent of either complex embedding of theta.

## Equivalent Newton-polygon statement in delta

The coefficient of `delta^(s+1)` in C0 is

`2(3k-2)/s!`,

with valuation `-2 v_3(s!)`. The constant coefficient is

`(theta-2k+4) binom(theta,s)`,

with valuation

`-(s+1)-2v_3(s!)`.

Thus the unscaled Newton polygon is the single segment of slope 1; (8)-(10) give a direct proof that no intermediate coefficient lies below it.

## What remains

The residue statement (12) makes the origin equation highly non-generic: at a contact root, both scaled Laguerre polynomials reduce to zero to order s at the same residue `z=1`. A terminal proof now requires the *translated* Newton polygon at `z=1`, or an exact evaluation of the valuation of

`3(4k-3)delta B^2(delta B-theta A)`.

The coarse valuation `v(delta)=-1` alone is not yet enough because B and `delta B-theta A` gain positive valuation in this residue disc.

## Prediction before the translated computation

Write `z=1+w`. Prediction: the Newton polygon of `Ctilde(1+w)` has a small number of slopes controlled by the base-3 digits of s. Its smallest-slope edge should determine `v(w)` and thereby the exact valuations of Btilde and `z Btilde-Atilde`. If several slopes occur, treat each edge/residual polynomial as a separate k-stratum; do not infer a unique lift from the repeated residue root in (10).

## Persistence decision

**FOLLOW THROUGH.** Next executable step: compute and then prove the translated Newton polygon using the product formulas (5)-(6), followed by an O0 valuation comparison on every resulting edge. If one edge permits equality, compute its residual polynomial and the first nonzero residue of O0 rather than reverting to finite resultants.
