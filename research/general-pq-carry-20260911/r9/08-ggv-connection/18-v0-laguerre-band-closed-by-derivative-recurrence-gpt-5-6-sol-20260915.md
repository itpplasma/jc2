# R9-08 theorem: the entire v=0 next one-contact Laguerre band is empty

Status: AUTHOR PROOF within the reconstructed `m=c=0`, one-contact, `s=2k-2`, `v=0` Laguerre band. This closes that full all-k band, including the repeated 3-adic `v(w)=2/3` cluster left open by checkpoint 17. It is not a proof of the arbitrary one-contact or arbitrary-contact mission.

Retain the notation and proved reductions of checkpoint 17:

`s=2k-2`, `k>=2`,
`theta^2=(3k-1)/3`,
`B(delta)=L_s^(theta-s)(delta)`,

and the contact equation

`C0(delta)=2delta B' + h B=0`,                              (1)

where

`h=2delta(3k-2)-2k+theta+4`.                               (2)

The origin equation, on `C0=0`, is

`3(4k-3) delta B^3 L=2k`,
`L=2delta(3k-1)+2k-theta`.                                 (3)

Checkpoint 17 already excludes every contact root except the hard cluster

`delta=theta(1+w)`, `v(w)=2/3`,                             (4)

at the ramified 3-adic place normalized by `v(3)=2`, `v(theta)=-1`.

We now exclude (4) uniformly without resolving its repeated residual polynomial.

## 1. B is nonzero at a contact root

If `B(delta)=C0(delta)=0`, then (1) and `delta!=0` give `B'(delta)=0`. The Laguerre differential equation

`delta B''+(theta-s+1-delta)B'+sB=0`                       (5)

then gives `B''(delta)=0`. Differentiating (5) recursively gives every derivative zero, contradicting that B is a nonzero degree-s polynomial. Hence

`B(delta)!=0`                                               (6)

at every contact root in (4), and logarithmic derivative ratios are legal.

## 2. Derivative recurrence at a contact root

For `j>=0` define

`r_j=B^(j)(delta)/B(delta)`.                               (7)

Thus `r_0=1`. From (1),

`r_1=-h/(2delta)`.                                         (8)

Differentiate (5) exactly m times. Since the two coefficients of B'' and B' are linear, for `0<=m<=s-2` one obtains

`delta B^(m+2)`
` +(theta-s+1-delta+m) B^(m+1)`
` +(s-m) B^m=0`.                                           (9)

After division by `delta B(delta)`,

`r_(m+2)=-a_m r_(m+1)-b_m r_m`,                           (10)

where

`a_m=(theta-s+1-delta+m)/delta`,
`b_m=(s-m)/delta`.                                         (11)

## 3. Exact coefficient valuations on the hard cluster

From `delta=theta(1+w)` and `v(w)=2/3`,

`theta-s+1-delta+m = (m-s+1)-theta w`.                    (12)

The integer term has nonnegative even valuation, while

`v(theta w)=-1/3`.

The two cannot cancel. Since `v(delta)=-1`,

`v(a_m)=2/3`                                               (13)

for every `0<=m<=s-2`.

Also

`v(b_m)=1+2v_3(s-m)>=1`.                                  (14)

For r1, divide h by theta:

`h/theta=2(3k-2)w + 3(2k-1) +(4-2k)pi`,                  (15)

where `pi=theta^-1`. The w-term has valuation `2/3`; the other two terms have valuation at least 1. Hence

`v(h/theta)=2/3`, `v(h)=-1/3`,

and therefore

`v(r_1)=2/3`.                                              (16)

## 4. Uniform lower bound for all derivative ratios

We claim

`v(r_j)>=j/2`                                              (17)

for every `0<=j<=s`.

The cases j=0,1 follow from `v(r_0)=0` and (16). If (17) holds at m and m+1, then (10),(13),(14) give

`v(r_(m+2))`
` >= min( v(r_(m+1))+2/3, v(r_m)+1 )`
` >= min( (m+1)/2+2/3, m/2+1 )`
` = (m+2)/2`.                                              (18)

Possible cancellation can only RAISE the valuation, so the repeated residual root of the Newton polygon causes no difficulty.

## 5. The top derivative converts the bound into a value bound

The generalized Laguerre leading coefficient is

`(-1)^s/s!`.

Here `s=2k-2` is even, so

`B^(s)=1`.                                                  (19)

Consequently

`r_s=1/B(delta)`.                                          (20)

Equations (17),(20) yield the universal hard-cluster bound

`v(B(delta))<=-s/2=-(k-1)`.                               (21)

This is the key point: no second Newton blow-up, resultant, or finite cutoff is needed.

## 6. The origin equation requires the opposite inequality

On the hard cluster, the w-term is uniquely minimal in

`L/theta=2(3k-1)w+3(2k-1)+2kpi`,                          (22)

so

`v(L/theta)=2/3`, `v(L)=-1/3`.                            (23)

Put

`a=v_3(4k-3)`, `c=v_3(k)`.

Taking valuations in (3) gives

`2+2a-1+3v(B)-1/3 =2c`,

hence a common contact/origin root would require

`v(B)= 2(c-a)/3 - 2/9`.                                   (24)

Equivalently

`v(1/B)=2(a-c)/3+2/9`.                                    (25)

But `a<=k-1`: indeed `3^a<=4k-3<3^k` for every `k>=2`. Since `c>=0`,

`2(a-c)/3+2/9`
` <=2(k-1)/3+2/9`
` < k-1=s/2`,                                             (26)

where the final strict inequality is `(3k-5)/9>0`.

Equation (25) therefore contradicts the derivative lower bound

`v(1/B)=v(r_s)>=s/2`.                                     (27)

## Theorem

For every integer `k>=2` and both algebraic embeddings of

`theta^2=k-1/3`,

the v=0 next one-contact compatibility equations have no common solution:

`C0(delta)=O0(delta)=0` has no delta in an algebraic closure.        (28)

Together with checkpoint 17's easy-edge exclusions, (28) covers EVERY root of C0. The proof is characteristic zero and local at the ramified prime above 3; it uses no modular lift, root positivity, discriminant cancellation, or finite resultant cutoff.

## Relation to the sparse polynomiality route

Checkpoint 13 observed finite modular emptiness already from the stronger polynomiality remainder. The present theorem does not depend on that finite evidence: it closes the whole v=0 next band from the exact contact+origin equations alone. The modular checker remains only a regression oracle.

## First remaining one-contact gap

Checkpoint 12 writes arbitrary one-contact excess as

`s=2k-3+t`,
`N=y^(2k-2) M_t`, `deg M_t=t`,
`v=deg V<=t+2`.                                             (29)

The theorem above is the special `t=1,v=0` band. Remaining one-contact sectors include `t>=0` with nontrivial V and the other R8 low-band branches. The next objective is to identify an analogue of (9)-(18) for the general divisor/connection polynomial: a finite-order differential equation whose top derivative is normalized and whose contact equation forces a uniform lower valuation incompatible with the origin/source equation.

## Persistence decision

**FOLLOW THROUGH / GENERALIZE THE MECHANISM.** The second Newton blow-up is no longer needed. Next executable step: derive the differential equation satisfied by the general one-contact divisor polynomial S (or its canonical normalization) from

`(y-1)^2 S'+[(theta-s)(y-1)+delta]S=y^(2k-2)M_t`,

retain arbitrary `M_t,V`, and search for a derivative-ratio recurrence at a contact/origin root. If the inhomogeneous M_t term prevents closure, split off the homogeneous Laguerre solution and use variation of constants; fallback is the sparse Pell congruence of checkpoint 12.
