# Fixed-degree controls for the missing image-incidence implication

**AUTHOR-LEVEL — scoped no-go; independent Astra xhigh review required.**
Consumer: `COVERING_R4_RESIDUAL`; worker 2.3.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

The C3 residue map and its intrinsic finite sheet marks do not bound the
image's self-identifications or residual-pullback contact. This remains false
with fixed field degree **80**, a smooth full finite normalization containing
an actual open `A2`, a nonprincipal boundary `E=A1`, canonical divisor `2E`,
and no totally concentrated fibre. The family below proves this for every
integer `N>=3`, retaining `(e,f)=(3,2)` and all the C3 component marks.
Its precise failed hypothesis is the Keller condition on the retained plane;
the whole-boundary budget consequently fails as well.

This is a falsifier of deductions from the listed weaker hypotheses, not a
Keller witness or a counterexample to C3. The new delta beyond the banked
finite local model is **unbounded intrinsic target gluing at fixed field
degree, with an actual affine-plane open and nonconcentrated fibres**.

## Current evidence and dominated work

The capsule's C3 deductions have independent conditional passes in
`../review-independent-luna-low/review.md` and
`../../c3-author-review-20260925/review.md`. Their imported plane-source
inputs retain their stated review boundary. Reconstructing `psi=t^2` or
repeating its component budget would add nothing.

The later composition audit
`research/coord-20260924/r4-carrier-closure/review-luna-low.md` already excludes
all six passports of the exact `(mu,f,r)=(11,2,4)` three-polar carrier,
including the three node-only passports. The two-output packet's assertion
that those three survive is stale. This is a scoped closure, not elimination
of every source with this prime. The S03 scalable-residual audit keeps even
companion projection degrees `r>=6` open and supplies no uniform same-mate
inequality. Neither completed census is repeated here.

## The same affine normalization throughout the family

Use the `d=2` surface from `docs/paper-producer-obstructions.md`, section 1.
It has two affine charts, glued by

    U=A2_(t,z),       V=A2_(s,w),
    s=1/t,           z=s^4 w-s^2,
    w=t^4 z+t^2,     E=(s=0) in V.

Their union `Y` is smooth and `Y\U=E=A1_w`. For completeness, `Y` is the
hypersurface

    z T^4+T^2 S^2-w S^4=0

in `P1_[T:S] x A2_(z,w)`. Its projection to `A2_(z,w)` is finite: it is
proper and each fibre is a nonzero binary quartic, since its middle
coefficient is one. Thus `Y` is affine. The two displayed charts verify
smoothness. Also

    dt wedge dz=-s^2 ds wedge dw.

Hence the source volume form has divisor `2E`. The localization sequence
for divisor classes gives `Cl(Y)=Z[E]`: the open `U` is factorial, and any
relation supported on `E` would restrict to a unit of `C[t,z]`, hence to a
constant. In particular `E` is not principal or torsion.

The function `h=sw=t^3z+t` is global. Define on this one `Y`

    P=w^4-h,
    Q=w^6-(3/2)h w^2-(3/8)z,          Xi=(P,Q).

On the `V` chart this becomes

    P=w^4-sw,
    Q=w^6-(3/2)sw^3+(3/8)s^2-(3/8)s^4w,
    J_(s,w)(Xi)=s^2[(3/4)+6sw^4-(9/8)s^2w].            (1)

Thus `E` is an index-three ramification prime, and every other ramification
component is disjoint from it. Its image is the cusp parametrized by
`(P,Q)=(w^4,w^6)`.

Here is an exact finiteness and degree proof. The global functions satisfy
`h^4-h^2w-zw^3=0`. Eliminating `h=w^4-P` and
`z=-(4/3)w^6+4Pw^2-(8/3)Q` gives the monic equation

    (w^4-P)^4+w^9/3-2Pw^5-P^2w+(8/3)Qw^3=0.           (2)

