# Nonabelian marked-cover transport for complex tied-infinity unions

21 September 2026. AUTHOR-PROOF; independent reconstruction pending.
Owner: UNION-CORE/marked-orevkov-c00b3ee8-astra. Initial research main:
`f08caaf84a996abe37684d92c5462ccab5109f7c`; first import on main:
`be4b467ac2b306ebf8298b0215f4f0d16516d208`.
This continuation does not change the frozen Orevkov proof or another author's files.

## Exact conclusion and delta

Fix h>=2, coprime integers r>k>=1, and alpha=k/r. Let a_1,...,a_h be
complex numbers with pairwise distinct squares. Zero is allowed, at most once.
In ONE target frame let D be the reduced union of the actual curves

    C_i: (x,y)=(a_i+t^r, t^k(t^r+(1+alpha)a_i)).                (1)

**Theorem.** D cannot be the COMPLETE reduced nonproper divisor of an actual
polynomial Keller map F:A2->A2 of original field degree mu>1.
No inequality relating h,k,r, no real-centre hypothesis, and no generic finite
contact hypothesis is imposed. Every intrinsic and mutual finite singularity
of this complete D remains part of the source data. The hr projection
punctures are NOT the source field degree mu.

The real-centre endpoint is the independently reviewed ordered-multicore
Theorem A. The new implication transports the original nonabelian local
orbit covers to that endpoint, through finite contact changes and with
negative-power infinity separation. In particular this includes k>1, where
local cusp actions need not factor through the Orevkov quotient. It removes
the immersion requirement of the earlier k=1 appendix, not the requirement
that a divisor belong to (1). Opposite nonzero centres, and arbitrary
polynomial curves outside this family, are not covered by this proof.

The proof needs no new polynomial Keller source after deformation. It carries
one finite covering with its original sheet carrier and derived retained
sets; the original source supplies the ledger only once. The new topological
transport is AUTHOR-PROOF, even though its real endpoint has a separate review.

## 1. Original-source data used, and nothing inferred from a model

Use C/201--202 for the actual finite normalizer pi:Y->A2, the specified open
X=A2, its no-isolated-omission property, connected covering outside the
complete D, and full source-plane boundary. Use C/126 with all those
hypotheses. Its local orbit statement says that every missing normal-fibre
point has one distinguished ANALYTIC target branch beta; all other branch
meridians and their normal closures act trivially on that invariant orbit.
Original source points give retained singleton orbits. Slice punctures of a
singular analytic branch are not different analytic branches here.

On the original carrier Omega, |Omega|=mu, C/287--288 gives

    e_i=mu-d_i>0,
    Delta_p=mu-sum_i b_(i,p)e_i-n_p>=0,
    sum_i e_i+sum_p Delta_p=mu-1.                              (2)

The b_(i,p) count analytic branches, not their multiplicities. For each local
missing orbit O assigned to beta, mark the meridian cycles retained or missing
as specified by the actual source. Retained cycles have length one. Put

    m_O=number of sheets in the marked missing cycles,
    d_O=number of sheets in the marked retained cycles.

Then m_O>0, |O|=m_O+d_O, and

    sum_(O assigned to beta) m_O=e_(component of beta),
    Delta_p=sum_(missing O at p) d_O.                          (3)

The first equation counts actual generic missing sheets over the selected
branch. The second follows by partitioning Omega into retained singleton
orbits and the other local orbits: in the latter, the intersection of all
retained branch tests is exactly the d_O-sheet retained part of the one
distinguished branch. A meridian-fixed cycle inside a nonsingleton orbit is
therefore NOT counted as an original source point. Missing one-cycles stay
marked missing. These distinctions will be preserved, not assumed away.

## 2. A relative local transport lemma

Let B be a closed small ball about one finite singular point of a reduced
curve D_0, transverse to its boundary. Suppose a small deformation D_s has
the following properties in B:

(a) Each original analytic branch beta continues to one normalized branch
disk beta_s. Its embedded singular germ is unchanged up to an ambient
isotopy of the one-branch pair; it has at most its continuing intrinsic
singular point in B. A branch smooth at the original point remains smooth.
(b) The labelled links on the boundary have a common isotopy c_s beginning
at the identity; outside these balls the curve moves by a proper isotopy.
(c) On each local covering orbit the initial action is either a retained
singleton or factors through one distinguished branch as in C/126.

**Lemma.** There is a finite marked covering of B\D_s whose boundary covering
is identified with the original one via c_s. Each original non-singleton
orbit piece remains connected. The sum of its local defects, defined by
(3), is unchanged. No abelianness of a singular branch action is required.

