# Two attached collapse fibres generate in one source tube

23 September 2026. **AUTHOR-PROOF; independent review required.** Owner:
Codex `r7_reducible_generation_max`. Source revision:
`15837cbd7ba5d3fab714bdf1a3cc8b463457a1e5`. The reader is the independent
referee of the based geometric producer and its actual-source application.

The reviewed asynchronous-collapse theorem C/305 requires disjoint fixed
disks for the two puncture clusters, so its selected collapse points belong
to their own components alone. Here the second collapse point lies on a
smooth branch of the first component. Moving disks give ordinary generation,
and a connector in that first component's actual normal tube makes its
repeated local meridian redundant. This produces an exclusion for an
infinite equal-kappa family, including arbitrary inactive decorations.

## 1. Original source and corridor hypotheses

Let `F:X=A2_C -> T=A2_C` be a polynomial Keller map of field degree `mu>1`.
Keep its actual finite normalizer `pi:Y->T` and marked original plane
`X subset Y`. Fill precisely the index-one missing primes, as in the
reviewed source-preserving descent, to obtain `U=Et(pi)`. Let their number
be `u`, so `chi_c(U)=1+u`. Assume the complete active branch support is

    B = B1 union B2,

with two distinct irreducible components. Additional components of the
complete nonproper divisor are allowed when their inertia is trivial;
they are filled in `U`. They may meet any of the points or paths below.
No other active component is allowed. Smoothness of `Y` and residue degree
one are not assumptions.

Use one polynomial coordinate frame `(x,y)` on the target. Suppose `B1`
and `B2` are finite over the x-line, with reduced equations monic in `y`.
There are distinct x-values `a0,a1`, points `p0` over `a0`, `p1` over `a1`,
and a simple piecewise smooth path `gamma:[0,1]->C_x` from `a0` to `a1`
with the following properties.

1. At `p0`, the active union has precisely one analytic branch, belonging
   to `B1`. At `p1`, it has precisely two analytic branches: one smooth
   branch of `B1` and one branch of `B2`. No other preimage on either
   normalization maps to either of these selected points.
2. Every interior fibre over `gamma(s)` meets `B` in distinct smooth
   points and is transverse to it. Write `Zi(s)` for its punctures from
   `Bi`. A distinguished point `z(s) in Z1(s)` varies continuously,
   approaching `p0` at the first end and `p1` at the second.
3. For `0<s<1` there are continuously varying closed Jordan disks
   `D1(s),D2(s)` in the y-fibre. Their closures are disjoint, and the
   interior of `Di(s)` contains exactly all the points `Zi(s)`. A
   basepoint `b(s)` lies on `boundary D1(s)` and on a small positive
   normal circle to `B1` at `z(s)`. The path `s -> (gamma(s),b(s))` lies
   in ONE actual normal-circle tube of the smooth locus of `B1` in
   `T minus B`.
4. A continuously varying simple stem `lambda_s` joins `b(s)` to a
   point of `boundary D2(s)`, avoiding the interiors of both disks.
   As `s->0`, the disk `D1(s)` shrinks into `p0`. As `s->1`, the
   union `D2(s) union lambda_s` and `b(s)` shrinks into `p1`.

Shrinking means that the indicated subsets of the target eventually lie
in every sufficiently small fixed local ball at that point. Disk and stem
families are required only over compact subintervals, where they can be
taken piecewise smooth. In condition 3, a sufficiently small vertical disk
is a normal disk whenever the x-projection is transverse to the branch.

**Theorem.** An actual Keller map of degree greater than one cannot have
these two curves as its complete active support.

The corridor conditions are geometric hypotheses, not a claim that all
two-component active unions possess such a corridor. Section 4 gives exact
polynomial curves satisfying them and failing C/305's separation contract.

## 2. Ordinary generation in the prescribed connector frame

Fix an interior parameter `s*` and the common basepoint
`b*=(gamma(s*),b(s*))`. In its punctured vertical fibre define two subgroups:

    L1 = pi1(D1(s*) minus Z1(s*), b(s*)),
    L2 = lambda_(s*) * pi1(D2(s*) minus Z2(s*), lambda_(s*)(1))
                         * lambda_(s*)^(-1).

