# R9-08: the accessory-free v=2 scalar equation alone does not exclude the collision disc

Status: FALSIFIER / route correction. This file records an exact finite obstruction to the prediction at the end of checkpoint 24. It is not a full-solution construction and does not weaken any proved exclusion in checkpoints 22, 23 or 25.

Retain the exact scalar equation

    3 z^3 B^3 R [C-2z]^2
      = k(4k-3)(zR-1) pi^4,

with `s=2k-2`, `theta^2=k+1/3`, `pi=theta^-1`, and the integral Laguerre scalings

    b(z)=s! theta^-s B(theta z),
    a(z)=s! theta^-s A(theta z).

Using

    a=(1-s*pi)b+pi*z*b',
    e=z*b-a,
    d=b(C-2z),
    h=theta^s/s!,

the scalar equation clears exactly to

    3 z^3 h^3 b^2 d^2 = k(4k-3)e*pi^4.                 (1)

There are no Laguerre denominators in (1).

## Prediction that failed

Checkpoint 24 predicted that `z=1+w`, `v(w)>0`, would itself force incompatible valuations in (1). Exact coefficient arithmetic at the ramified prime above 3 falsifies that prediction: the polynomial obtained from (1), translated to `w=z-1`, has genuine positive Newton slopes.

With valuation normalized by `v(pi)=1`, `v(3)=2`, the lower hulls for the first cases are:

    k=2: (0,0) -- (8,-4) -- (13,-4)
    k=3: (0,-2) -- (2,-6) -- (4,-8) -- (16,-16) -- (21,-16)
    k=4: (0,-12) -- (24,-28) -- (29,-28)
    k=5: (0,-14) -- (24,-30) -- (32,-34) -- (37,-34)
    k=6: (0,-18) -- (2,-26) -- (4,-28) -- (40,-52) -- (45,-52)
    k=7: (0,-32) -- (48,-64) -- (53,-64)
    k=8: (0,-34) -- (48,-66) -- (56,-70) -- (61,-70).

Thus, for example, the cleared necessary equation has collision roots of valuation `1/2` already at `k=2`, and several positive valuation classes at `k=3`. A claim that the scalar equation by itself has no collision root is false.

These are exact Newton polygons in the quadratic field, not floating point root plots. They prove only existence of algebraic roots of the **necessary scalar equation**. They do not provide a full GGV solution: the derivation of (1) consumed contact/origin compatibility and `V|K`, but it did **not** consume the global polynomiality condition

    D | q^2+4by

(or its sparse form from checkpoint 12), nor all original reconstructed coefficients.

## Route correction

The collision branch must now be intersected with polynomiality before any exclusion or counterexample conclusion is drawn. The scalar root is a candidate only.

The next executable test is therefore exact and stronger:

1. impose the Laguerre source equation and scalar collision equation (1);
2. reconstruct `gamma`, the quotient root `r`, and the monic quadratic `V=K/[lc(K)(y-r)]`;
3. impose the sparse polynomiality congruence

       D | y^(2k+1) N^2 V^2 + b (y-1)^2;

4. retain every repeated/collision stratum and check the whole remainder, not a prefix.

If the polynomiality remainder is automatically zero on (1), this route adds nothing and must be recorded as another collapse. If it is nonzero, derive a uniform valuation/resultant obstruction from that remainder rather than extrapolating finite cases.

## Persistence decision

**PIVOT TO POLYNOMIALITY.** The collision-scalar-only route is refuted. The mission remains unchanged: exclude every full corrected c=0,b!=0 solution, and do not promote a necessary scalar candidate to a solution.
