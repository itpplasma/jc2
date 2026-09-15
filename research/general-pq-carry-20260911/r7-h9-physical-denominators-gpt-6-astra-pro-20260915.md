# R7-4 physical denominator confinement

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF; unreviewed.**

The full general-corner H9 theorem remains OPEN. This note records the proved physical-pole result and its exact scope.

## Theorem

Use physical variables `(delta,t)` with coprime weights `wt(delta,t)=(-a,b)`, `0<a<b`. Let `B in C[delta,t]` be nonzero weighted-homogeneous of positive weight `d`, and let `U in C(delta,t)` be weighted-homogeneous with

    J(B,U)=c0*t^p,  c0 != 0.

Then, in reduced form,

    den(U) | B/rad(B).

This includes the coordinate divisors `delta=0` and `t=0`.

### Proof

Write a prime factor `P` of `B` with multiplicity `h`, and suppose `U` has pole order `L>0` at `P`. Locally write `B=P^h B0`, `U=P^{-L}U0`, with `P` not dividing `B0 U0`. The principal part of the Jacobian has order `P^(h-L-1)` and coefficient

    P^(h-L-1) ( -L B0 J(P,U0) + h U0 J(P,B0) )

up to terms divisible by `P^(h-L)`. Weighted Euler reduction along the homogeneous prime gives the leading coefficient proportional to

    d (L + h*gamma),   gamma = wt(U)/d.

Here `wt(U)=(p+1)b-a-d`, hence `gamma>-1`. If `L>=h`, then `L+h*gamma>0`; therefore the principal coefficient cannot vanish. Since the right side `c0*t^p` has no pole at a non-coordinate prime, this is impossible. Thus `L<=h-1`. The same valuation computation at the coordinate primes gives the identical bound there. Consequently every denominator exponent is at most multiplicity minus one, i.e. `den(U)|B/rad(B)`. QED.

## Corollary: squarefree constant-source sector

If `p=0` and `B` is squarefree, then `U` is polynomial. Homogeneity gives `wt(B)+wt(U)=b-a`. For a nonmonomial squarefree homogeneous `B`, write

    B=t*f(z),  U=delta*g(z),  z=delta^b*t^a,

with `f(0)g(0)!=0`. Direct differentiation yields

    J(B,U)=-(f*g + a*z*f'*g + b*z*f*g').

If `L=deg f`, `K=deg g`, its leading coefficient is

    -(1+aL+bK) lc(f) lc(g),

nonzero in characteristic zero. Hence a constant Jacobian forces `L=K=0`. Therefore

    B=beta*t,  U=eta*delta.

So every nonmonomial squarefree effective face is excluded at `p=0`, including nonprimitive local vertices. In the R6 extraction this applies to every corner with `rho=h+1`, not merely the H5 shape.

## Sharp scope

Repeated primes survive. For example

    B=t*(delta^2*t-1)^3,
    U=delta/(delta^2*t-1)^2

has `J(B,U)=1`; the denominator exactly reaches `B/rad(B)`. Thus physical pole confinement does not by itself prove the requested integral absorption in the nonsquarefree fractional-resonance sector.

**U2 mapping.** This resolves the physical-valuation part of obstruction (2) and excludes a genuine part of obstruction (3). It does not resolve the original opposite-endpoint modes (1) or the adapted-collapse requirement (4).

Controller T1--T3 are unchanged. No B16 stratum, c4 root, or mu_3 stratum is promoted or removed by this local theorem.
