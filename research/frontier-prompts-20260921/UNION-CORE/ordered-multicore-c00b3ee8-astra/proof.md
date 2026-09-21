# Ordered multicore generation for arbitrarily many tied-infinity components

21 September 2026. AUTHOR-PROOF; independent reconstruction pending.
Owner: UNION-CORE/ordered-multicore-c00b3ee8-astra only.
Initial main: c00b3ee87ca731c3283ab6dac544fc3e75a7a97d.

## EXACT TARGET

Fix integers h>=2 and r>k>=1 with gcd(r,k)=1, put alpha=k/r, and choose
pairwise distinct NONNEGATIVE REAL numbers a_1<...<a_h. In one actual
target coordinate system (u,v), let

    C_i: (u,v)=(a_i+t^r, t^k*(t^r+(1+alpha)*a_i)),
    D=union_i C_i.                                             (1)

Theorem A. There are explicitly specified connectors for the full local
complement groups K_i at z_i=(a_i,0) such that

    <K_1,...,K_h> = pi_1(C^2 minus D).                          (2)

Consequently (1) cannot be the COMPLETE reduced nonproper divisor of any
actual polynomial plane Keller map F=(P,Q) of original field degree mu>1.
The theorem is uniform in h,r,k and the displayed real parameters, with
no degree cutoff or generic-contact assumption. It includes all affine
complex images and common polynomial target shears described in section 7.
It does not claim that arbitrary complex centres can be made nonnegative
real. Nor does it produce (1) for arbitrary complete nonproper divisors.

The hr projection punctures are NOT the original Keller degree mu. The
source is never changed or replaced by a topological realization. All
source counts use C/287--288 on the original complete divisor and actual
finite normalizer, including every unselected singularity and infinity.

## FIRST UNSUPPORTED BRIDGE

The new bridge is ordered, ordinary subgroup acquisition through actual
node crossings and isolated component collapses. Keeping only puncture
labels would not prove it. Sections 3--5 keep the geometric meridian stems:
node commutators remove the exact Artin conjugations; a collapse changes
outer stems only by words in the newly acquired local group. The latter
claim requires the displayed disk and common-section connector, not an
arbitrary pure braid. These are mandatory independent-review obligations.

## 1. Exact normalization, local points, and infinity

The reduced equation of C_i is

    v^r=f_i(u),     f_i(u)=(u-a_i)^k*(u+alpha*a_i)^r.            (3)

The parameter is integral by t^r=u-a_i. In the function field,
t^k=v/(u+alpha*a_i); Bezout exponents for r,k recover t. This proves
finite birational normalization A1, not a change of source coordinates.
Irreducibility also follows from the coprime local binomial at (a_i,0).
If a_i=0, that binomial is v^r=u^(r+k), still irreducible.

For a_i>0 the selected point is a unibranch germ of type (r,k); it is
smooth when k=1. At (-alpha*a_i,0) there is an ordinary r-fold point:
the r branches v=zeta*(u-a_i)^(k/r)*(u+alpha*a_i) have distinct nonzero
slopes. There are no other intrinsic singularities, since away from these
values the r roots in (3) are distinct smooth graphs. For a_i=0 there is
just the unibranch (r,r+k) point. Each selected z_i lies on C_i alone:
all other nonnegative centres give f_j(a_i)!=0. Distinct components follow.

For matching infinity roots and a_i>0, or a_i=0 by the same expansion,

    v_i,zeta = zeta^k*u^(1+alpha)
      *[1-alpha*(1+alpha)*a_i^2/(2*u^2)+O(u^(-3))].             (4)

The linear term cancels. Thus the nonnegative Puiseux polynomial part is
zeta^k*u^(1+alpha), IDENTICAL for different components with matched roots.
For distinct nonnegative centres, the first difference has exponent
alpha-1<0 and nonzero coefficient. This is outside the distinct-polynomial-
parts assumption of contact-transport-b6921e3d-astra/02. No deformation of
this infinity contact is made here.

