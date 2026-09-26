# Two-chart completion and an affine-extension control

22 September 2026. **AUTHOR-PROOF; independent review pending.**
Source revision: `6c96fd02c796b0ed6b586826d9a04dfbea4644c5`.
The reader is a referee assessing a proposed obstruction to an etale map from
the particular Danielewski surface below to the affine plane.

The completion argument produces a fibration only under the explicitly stated
boundary hypothesis in Section 2. Even granting that hypothesis, a smooth
affine extension with the resulting fibration, disjoint boundary, and effective
exact canonical form exists. Section 3 constructs it directly. Thus those
properties alone cannot exclude a bracket-one pair. The construction does not
provide the finite map to the plane required of an actual normalization.

## 1. The source and its two plane charts

Fix `a in C*`; the retained-pole model has `a=-4/27`. Write

    Y = Spec B,     B=C[x,v,w]/(x^2 w-v(v-a)),
    Omega=dx wedge dv/x^2.

The form extends to a nowhere-zero regular two-form. Its Poisson brackets are

    {x,v}=x^2,       {x,w}=2v-a,       {v,w}=2xw.

Let `M_0={x=v=0}` and `M_a={x=0,v=a}`. The open immersions

    j_0:A2_(x,u) -> Y,
        (x,u) |-> (x,x^2u,x^2u^2-au),

    j_a:A2_(x,q) -> Y,
        (x,q) |-> (x,a+x^2q,x^2q^2+aq)

have respective images `Y-M_a` and `Y-M_0`. They cover `Y`, and on their
intersection

    q=u-a/x^2,       j_0^*Omega=dx wedge du,
                    j_a^*Omega=dx wedge dq.             (1.1)

These are birational plane charts, independent of the degree-three etale map
in `../rational-deformation/proof.md`.

Consequently, if `F,G in B` satisfy `{F,G}=1`, then both `H j_0` and `H j_a`
are polynomial Keller maps, where `H=(F,G):Y->A2`. Their geometric degree is

    delta=[C(x,v):C(F,G)],                              (1.2)