Their images generate the entire fibre group. Indeed, the two disjoint
disks and their joining stem provide meridians of every puncture based at
the same `b*`; the complementary region adds no puncture.

Choose `s0` sufficiently close to zero and `s1` sufficiently close to one.
Let `tau_i` be the segment of the path `(gamma(s),b(s))` from `s*` to `si`.
At the first endpoint all of `D1(s0)` is inside a local ball at `p0`. At
the second endpoint all of `D2(s1) union lambda_(s1)` is inside a local
ball at `p1`. Take the local-group basepoints to be the respective `b(si)`.
Denote by `K0,K1` the based images of these whole local complement groups.

The moving disks, roots, stems and basepoint over each compact interval
admit an ambient fibre isotopy. This follows by extending the motion of
finitely many distinct interior points, disk boundaries and the stem;
there are no collisions or crossings of those boundaries. This isotopy
tracks the prescribed basepoint `b(s)`, so its induced fundamental-group
transport is along `tau_i`. It gives, without a subsequent rewhiskering,

    L1 subset K0,       L2 subset K1.                    (1)

The reduced equation of the union is monic in `y`. Hence affine
Zariski--van Kampen makes the generic vertical-fibre group surject onto
`G=pi1(T minus B,b*)`. One direct justification, used in C/305, is to
remove the finitely many exceptional x-values. The complement there is a
punctured-line bundle. A continuous section above all of `C_x` is obtained
by choosing a positive real y-coordinate larger than a monic root bound.
The section kills the lifted base loops when the exceptional fibres are
restored, and a general-position perturbation makes inclusion from their
complement surjective on fundamental groups. Thus

    G = <K0,K1>.                                        (2)

Both (1) and (2) concern ordinary based subgroup generation. No normal
closure or component-colour partition is substituted for them.

## 3. The repeated smooth branch costs no additional support

Apply the monodromy representation of the SAME connected finite cover
`Y|_(T minus B)` to all groups in section 2. Its sheet set is `Omega`,
with `|Omega|=mu`, and its image is transitive. Below, group names denote
these finite images when support or fixed sets are used.

Let `wi` be the support size of a generic meridian of `Bi`. For an actual
local branch factor at a point `p`, the reviewed multi-active theorem
gives support size `wi+delta_(p,beta)`, with `delta>=0`. Its same-source
Euler identity is

    w1+w2+sum_(p,beta) delta_(p,beta) = mu-1-u.          (3)

At `p0`, the whole local image `K0` is a single B1 branch factor. Put
`delta0=delta_(p0,B1)`, so `|supp K0|=w1+delta0`.

At `p1`, disjointness and analytic unibranchness of the actual missing
primes give a product of branch factors with disjoint supports. This is
the reviewed decomposition of FINITE MONODROMY IMAGES, not a claimed
splitting of the abstract complement group. To reconstruct it, each
non-singleton local orbit corresponds to a non-etale point of the finite
normalizer. That point lies on exactly one missing prime; the prime's
analytic branch maps into precisely one target branch. Its finite local
summand extends over the other branch, so the normal closure of that
other branch's meridian acts trivially on the orbit. On orbits assigned
to the smooth B1 branch, the summand factors through the complement of
that branch alone, whose local group is Z. Its image is therefore cyclic.
Combining these orbits, the B1 branch-normal-closure image is exactly the
single cyclic subgroup of its actual meridian, with defect zero. The B2
branch-normal-closure image acts on the other, disjoint, nontrivial orbits.
Normal generation by the two branch meridians supplies their product as
the whole finite image. The intersection multiplicity of the two target
branches does not change this orbitwise argument.

Both `tau_0` and `tau_1` lie in the same oriented B1 normal tube.
Transport therefore identifies this meridian with a meridian `sigma1`
already contained in `K0`. If `J2` is the B2 branch factor at `p1`, in
this very frame, then

    K1 = <sigma1> x J2,       sigma1 in K0,
    <K0,K1> = <K0,J2>,
    |supp J2| = w2+delta1,                            (4)

