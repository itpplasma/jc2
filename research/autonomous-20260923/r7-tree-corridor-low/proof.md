# A rooted tree of attached collapse corridors

23 September 2026. AUTHOR-PROOF, awaiting independent review. Owner:
`r7_tree_corridor_low`. Base revision is recorded in `freeze.json`.

## Claim and the new geometric requirement

The reviewed two-component attached-collapse exclusion extends to any finite
rooted tree of active components, provided the collapse groups generate in
one specified frame and each edge uses its parent's actual normal tube.
The extra requirement is a coherent based system for the whole tree; the
abstract incidence graph being a tree does not supply that system.

This is a theorem about the actual finite normalizer of a plane Keller map.
It removes the two-active-component hypothesis of the reviewed theorem. It
does not assume smoothness of that normalizer or residue degree one. Its
consumer is the R7 cell with at least three active components. The decisive
checkpoint is that every repeated smooth parent factor belongs to an
already acquired based local image, before any support is counted.

## 1. Exact corridor-tree contract

Let `F:A2_C -> T=A2_C` be a polynomial Keller map of degree `mu>1`, with
actual finite normalizer `pi:Y->T`. Fill every index-one missing prime in
this same normalizer. The resulting open `U=Et(pi)` has `chi_c(U)=1+u`,
where `u>=0` is the number filled. Let the complete active branch support
be the union of distinct irreducible curves `B_0,...,B_(r-1)`, with `r>=1`.
Arbitrary inactive components of the complete nonproper divisor are
allowed; they do not belong to B. Use a target coordinate x for which B
has a reduced equation monic in y.

Give the indices a rooted tree with root 0, ordered so every parent
`p(i)` precedes its child i. Require distinct points `q_i` as follows.

* At q_0 the active support has exactly one analytic branch, from B_0.
* At q_i for i>0 it has exactly two analytic branches: one smooth branch
  from B_(p(i)), and one branch from B_i. No other normalization preimage
  or active component is incident there.

Choose small local neighborhoods V_i at q_i, basepoints b_i in their
complements, one regular reference vertical fibre with basepoint b, and
paths `tau_i:b -> b_i` in `T minus B`. Every local image below uses THESE
paths. The two remaining conditions are geometric, not conclusions about
unbased conjugacy classes.

**Parent-tube compatibility.** For each i>0 there is a path alpha_i inside
`V_(p(i)) minus B` from b_(p(i)) to a point on a positive normal circle
of its OWN branch B_(p(i)). From there a path eta_i runs in an oriented
normal-circle tube of the smooth locus of B_(p(i)), avoiding every other
active branch, to b_i near q_i. Require the path identity, up to homotopy
with fixed endpoints,

    tau_i = tau_(p(i)) * alpha_i * eta_i.                (1)

The terminal normal circle is a meridian of the smooth parent branch in
V_i. The starting circle may approach q_(p(i)) through its own branch;
that branch need not be smooth at q_(p(i)) itself.

**Whole-cluster generation in this frame.** In the reference fibre choose
pairwise disjoint closed Jordan disks D_i containing exactly all punctures
from B_i. Based stems give disk subgroups L_i which jointly generate the
whole punctured-fibre group. For each i, the disk, all its punctures, and
its stem have a continuous collision-free transport into V_i, with the
disk and stem contained in V_i near the end. Its tracked basepoint path
is `c_i * tau_i`. Here c_0 is constant, and for i>0, c_i is a concatenation
of already specified based loops in the earlier V_j, j<i: concretely
products of `tau_j * ell * tau_j^(-1)` with ell inside V_j minus B.
All disks and stems in each such transport avoid other punctures.

The option c_i permits a stem to pass through the previously acquired
local region; it is not permission to conjugate by an arbitrary global
loop. The strict moving-disk contract with every c_i constant is a
special case. It is enough to specify transports over compact intervals
with their final disks and stems shrinking into q_i.

**Theorem.** No actual plane Keller pair of degree greater than one has
this corridor-tree contract.

## 2. Generation and induction, with no change of frame

Let K_i be the image of the whole local complement group of V_i in
`G=pi_1(T minus B,b)` using tau_i. Moving the specified boundaries,
punctures, stem and basepoint gives fibre isotopy, so the last contract
condition gives

    L_i subset c_i K_i c_i^(-1).

By definition c_i belongs to `<K_j:j<i>`. Consequently all L_i belong to
`<K_0,...,K_(r-1)>`. The monic affine Zariski--van Kampen surjection of
the regular punctured vertical fibre onto G gives

    G = <K_0,...,K_(r-1)>.                              (2)

One can obtain that surjection by removing the exceptional x-values,
using the punctured-line bundle there, and choosing a section above all
of C_x with y larger than a monic root bound. Restoring exceptional fibres
kills the section lifts of the base loops. The reasoning is the same
reviewed monic argument as in the two-component theorem and C/305.

