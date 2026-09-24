# G14 — the minimal mixed-fold quartic profile

24 September 2026. **AUTHOR-PROOF; independent review required.**

## Result and exact scope

A smallest common-`r=4` profile left outside the reviewed three-cusp
quartic consumers is degree pair `(4,5)` with one isolated `A4` cusp and two
simple smooth projection folds whose `p`-critical values coincide. The
degree `s=5` is the smallest one allowed by S10 (`s>4` odd). The new
conditional consumer removes the prior requirement that every simple
`p`-critical point produce a cusp: two produce smooth folds with equal
critical value, and the third produces `A4`. It does not weaken S10's source
admission contract. For the concrete carrier

```text
p(t)=t^4-2t^2,       q(t)=t^5,
```

I checked Chau 2004 Theorem 1 first. It does **not** exclude this carrier:
its `(4,5)` are degrees on the target curve's normalization, whereas Chau's
`(d,e)` are the primitive ratio of the **global source polynomials** in a
degree-aligned source frame. S10/T05 provide no such global degree frame.
If that additional global ratio were `4:5`, the literal component is
consistent with Chau, with multiplier `m=1`.

For the indicated `(4,5)` source profile, there is a direct marked-frame
consumer. The two fold relations and the single `A4` cusp pair generate the
whole component complement. Hence the image of the cusp subgroup is already
transitive in any original Keller action that factors through this component.
Its one cusp defect is therefore `mu-w`, while the original saturated
source identity requires `mu-w-delta=1+u>0`. This contradicts `delta=mu-w`.

The argument covers every member of the normalized one-parameter family
that has the stated profile, including allowed two-smooth-branch contacts.
The parameter values where a fold ceases to be simple, the cusp ceases to be
isolated, or a nonmarked point has more than two branches are excluded by
the stated profile. Equivalently this is the equal-fold-critical-value subprofile:
any quartic whose two fold critical points have the same `p`-value has
`p-c=A(t-c_2)^2(t-c_3)^2` and is affinely equivalent to the displayed `p`.
Composed with the reviewed S10 one-active
reduction it excludes a complete common-`r=4` source whenever its selected
active component has this profile and the cited original-source interfaces
hold. It does not prove that an arbitrary S10 survivor has this profile, nor
that any actual Keller source realizes it.

## 1. Exact profile and boundary data

The projection critical points are `t=-1,0,1`, all simple, with values
`p(-1)=p(1)=-1` and `p(0)=0`. The complete fibres are:

| `x` | Normalization fibre and image | Local type |
|---|---|---|
| `0` | `t=0` maps to `(0,0)` with multiplicity two; `t=±sqrt(2)` map to `(0,±4sqrt(2))` simply | one `A4` cusp, two smooth points |
| `-1` | `t=±1` map to `(-1,±1)`, each with multiplicity two | two distinct smooth folds |
| `x_±=-6±2sqrt(5)` | two distinct double image points in each fibre, with `y^2=-8(5x+8)` | four ordinary nodes total |
| other finite `x` | four distinct points | unramified |

An exact implicit equation is

```text
F(x,y)=y^4-(10x^2+40x+32)y^2-x^5.
```

Its projection discriminant is
`-256*x^5*(x+1)^2*(x^2+12x+16)^4`. At the two roots of
`x^2+12x+16`, the singular points satisfy `y^2=-8(5x+8)`; the Hessian
determinant reduces modulo that quadratic to `-10240*(47x+72)`, which is
nonzero there. The origin has leading local form `y^2+c*x^5` with `c!=0`,
so it is `A4`. At `(-1,±1)`, `F_x=-25`, so these are smooth projection folds,
not additional curve singularities. The exact symbolic identities are
replayed by `profile-check.py`. Run from the repository root:

```sh
timeout 120 python3 research/coord-20260924/strategy-execution/G14-quartic-profile-admission/profile-check.py
```

There is one place at infinity. With `w=1/t` and projective chart
`u=X/Y, v=Z/Y`, its parametrization is

```text
u = p/q = w-2w^3,       v = 1/q = w^5.
```

Thus it is smooth, has local orders `(1,5)`, and meets the line at infinity
with multiplicity five. This is precisely the coprime `(s-r,s)=(1,5)` branch
allowed by the S10 common-`r` contract.

## 2. Legal normalization of every fixed-projection degree-five member

Let `q` have degree five and suppose the curve has an isolated `A4` germ
above the critical point `t=0`. In the Morse coordinate
`z=t*sqrt(1-t^2/2)`, `p=-2z^2`. The even part of `q` is an analytic function
of `p`; the odd part must begin with `z^5`. Since `deg q=5`, this says

