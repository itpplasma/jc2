# Affine hyperplane slices of the cubic three-dimensional map

22 September 2026. AUTHOR-PROOF; independent review and promotion pending.
Source base supplied by the controller: `4bf6992e`. The intended reader is an
independent referee testing whether the known three-dimensional counterexample
can supply a plane counterexample by restriction and polynomial parametrization.

The cubic map has no nontrivial affine hyperplane section dominated by the
affine plane. Its one plane component maps isomorphically to its target plane.
Thus restricting this map to an affine target plane cannot supply new
noninjectivity, even if the proposed source parametrization is allowed arbitrary
polynomial degree. This does not exclude nonlinear target surfaces or construct
or exclude an arbitrary bracket-one pair on a Danielewski surface.

## The map and theorem

Over `C`, set `h=1+xy` and use the original polynomial map

    a=h^3 z+y^2 h(4+3xy),
    b=y+3x h^2 z+3xy^2(4+3xy),
    c=2x-3x^2 y-x^3 z.

Its Jacobian is `-2`. The exact map, its degree three, and a three-point
collision appear in Gao, [arXiv:2608.00222v1, Section 3.4](https://arxiv.org/html/2608.00222v1#S3.SS4),
and are independently calculated in `docs/control-normalization.md`. Only the
displayed map and its nonzero constant Jacobian are needed below.

**Theorem.** Let `(alpha,beta,gamma) != (0,0,0)` and `lambda in C`. Every
irreducible component of

    S={alpha a+beta b+gamma c=lambda} subset A3

admits no dominant morphism from `A2`, with exactly one exception:
`alpha=beta=lambda=0`, where the component `x=0` is `A2` and the restriction
`(a,b)=(z+4y^2,y)` is an automorphism.

The exception refers to the source component and its restriction map. An
arbitrary further parametrization `A2 -> {x=0}` can itself be an unknown plane
Keller map; the theorem does not assume that it is invertible.

## The polynomial logarithmic-form obstruction

If `U,V in C[s,t]` are algebraically independent, then

    dU wedge dV/(UV)

is not regular on `A2`. Indeed regularity would give
`J(U,V)=UV R` for a polynomial `R`. Algebraic independence in characteristic
zero gives `J(U,V)!=0`, whereas

    deg J(U,V) <= deg U+deg V-2 < deg(UV R).

Consequently a surface carrying a regular rational two-form
`du wedge dv/(uv)` for algebraically independent regular functions `u,v`
admits no dominant morphism from `A2`. Pullback under a dominant morphism
preserves their algebraic independence and gives the forbidden regular form.

## Proof for every component

Write `L=alpha a+beta b+gamma c`. Since the three-dimensional Jacobian is
nonzero everywhere, `dL` never vanishes. Each fiber `S` is smooth, and it has
the global regular nowhere-zero residue form `Omega` characterized by

    dL wedge Omega=dx wedge dy wedge dz.

More concretely, complete `L` to independent target linear coordinates
`(L,M,N)`, with coefficient-matrix determinant `d!=0`. Then
`Omega=-(2d)^(-1) dM wedge dN` on the fiber. Wherever

    E=partial_z L=alpha h^3+3 beta x h^2-gamma x^3

is nonzero, this form is `dx wedge dy/E`.

Suppose first that `(alpha,beta)!=(0,0)`. The nonconstant polynomial
`alpha r^3+3 beta r^2-gamma` has a complex root `r`. Thus

    ell=h-rx,                 E=ell E_1

for a polynomial `E_1 in C[x,h]`. On any component where `xE` is not
identically zero, the regular form `E_1 Omega` has the rational expression

    E_1 Omega = dx wedge dy/ell
              = dx wedge dh/(x ell)
              = dx wedge dell/(x ell).                 (1)

The functions `x,ell` are algebraically independent there. To see this,
localize the equation `L=lambda` at `E`: it solves uniquely for `z`, so this
open subset is the corresponding open subset of the `(x,y)` plane.
Localizing also at `x` permits the inverse change `y=(h-1)/x`. Formula (1)
therefore excludes a dominant morphism from `A2` by the preceding lemma.

No component was lost in this localization. A component contained in `x=0`
would equal that plane, on which

    L=alpha(z+4y^2)+beta y

is nonconstant when `(alpha,beta)!=(0,0)`. Such a component cannot occur.
If instead `E` vanishes identically on a component, factor the homogeneous
polynomial `E` into `x` and linear factors `h-r_i x`. The component must lie
in one of the surfaces

    h-r_i x=0,              x(y-r_i)=-1.

Each is an irreducible surface `G_m x A1`, so dimensional equality makes
the component that whole surface. The function `x` is a nonconstant unit
there. A dominant morphism from `A2` would pull it back to a nonconstant
unit of `C[s,t]`, which is impossible. This handles every component with
`E` identically zero, without needing to enumerate its fiber value.

It remains to treat `alpha=beta=0`, so the fiber is `c=c_0`. If `c_0!=0`,
then `x` is a nonconstant unit and the fiber is `G_m x A1`, by solving

    z=(2x-3x^2 y-c_0)/x^3.

If `c_0=0`, the two disjoint components are

    x=0,                  2-3xy-x^2 z=0.

The second is again `G_m x A1`, since `x(3y+xz)=2`; it is excluded by its
nonconstant unit. The first is the claimed plane, and the displayed
restriction has inverse `y=b, z=a-4b^2`. This proves the theorem.

## Consequences for the plane construction

The resultant construction has an independent dimensional obstruction.
For binary forms of degrees `m,n`, bihomogeneity gives

    Res(t L,t^(-1) Q)=t^(n-m) Res(L,Q).

For the `Sym^1 x Sym^2` construction the character is `t`, which permits
normalizing the scaling orbit by `Res=1`. For `Sym^1 x Sym^1` it is trivial:
`Res=1` leaves the entire scaling orbit and constrains the discriminant of
the product. This defeats that direct plane copy, not every plane mechanism.
The theorem above additionally rules out recovering a plane source by any
polynomial parametrization of an affine hyperplane slice of the displayed
three-dimensional counterexample.

For the focused ring

    B=C[P,v,W]/(P^2 W-v(v+4/27)),

the reviewed open plane charts and the cubic punctured-plane cover remain
available. A dominant morphism from this surface to a nontrivial component
of `S` would compose with either open plane chart to contradict the theorem.
Thus a bracket-one construction on `B` cannot inherit the cubic map's
noninjectivity through such a slice. The exceptional plane component supplies
only an automorphism after a map to that plane has already been constructed.

The logarithmic form in (1) has no automatic counterpart on `Spec B`:
that surface is already dominated by `A2`. Its exact symplectic form
`dP wedge dv/P^2` alone gives no product-denominator obstruction. The
remaining endpoint still requires arbitrary jointly regular `F,G in B`
with `{F,G}=1`, or a theorem excluding all such pairs. No fixed-coordinate
pole correction, finite support search, or conditional completion argument
has been promoted here.

## Verification and review scope

The companion `check.sage` checks the original three-dimensional Jacobian,
the residue numerator in independent rational coordinates, the factor and
exceptional-component identities, and the exceptional plane automorphism.
It also tests the logarithmic-form guard against the identity plane map and
the reviewed dominant polynomial map to `Spec B`. These are exact identity
and mutation controls; the all-component exclusion is the degree argument
and proof above. Review must separately check residue regularity, the
components lost by localization, and the scope of the final construction
consequence. No independent review or unrestricted JC2 conclusion is claimed.

Executed on 22 September 2026: `sage` on the companion checker returned
`PASS: original map, residue coordinates, all exceptional strata, and carrier controls`;
the local heading/prose checker returned `PASS`. The source file
`docs/control-normalization.md` has SHA-256
`6f1d395498899927dd7a4ebea6fa3343e53e38d31cb2f975c287bfaffd6c14e5`.
The primary source was read at version v1, Section 3.3--3.4, including the
displayed monomial twist, original map, determinant, and collision. Novelty
of the slice obstruction has not been established.