First, inclusion B\D_0 -> B\beta is pi1-surjective, with kernel the normal
closure of meridians of the other branches. General position perturbs paths
away from those curves. Perturb a disk homotopy relative to its boundary,
avoid the isolated singular loci, and excise small disks at its transverse
intersections with the other smooth branches. This proves the kernel claim.
Consequently (c) gives a connected covering of B\beta for each assigned
orbit, with the original meridian-cycle marking.

Here is the required RELATIVE boundary matching. Choose a one-branch ambient
isotopy f_s of B taking beta to beta_s. Both f_s on the boundary and c_s
carry the labelled beta link to the same moving link. Their difference
q_s=(f_s|boundary)^(-1)c_s is a CONTINUOUS PATH of diffeomorphisms preserving
the initial beta link, with q_0=id. It is not an arbitrary endpoint mapping
class. In a product collar of that link, extend q_s by
(q_(eta(v)*s),v), where the smooth cutoff eta is one at the outer boundary
and zero at the inner boundary. This is a collar diffeomorphism, preserves
the branch collar, is identity inside, and agrees with q_s outside. Composing
f_s with this extension makes its boundary restriction exactly c_s.
Collars may first be straightened by the transverse product structure.

Transport the connected one-branch cover by this corrected f_s, then pull it
back along B\D_s -> B\beta_s. The same general-position proof makes this
inclusion pi1-surjective. Its action on the old orbit is still transitive,
so this covering piece remains connected. Its boundary restriction is the
old piece transported by the SPECIFIED c_s. Take the disjoint union of all
these pieces and the continuing retained identity sheets. This constructs
the asserted covering, not merely a list of conjugate subgroup images.

At the continuing singular point of beta_s, its entire single-branch group,
transitive orbit and meridian-cycle marking are unchanged. Thus its d_O
contribution in (3) is unchanged there. At any other point beta_s is smooth.
The restricted cover then decomposes into the cyclic meridian orbits; a
retained cycle is a singleton fixed by the whole local image and gives no
extra defect. A missing cycle, including a missing singleton, stays missing
and also gives no retained defect. Other analytic branches are inert on this
piece. Contacts of several pieces therefore add their separate contributions,
without creating another defect. Summing proves

    sum_(p in B for D_s) Delta_(p,s) = Delta_(p,0).            (4)

This argument includes cusp/cusp, cusp/smooth, and higher multibranch contacts.
It does not smooth a singular beta into new cusps or silently assert that
such a change would conserve (4). Conditions (a)--(c) are essential.

## 3. Global covering and ledger transport

Apply the local lemma in disjoint balls containing every initial singular
point. On the exterior use the proper ambient isotopy in (b). The transported
exterior covering and the newly constructed ball coverings have IDENTIFIED
restrictions on their common collars. Glue along those specified covering
isomorphisms. Fix the exterior basepoint and its fibre identification once.
All representations continue to act on the original Omega.

Connectivity is preserved. Form the incidence graph whose vertices are
connected exterior covering pieces and the connected original ball-orbit
pieces, and whose edges are connected covering pieces on the common collars.
The exterior and collar coverings do not change; the local lemma preserves
connectivity and attachments of each ball-orbit piece. The graph is unchanged
and connected, since the original global covering was connected. Thus the
glued covering is connected and its global action remains transitive.

The retained/missing labels glue for the same reason: on each overlap they
were transported from the SAME original marked tube, not chosen afresh.
Local restrictions still have retained singleton orbits and distinguished-
branch pieces. We use this construction ONCE, to leave the initial contact
stratum. It does not assert that an arbitrary reverse collision admits
extension. The later path in Section 5 is an ordinary ambient isotopy.
For every new finite point define

    A_(p,s)=Fix(local image) intersect
            intersection_(analytic branches beta) R_(beta,s).

These are DERIVED finite sets, not asserted fibres of a polynomial source.
Equations (3)--(4) give, at every stage,

    |Omega\A_(p,s)| = sum_i b_(i,p,s)e_i+Delta_(p,s),
    Delta_(p,s)>=0,
    sum_i e_i+sum_p Delta_(p,s)=mu-1.                         (5)

The final equality is transported from (2), not obtained by assigning plane
Euler characteristic to a new source. Generic missing degrees e_i and the
lengths and markings of all normal meridian cycles are unchanged. Every
connector bases its local group and its A-set together. All further use of
(5) is purely finite-set algebra; algebraization of the deformed covering is
unnecessary.

## 4. The exact family and its proper negative-tail motion

For (1) the reduced equation is

    y^r=(x-a)^k(x+alpha*a)^r.                                (6)