where `delta1=delta_(p1,B2)`. The B2 reference stem may be chosen as
`tau_1` followed by a local path to its normal circle; that is the same
stem defining `J2`, not an independent conjugation after (2).

Equations (3)--(4) show

    |Fix K0 intersect Fix J2|
       >= mu-(w1+delta0)-(w2+delta1)
        = 1+u+sum_(unselected branches) delta_(p,beta)
       >= 1+u.                                         (5)

By (2) and (4), this is a fixed set for the whole transitive image, which
is impossible for `mu>1`.

The actual-source transport behind (4) can be stated directly. A fixed
generic-meridian sheet after saturation has an etale inverse disk whose
radial limit belongs to `U`. Along `tau_0` or `tau_1`, continuation is the
finite etale retained-curve lift over the same smooth B1 arc. Subdivide
that compact arc into inverse charts; their continuations agree on
overlaps. This transports the retained set and the positive meridian in
one frame. At `p1`, a sheet fixed by both `sigma1` and `J2` is a singleton
orbit of the WHOLE local image and therefore an actual etale point of
`Y` over `p1`. At `p0`, the analogous assertion uses `K0`. Thus the sheets
counted in (5) really extend into both local balls on the same `U`.

In particular, using the whole groups `K0,K1` in the unaligned weighted
formula would count B1 twice and would not prove the theorem. The smooth
branch factor and the explicit normal-tube connector in (4) are the
necessary saving. Nor is invariance of the full componentwise fixed core
under an arbitrary additional connector asserted. This theorem supplies
generation for one controlled geometric corridor.

If the nonempty active-support assumption is part of a larger degree
split, the contradiction forces degree one. Normality then identifies
`Y` with the target plane, and the original affine plane open must be the
whole target: a divisorial complement gives a nonconstant unit on it,
while an affine open complement cannot be purely codimension two. Thus
the original pair is a polynomial automorphism with all four inverse
identities. The main theorem needs only the `mu>1` contradiction.

## 4. An infinite equal-kappa polynomial family

For every real `M>=2`, take the actual polynomial images

    B1: t -> (t^4, M*t^6+t^7),
    B2: s -> (1+s^4, M+1+s^7).                          (6)

Both parametrizations are finite, since their parameters are integral
over the x-coordinate. They are birational: the field degree of the
parametrization divides both coordinate degrees 4 and 7. Their monic
reduced equations are

    f1 = y^4-2*M^2*x^3*y^2-4*M*x^5*y+M^4*x^6-x^7,
    f2 = (y-M-1)^4-(x-1)^7.                             (7)

The two curves have the same coprime infinity type `(4,7)` and the same
leading ratio `kappa=1`. The first branch at `p0=(0,0)` has successive
orders `(4,6,7)`; the second has a `(4,7)` cusp at `p1=(1,M+1)`. These are
not an ordinary node/cusp pair or the first-E6 graph-dual family. Only B1
passes through p0: over x=0 the B2 y-values lie at distance one from M+1.
At p1 the B1 parameter is uniquely t=1, since its four values over x=1
are `M+1,M-1,-M-i,-M+i`. Its derivative there is `(4,6*M+7)`, so its
branch is smooth. The B2 preimage at p1 is uniquely s=0.

Use the real interval `gamma(x)=x`, `0<x<1`. Its B1 punctures are

    M*x^(3/2)+x^(7/4),  M*x^(3/2)-x^(7/4),
    -M*x^(3/2)+i*x^(7/4), -M*x^(3/2)-i*x^(7/4).

They are pairwise distinct. Set

    c=M+1,
    R1(x)=M*x^(3/2)+x^(7/4),
    R2(x)=(1-x)^(7/4),
    g(x)=c-R1(x)-R2(x),
    eps(x)=g(x)*x^2*(1-x)^2/(16*c).                     (8)

All B1 punctures lie in the disk of radius R1 about zero, and all B2
punctures lie on the circle of radius R2 about c. For `0<x<1`,

    R1+R2 < M*x+x+(1-x)=M*x+1 < M+1=c.                (9)

