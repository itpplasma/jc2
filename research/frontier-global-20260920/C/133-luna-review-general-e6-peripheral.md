# Independent proof audit — general first-E6 far-root peripheral saturation

VERDICT: PASS (scoped; the all-degree one-member peripheral construction is
sound, with stratum-wide transport conditional on the separately reviewed
embedded-pair transport)

## REVIEWED SCOPE:

I audited §5 of the frozen first-E6 packet: the rational far-root model,
choice of the puncture-free disk, connectedness of its branched cover,
embedded vanishing arcs, mixed-braid generation, and the normal-boundary
collapse to the half-twist centralizer.  I also checked the dependence of
the final transport sentence on the relative charts/horizontal-flow result
of §§2 and C/79--82.  I did not re-review the local E6 specialization,
root-injectivity induction, the stratum nonemptiness proof, or any Euler or
source-label application.

## FROZEN INPUTS AND REPLAY:

The candidate `/tmp/astra-general-first-e6-geometry.md` has SHA-256
`382294a17197a323dfdba5e3a1f18bb600e55681f8234165eb4ded4ae407b2c6`,
matching the requested freeze.  The finite checker
`/tmp/astra-general-first-e6-check.py` has SHA-256
`eb13e75464d063159fbafaae5ef1f4e7b3b17d28dea40b091195557e213b474b`;
it exits 0.  It verifies the displayed scaling identity for 5->6 through
10->11, the Q/R identities for m=5,...,12, and the marked derivative.
These are algebraic controls only, not a substitute for the topology.

The packet's cited research pin is
`efeb35bf74540219f97b943f26a689bad245e3e3`.  At that pin the relevant
source blobs hash as follows:

    C/79  7fab57a8065db0b3129bbbdad901c3d3dc65a8ece27d78997dc76a69b4d59ac7
    C/82  0be9d1f82b8d7d30bbb9795eeae2070739e6406f33785eaf71e1f6c15c48f99b

The FRZ primary-source extract used for the centralizer has SHA-256
`8c6d3d45c7edb1afde3ae0b2272afe95efa19eee8e7eb67946a0566e01af4334`.

## FIRST BAD BRIDGE:

None in the reviewed §5 argument.  In particular, the proof does not stop
at a transitive permutation group: it constructs actual disjoint lifted
arcs in the w-plane and uses half twists supported on a geometric
spanning tree.  The only suffix hypotheses are the explicitly imported
relative embedded-pair transport and the FRZ centralizer theorem.

## EVIDENCE — RATIONAL MODEL AND DISK:

Write

    Q_j(w)=(w^j-jw+j-1)/(w-1)^2,
    R=-Q_m/Q_(m+1),   d=m-1=n-2.

If a root of the numerator other than 1 were repeated, its derivative gives
`w^(j-1)=1`, while the numerator then gives `-(j-1)(w-1)=0`.  Thus each
Q_j has simple roots; the identity

    w(w^m-mw+m-1)-(w^(m+1)-(m+1)w+m)=-m(w-1)^2

gives coprimality of Q_m and Q_(m+1).  Hence R has degree d, all finite
zeros and poles are simple, and its zero at infinity is simple.  Therefore
0 is not a branch value.  The displayed values

    R(1)=-(m-1)/(m+1),
    R'(1)=(m-1)/(3(m+1))

are nonzero in the stated range.

The finite branch-value set together with R(1) is disjoint from 0.  A
regular-neighborhood-of-a-finite-tree construction in C therefore supplies
a bounded smooth closed disk D containing that set in its interior and
disjoint from 0, with boundary avoiding branch values.  Put
`V=R^{-1}(D)`.  The complementary target disk contains no branch values;
its inverse image is d disjoint disks, since it is simply connected and R
has degree d.  The complement of their interiors in the source sphere is
connected, so V is connected.  This is the required connected cover, not
an assumption about a generic crossing diagram.

## EVIDENCE — PERTURBED COVER AND EMBEDDED TREE:

For `t=tau/epsilon`, `z=t w`, the exact equation is the packet's (9):

    q_g(t,tw)/t^(m-2)
      = Q_m(w)+tau Q_(m+1)(w)
        + sum_(j=4)^(m-1) c_j(epsilon/tau)^(m-j)Q_j(w).

Because D stays away from 0 and V avoids the poles, the last terms converge
uniformly holomorphically near the compact limit graph.  Since the tau
derivative of the limit is Q_(m+1), nonzero on V, the implicit-function
theorem gives a single glued holomorphic map `tau=R_epsilon(w)` near V.
For sufficiently small perturbation, the boundary remains regular and
the inverse image `V_epsilon` is isotopic to V, hence connected, with
degree d over D.  The degree-d q polynomial and the argument principle then
show that all d remaining roots over D, not merely selected roots, occur in
this cover.