Consequently `w,z` are integral over `C[P,Q]`. Since `Y` is finite over
`C[z,w]`, it is finite over `C[P,Q]`. Over `C(P)`, equation (2) expresses
`Q` as a rational function of `w` with numerator degree 16 and denominator
`w^3`. The numerator's constant term is `P^4`, so there is no cancellation.
Also `s=(w^4-P)/w` generically. Therefore its function-field degree is 16.
Smooth source and target give finite flatness.

## Uniform insertion of N nodes at fixed degree

For every `N>=3` put

    p_N(a)=(3/2)a^(N-3)-(1/5)a^3,
    T_N(a,b)=b+b^5/5+(p_N(a)-a^3)b^3/3-a^3p_N(a)b,
    B_N(a,b)=(a,T_N(a,b)),          Phi_N=B_N o Xi.

The constant leading coefficient `1/5` makes `B_N` finite free of degree
five. Thus `Phi_N` is finite flat of degree **80**, independently of `N`.
The normal affine ring of `Y` is the full integral closure of
`C[P,T_N(P,Q)]` in `C(t,z)`: it is finite over that ring and integrally
closed. The original open plane `U` and omitted divisor `E` stay fixed.

The controlling identities are

    (T_N)_b=1+(b^2-a^3)(b^2+p_N(a)),
    T_N(r^2,r^3)=r^3(1-r^(2N)).                         (3)

The post-map is analytically invertible at every point of the old cusp.
Hence it changes none of the local map data along `E`; all additional
ramification remains disjoint from `E`.

The image has normalization and reduced equation

    eta_N(r)=(r^2,r^3(1-r^(2N))),     r=w^2,
    D_N: y^2=x^3(1-x^N)^2.                              (4)

This is the full finite normalization: `r^2=x` is integral and
`r=y/[x(1-x^N)]` is a rational inverse. The selected prime's entire finite
ledger is independent of `N`:

| Point of E | k | ell | b=ell-3k | Selected intrinsic branch |
|---|---:|---:|---:|---|
| `w=0` | 2 | 8 | 2 | cusp `(2,3)` |
| every `w!=0` | 1 | 3 | 0 | smooth |

To check the only exceptional local length, `P=w(w^3-s)` has two smooth
branches at zero. On `w=0`, `Q` has order two in `s`; on `s=w^3`, it is
`-w^6(1+3w^7)/8`, of order six. Their intersection lengths add to eight.
Away from zero, `P|E=w^4` has nonzero derivative and (1) gives the cyclic
local degree-three model. Equation (3) preserves both calculations. The
component expression `ef+sum b` is always eight.

The residue cover stays `P1_w -> P1_r`, `r=w^2`, with local degree two at
zero and infinity. The image, however, has exactly `N` ordinary nodes
`(zeta,0)`, `zeta^N=1`, in addition to the cusp at zero. Each node identifies
`r` and `-r`, with distinct slopes `-Nr` and `Nr`. There are no further
affine singularities: the equation's `y` derivative is `2y`.

The unique image point at infinity is `[0:1:0]`. The coordinate pole orders
on its normalization are `(2,2N+3)`. Dividing by `y` gives local orders
`(2N+1,2N+3)`, which are coprime, and hence that single infinity Puiseux
pair. This records both endpoints without converting infinity ramification
of the residue cover into a finite correction.

## Fibre nonconcentration and residual contact

No fibre of `B_N` has only one point. Otherwise the quintic
`T_N(a,b)-c`, whose `b^4` coefficient is zero, would be `(b-b0)^5/5`.
It follows that `b0=c=0`, and both its `b^3` and `b` coefficients vanish.
The case `a=0` fails the latter equation. For `a!=0`, the two equations give

    a^N=(4/5)a^6,       a^6=1.

This is impossible: raising `a^N=4/5` to the sixth power gives both one and
`(4/5)^6`. Since `Xi` is finite and surjective, every `Phi_N` fibre also has
at least two points. In particular every local fibre length is at most 79.
This removes the concentrated-fibre defect of the original C3 finite model.

There is also a quantitative contact discriminator. Let
`H_N(x,y)=y^2-x^3(1-x^N)^2` and consider the actual effective residual divisor

    R_N=div_Y(H_N(Phi_N))-3E.