For two distinct positive centres, the older rational-ray sufficient
criterion also fails on the selected cores: both exceptional exponents
are k, the two distinct linear multiplier factors have reduced degree 1,
and that criterion would require k>r. It is not claimed that failure of
that sufficient criterion is itself an obstruction to generation.

## 2. Complete classification of events on the positive u-axis

For u>0 away from the centres put

    A_i(u)=|u-a_i|^alpha*(u+alpha*a_i)>0.                       (5)

These are the radii of the component root polygons. Treating a as a real
variable, logarithmic differentiation gives

    d_a log A = -alpha*(1+alpha)*a/[(u-a)*(u+alpha*a)].         (6)

For 0<=a<u the radius is strictly decreasing in a (the derivative at a=0
can vanish but the function is strictly decreasing on each nontrivial
interval). For a>u it is strictly increasing. Therefore roots from centres
on the same side of u have different radii and cannot collide.

When k is odd, f_i(u) is positive for a_i<u and negative for a_i>u.
The two root sets lie respectively on the rays 2*pi*j/r and (2*j+1)*pi/r.
These sets of rays are disjoint. There are NO mutual intersections above
the positive axis in this case.

When k is even, all roots lie on the rays 2*pi*j/r. A collision can occur
only for a_i<u<a_j. On that interval,

    d_u log(A_i/A_j)
      =alpha*(a_j-a_i)*[1/((u-a_i)*(a_j-u))
                        +1/((u+alpha*a_i)*(u+alpha*a_j))]>0.  (7)

The ratio increases from zero to infinity. Each positive pair therefore
has exactly one crossing value between its centres; a pair involving the
zero centre is covered by the same endpoint limits. Each crossing gives
r distinct ordinary nodes, since the radial derivatives are unequal and
v!=0. No target point at a crossing is triple: at most one centre on each
side of u can have a given radius by (6). Several pairs may have the same
u-value, but their nodes then have different v-values and disjoint small
neighborhoods. These simultaneous events must not be silently separated
by changing the polynomial curve.

The remaining exceptional values on this axis are precisely the centres,
where all r punctures of ONE component collapse to zero. No other component
has a puncture at zero there. All ordinary r-fold intrinsic points with
positive centre lie on the NEGATIVE axis and remain unselected. A crossing
value of other components may coincide with a_i; the associated nodes have
nonzero v and are disjoint from the collapse at (a_i,0).

## 3. Based meridian combs and the two permitted local changes

At a regular positive u, the punctures occupy finitely many rays from
v=0, with a strict radial order on each ray. Choose disjoint narrow angular
sectors about these rays and a small empty central disk. Along each ray
use a thin comb: a stem from 0, detours on a fixed side of each nearer
puncture, and small positive circles about the punctures. Split common
edges slightly within the sector to obtain an embedded cut tree. These
hr meridians form a free basis of the punctured vertical-line group.

Moving positive u through an interval without an event moves each puncture
radially without changing its ray or order. The entire comb then moves by
a literal homotopy of loops, based along (u,0). This statement retains the
stems, rather than identifying bases by the enclosed labels.

Node rule. Bypass a positive crossing value by a sufficiently small upper
semicircle in the u-plane. In each small fiber disk containing a colliding
pair, the local motion is one half twist, with either Artin convention

    (a,b) -> (a*b*a^(-1),a)

or its inverse. The based local ordinary-node relation is [a,b]=1 in the
FULL complement group. Hence, after matching the travelling component
labels, both meridian images are unchanged: the displayed conjugation is
actually killed, not forgotten. Other stems can be chosen outside that
disk and are unchanged. Several nodes over the same u-value give disjoint
fiber disks and commuting supported half twists, so the rule applies to
all of them at once. All local relations use the same exterior stems as
the comb. No source hypothesis is needed for this ordinary-node rule.