Now pass to the finite monodromy representation on the SAME generic
sheet set Omega of cardinality mu. Its global image is transitive.
Write w_i for the support size of a generic B_i meridian. The reviewed
saturated multi-active identity and branch-factor decomposition give

    sum_i w_i + sum_(q,beta) delta_(q,beta) = mu-1-u,     (3)

with every delta nonnegative. A branch factor at (q,beta from B_i) has
support w_i+delta_(q,beta). Distinct branch factors in one local finite
image have disjoint supports and generate their product. This is an
actual finite-image statement from disjoint, analytically unibranch
missing primes; it is not a product presentation of a link group.

At q_0 put J_0=K_0. At q_i, i>0, let J_i be the child branch factor. The
parent is smooth there, so its factor is the cyclic group generated by
its actual meridian sigma_(p(i),i), and its defect is zero. Thus

    K_i = <sigma_(p(i),i)> x J_i,
    |supp J_i| = w_i + delta_(q_i,B_i).                 (4)

Equation (1) identifies sigma_(p(i),i) with the parent meridian based
inside V_(p(i)) and then transported by tau_(p(i)). Hence

    sigma_(p(i),i) belongs to K_(p(i)).                 (5)

This is where a bare incidence tree would be insufficient. We use a
specific normal-circle path, not just conjugacy of meridians in G.

Inductively set H_i=<K_0,...,K_i>. Equations (4)--(5) give

    H_i = <J_0,...,J_i>.

Indeed, the repeated parent factor in K_i is already in H_(i-1), while
J_i is a subgroup of K_i. Combining with (2), the J_i generate the full
transitive image. Every generic component cost is now charged exactly
once. Since the selected q_i are distinct, their selected defects form
a subset of the nonnegative terms in (3), and the support union bound is

    |intersection_i Fix(J_i)|
      >= mu - sum_i(w_i+delta_(q_i,B_i))
      = 1+u + sum_(unselected branches) delta_(q,beta)
      >= 1+u.                                         (6)

The transitive image on mu>1 sheets cannot fix any sheet. This proves
the theorem. Inactive decorations have already been included through U
and u; none is silently deleted from the source Euler characteristic.

The normal-tube lift uses the same finite normalizer throughout. A
singleton local orbit extends to an etale point of Y; along a compact
smooth parent arc the local inverse charts transport its sheet label
consistently. No separate alignment of retained sets follows generation.

## 3. An explicit three-component star

The following exact polynomial target curves verify that the geometry
with r=3 is nonempty. They are not asserted to be a Keller branch locus.
Fix a real number `0<epsilon<=1/16` and take

    B_0: t -> (t^2, t^3),
    B_1: s -> (1+s^2, 1+epsilon*s^3),
    B_2: v -> (-1+v^2, -i+i*epsilon*v^3).              (7)

Their finite birational parametrizations have implicit monic equations

    f_0 = y^2-x^3,
    f_1 = (y-1)^2-epsilon^2*(x-1)^3,
    f_2 = (y+i)^2+epsilon^2*(x+1)^3.                   (8)

Finiteness follows from the quadratic x-coordinates; birationality from
gcd(2,3)=1. Set q_0=(0,0), q_1=(1,1), q_2=(-1,-i), with both children
parented by B_0. At q_0 only B_0 occurs. At q_1, B_0 is smooth with its
unique parameter t=1, and B_1 has its unique cusp parameter s=0; B_2 is
absent. At q_2, B_0 is smooth with unique t=i, B_2 has its cusp v=0,
and B_1 is absent. Each attachment has intersection multiplicity two.

Here are disks and connectors proving the contract, rather than merely
the incidence conditions. For `0<r<1` put

    a=r^(3/2), R=epsilon*(1-r)^(3/2),
    g=1-a-R,
    h=min(a/100,g/100,1/100).

We have g>0: `r^(3/2)+(1-r)^(3/2)<1` and epsilon<=1.
For the positive x interval x=r, the root punctures are +/-a. Take its
whole-cluster disk to be a thin capsule around [-a,a] of radius h. The
B_1 disk has center 1 and radius R+h. The B_2 disk has center -i and
radius `epsilon*(1+r)^(3/2)+h < 1/4`. The root basepoint is a+h, a point
of its positive normal circle, and the B_1 stem is the real segment
from a+h to 1-R-h. These disks are disjoint: the stem gap is g-2h>0,
the third disk stays more than 3/4 from the real axis, and the two child
centers have distance sqrt(2). The root capsule width is at most 1/100.
All punctures of each component lie in the interior of its assigned disk.
As r->0 the root capsule shrinks to q_0. As r->1 the B_1 disk, its stem
and the root basepoint shrink to q_1. The basepoint is in the actual
B_0 normal tube: its radius h is less than the distance to any other
puncture. This supplies the first child corridor.