not `3 delta`. This observation gives the scoped bound `delta>=4`. Indeed,
degree one would make the birational etale map `H j_0:A2->A2` an open
immersion. Its image cannot omit a divisor: the defining polynomial of an
omitted divisor would pull back to a nonconstant unit. An omitted finite set
does not change the ring of regular functions, so this affine open immersion
is an isomorphism. It would follow that `F,G` generate `C[x,u]`, although they
belong to its proper subring `B` (`u` has a pole along `M_a`). Degrees two and
three are excluded by Orevkov's Theorem 1.1 for polynomial locally invertible
maps of the complex plane. The primary statement has no one-boundary-component
hypothesis: [Orevkov, *On three-sheeted polynomial mappings of C2*, Section 1,
Theorem 1.1, PDF p. 1](https://www.math.univ-toulouse.fr/~orevkov/jc86.pdf).
Composing with the reviewed cubic map would therefore have degree at least
twelve. This bound does not decide existence of `H`.

There is also no obstruction from the class of `Omega` alone. In fact

    Omega=-d(dv/x),

and `dv/x` is regular: near `x=0`, differentiate the defining equation to obtain

    dv/x=(2w dx+x dw)/(2v-a).

Nevertheless `H^2_dR(Y)=C`. This follows from the two affine-plane charts and
their intersection `G_m x A1`. The form `x Omega` represents a nonzero class:
its chart primitives `x^2 du/2` and `x^2 dq/2` differ by `-a dx/x`.
Exactness of the volume form does not erase this cohomology group.

## 2. A conditional deduction for the finite normalization

Suppose that a bracket-one pair exists. Let

    pi:Z -> A2

be the normalization of the target in `C(Y)`. Zariski's Main Theorem identifies
`Y` with an open subset of the normal affine surface `Z`, and `pi|Y=H`.
For this section assume the following boundary statement for both plane
charts:

> **(BD)** Each of `Z-j_0(A2)` and `Z-j_a(A2)` is a finite disjoint union of
> curves isomorphic to `A1`, with no additional isolated points.

This is a conditional input here. Rodriguez Diaz, arXiv:2403.02219v2,
Theorem 3.2, quotes such a statement from Gurjar--Miyanishi, *The Jacobian
problem for singular surfaces*, J. Math. Kyoto Univ. 48 (2008), Theorem 1,
pp. 757--764. The latter primary theorem was not retrieved successfully in
this work. No unconditional import is made from the 2024 quotation, and none
of that paper's subsequent smoothness or multiplicity deductions is used.

**Conditional completion lemma.** Under (BD), the rational function `x`
extends to a morphism `rho:Z->P1`. Every component of `D=Z-Y` is vertical for
`rho` and disjoint from `M_0` and `M_a`. The image of `rho` is either `A1` or
`P1`, and its generic fiber is `A1`. The ramification divisor of `pi` is
effective and supported on `D`, hence vertical; its support need not lie over
infinity.

To prove the claim, intersect `Z-j_0(A2)` with `Y`. The intersection is exactly
`M_a`, an irreducible open subset of one of its disjoint `A1` components. An
open subset of `A1` isomorphic to `A1` is the whole affine line: removing any
closed point creates a nonconstant unit. Thus `M_a` is an entire closed
boundary component in `Z`. Applying the same argument to the other chart
shows that `M_0` is also a closed affine line and that all remaining boundary
components are disjoint from both retained lines. In particular, `D` is a
disjoint union of affine lines.

On `Y` the zero divisor of `x` is `M_0+M_a` and there are no poles. On `Z`,
all additional zero or pole divisors lie in `D`. The supports of the positive
and negative parts of `div_Z(x)` are disjoint, since all these curves are
mutually disjoint. At every point of the normal surface `Z`, either `x` or
`1/x` has nonnegative order at every height-one prime of the local ring.
The local Krull intersection then places that function in the local ring.
These local maps glue to `rho:Z->P1`. This argument handles codimension-two
points directly; no unresolved pencil or omitted exceptional divisor is used.

Let `D_i` be a component of `D`. If `ord_(D_i)(x)` is positive or negative,
`rho(D_i)` is respectively zero or infinity. If it is zero, both `x` and
`1/x` are regular near `D_i`, since it meets no zero or pole divisor. Its
restriction is a unit on `D_i=A1`, and hence constant. Thus every `D_i` is
vertical. Since `rho(Y)=A1` and the added components are vertical, its generic
fiber is the original generic fiber of `x:Y->A1`, namely `A1`.

Finally, `pi` is etale on `Y`. At the generic point of each added divisor it
has a nonnegative ramification coefficient; in characteristic zero this is
`e_i-1`. Therefore the rational form

    pi^*(dX wedge dY)=dF wedge dG=Omega

has an effective canonical divisor supported on `D`. The argument neither
makes `Z` smooth nor asserts that every `e_i` is greater than one.

## 3. A smooth affine extension with an exact canonical form

The following direct construction has all the conclusions relevant to the
proposed fibration/canonical-divisor obstruction, even with a smooth ambient
surface and a single added line. It retains the entire original `Y`.

Set

    f=x^2(x-1)^2,          g=a(x-1)^2+x^2,
    A_0=C[x,z,r]/(fr-z(z-g)),       Z_0=Spec A_0.

The surface `Z_0` is smooth. Away from `x=0,1`, the derivative with respect to
`r` is nonzero. Over those two values, `g` is respectively `a` and `1`, so the
two roots `z=0,g` are simple. The two plane charts

    z=fu,       r=u(fu-g),
    z=g+fq,     r=q(g+fq)

cover `Z_0`, with transition

    q=u-g/f=u-a/x^2-1/(x-1)^2.                         (3.1)

Their symplectic forms `dx wedge du` and `dx wedge dq` glue to

    Omega_0=dx wedge dz/f.

The polynomial map

    i_0:Y -> Z_0,
    (x,v,w) |-> (x, (x-1)^2v, (x-1)^2w-v)             (3.2)

is an open immersion with complement

    C_1={x=1,z=1} ~= A1_r.                            (3.3)

For `x!=1` the inverse is `v=z/(x-1)^2` and
`w=(r+v)/(x-1)^2`. At a point with `x=1,z=0`, use instead

    v=x^2r/(z-g),        w=v(v-a)/x^2.

These are regular on a neighborhood of that line and agree with the first
inverse. The equation of `Z_0` shows that they cover its complement of `C_1`.
Also, direct differentiation of `z=(x-1)^2v` gives

    i_0^*Omega_0=Omega.                                (3.4)

Now form the affine modification

    A=A_0[t] subset Frac(A_0),       t=zr/(x-1),
    Z'=Spec A,          beta:Z'->Z_0.                  (3.5)

The notation in (3.5) means adjoining this particular rational function, not
adjoining an independent polynomial variable. For an entirely polynomial
presentation, `A` is the quotient of `C[x,z,r,t]` by

    fr-z(z-g),
    (x-1)t-zr,
    (z-g)t-x^2(x-1)r^2.                               (3.6)

Here is a chart verification of both (3.6) and smoothness. Where `x-1` is
invertible, the modification is an isomorphism. Where `z-g` is invertible,
the identity

    t=x^2(x-1)r^2/(z-g)

again makes it an isomorphism. Where `z` is invertible, eliminating
`r=(x-1)t/z` gives the hypersurface

    x^2(x-1)^3 t=z^2(z-g)                              (3.7)

in `Spec C[x,z,z^-1,t]`. These three open sets cover: at `x=1`, the original
relation forces `z=0` or `1`. Their coordinate rings give exactly the
subalgebra in (3.5), so (3.6) has no spurious component over `x=1`.

The only new points lie over `(x,z,r)=(1,1,0)` and form

    E={x=1,z=1,r=0} ~= A1_t.

Equation (3.7) has derivative `z(3z-2g)=1` with respect to `z` on `E`.
It is smooth there. At every other point the map is an isomorphism to an
open subset of the smooth surface `Z_0`. Thus `Z'` is a smooth affine surface,
and

    Z'-E ~= Z_0-C_1 ~= Y.                             (3.8)

The inclusion of `Y` is explicitly polynomial: append to (3.2) the coordinate

    t=(x-1)v((x-1)^2w-v).

Let `Omega'=beta^*Omega_0`. On the chart (3.7), implicit differentiation gives

    Omega'=(x-1)/(z(3z-2g)) dx wedge dt.                (3.9)

The denominator is a unit near `E`. Therefore

    div_(Z')(Omega')=E,        Omega'|Y=Omega.           (3.10)

There are no further zeros, since `beta` is an isomorphism on `Y` and
`Omega_0` is symplectic. In particular, this canonical divisor is effective
with a strictly positive coefficient on the only added line.

Exactness also survives. Define polynomials and a rational primitive by

    c=x(x-1)(1-2x),
    ell=-2(a+1)x+3a-1,
    R=-a/x-1/(x-1).

Then

    R'=g/f,       c g/f-ell=R.

On the two plane charts of `Z_0`, respectively, put

    alpha_0=-u dx+d(cu-ell),
    alpha_1=-q dx+d(cq).

Their difference is `-(g/f)dx+dR=0` by (3.1). They glue to a global regular
one-form `alpha` satisfying `d alpha=Omega_0`. Consequently

    Omega'=d(beta^*alpha).                             (3.11)

The map `x:Z'->A1` has the two original reduced lines over zero, an ordinary
line and the disjoint added line `E` over one, and one affine line over every
other value. The boundary of either original plane chart is the other
retained line together with `E`, a disjoint union of two affine lines.
Thus (BD), smoothness, a global `A1`-fibration, and (3.10)--(3.11) all hold in
this control. The positive canonical coefficient occurs over the finite
base value one.

## 4. The remaining finite-map condition

The construction refutes the implication

    two retained plane charts + disjoint added A1 boundary
    + a global A1-fibration + an exact two-form with effective boundary divisor
        => no such affine extension exists.

It does not refute the stronger implication in which the ambient surface is
finite over `A2` and the two-form is the pullback of its coordinate volume.
The first additional condition needed for that argument is an actual pair
`F,G in Gamma(Z,O_Z)` for which

    Z -> A2_(F,G) is finite,       dF wedge dG=Omega.     (4.1)

For the control `Z'`, no such pair is supplied. Finiteness would mean that
`Gamma(Z',O_Z')` is integral over `C[F,G]`; the globally regular primitive in
(3.11) gives no such integral subring or pair of exact coordinate forms.
Conversely, a pair satisfying (4.1) on this control would restrict by (3.8)
to the still-open bracket-one problem on `Y` and hence to a plane Keller
counterexample. The fibration and canonical-divisor information cannot be
silently substituted for (4.1).

This is the endpoint of the completion attempt, not a new universal
retained-pole obstruction. It does not classify arbitrary mixed `F,G`, force
degree descent, or close the global polynomiality lane.

## 5. Scope, provenance, and exact checks

The closest existing exclusions are the fixed-coordinate rational-time and
principal-part arguments and the monic/weighted Danielewski exclusions in
`../../frontier-parallel-20260920/D0/03-rational-time-and-asymmetric-repair.md`
and `../../frontier-parallel-20260920/D0/07-parameter-onset-and-all-degree-monic-obstruction.md`.
None gives a normalization of an arbitrary bracket-one pair into its excluded
class. This note changes the object to the whole finite completion and then
gives an exact control for the resulting geometric criterion.

The exact surface is also an established historical test case: after scaling,
`Y` has equation `x^2 r=z^2-1`. Dubouloz's 2009 Basel workshop abstract discusses
etale maps from this surface to the plane and the limitations of immediate
differential/cohomological tests. That abstract is a scope warning, not a
no-map theorem or an equivalence with unrestricted JC2:
[Basel workshop program, p. 2](https://dubouloz.perso.math.cnrs.fr/GdTs/GdTAutos/Prog-Basel-09-11.pdf).

The companion `check.sage` verifies named polynomial identities, both original
chart Jacobians, the explicit inclusion into (3.6), the new boundary chart,
and the exact-primitive gluing. The written inverse charts and local-ring
arguments prove the global claims; symbolic identities alone do not certify
open immersion, smoothness, or nonexistence of a finite map.

Executed on the stated base revision with this worktree addition:
`sage research/autonomous-20260922/danielewski-bracket/check.sage` returned
`PASS: chart Jacobians, inclusion relations, boundary zero order, primitive gluing`.
The local heading/prose checker also returned `PASS`.

Review should reconstruct (3.8)--(3.11) first, check the codimension-two step
of the conditional lemma separately, and leave the unverified primary input
(BD) conditional. No independent review or unrestricted JC2 result is claimed.