The parameter is integral by t^r=x-a. In the function field t^k=y/(x+alpha*a),
and gcd(r,k)=1 recovers t. This proves finite birational normalization A1.
For a!=0 the only intrinsic singular points are (a,0), unibranch of type
(r,k), and (-alpha*a,0), with r distinct smooth branches. The first is smooth
for k=1. For a=0 there is just the unibranch (r,r+k) germ. Distinct squared
centres give distinct equations, as also follows from (7) below.

All nonzero members are individually affine equivalent. Along a parameter
interval choose lambda=a(s)/a(0) and a continuous eta with
eta^r=lambda^(r+k). The invertible map (x,y)->(lambda*x,eta*y) takes the old
component to the new one. This is used only to transport its individual
analytic branch pair; it is NOT asserted to be a common target change of F.
It fixes the intrinsic germ types, including all r branches at the ordinary
multiple point. A zero-centre component will remain stationary.

On the tails choose the r branches, with zeta^r=1,

    y_(a,zeta)=zeta*(x-a)^alpha*(x+alpha*a)
      =zeta*x^(1+alpha)*(1-alpha*(1+alpha)*a^2/(2*x^2)
                          +O(x^-3)).                        (7)

Their nonnegative polynomial parts coincide for different a with the same
zeta. The first difference is a NONZERO negative-power term proportional to
(a_i^2-a_j^2)*x^(alpha-1). Along a compact path avoiding these equalities,
matching-root separations are at least c|x|^(alpha-1) for sufficiently large
|x|, uniformly in the path. Nonmatching roots have much larger separation,
of order |x|^(alpha+1). Laurent remainders and their derivatives are uniform
by the convergent binomial series, with bounded a(s).

The exact parameter derivative is

    partial_a y_(a,zeta)
      =-zeta*alpha*(1+alpha)*a*(x-a)^(alpha-1).                (8)

Thus the velocities along a smooth compact path are O(|x|^(alpha-1)), the
SAME scale as the smallest separations. Around each root take a disjoint
fibre disk of radius epsilon|x|^(alpha-1), and multiply its root velocity
by a smooth radial cutoff supported there and equal to one at that root.
Sum these vertical vector fields, with horizontal component zero. Going
around infinity permutes the roots, so the sum is globally defined. Its
norm is bounded, and the vertical derivatives are bounded because velocity
and disk radius have the same scale. It has complete flows on the compact
time interval and tracks each actual root. Taper at a finite inner boundary.
This is a proper tail isotopy, despite root distances tending to zero.
It preserves the actual negative-power contact, not just puncture labels.

On bounded x, monicity of p_a=t^r+a bounds all parameters and then all y.
Consequently every singular point and changing contact stays in a fixed
compact region. No finite contact enters from infinity along this path.

## 5. One outward splitting, then an explicitly equisingular path

Fix which centre, if any, is zero. For the remaining labelled centres the
allowed parameter space V is the complement of the hyperplanes

    a_i=0, a_i-a_j=0, a_i+a_j=0.                             (9)

It is path connected. It is NOT enough to join two points by an arbitrary
path and invoke Section 2 in both directions: an action on the separated
configuration has not been shown to extend across every reverse collision.
Here we prove and use a smaller open set U with an ordinary ambient isotopy.

Remove first the hyperplanes a_i=-alpha*a_j and -alpha*a_i=a_j for nonzero
centres. On the resulting open W, no component passes through an intrinsic
singularity of another. The optional zero component has no such collision,
since f_a(0)!=0 for a!=0. Thus a mutual intersection has y!=0.

For a pair put g_ij(x)=f_(a_i)(x)-f_(a_j)(x), with f_a from (6). Its degree is
r+k-2, and its leading coefficient is

    -k*(1+alpha)*(a_i^2-a_j^2)/2,

a unit on V. After division by this coefficient its root scheme is finite
over V. On the locus g_ij=0 in W all f values and all x-a, x+alpha*a are
nonzero. At a nonzero varied centre a the derivative is

    partial_a f_a = -k*(1+alpha)*a*f_a/((x-a)*(x+alpha*a)),   (11)

which is nonzero there. Hence the universal pair incidence is reduced;
in characteristic zero its generic polynomial in x is squarefree. More
explicitly a repeated factor of g over the parameter fraction field would
also divide every parameter derivative, contradicting (11) after clearing
parameter denominators. The finite root scheme therefore has a proper closed
branch locus in W. Removing it makes every pair intersection transverse:
at y!=0 both curve equations have the same nonzero y derivative, and their
x derivatives differ by the nonzero g'_ij.