Choose the coefficient perturbation in S_(m+1).  A critical point of
R_epsilon is exactly `q=q_w=0`: the polynomial has the double root t and
another double root, hence an ordinary node.  At an ordinary node
`q_t != 0` and `q_ww != 0`, so the critical point of R_epsilon is simple.
Two critical points over one tau would give three double roots at the same
t, excluded by S_(m+1).  The point w=1 gives the unique far ordinary cusp;
the nonzero derivative at 1 makes the q-root cross the distinguished point
linearly.  The cusp value is distinct from node values by the same S-open
condition.

Take pairwise interior-disjoint based paths in D to all node values and to
the cusp value.  Lifting a node path to its colliding sheets gives an
embedded arc between two base roots.  Distinct path interiors have disjoint
lift interiors: equality of a lift point would force equality of the
corresponding tau values.  Since V_epsilon is connected, the resulting
transposition graph is connected.  A spanning tree of these *embedded*
arcs has a regular neighborhood disjoint from w=1, and the associated node
loops are half twists on its edges.  Half twists on the edges of a
geometric spanning tree generate the full B_d; this is the point where the
proof establishes braid generation rather than only permutation generation.

The lift of the cusp path ending at w=1 is an embedded arc meeting the
tree only at its root endpoint.  Since R_epsilon'(1) is nonzero, a loop of
the cusp parameter makes the q-root go once around w=1.  It is therefore a
full twist/point-push in the kernel of forgetting the distinguished point.
The Fadell--Neuwirth sequence

    1 -> pi_1(C minus d points)=F_d -> B_(1,d) -> B_d -> 1

shows that its conjugates under B_d generate the whole mixed braid group.
No arbitrary crossing arcs or finite permutation quotient is used.

## EVIDENCE — LITERAL FRAME AND CENTRALIZER:

On D, tau has a logarithm relative to tau_b because D is simply connected
and avoids 0.  The homotopy replacing the variable dilation
`tau/epsilon` by the constant `tau_b/epsilon` is nonzero throughout.  It
keeps the distinguished point and q-root configuration in the complement,
so the above mixed braids are the actual literal root braids in one common
frame, not merely w-coordinate monodromies.

Along the chosen compact based loops in the smooth discriminant, choose a
normal push-off radius smaller than all root separations.  Its meridian is
the positive half twist sigma on the double-root pair.  Collapsing the
small pair disk gives the mixed configuration of the distinguished point
and d remaining roots.  Every mixed generator has a lift in the normal
boundary; changing the lift changes it by a power of sigma.  FRZ Theorem
4.2--4.4 identifies

    C_{B_n}(sigma)/<sigma> = B_(1,n-2).

The normal-boundary image is contained in C_{B_n}(sigma), since the normal
circle is central in the oriented complex line-bundle boundary.  It
contains sigma and surjects to the displayed quotient, so it equals the
full centralizer.  The node/cusp loops are represented by compact loops in
the smooth locus; the vanishing arcs ending at the singular values are
only used to identify their braid generators.  This is the precise
interpretation of the packet's uniform-radius sentence.

## REPLACEMENT ARGUMENT:

None is needed for the reviewed scope.  If the packet is made fully
literal, replace “all paths used above” in the uniform-radius sentence by
“the finitely many truncated based loops in the smooth normalization”; a
normal radius cannot be chosen at the singular endpoints themselves, but
this wording change does not alter the generated subgroup.

## CONDITIONAL SUFFIX THAT SURVIVES:

For one sufficiently small generic degree-raising perturbation of any
monic f_m in S_m, m>=5, the smooth-curve normal peripheral root image is
the full half-twist centralizer, independently of root injectivity and of
the old peripheral subgroup.  The relative E6/node/cusp/infinity charts
and horizontal-field transport of C/79--82 then propagate this equality
along S_(m+1), up to the ordinary simultaneous root-frame conjugacy.
The packet's separate degree-five root seed is not used for this peripheral
claim.

## UNNECESSARY DEPENDENCIES:

No abstract complement presentation, root-map injectivity, numerical
continuation, Fable path-tree assignment, Euler identity, or downstream
retained-label/source theorem is used here.  The checker verifies finite
identities only.

## NON-CLAIMS:

This report does not certify the local specialization kernel, the
root-injectivity induction, the nonemptiness/path-connectedness proof for
S_n, the seed root isomorphism, or any affine-open Euler/source conclusion.
It does not cover higher flexes, multiple E6 points, or other singular
strata.

## REOPENING CONDITION:

Reopen if the cited transport is unavailable, if D cannot be chosen away
from 0, if a perturbation introduces a branch/cusp on the D boundary, if
the lift graph is not embedded, or if the normal-boundary map fails to
surject onto the mixed quotient.  Under the stated S-open and FRZ inputs,
none of these failures occurs.