Thus `g>0`. Choose D1 centered at zero with radius `R1+eps`, D2 centered
at c with radius `R2+eps`, and

    b(x)=(x,R1(x)+eps(x)),
    lambda_x=[R1(x)+eps(x), c-R2(x)-eps(x)]             (10)

in that vertical fibre. Since `2*eps<g`, the closed disks are disjoint
and the real segment is a puncture-free stem outside their interiors.

The distinguished B1 point is `(x,R1(x))`, with parameter `t=x^(1/4)`.
The path b is a positive-radius point in its vertical normal disk. Indeed
`eps < x^(7/4)/16`, whereas its distance from every other B1 puncture is
at least `2*x^(7/4)`, and its distance from B2 is at least g. Therefore
these small normal disks meet no other active branch. Over every compact
subinterval they form the required actual B1 normal tube.

As x tends to zero, `R1+eps` tends to zero. As x tends to one, R2 and eps
tend to zero and both endpoints of the stem tend to c. Consequently D1
shrinks into p0, while D2, the stem and b shrink into p1. The corridor
theorem applies to (6) for every M>=2, with arbitrary inactive decorations.

This family fails C/305's fixed-disk hypothesis: p1 belongs to both
components. In the displayed frame, disks containing both whole clusters
over a base disk containing x=1 cannot be disjoint. The obstruction also
persists under a proposed alternate pure-power frame. Each curve is
nonimmersed at its displayed cusp, so every polynomial coordinate has
derivative zero there on the normalization. A pure-power coordinate of
degree at least two has just one derivative zero and must therefore
collapse at that same cusp; degree one is impossible. Thus C/305 cannot
choose different collapse points to remove their incidence. The new
geometric clause is this attached collapse, rather than a different
restatement of separated clusters.

## 5. Checks and scope

`check_geometry.py` provides an exact independent route for M=2. Starting
from the implicit equations, it uses resultants and Sturm root counting
to check that there is no exceptional projection value in `(0,1)`, checks
the endpoint fibres and gradients, and computes the mutual intersection
order at the attached cusp. It also verifies the normalization identities
and rejects mutations of the attachment and the unique-branch condition.
The calculation does not certify the based isotopy or the source theorem.
Those are the review checkpoints in sections 2 and 3.

The C/285 control still separates the assertions: `<(12)>` and `<(23)>`
generate S3, but rewhiskering the latter to align a fixed point destroys
generation. Here no independent rewhiskering follows (2). Both whole
groups use b(x); only then does the source-supported factorization (4)
remove an already present meridian. C/305's pure-braid control likewise
lacks the present moving disks, stem and normal-tube basepoint.

For the fold-cusp finite map the corresponding etale open has Euler
characteristic zero, so the right side of the support budget is mu and
the positive bound (5) disappears. The map `(x,y)->(x^2,y^2)` has
intersecting ramification primes and fails the unique-branch assignment
underlying (4). The three-dimensional normalization control has boundary
surfaces, so neither the A1-curve Euler budget nor this monic punctured-line
producer applies. The dimension-two input is explicit.

At the concrete attachment the local intersection multiplicity is four.
Its link is a `(4,7)` cusp together with a smooth branch of linking number
four. The abstract local complement group need not be a product. Replacing
the finite-image assertion in (4) by that abstract product would be an
invalid extra claim; the separate local finite summands above are essential.

The theorem excludes the stated corridor class of reducible active
supports, including (6). It does not prove the corridor hypotheses for
an arbitrary equal-kappa or mixed-type union, invariance under arbitrary
incidence-cycle holonomy, the residual degree-six reflected nodal case,
or unrestricted JC2. There is no new finite-group presentation imported
from the disputed `(3,5)` computations.

Frozen dependencies are recorded in `freeze.json`. They are the reviewed
saturated weighted budget, the componentwise local-factor theorem, the
source-preserving tube adapter, C/305, and the C/285 wrong-frame control.
No current proof-graph or plan status is changed by this author packet.
