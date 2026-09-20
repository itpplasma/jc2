# Luna review: Kulikov exact control

20 September 2026. **PASS, control scope only.** This is an independent audit
of `C/10-kulikov-exact-control.md` and `check_kulikov_control.py`. The control
guards the plane-Euler and one-place-at-infinity adapters; it is not a
counterexample to the actual Chau-restricted C lane.

## Frozen review packet

Before reading the candidate, the packet was frozen at

    checkout HEAD = a928d7c3b97836121332879c6b7629db54f3d90c

with

    C/10-kulikov-exact-control.md
    560aff3dc4bf502493abcdee6da8da62360efbba563dd9c1b7eb775e694cb114

    C/check_kulikov_control.py
    78023413fceb7df370f3a6ed4438d857ef0b155f78d3eabdd4304286e4c08e8e

Both files are untracked at the candidate's stated ancestor pin
`a0d1429d...`; that pin does not contain these paths. The review therefore
freezes and certifies the two exact file hashes above, not an implied Git blob.

## Primary-source scope

The cited [Adjamagbo arXiv:1210.5281v1](https://arxiv.org/pdf/1210.5281),
printed pp. 3--4, gives the following imported construction. With
(P=(1:1:1)), the quadrics

    Q_i = 3 X_i^2 - X_1X_2 - X_1X_3 - X_2X_3

define the rational map away from (P); its ramification closure is the nodal
cubic (R). A generic conic (C) through (P) is chosen transverse to (R),
and the blowup of (P), with the strict transforms of (R) and (C) deleted,
is the surface (S). The paper states that Kulikov proved (S) rational and
simply connected and that the induced map to a target affine plane has
geometric degree three and is unramified. Its Theorem 1 states that a Kulikov
surface is affine and nonsingular (and also rational, factorial, and simply
connected). Those are imported geometric claims; the local script does not
prove them.

The paper's wording is “unramified.” Any use of “etale” additionally invokes
the standard equal-dimensional smooth upgrade and remains imported here; it is
not inferred from the determinant calculation alone.

## Exact algebraic reconstruction

The script's base-locus proof is correct. Since

    Q_i-Q_j = 3(X_i^2-X_j^2),

a common projective zero has equal coordinate squares. A zero coordinate would
force all coordinates zero, so after (X_1=1) only four sign cases remain; the
exact substitution leaves (P) alone. In the chart (X_3=1), the first two
linearized equations in (u=X_1-1,v=X_2-1) have determinant (12), proving
that the base point is simple.

The Jacobian determinant check

    det(∂Q_i/∂X_j) = -36 R

is exact. At (P) the Jacobian has rank two, while (R(P)=0) and
(\nabla R(P)=0). The local quadratic term is

    2(u^2-u v+v^2),

whose discriminant is nonzero over (\mathbf C); (P) is therefore an
ordinary node. The affine Groebner basis and the two infinity-chart checks
find no further projective singular point. Together with the parametrization
below, this supports the stated rational nodal branch; the script itself does
not call a general irreducibility routine, so irreducibility is best regarded
as supplied by the primary construction (or inferred from the birational
quartic image).

Lines through the node give the residual parametrization

    [Y_1:Y_2:Y_3] = [(t-1)^2 : t^2(t-1)^2 : t^2].

The exact image equation is

    (Y_1Y_3+Y_2Y_3-Y_1Y_2)^2 - 4Y_1Y_2Y_3^2 = 0.

The displayed rational inverse for (t) is valid away from the finite
exceptional set, so the image is birational to (\mathbf P^1). A generic
target line pulls back to a degree-four polynomial; the script supplies a
square-free witness. Thus a generic target line meets this rational branch
quartic in four distinct parameter points, rather than one. This is the exact
“four places at infinity” guard when the chosen target line is the line at
infinity and is generic for the branch.

The last qualification matters: the script does not prove that its numerical
line witness is the particular line (L) chosen in the primary Kulikov
construction, nor does it prove the primary image-containment condition for
that (L). Those remain imported/genericity hypotheses, not hidden script
conclusions.

## Blowup lattice and Euler arithmetic

On (X=\operatorname{Bl}_P\mathbf P^2), with (H^2=1), (H\cdot E=0), and
(E^2=-1), the strict transforms have

    [R'] = 3H-2E,       [C] = 2H-E.

The exact products are

    R'^2=5,  R'\cdot C=4,  C^2=3,
    I_(R',C) = [[5,4],[4,3]],  det(I)=-1.

The coefficient matrix with columns ((3,-2)), ((2,-1)) has determinant
(1), so these classes span (H_2(X;\mathbf Z)), not merely rationally.
This is consistent with, but distinct from, the nonzero displayed Gram
matrix.

The node lowers the cubic's normalization to (\mathbf P^1), so
\(\chi(R')=2\); a generic smooth conic has (\chi(C)=2\). Under the primary
genericity that the four intersections are distinct and transverse,

    chi(X)=4,
    chi(S)=4-2-2+4=4.

The four-point intersection number is exact lattice arithmetic; smoothness of
the selected conic and transversality/distinctness of its four intersections
are not proved by the script. Consequently the value (\chi(S)=4) is
conditional on precisely that genericity, as the candidate states.

## Consequence from the complement-intersection theorem

Apply the reviewed C/09 rational rank theorem to a compact core obtained from
this (X) by deleting a regular neighborhood of (R'\cup C). The two deleted
classes already span (H_2(X;\mathbf Z)), hence the image (V) of the
neighborhood's (H_2) is all of (H_2(X;\mathbf Q)). Since the global form is
nonsingular,

    dim V=2,  V\cap V^perp=0,
    rank(iota_core)=2-2-0=0.

This does not say that the displayed Gram matrix is zero. It says the absolute
intersection form of the complement core has rank zero: compact cycles in the
complement map to (V^perp=0) in the closed surface, so their pairwise
intersections factor through the zero global class.

The same compact-cycle conclusion survives deleting any additional curves
from (S): every compact cycle in the smaller open surface remains disjoint
from (R'\cup C), and its class in (H_2(X)) is orthogonal to classes that
span (H_2(X)). Thus all such compact-cycle intersections vanish. This is a
statement about the compact-core/absolute intersection form; it does not
silently assert a relative map for an unspecified noncompact end or an Euler
identity for a plane source.

## Checker replay and limits

The frozen checker was run with:

    python3 -m py_compile research/frontier-global-20260920/C/check_kulikov_control.py
    python3 research/frontier-global-20260920/C/check_kulikov_control.py

It exited zero with the claimed base-locus, Jacobian/node, lattice, quartic,
and conditional Euler outputs. The checker is an exact algebra/divisor-class
oracle, but it does not prove:

* affineness, nonsingularity, rationality, simple connectivity, or geometric
  degree three/unramifiedness of the Kulikov morphism;
* the selected conic's smoothness/transversality or the chosen target line's
  image-containment condition;
* a full source complement Euler identity, a Chau one-place adapter, or any
  polynomial Keller counterexample.

The arithmetic is therefore a valid guard against replacing the plane-source
Euler and one-place hypotheses by “simply connected,” “rational,” or “rank
zero” alone. It is not synthetic-data evidence for the actual C theorem.

## Proof-audit output

**VERDICT:** PASS for the exact control and its stated conditional scope.

**FIRST BAD BRIDGE:** none in the checked algebra. The first unsupported use
would be treating the imported Kulikov geometry, generic conic/line choices,
or (\chi(S)=4) without the four-point transversality hypothesis as a script
conclusion.

**CONDITIONAL SUFFIX THAT SURVIVES:** the nontrivial degree-three unramified
surface control has zero complement-core intersection rank but Euler
characteristic four and a four-place generic branch-at-infinity profile; hence
intersection rank alone cannot force plane topology.

**NON-CLAIMS:** no actual Chau-restricted Keller source, no complete nonproper
set, no plane-source Euler identity, no JC2 counterexample, and no positivity
or nontrivial-cover theorem.

**REOPENING CONDITION:** use this control only after separately establishing
the actual plane/source Euler identity, one-place boundary adapter, and
source-labelled complement hypotheses for the C application.