For the negative interval x=-r, use the rotated root capsule around
[-ia,ia], root basepoint -i(a+h), the B_2 disk of center -i and radius
R+h, and the straight negative-imaginary stem. The unused B_1 disk has
center 1 and radius `epsilon*(1+r)^(3/2)+h<1/4`. The same inequalities
supply the second child corridor and its shrink at q_2. The distinguished
root on this interval is t=i*sqrt(r), hence y=-i*a, as required.

To place these two corridors in ONE frame, choose a sufficiently small
`0<d<1/16` and use the regular reference fibre x=d. Its root capsule is
inside a small central y-disk E, while both child clusters have disjoint
disks of radius 1/8 about 1 and -i. Select a reference meridian system
from that root capsule to the two child disks, with outer tails toward
1 and -i. All ambiguity of the stems inside E is a word in the root
disk group; the region E minus the two root punctures retracts onto that
disk with an annular collar. Consequently this is a generating system
for the entire reference punctured fibre.

Connect x=d to x=-d along `x=d*exp(i*theta)`, 0<=theta<=pi.
The root punctures follow `+/-d^(3/2)*exp(3*i*theta/2)`, entirely inside
E. The distinguished positive root ends at -i*d^(3/2), the basepoint
required by the negative corridor. Each child cluster stays in its
fixed radius-1/8 disk, since

    epsilon*|1+/-x|^(3/2) <= (1/16)*(17/16)^(3/2) < 1/8.

Isotopy of the root capsule is supported in E; isotopies of the child
punctures are supported inside their fixed disks. The outer stem tails
stay fixed. At the negative end, the transported B_2 stem and the
straight stem for the negative corridor differ only by a path inside
E minus the root punctures, plus a path in the unpunctured collar of
its own child disk. The latter can be chosen boundary-fixed. The former
is a word in the root disk group. It is therefore represented by a
based loop in V_0 once d and E are sufficiently small. This is precisely
the allowed correction c_2 in section 1; it is not a free conjugation
by the other child's group. The B_1 corridor needs no such correction.

The reference basepoint itself lies in V_0; take b_0=b and tau_0
constant. The reference root disk is already in V_0. Choose tau_1 through
the positive root tube; choose tau_2 first through the small semicircle
root tube and then the negative root tube. Their initial portions lie
in V_0. Thus both equations (1) hold with actual paths alpha_i in V_0,
and the preceding stem comparison proves the whole-cluster generation
condition in those same frames. Equivalently, the three transported
local groups generate because their child disk generators differ from
one common fibre basis only by conjugations in K_0.

This proves the corridor-tree contract for every epsilon in the stated
interval. It is not C/305's separated-collapse geometry: each child cusp
lies on the root component. A polynomial coordinate restricted to that
child normalization has derivative zero at its cusp. If it is a pure
power, its only critical point must be this cusp, so changing the
pure-power frame cannot separate that collapse from the root curve.
This particular witness is used to test the new tree-and-frame mechanism;
no claim is made that it avoids every other reviewed exclusion.

## 4. Checks, controls, and exact boundary

The independent oracle at epsilon=1/16 starts with the implicit equations
(8). It checks their discriminants, endpoint incidence and gradients,
intersection orders by local substitution, and pairwise resultants using
exact real-root counts on (-1,0) and (0,1). It also rejects an attachment
mutation. Those are finite algebraic geometry checks, not certification
of the moving stems, actual-source theorem, or Keller realizability.
The all-epsilon geometry and common-frame argument above are the proof.

The C/285 S3 control is respected: generation is not followed by an
independent conjugation to align fixed sheets. Equation (1) is part of
the generating frame, and each correction c_i is already in acquired
local images. C/305's pure-braid control lacks these connector identities.
A tree of abstract component incidences, without them, proves nothing
about (5). In particular, this theorem does not cover incidence-cycle
holonomy or arbitrary R7 active supports.

The dimension-two input remains the actual A1-normalized boundary-curve
Euler identity (3), local missing-prime branch assignment, and monic
punctured-line generation. The three-dimensional normalization control
has boundary surfaces and does not satisfy these inputs. A fold-cusp
finite-map control has chi_c(U)=0, so loses the positive fixed-sheet
margin. The map (x,y)->(x^2,y^2) has intersecting source ramification
primes and violates the branch-factor input. Neither supplies a contrary
example inside this theorem's actual plane-source hypotheses.

Only the controller may promote this result after a fresh independent
review. The two-component reviewed theorem is unchanged. General R7 and
unrestricted JC2 remain open.