Collapse rule. Near a_i take a small ball U_i about z_i, disjoint from the
other components. At u just before a_i, all component-i punctures, their
small loops and 0 lie in a disk Delta contained in that ball. All other
punctures lie outside Delta. Let tau_i be the section connector from the
fixed global base to this local basepoint; K_i is the image of the FULL
local group pi_1(U_i minus D), based by tau_i. In particular it contains
the entire punctured-Delta group.

Bypass a_i by a still smaller upper semicircle. Throughout this bypass
all component-i punctures remain in U_i near zero; the others stay outside
Delta after a small trivialization. If other components have nodes over
this SAME u-value, put them in disjoint small fiber disks outside Delta.
None involves component i, whose punctures all tend to zero. The bypass
is the product of the central collapse motion and these disjoint node
motions. Apply the node rule in the outer disks; in G those label-matched
meridian images are unchanged. After these explicit corrections, the
remaining exterior trajectories extend over the small u-disk without a
collision and are trivialized relative to the inner fiber boundary. The
component-i rotation, including
all of its k/r winding (or (r+k)/r when a_i=0), is confined to Delta and
is NOT replaced by a permutation of labels.

Compare the transported comb with a comb just after the bypass. For an
outer puncture the exterior stem can be kept the same; only its portion
from 0 to the inner boundary may differ. Two such portions differ by a
based word w in pi_1(Delta minus the component-i punctures). Therefore its
new meridian is w*m*w^(-1) relative to the transported one, with w in K_i.
The whole section path during this comparison lies inside U_i, so these
words belong to the SAME already based K_i. The component-i meridians are
in K_i on both sides. Consequently adjoining K_i preserves membership of
all previously acquired meridians, even if the new comb changes them.

This last rule does not assert that any disk enclosing the same labels is
isotopic. It constructs a specific relative inner disk, keeps the exterior
stems fixed, and identifies the correction words inside that disk. General
mixed pure-braid corrections need not lie in K_i and are not permitted.

## 4. One path and induction; no independent rewhiskering

Choose a regular u_0>0 below the first positive centre and take b=(u_0,0).
If a_1=0, choose u_0 so small that the component-1 punctured inner disk is
already in a ball U_1; take its connector at this initial fiber and acquire
K_1 first. Otherwise the initial acquired subgroup is trivial.

Follow the positive axis to a value above every centre, replacing each
event by the small upper semicircle specified in section 3. There are
finitely many events by section 2. The section (u,0) along the resulting
path stays in the complement. For each centre, tau_i is exactly the prefix
of this section path up to its pre-collapse local basepoint. These are the
connectors defining (2); there is no subsequent individual conjugation.

Induction invariant, with all current fiber groups identified in G by the
section prefix: every current comb meridian belonging to a component whose
centre has been passed belongs to H=<the already selected K_i>.

It holds initially, including the optional zero centre. Between events it
is preserved by the radial homotopy. At a node it is preserved by the
actual commutator/Artin rule. For a simultaneous node/collapse value first
apply that rule in the disjoint nonzero-v disks, and then the central
collapse rule; no collision value is split by deforming D. At a collapse,
the newly selected K_i contains
all its own meridians, and every change to an older acquired meridian is
conjugation by a word in K_i. Thus the invariant holds with H enlarged by
K_i. This is ordinary subgroup induction, not normal-closure induction.

After the last centre, H contains EVERY meridian of the final fiber.
It remains to check that the complete fiber group surjects onto G.

## 5. Full-divisor monic fiber surjectivity

The reduced equation product_i(v^r-f_i(u)) is monic in v. Away from its
finite discriminant set the complement is a punctured-line bundle. There
is a continuous section over the whole u-plane: choose a positive real v
larger than 2 plus the sum of absolute values of the nonleading coefficients
of that monic polynomial. The elementary root bound keeps it off D.

