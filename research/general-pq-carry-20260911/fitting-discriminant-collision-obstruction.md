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

The same obstruction applies to the natural complete pre-scalar map, not just
to the isolated scalar coordinate.  Write `mu_r` for the fixed Magnus
coefficient of the column `r`.  At the zero-digit point, for `p=4`, the
linearization of `(R_1,R_2,R_3)` on each of the `beta` coefficient residues is

    M_4 = 1/4 * [[3*mu_3, 2*mu_2,   mu_1],
                [2*mu_2,   mu_1,      0],
                [  mu_1,     0, -mu_(-1)]].              (3)

The entries follow directly from the full block rule: a first-order digit
`C_h` enters row `k` with Magnus index `4-h-k`, and the coefficient is
`(4-h-k)*mu_(4-h-k)/4`; the index-zero entry vanishes.  Thus

    det(M_4) = (-3*mu_3*mu_1*mu_(-1)
                +4*mu_2^2*mu_(-1)-mu_1^3)/64.          (4)

In particular, the allowed zero stratum `mu_1=1`, `mu_(-1)=mu_2=0` gives
`det(M_4)=-1/64`, independently of `mu_3` and of `beta`.  For the collision
family, choose `mu_(2*beta-5)!=0` as required by the displayed block (for
`beta=3` this is the same `mu_1`; for `beta=4` it is `mu_3`) and keep
`mu_1=1`, `mu_(-1)=mu_2=0`.

Now choose an active torus root `u=(u_0,u_1,u_2)` of (1), and scale all
three digits to `epsilon*u`.  Since `H_beta` is homogeneous,
`H_beta(epsilon*u)=0` for every `epsilon`.  The full carry Jacobian determinant
restricted to this one-parameter family is a polynomial in `epsilon` whose
constant term is `det(M_4)^beta!=0`.  It is therefore nonzero for generic
nonzero `epsilon`, while every digit remains nonzero.  This proves directly
that the generic active collision branch meets the etale locus of the natural
complete pre-scalar carry map.

On the smooth torus component, at least one first derivative of
`H_beta,red` is a unit in the local ring.  Hence the reduced Jacobian/Fitting
ideal which detects criticality of the scalar collision map

    (a0,a1,a2) |-> H_beta(a0,a1,a2)

has empty support at the generic point of that component.  Equivalently, the
reduced cancellation divisor `H_beta=0` is not a discriminant component: it is
a regular cancellation locus, not a rank-drop locus.  The digit-zero divisor
cannot repair this, because the component has all three multipliers nonzero.

If one keeps the unreduced scheme defined by the displayed coefficient, a
scheme-theoretic discriminant may record repeated factors (for example the
visible `a1` factor at even `beta`).  That is multiplicity bookkeeping, not a
relation forcing the full linked equations to vanish; after reduction the
non-coordinate component above remains.  Any proposed use of such a
discriminant must therefore state the extra full-equation input rather than
call the repeated collision coefficient itself a contradiction.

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