```text
q(t)=c0+c2*t^2+c4*t^4+c5*t^5,       c5!=0.
```

The affine target automorphism
`(x,y) -> (x,(y-c0-c4*x)/c5)` is legal for a Keller pair: it multiplies the
Jacobian by a nonzero constant, preserves the source, the covering degree,
and all source-prime labels. It reduces the entire family to

```text
q_lambda(t)=t^5+lambda*t^2,       lambda=(c2+2*c4)/c5.
```

The fold derivatives are `5+2*lambda` and `5-2*lambda`, so smoothness
requires `lambda != ±5/2`. At `lambda=±2sqrt(2)`, the cusp image also
contains one of the regular parameters `t=±sqrt(2)`; these values are not in
the isolated-cusp profile. The two fold images are always distinct, and their
`x`-coordinate `-1` separates them from the cusp image at `x=0`.

For an off-diagonal equal-image pair, the factorization
`p(t)-p(z)=(t-z)(t+z)(t^2+z^2-2)` shows that `z=-t` cannot give an image
collision. On the other factor put `s=t+z`; eliminating `tz` gives the exact
contact equation

```text
-s^4+8s^2+4+4*lambda*s=0.
```

At `lambda=0` its four roots are simple and correspond to the four transverse
nodes already checked. The locus where every nonmarked singularity is a
two-branch node is a nonempty Zariski-open subset of the parameter line:
the anchor verifies nonemptiness, and the excluded degeneracies are
algebraic. Its complement is finite, so this nodal locus is connected. The
marked plane pair
(`curve`, infinity line, cusp point, two fold points) is locally trivial on
this open. Hence its nodal locus is path connected and transports the full
complement and based cusp inclusion from `lambda=0`.

For an allowed special `lambda` with a two-smooth-branch contact, the same
one-parameter family deforms the contact to ordinary nodes while preserving
the marked `A4` and fold types and the infinity branch type. The contact
branches are `p`-regular, and their image disks are disjoint from the marked
cusp and fold disks. This reuses only the local pair-disk quotient mechanism
from the reviewed quartic all-contact proof, not its degree-bound consumer;
here the family gives an explicit deformation. If `s=t+z`, then along the
non-diagonal equal-`p` component the base coordinate is
`x=-(s^2-2)^2/4`. A two-smooth contact in the stated profile has
`s!=0` and `s^2!=2`, so this contact coordinate is regular. At an
off-diagonal pair `t!=z` with `p(t)=p(z)` and
`q_lambda(t)=q_lambda(z)`,
`d(q_t-q_z)/d lambda=t^2-z^2` is nonzero: if `z=-t`, equality would force
`t=0`, contrary to `t!=z`. Thus the contact equation is unfolded
transversely. The reduced contact polynomial
`-s^4+8s^2+4+4*lambda*s` has nonzero parameter derivative at every contact
root. Disjoint contact disks give the usual local quotient
`G_nodal = G_original / <<[r_j,s_j]>>`, with the based cusp subgroup
unchanged. Under the reviewed original-source branch-separation contract,
`rho(r_j)` and `rho(s_j)` have disjoint supports and commute, so the same
original action factors through this nodal quotient. Varying `lambda` is an
auxiliary curve deformation, not a deformation asserted to preserve the
Keller equation; the original action is retained only through the reviewed
branch-separation quotient. This degree-five contact deformation does not use
the degree-13 fixed-jet perturbation
`q+R h` from the higher-degree quartic packet.

## 3. The full marked complement at the real anchor

At `lambda=0`, take a generic real `x0` in `(-1,0)`. The four roots of
`p(t)=x0` are real and ordered
`-b < -a < a < b`, with `0<a<b`. They give one based generic-fibre frame
`(g1,g2,g3,g4)`. The node values `-6±2sqrt(5)` lie to the left of `-1`, so
the corridor from `x0` to the three marked critical events crosses no node.

At `x=-1`, the two simple folds occur in disjoint `y`-disks and van Kampen
gives

```text
g1=g2,       g3=g4.
```

At `x=0`, the middle pair is the `A4` cusp, whose based local subgroup is
`K=<g2,g3>`. The complement of a curve finite over the `x`-line is generated
by a regular fibre's meridians, so

```text
G_D = <g1,g2,g3,g4> = <g2,g3> = K.
```

This is an equality in the **full affine complement group**, not only in a
local tube group or an abstract permutation image. Connected transport of
the marked nodal family preserves this based inclusion. The contact quotient
preserves it for every allowed special member as well.

## 4. Original Keller action and contradiction

