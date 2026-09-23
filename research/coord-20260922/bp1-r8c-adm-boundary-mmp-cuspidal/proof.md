# A cusp restriction cannot have a pure order-two Jacobian

Status: AUTHOR-PROOF; independent review required before promotion.
Source base: be65ff358a3070c3ecc68ad72def222ebc061f30.

Let U,V belong to C[[t,w]], with U(0,w)=w^2 and V(0,w)=w^3.
If J=U_t V_w-U_w V_t is divisible by t^2, then (J/t^2)(0,0)=0.
Thus J cannot equal t^2 times a unit. This is a local formal theorem;
application to a boundary model requires precisely these smooth source
coordinates, regular outputs, cusp restriction and volume order two.
No general row-8c admission or exclusion is asserted.

Write U=w^2+t a(w)+t^2 b(w)+t^3 c(w)+O(t^4) and
V=w^3+t d(w)+t^2 e(w)+t^3 h(w)+O(t^4).
The constant t coefficient of J gives 3w^2 a-2w d=0, hence d=3wa/2.
The linear t coefficient then gives

    0 = a d'-a' d+6w^2 b-4w e = 3a^2/2+6w^2 b-4w e.

Evaluation at w=0 forces a(0)=0. Write a=w A. It follows that

    d=3w^2 A/2,   e=3w A^2/8+3w b/2.

In particular a(0)=d(0)=d'(0)=e(0)=0. The quadratic t coefficient is

    a e'-2a' e+2b d'-b' d+9w^2 c-6w h,

which vanishes at w=0 by the preceding identities. Higher t terms
cannot affect this coefficient, so there is no degree cutoff.

The exact rational Groebner checker `route1_sympy.py 4` independently
eliminates all coefficients in its bounded polynomial family. Its
original total-degree truncation omitted low-t, high-w constraints
and failed both line calibrations. The repaired version imposes every
coefficient at t^0 and t^1. It returns radical membership for the cusp,
fold and cubic-line examples and nonmembership for the two immersions.
Only the cusp case has the all-orders proof above. Explicit immersion
controls U=w,V=t^3/3 and U=w,V=w^2+t^3/3 have J=-t^2, demonstrating
that the nonimmersion hypothesis matters.

The elementary coefficient derivation is independent of the elimination
algorithm and is the behavioral oracle for the cusp result. Passing
finite line tests does not promote an all-orders line theorem. No
finite-normalizer singularity is assumed smooth by this argument.