Over the punctured base, fiber loops and section lifts of base loops
generate the group. On restoring the exceptional fibers, the section
loops contract. Any loop in the full complement can first be perturbed
off these finitely many fibers (real codimension two), so inclusion of
the restricted complement is pi_1-surjective. Hence one regular complete
fiber group surjects onto G. No generic-at-infinity assumption is used;
monicity prevents finite-base escape. Section 4 proves (2).

## 6. Original-source contradiction and exact cost

Now suppose D is the COMPLETE reduced nonproper divisor of an actual
Keller source of original field degree mu>1. Use its actual finite
normalizer and the full original-source prerequisites of C/287--288.
For a finite S containing every singular point and all z_i, retain

    e_i=mu-d_i>0,
    Delta_y=mu-sum_i b_(i,y)*e_i-n_y>=0,
    sum_i e_i+sum_(y in S)Delta_y=mu-1.                        (8)

Use tau_i to transport BOTH K_i and the actual source-point sheet set A_i
over z_i. Then K_i fixes A_i pointwise. Since z_i has exactly one analytic
branch, belonging to C_i alone,

    |Omega minus A_i|=e_i+Delta_(z_i),
    sum_i |Omega minus A_i|<=mu-1.                             (9)

Thus intersection A_i is nonempty. By (2) its sheet is fixed by the whole
original transitive image, a contradiction. Every component appears once
in this sum. Nodes used only as RELATIONS do not add selected source sets
or incur extra component charges. This is also why the argument introduces
no artificial reserve when all original defects vanish.

## 7. Exact scope, affine transport, and falsification controls

Common target automorphisms

    (u,v) -> (A+lambda*u, eta*v+B(A+lambda*u)),
    lambda*eta!=0, B in C[U],

are allowed, with inverse u=(U-A)/lambda, v=(V-B(U))/eta. Applying this
same map to D and the original source preserves the Keller condition and
field degree. It gives complex affine/shear copies, not arbitrary complex
independent centres. There is no claimed realification of a general input.

For r>=3 the ordinary r-fold intrinsic points are explicitly multibranch.
When k is even, there are r positive-axis mutual nodes for every pair, so
h>=3 includes contact cycles. Other finite contacts and infinity remain in
the complete divisor regardless of whether the chosen path visits them.

Required controls: erase [a,b]=1 at a node and the Artin conjugation need
not disappear; replace the collapse correction by an arbitrary mixed pure
braid and it need not lie in K_i; independently rewhisker two S3 generators
and generation can fail. Drop positivity and (6)--(7) no longer describe
the complete event list (an intrinsic r-fold point may lie on the path).
Do not identify a multibranch r-fold point with the selected unibranch
point. Replacing mu-1 by mu destroys the fixed-sheet argument.

FIRST STILL-OPEN IMPLICATION: arbitrary actual source divisors need not
admit (1), and arbitrary complex centre data need not admit this ordered
path. No universal acquisition/no-stalling theorem is claimed. The
ramification-core adapter can be used separately on an active subunion
only at its own AUTHOR-PROOF status; it is not an input to Theorem A.

## Provenance and independent-review contract

C/287 proof blob 0cdd83ccdd375743d361b5ec4d14ff4182b9513d and C/288 review
blob db6f86eafde5aef79f1e3ad05f3a415339578f3e are the logical source inputs.
Their prerequisites include C/31, C/126 and the C/201--202 actual plane
normalizer/full-boundary construction. The prior radial-corridor proof
blob 043b81491d58442880b367bb230e4f586e029fef is credited for its two-core
star method, not consumed as an independent review. The C/305 Artin control
is preserved. This packet uses neither rejected AB4 endpoint identification
nor the unreviewed marked-cover contact deformation.

The new theorem is AUTHOR-PROOF. An independent reader must reconstruct
both relative meridian rules, their common connectors, simultaneous nodes,
the zero-centre case, the ordinary induction and (8)--(9). Exact checkers
verify algebra and scoped controls, not topology or full source coverage.
No independent review, repository gate, Lean proof, or novelty certification
is claimed. No authoritative PLAN/proof-graph status is changed here.