Apply the reviewed S10 one-active reduction to an actual complete source
whose common projection degree is four and whose second component degrees
are distinct odd numbers greater than four. Its original transitive action
factors through the selected component complement `G_D`, with the same
normalizer, retained/missing prime labels, peripheral maps, and `mu`. In the
profile above, `G_D=K`, so `rho(K)` is the full transitive image and
`|supp rho(K)|=mu`. Since the curve is irreducible, a generic meridian has
support size `w`; the sole intrinsic defect is

```text
delta_A4 = |supp rho(K)|-w = mu-w.
```

Folds are smooth points and add no local defect. Ordinary nodes and the
allowed smooth two-branch contacts contribute zero under the same
branch-separation contract. The original saturated-source identity is
`mu-w-delta_A4=1+u` with `u>=0`; the left side is zero. Contradiction.

The target-plane action is kept separate from the degree-four projection
monodromy: the four `g_i` are meridians in `pi1(A^2 minus D)`, while `mu`
counts sheets of the original Keller normalizer. The argument uses the
original source action only after S10 transfers it to `G_D`.

## 5. Chau 2004 applicability check

I read the canonical `literature/chau-2004.pdf`, Theorem 1, pp. 203–204.
Under the exact hypotheses

```text
deg P = deg_y P = K*d,     deg Q = deg_y Q = K*e,     gcd(d,e)=1,
```

for the **global source polynomials** of a Keller pair, each nonproper
component has a polynomial parameterization with degree pair `(m*d,m*e)`.
The G14 values `(4,5)` are instead the degrees of the restrictions of the
target-coordinate functions to this component's normalization `t`. Neither
S10's curve data nor its retained-source contract assert the global Chau
degree hypotheses. Thus Theorem 1 cannot presently exclude this singleton
component.

If those global hypotheses and ratio `d:e=4:5` are separately proved, Chau
allows this component with `m=1`. For a multi-component common-`r=4` union
with distinct `s_i`, the same global ratio would force every multiplier
`m_i=4/d` and hence every `s_i=m_i*e` equal; Chau would then exclude that
multi-component subclass. This does not remove the one-active or singleton
case considered here. No source-coordinate degree alignment was inferred
from target-normalization degrees.

## 6. Exact source-admission barrier

The reviewed S10 map supplies an actual one-active source action and a
component parametrization with degrees `(4,s)`, odd `s>4`, finite
birationality, the common infinity data, and the marked normalizer action.
The missing implication for this packet would be:

```text
actual S10 one-active survivor with r=4
    -> its active (p,q) has three simple critical parameters,
       two fold critical values coincide, the third point is an isolated
       A4, and every other finite singular point has exactly two
       p-regular smooth branches.
```

Neither S10 nor Chau proves this arrow. The curve `(t^4-2t^2,t^5)` meets
the component-level degree, finiteness, birationality, and infinity
conditions but is not a Keller-source realization. Thus it falsifies the
curve-only inference while leaving the actual-source question open. G14
adds a conditional consumer for this profile; it does not admit an arbitrary
S10 survivor to it or remove the remaining S10 profile hypotheses.

## 7. Local adverse control and scope boundary

The smooth source germ `(a,b) -> (a,b^3+a*b)` has smooth ramification
`a=-3b^2` and cusp discriminant `4a^3+27c^2=0`. Its local monodromy contains
the noncommuting adjacent transpositions `(12)` and `(23)`. This rules out
the shortcut “smooth source implies cusp action abelian” and any smoothing
argument that discards the based cusp subgroup. It is a local finite-map
control, not a Keller source. The argument above keeps the full cusp subgroup
and never uses that shortcut.

**What remains open:** the S10 component need not have this profile. I did
not prove admission of an arbitrary common-`r=4` survivor to this class, nor
the consumer for other quartic profiles, other odd second degrees, or
nonsimple projection-critical points. The profile computation is a curve
control, not a realization by a plane Keller pair. This packet does not
close R7, row 8c, or JC2.

## Frontier record

- **Mode/result:** REPAIR — a conditional mixed-fold degree-five consumer;
  Chau's degree-ratio theorem does not supply its source admission.
- **Claim:** exclude an original sole-active `(4,5)` Keller component with one
  isolated `A4`, two simple smooth folds, and only two-smooth-branch other
  contacts, under the reviewed original-source contracts.
- **New information:** lawful target normalization to `q_lambda`; the exact
  based fold/cusp path relation; a one-parameter contact unfolding; original
  action retained through the node quotient.
- **First gap:** independent reconstruction of the marked-family transport
  and the saturated-source defect identity at this mixed-fold profile.
- **Falsifier:** a based meridian transport where either fold equality fails
  to join the cusp pair in the marked full complement, or a source contact
  for which branch separation does not kill its commutator.
- **Non-claims:** no actual source realization; no arbitrary R7 admission;
  no unconditional status promotion or JC2 result.