It contains no `E`. In the chart containing the whole affine `E`, its
restricted equation is exactly

    [H_N(Phi_N)/s^3]_(s=0)=-(1/8)w^3(1-w^(4N)).         (5)

To prove (5) uniformly, divide `H_N(a,T_N(a,b))` by the old cusp equation
`b^2-a^3`. Its quotient restricts to `1-a^N` on that cusp: differentiate
with respect to `b` and use (3), first where `b!=0`, then extend by the
polynomial identity. Separately, (1)'s explicit `P,Q` give
`[(Q^2-P^3)/s^3]_(s=0)=-w^3/8`. Multiplying proves (5).

Thus the affine scheme contact has length **4N+3**, while the component's
finite sheet-correction sum stays two and its entire component budget stays
eight. This agrees with the existing conductor identity: the intrinsic
conductor polynomial of (4) is `r^2(1-r^(2N))`, of degree `2N+2`, giving
`H(w^2)/(2w)` and length `2(2N+2)-1`. That identity is a surviving formula,
not the new obstruction; the fixed-degree realizing family is new here.

## The failed Keller gate and the next discriminator

The restriction of `Xi` to the original `U=A2_(t,z)` has Jacobian

    J_(t,z)(Xi)=3/8+(9/8)t^2z-6t^7(1+t^2z)^4.           (6)

It vanishes at `z=0, 16t^7=1`. These are retained source points, and the
Jacobian of `Phi_N|U` vanishes there too. Therefore the family fails the
exact nonzero-constant Jacobian hypothesis, despite retaining the actual
open plane and the full normalization. No change of source or transport to
a hypothetical Keller pair is asserted.

It also fails the source's whole-boundary budget: its only omitted prime is
`E`, so that budget would require `mu=1+6+2=9`, whereas `mu=80`. The retained
ramification explains the failed premise. Accordingly this family does NOT
falsify a deduction which uses the full Keller condition or the valid
whole-boundary budget; both remain authoritative for the assigned capsule.

**First gap on an actual source:** there is still no implication from C3's
selected-component marks to the complete joint image/companion/infinity
record. Even the plane open, its free boundary class group, and fibre
nonconcentration leave that implication unsupported without using retained
étaleness and the full source budget substantively.

**Surviving conditional suffix:** keep the same original `P,Q`, all missing
and retained primes, C3, and the exact conductor-companion identity. The
reviewed three-polar closure remains available at its exact admission scope.
An actual full-carrier R6/R7 adapter or a new source obstruction would still
consume those facts. No existing valid mathematical suffix is discarded.

**Strongest next discriminator:** determine whether the full Keller source
and complete budget impose a bound, at fixed `mu`, on the *intrinsic affine
conductor* of the image of an actual `(3,2)` prime. Equivalently, use the
conductor identity to control its actual companion contact, with all other
image components included separately. This is invariant under target
polynomial automorphisms, unlike an unnormalized coordinate-degree bound.
Any proposed proof using only C3 marks, smoothness, the plane open, divisor
classes, or nonconcentration must reject the present family at an explicit
additional step. The source identity (6) and budget discrepancy are the
first available rejection tests.

**Change to the next action:** retire selected-component reconstruction as
a way to bound global target gluing. Seek a condition using the simultaneous
Keller Jacobian and complete divisor, rather than extending a finite
passport list or deriving the conductor identity again. The suggested
cross-profile transfer is this hostile family and gate to the other R4
residue/companion/infinity workers, not an R6/R7 exclusion.

`verify.py` independently checks the local intersection length, integrality
polynomial, Jacobians, node slopes, nonconcentration eliminant, and actual
transverse coefficient for `N=3,4,7` over `Q`. It includes a triangular
positive control and a deliberately uncompensated post-map mutation. All
checks pass in under a second here; they test the displayed mechanisms, not
repository state. The proof above, not those finite checks, covers every
`N>=3`. `freeze.json` pins exact inputs, results, and the uncommitted patch.
