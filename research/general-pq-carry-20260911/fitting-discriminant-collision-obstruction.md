# Fitting/discriminant ideals do not control the Laurent collision divisor

12 September 2026. AUTHOR PROOF with an exact symbolic replay; original
unrestricted plane JC2 remains OPEN.

## 1. The universal collision coefficient

Put

    delta = beta-1,       a = (2*beta-5)/4 = (2*delta-3)/4,

and let `a0,a1,a2` be the three nonzero multipliers of the source-invariant
Laurent digit `U=z*t^(beta-1)` in the `p=4` hostile block.  The colliding
multi-indices in the column `r=2*beta-5` give

    H_beta(a0,a1,a2)
      = sum_(j=0..floor(delta/2))
          a^(falling(delta-j))
          /(j!^2 (delta-2j)!)
          (a0*a2)^j a1^(delta-2j).                    (1)

This is the coefficient of the wrapped `R_4` carrier.  It is homogeneous of
degree `delta` and is nonzero because its first and last coefficients are
nonzero: `a` is not an integer, so no factor in either relevant falling
factorial vanishes.

## 2. A torus collision component exists for every beta

Restrict to the line `a0=a2=1`, and write

    h_beta(u)=H_beta(1,u,1).

If `delta=2m`, then `h_beta` is a polynomial in `u^2` of degree `m`, with
nonzero constant and leading coefficient.  If `delta=2m+1`, then
`h_beta(u)=u P_beta(u^2)`, where `P_beta` has degree `m` and nonzero constant
and leading coefficient.  In both cases `m>=1`, so the fundamental theorem
of algebra supplies a root `u` with `u!=0`.  Thus

    V(H_beta) meets (C^*)^3                              (2)

for every `beta>=3`.  This includes the even-beta factor `a1` but uses a
separate non-coordinate factor, so the collision is not a digit-zero stratum.

Let `H_beta,red` be the square-free part of `H_beta`.  In characteristic zero,
the generic point of every irreducible component of the hypersurface
`H_beta,red=0` is smooth.  Since (2) gives a torus point, at least one such
component has a generic smooth point in the digit torus.

## 3. Consequence for Fitting/discriminant proposals

On the smooth torus component, at least one first derivative of
`H_beta,red` is a unit in the local ring.  Hence the Jacobian/Fitting ideal
which detects criticality of the scalar collision map

    (a0,a1,a2) |-> H_beta(a0,a1,a2)

has empty support at the generic point of that component.  Equivalently,
the cancellation divisor `H_beta=0` is not a discriminant component: it is a
regular value/cancellation locus, not a rank-drop locus.  The digit-zero
divisor cannot repair this, because the component has all three multipliers
nonzero.

Therefore no universal relation of the form

    collision divisor  <=  discriminant/Fitting support

can control the `H_beta=0` branch without discarding its torus component.
Any useful eliminant must use the *full* pre-scalar equations and retain `H=0`
as an equation, rather than infer it from singularity of the carry map.  Such
an eliminant would be exactly the unresolved simultaneous linked-column
cancellation problem; it is not supplied by the carry-map discriminant.

This conclusion also survives zero and singular strata: replacing `H_beta` by
its square-free part retains the torus component, while retaining a repeated
or zero-resultant component only enlarges the data and does not turn a smooth
collision point into a critical one.

## 4. Scope and non-claims

The result is a universal obstruction to the proposed L1 shortcut.  It does
not say that the full Keller equations cannot cut the collision component, nor
does it construct a complete pre-scalar solution, an endpoint pair, a Keller
map, or a plane-field element.  In particular, linked columns may still cancel
`H_beta` after the full equations are imposed.  G0 remains open at that exact
global elimination step.

Replay: `check_fitting_discriminant_collision_obstruction.py`.
