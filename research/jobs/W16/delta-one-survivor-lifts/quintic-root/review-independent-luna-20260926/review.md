# Independent review: quintic-root Euler-field exclusion

**Disposition: PASS WITH SCOPE.** I independently reconstructed the endpoint,
equilibrium, invariant-line, and transverse-fibre arguments for the frozen
quintic-root profile. I find no invalid bridge in this scope.

## Frozen inputs and result

The reviewed candidate is `astra-xhigh-20260926T013522Z/result.md`, frozen
against base commit `f429fa2302bc0934ae2c9005b69f3be41d5cb8f0` as requested.
Its own freeze records an earlier base; the candidate bytes and patch are
unchanged at the requested review base. I also read the candidate freeze,
the `generic-audit-20260926/result.md`, and the existing GPT-6 audit. The
generic audit correctly flags that it was not the required independent review.

The hypotheses retained are one unchanged pair in the specified common
function field, the exact full power identity, constant nonzero Jacobian,
complete literal membership in both charts, both endpoints, and the quintic
leading profile. The argument is uniform for even `d>=6` and coprime
`h,k>=2`. It says nothing about chart admission or another profile.

## Endpoint membership

The first membership bound follows from the derivative conversion
`partial_c=u^3 partial_t`: `u^3 U=(hP Q_c-kQ P_c)/kappa` is in `C[u,c]`.
After substituting `s=1/u`, `t=u^3c-u^2`, and
`U=Astar(s-a)^5t+b(s)`, the terms involving `Astar` are polynomial in
`u,c`; the remaining term `u^3b(1/u)` is polynomial only if `deg b<=3`.
This uses all of `P,Q in I`, without assuming `partial_t(I) subset I`.

For the other endpoint, `partial_s` at fixed `t` preserves
`I=C[t,st,s^2t,c]`: the generator derivatives are `0,t,2st,3s^2t+1`.
Thus `Z in I`. In the second chart, the coefficient of `c^0` is
`-(5/2)Astar(1/u-a)^4u^4 -(H-b'(1/u))u^2+e(1/u)`.
The first term is polynomial; the second is polynomial after `deg b<=3`.
Polynomiality of the whole coefficient then forces `e(1/u)` polynomial,
so `e` is constant. The two endpoint deductions are valid independently of
any selected finite coefficient rows.

## Equilibria and `b0=0`

At a zero of the polynomial vector field, `V(P)=hP` and `V(Q)=kQ` imply
`P=Q=0`. Differentiation gives
`D(P,Q) DV=diag(h,k)D(P,Q)`. Since the same-pair Jacobian is the nonzero
constant `kappa`, `D(P,Q)` is invertible at every affine equilibrium.
Therefore `DV` is similar to `diag(h,k)` and has trace `H=h+k` and
determinant `K=hk`.

When `b0=0`, the actual source line `s=a` is invariant and the restricted
field is `((H-b1)t+e)partial_t`. If `H-b1=0`, the scalar equations admit
no nonzero polynomial restriction (whether `e` vanishes or not), contrary
to the nonzero restricted Jacobian. Otherwise shifting the line parameter
makes every nonzero restriction a single monomial. If both restrictions
are nonzero, their degrees are positive integers proportional to `h,k`;
coprimality makes them `hm,km` for a common `m>=1`. Both derivatives
vanish at the shifted origin, contradicting the Jacobian. Exactly one
restriction must vanish. The line Jacobian then says the product of the
remaining restriction's derivative and the transverse derivative of the
vanishing component is `kappa`; in particular the remaining restriction is
affine with nonzero slope. The pair is injective on this actual source line.
The cited one-line theorem applies to this polynomial map with constant
nonzero Jacobian, yielding an automorphism. This would imply
`s in C[P,Q] subset C[u,c]`, impossible since `s=1/u` is not in that
polynomial ring.

## Transverse fibre and exceptional degrees

For `b0!=0`, `R(0)=-(5/2)b0^2`, so every root of `R` is nonzero. Each root
therefore gives an affine point with `U=Z=0` via `t=-b/(Astar x^5)`.
The determinant computation on that fibre yields
`-R'(rho)/rho=K`; nonzero `K` makes every root simple. If `deg R>=3`,
`R'+Kx` has degree at most `deg R-1` (and exact degree for degree at least
3) yet vanishes at every root, an impossible root count.

For degree zero, `r1=r2=r3=0` give the displayed values of `b1,b2,b3`,
and substitution gives `r4=155 H^4/(18432 b0^2)`, nonzero. For degree two,
the two distinct roots force `R'+Kx` to vanish identically; its coefficients
give `r1=0`, `r2=-K/2`, and `r3=0`. Substitution gives the displayed `r4`;
both factors are positive because `H>0`, `K>0`, and `16K<=4H^2`.
For degree one, `r2=r3=0` give the displayed `b2,b3,r4`. Its vanishing
forces `b1/H` into the four listed real values. At the unique root,
`K=r1^2/r0=-(2/5)(H+4b1)^2<=0`, contradicting `K>0`. These cases exhaust
the degree possibilities, including possible cancellation of the top
coefficient in (3).

The exact checker passes and corroborates the symbolic eliminations; it is
not the basis for the proof verdict. I verified the algebraic implications
above from the displayed formulas. No step promotes the result to another
ODE profile, chart admission, q>1, W16 closure, or JC2.
