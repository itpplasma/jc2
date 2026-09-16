# R9-08 theorem: the saturated v=3 next one-contact Laguerre band is empty

Status: AUTHOR PROOF inside the reconstructed `m=c=0`, one-contact, `s=2k-2`, `v=3` Laguerre presentation. This closes the all-k saturated top family left open in the unregistered R8 reduction. It does not yet close v=1,2 or arbitrary pole mass.

Retain

`s=2k-2`, `k>=2`,
`theta^2=k+2/3=(3k+2)/3`,
`B(delta)=L_s^(theta-s)(delta)`.                              (1)

The exact R8 algebraic reduction, independently rechecked here through the finite Laguerre identities, gives at a hypothetical full v=3 solution

`4delta B' + H3 B=0`,                                      (2)

with

`H3=2delta(3k-1)-10k+5theta+8`,                            (3)

and the value/origin equation

`48 delta^5 B^3`
` = k(4k-3)[2delta(3k+1)-(2k-theta)]`.                     (4)

We prove that (2),(4) have no common root for any k.

Let K=Q(theta) and use the ramified place above 3 normalized by

`v(3)=2`, `v(theta)=-1`, `pi=theta^-1`, `v(pi)=1`.          (5)

## 1. Every contact root lies in the residue disc delta/theta=1

Put `delta=theta z` and

`Btilde(z)=s! theta^(-s) B(theta z)`.                       (6)

Exactly as in checkpoint 15, the finite Laguerre coefficient formula gives

`Btilde(z)=(1-z)^s  (mod pi)`.                             (7)

Scale (2) by `s! theta^(-(s+1))`. The contact polynomial becomes

`C3tilde(z)=4pi z Btilde'(z)`
` +[2(3k-1)z+5+(8-10k)pi]Btilde(z)`.                       (8)

Modulo pi, since `3k-1=-1` in characteristic 3,

`C3tilde(z)`
` =[z+2](1-z)^s`
` =-(1-z)^(s+1)                         (mod pi)`.          (9)

Both endpoint coefficients are units, so every root z of C3tilde is integral and its residue is the unique root z=1. Thus at every contact root

`delta=theta(1+w)`, `v(w)>0`.                              (10)

No slope classification is needed.

## 2. Contact equation makes every derivative ratio positive

As in checkpoint 18, B is nonzero at a contact root: otherwise (2) gives B'=0 and the Laguerre differential equation forces all derivatives to vanish.

Define

`r_j=B^(j)(delta)/B(delta)`.                               (11)

The Laguerre equation and its m-th derivative give

`r_(m+2)=-a_m r_(m+1)-b_m r_m`,                           (12)

where

`a_m=[theta-s+1-delta+m]/delta`,
`b_m=(s-m)/delta`,                                        (13)

for `0<=m<=s-2`.

From (10),

`theta-s+1-delta+m=(m-s+1)-theta w`.                       (14)

If `0<v(w)<1`, the second term in (14) has valuation `-1+v(w)<0` and dominates, giving `v(a_m)=v(w)>0`. If `v(w)>=1`, the numerator of (14) has nonnegative valuation and division by `v(delta)=-1` gives `v(a_m)>=1`. Hence in all cases

`v(a_m)>0`.                                                (15)

Also

`v(b_m)=1+2v_3(s-m)>=1`.                                  (16)

For r1, divide (3) by theta:

`H3/theta`
` =2(3k-1)w +3(2k+1)+(8-10k)pi`.                          (17)

Every displayed term has strictly positive valuation, so

`v(H3/theta)>0` and therefore, from (2),

`v(r_1)>0`.                                                (18)

Starting with `v(r_0)=0`, recurrence (12) plus (15)-(18) gives inductively

`v(r_j)>0` for every `1<=j<=s`.                            (19)

Cancellation can only raise these bounds.

Since s is even and the leading coefficient of `L_s^(theta-s)` is `1/s!`,

`B^(s)=1`, hence `r_s=1/B(delta)`.                         (20)

Thus every contact root satisfies

`v(B(delta))<0`.                                           (21)

## 3. The origin/value equation forces B to have positive valuation

Let

`M3=2delta(3k+1)-(2k-theta)`.                              (22)

Using (10),

`M3/theta`
` =2(3k+1)w +3(2k+1)-2kpi`.                               (23)

Again all three terms have strictly positive valuation, so

`v(M3/theta)>0`, hence

`v(M3)>-1`.                                                (24)

Take valuations in (4). The left side has

`v(48 delta^5 B^3)=2-5+3v(B)=-3+3v(B)`.                  (25)

The right side has valuation

`2v_3(k)+2v_3(4k-3)+v(M3)>-1`.                            (26)

Equality would therefore require

`-3+3v(B)>-1`, i.e.

`v(B)>2/3`.                                                (27)

This contradicts (21).

## Theorem

For every integer `k>=2` and both algebraic embeddings of

`theta^2=k+2/3`,

the saturated v=3 compatibility equations have no common root. Therefore the entire one-contact `s=2k-2`, `v=3` family is empty.        (28)

The proof is characteristic zero at the ramified 3-adic place. It uses no finite scan, no modular lifting, no positivity, and no unproved root classification.

## Consequence for the next-band catalogue

Together with checkpoint 18, the two extreme families in the R8 cubic-defect catalogue are now closed uniformly:

- `v=0`: EMPTY by the quantitative derivative-ratio bound;
- `v=3`: EMPTY by the valuation-sign contradiction.

The remaining next-band families are exactly v=1 and v=2, including all multiplicity placements allowed by the cubic defect divisor.

## Persistence decision

**FOLLOW THROUGH.** Next executable step: fold the v=1,2 cubic-defect root data into the same ramified-place argument. Derive their contact equations in Laguerre variables plus the exact V-root contribution `g=V'(1)/V(1)`. The target is to prove that every allowed divisor of the explicit cubic K gives a contact root in the same z=1 residue disc and then reuse the derivative-ratio sign/bound against the origin equation. If the V-root contribution can cancel the ramified leading term, split by the finite multiplicity catalogue rather than dropping that stratum.