For three distinct components, the equations g_ij=g_il=0 have independent
parameter derivatives in a_j and a_l, after choosing i to be the optional
zero centre if it occurs. Both derivatives are nonzero by (11). Thus their
incidence has dimension at most dim(V)-1. It is finite over its image in V,
because it is a closed part of a pair root scheme. Its image is closed and
proper. Remove these finitely many triple-incidence images as well. This
constructs a nonempty Zariski open U in V on which every mutual intersection
is a transverse double point, disjoint from all intrinsic singularities.
All individual intrinsic germs remain the specified fixed types.

The complement of a proper complex algebraic subset of affine space is path
connected: a complex line through two allowed points cannot be contained in
the bad set; on a generic pair of such lines its intersection with the bad
set is finite, and small detours give a path. The same applies to U with
one coordinate fixed at zero. Moreover U meets the open region of distinct
positive real centres (and the optional zero), since a nonzero complex
polynomial cannot vanish on an open real box. Thus there is a positive-real
endpoint a'' in U where the reviewed ordered theorem applies.

Now start with the GIVEN a in V, not assumed to lie in U. Choose a' in U
sufficiently close to a. At a, take disjoint balls about all finite singular
points, transverse boundaries, and normalization disks for all their analytic
branches. Individual affine component motions give the one-branch isotopies
in Section 2. To keep each ball fixed, correct the motion in its transverse
boundary collar by a vector field tangent to the branch collar whose normal
boundary velocity cancels the moving boundary; transversality supplies that
field. Leave the intrinsic germ unchanged and extend the correction smoothly.
For small parameter change no branch enters or leaves a ball. Singular
branches retain their intrinsic germ and smooth disks remain smooth. On the
compact exterior the embedded disjoint smooth strata have tubular isotopy;
Section 4 supplies the proper tail. Sections 2--3 therefore transport the
original marked covering from a to a' in this ONE outward step.

Join a' to a'' by a piecewise smooth compact path entirely in U. Here the
WHOLE curve has an ordinary proper ambient isotopy, constructed as follows.
Near each intrinsic point, use its explicit component affine trivialization;
no other component meets it. Near a mutual node use the two transverse curve
equations as local coordinates. Their independent gradients solve for a
smooth ambient velocity carrying both branches and the moving intersection.
On a remaining smooth stratum solve its single normal-velocity equation.
Patch these fields by a partition of unity: the required tangency equations
are linear in the velocity, so they remain satisfied on the curve. Near the
singular germs the prescribed smooth fields are retained. On the tails use
Section 4 and match in a compact collar. All velocities are bounded outside
a compact region and smooth inside it, so the flows exist for the compact
path interval. Finitely many parameter neighborhoods suffice. No projection-
critical-value separation is needed; two distinct nodes may share an x-value.

Transport the ENTIRE covering and its markings by this proper isotopy from
a' to a''. Connectivity, local orbit types and the ledger (5) are unchanged.
There is no second singular splitting and no unsupported reverse-wall step.
This treats every initial finite collision permitted by V without asserting
a global isotopy through that collision. The arguments using finite schemes,
nonzero derivatives and compact paths are universal in r,k,h and the stated
complex parameters, not consequences of a bounded enumeration.

## 6. Reviewed endpoint and source contradiction

At the nonnegative real endpoint the ordered-multicore Theorem A supplies
actual full local groups K_i at (a_i,0) which ordinarily generate the affine
complement. Its connectors are the prefixes of its explicit single section
path. It handles either parity of k, simultaneous nodes, and the optional
zero centre. Use its REVIEWED REPAIRED simultaneous-event version: at a
central collapse with exterior nodes at the same base value, choose disjoint
central and nonzero node disks. Apply the actual outer node relations and
then the central correction; no critical value is split by perturbation. We use ONLY its geometric generation; its original-source
hypothesis need not hold for the transported model covering.

At this endpoint every selected point has exactly one analytic branch of
its own component and none of another. Use those SAME connectors for the
transported A_i of Section 3. Then each K_i fixes A_i pointwise and (5) gives

    sum_i |Omega\A_i|
       =sum_i e_i+sum_i Delta_(a_i,0) <= mu-1.                (10)

Thus their intersection is nonempty. The generated action fixes a sheet,
contradicting its preserved transitivity when mu>1. This proves the theorem.
All original mutual and intrinsic multibranch events were carried by the
local orbit construction; none was omitted from (5). Each component is
selected once. In particular no fictitious repetition credit is introduced
in the zero-defect case.

For completeness, original mu=1 identifies the finite normalizer with the
normal target plane. C/201--202 makes the original F an open immersion with
no isolated omissions. An omitted curve H=0 would make H(P,Q) a nonzero
constant, impossible by dominance unless H is constant. Therefore F is an
isomorphism. Its inverse coordinate polynomials A,B satisfy separately
A(P,Q)=x and B(P,Q)=y. Pull back P(A,B)-U and Q(A,B)-V by the injective target
inclusion; both vanish, so P(A,B)=U and Q(A,B)=V separately. This suffix is
for sources satisfying the theorem's divisor hypothesis, not unrestricted JC2.

## 7. Controls and first uncovered implication

Nonabelian positive control: (u,w)->(u,w^3+u*w) has local degree three and
cusp discriminant 4U^3+27V^2=0. Its critical prime u+3w^2=0 has index two;
the local image S3 has a transposition meridian with one fixed sheet but no
whole-group fixed sheet. This contributes m_O=2,d_O=1, not zero defect.
The exact pullback is (u+3w^2)^2(4u+3w^2). Transporting its cusp by an
ambient isotopy preserves the whole S3 orbit and this phantom retained
contribution. It is a local control, not a global Keller map.

Negative control: two smooth tangent branches y=0 and y=x^3 permit meridians
(12),(23) satisfying (ab)^3=(ba)^3. Their nonabelian S3 action cannot survive
with the same marking after generic splitting into three nodes: the
2-puncture local van Kampen relation becomes [a,b]=1. It fails the
one-distinguished-branch property. Thus neither arbitrary boundary actions
nor LCP alone justify the new nonabelian transport lemma.

The condition a_i^2!=a_j^2 cannot simply be dropped from the infinity proof.
At opposite nonzero centres the x^(alpha-1) separation cancels and the next
coefficient is proportional to a_i^3-a_j^3. Moving off that wall changes the
contact order. For r=2,k=1 the difference of the two polynomials f_a-f_-a is
constant: that particular disjoint pair is covered elsewhere, not evidence
that the present tail construction crosses the wall. The remaining opposite-
centre cases require their own argument.

Other controls: missing one-cycles must not be marked retained; fixed
meridian cycles in a singular orbit must not be called source points; changing
connectors separately can destroy generation; mu rather than mu-1 in (10)
allows a fixed-point-free transitive action. Parameter paths are not common
polynomial automorphisms of the original source.

FIRST OPEN IMPLICATION: an arbitrary complete intersecting nongraph divisor
need not admit (1), and general tied-infinity configurations need not admit
this fixed-germ proper path to an endpoint with a proved core. No universal
branch-equisingular deformation or source classification is established.

## Frozen dependencies and fresh-review request

C/126 blob ee7313cd1d7a4da094d91d0278128519ec0edad7; C/202 blob
e6c763738a67c59bb47d75887cf32fa24b9e2dea; C/287 blob
0cdd83ccdd375743d361b5ec4d14ff4182b9513d; C/288 blob
db6f86eafde5aef79f1e3ad05f3a415339578f3e, at their recorded actual-source
scopes. Ordered endpoint: CURRENT proof blob
048c86f7b7196b25f718fccb3124a71c8f361ac6 and its review-addendum.md blob
126956a0d2e579f014bd6969de6742b528d1c1f9, independently reconstructed in
UNION-CORE/review-ordered-addendum-f08caaf8/review.md, blob
7917b500a52379456504430ad2f0caa77f43a82f, Sections A and its stated scope.
This review was read at 51b82ecfd4c577a14b622ad4ccfa2c08cd68f9e0.
The old proof blob 86d7694651d961b9034c60a689ea7a2d0659a20d and its
first review are NOT used alone for simultaneous outer-node/collapse events.
The source-capacity theorem in Section B of that review is separately valid
but is not a premise here; it covers complementary opposite-centre strata
under its own degree/component bounds.

The branchwise idea appeared at author scope in contact-transport-b6921e3d-
astra/02-marked-contact-transport.md for vertical translation with distinct
nonnegative parts. Sections 2--5 here supply the relative-path justification
and its fixed-germ, negative-tail complex application. No general new LCP
invariance theorem or novelty priority is claimed. The Orevkov quotient and
the unreviewed maximal-etale-enlargement theorem are NOT inputs.

Fresh review must reconstruct the path in the boundary stabilizer, collar
extension, orbit connectivity and actual gluing, retained-cycle marking,
defect conservation, shrinking-tail vector field, reduced finite incidence
and the one-way genericization/equisingular path,
and composition with the reviewed endpoint. The checker cannot certify these
geometric assertions. The author does not certify independent review,
a repository-wide gate, Lean, or full JC2 coverage.
