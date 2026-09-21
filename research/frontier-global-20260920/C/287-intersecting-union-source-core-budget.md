# Intersecting unions: actual local-core budget and immersed-component rigidity

21 September 2026. AUTHOR-PROOF; independent review required. Scratch only.
Source pin inspected: `jc2@5cfdd4bac3f196cd2f37980efc314c75f0bb8c9d`.
Consumer: the actual-source bridge in C/273, beyond nodal unions.

## 1. Result and boundary

There is a uniform source theorem and an all-parameter geometric producer,
but no universal generating-core producer is proved here. The consequences
for an actual plane Keller source are:

1. A point carrying at most one analytic branch from each global component
   has an actual source preimage, even at arbitrary tangencies, multiple
   contacts, or intrinsically singular branches.
2. The C/273 one-meridian-per-component obstruction holds for arbitrary
   finite singularities. More generally, a precise weighted inequality below
   consumes any finite collection of actual based local groups.
3. Over an immersed target component, every missing prime is smooth and
   maps isomorphically to the component normalization. If every component is
   immersed, the finite normalization is smooth and all its missing primes
   are disjoint affine lines. Arbitrary mutual contact does not change this.
4. Every complete union with a common simultaneous pure-power projection
   coordinate is excluded, even when the components have DIFFERENT values
   in the other coordinate over that fibre. See section 4.1.

The root-of-unity (3,5) pair still needs its actual based generation theorem.
These results do not infer generation from normal generation, from the
contact graph, or from individual component groups.

## 2. Source and exact inputs

Let F:A2->A2 be Keller, of generic degree mu>1, with COMPLETE reduced
nonproper divisor D=union_i C_i, i=1,...,h. Each C_i has normalization A1.
Use the actual finite normalization pi:Y->A2 and open source X=A2=Y\M.
All groups and retained sets are transported into one actual sheet carrier
Omega, of cardinality mu, by explicitly chosen complement paths.

The reviewed inputs are C31's local fixed-sheet formula and original-source
Euler stratification; C126's local-orbit assertion (L), including the
pairwise disjoint missing sets; and C201--202's actual normalization/source
interface. Put d_i=generic retained degree and e_i=mu-d_i. Each e_i is
strictly positive: a missing prime dominates every component of the COMPLETE
nonproper divisor, contributing positive generic finite degree there.

Choose finite S subset D containing all singular points and any selected
smooth core points. For y in S let b_(i,y) be the number of analytic C_i
branches, b_y=sum_i b_(i,y), and n_y=#F^(-1)(y). Set

    Delta_y = mu - sum_i b_(i,y)e_i - n_y.

C126 gives n_y <= |intersection_branches R_(y,j)|, and that intersection
has cardinality mu-sum_i b_(i,y)e_i. Therefore Delta_y>=0. C31's
stratification and normalization A1 give

    sum_i e_i + sum_(y in S) Delta_y = mu-1.                 (B)

This identity is already present at author scope in T123/higher-singularities/
01, section 6; it is not claimed as new here. It also follows directly from
the reviewed C262 calculation, without importing the later sections of that
author packet. Smooth added points have Delta=0 by C31.

## 3. Component-simple local saturation

Call y component-simple if b_(i,y)<=1 for every i. Intrinsic singularity of
the one branch, and arbitrary contact among different components, are allowed.
Solving (B) for the selected source count gives

    n_y = 1 + sum_(z in S, z!=y) Delta_z
              + sum_i (1-b_(i,y))e_i.                       (1)

At a component-simple point every term after 1 is nonnegative. Hence n_y>=1.
Indeed n_y>=1+sum_(i not incident at y)e_i. Each actual source point supplies
a sheet fixed by the entire local complement group, so its action is not
transitive on mu>1 sheets.

This extends C262 from a point with one TOTAL branch to a point with at most
one branch of EACH global component. It does not apply this lower bound to
an intrinsic self-node: there b_(i,y)=2 for its component.

The stronger nontransitivity statement for EVERY local action was already
proved at author scope in C/one-fibre-source-saturation-unions-20260921.md
section 2, committed at d3932487. It is not a new claim here and is not
needed below. Its multibranch argument need not give an actual source point;
the new component-simple formula (1) does.

## 4. The weighted local-core theorem

Select finitely many DISTINCT points T subset D, which can include smooth
points. Let K_y be their actual based local-group images in G=pi1(A2\D).
Let A_y subset Omega be the sheets of actual source points over y, transported
using the SAME connector as K_y. C31 gives |A_y|=n_y and K_y fixes A_y
pointwise. Put c_i=sum_(y in T)b_(i,y). Then

    sum_(y in T) |Omega\A_y|
      = sum_i c_i e_i + sum_(y in T) Delta_y.                 (2)

If these local images jointly generate the actual sheet action and

    sum_i (c_i-1)e_i <= sum_(y in S\T) Delta_y,              (3)

there is a contradiction. Indeed (B), (2), and (3) give total complement
size <=mu-1. The union bound makes intersection_(y in T) A_y nonempty.
Every selected local image fixes a sheet in that intersection, whereas their
generated action was transitive of degree mu>1.

Generation means subgroup generation of the ACTUAL permutation image;
normal generation is insufficient. Connectors may be chosen freely, but
the same choice must be used for local groups and retained/source sets.
No assertion of Euler descent to a quotient or block action is involved.

Two useful specializations are:

* If one generic smooth meridian per component generates the actual image,
  then c_i=1 and every selected Delta is zero. Inequality (3) is automatic.
  Thus C273 extends to arbitrary singularities and nonprimitive infinity.
* More generally, partition the components into groups, each represented by
  one actual local point having exactly one branch from each component in
  that group and no other branches. If those local images jointly generate,
  the same c_i=1 argument excludes the source. A local core may therefore
  absorb several components at one contact instead of insisting on separate
  cyclic generators.

For a proposed contact-tree core, c_i counts the actual repetitions of its
component at the chosen vertices. Formula (3) is the precise budget: repeated
component occurrences spend e_i, and unselected intrinsic branch defects
provide the only numerical slack. A contact tree without based generation
and retained transport does not satisfy the theorem merely by being a tree.

### 4.1. Actual producer: simultaneous pure-power coordinate unions

Suppose the COMPLETE D has finite birational parametrizations

    C_i: (p_i(t),q_i(t)),   p_i(t)=a+alpha_i(t-b_i)^(r_i),
    alpha_i!=0,            r_i>=1,               i=1,...,h,       (P)

in ONE common target coordinate pair, with a COMMON a. The q_i are arbitrary
polynomials subject only to the finite birational normalization condition;
no coprimality, node/cusp condition, real form, or restriction on finite
mutual contacts is imposed. Then D cannot be the complete nonproper divisor
of a Keller map of degree mu>1.

Proof. The projection to the first target coordinate is finite on D. Each
component has a monic reduced equation in the second coordinate, of degree
r_i, so their reduced product is monic. Put z_i=q_i(b_i), and let z range
over the DISTINCT values among the z_i. The fibre above a is supported at
the points y_z=(a,z). For a fixed component i, its normalization has exactly
one point above that fibre, namely b_i. Hence y_z has exactly one analytic
branch from each component with z_i=z, and no other branches. These points
partition the components in the sense of section 4.

Take pairwise disjoint small balls around the y_z. For a sufficiently small
regular epsilon, all r_i parameters solving p_i(t)=a+epsilon are near b_i,
and their q_i-values are near z_i. Thus ALL generic vertical punctures of
the union are contained in vertical subdisks of these balls. Choose stems
inside those disks and connecting paths in the same vertical complement
to one basepoint. Every generic-fibre meridian belongs to one of the based
local groups so obtained.

For this fixed monic polynomial, affine Zariski--van Kampen makes the generic
vertical-fibre group surject onto the full complement group. One direct
justification is to remove its finitely many critical base values, use the
punctured-fibre bundle, then restore each critical disk: a constant second
coordinate sufficiently large over that disk supplies a section contracting
the base loop, so no base generator is needed beyond fibre words. Polynomial
monicity prevents finite-base escape. Therefore the chosen local groups
jointly generate G, with the very connectors used for the retained sets.

Here c_i=1 for every i. Inequality (3) is automatic, so section 4 gives the
contradiction. This proves (P) in every covering degree. The argument also
allows several z_i to coincide; it does not require separate local balls
for distinct components meeting at the same y_z.

The earlier complete-union one-fibre packet requires all z_i to be equal.
The new case of differing z_i uses several actual local groups and the
Euler overlap budget; it does not incorrectly put them in one local ball.
For example, the two distinct cusp curves parametrized by (t^2,t^3) and
(t^2,t^3+1) satisfy (P), have distinct values over the common fibre, and
intersect at (x,y) with x^3=1/4,y=1/2. Their union is covered directly.
This example is only a scope illustration; the proof quantifies over all P.

## 5. Immersed components force residue degree one

Assume all finite analytic branches of C_i are smooth; C_i can have intrinsic
nodes/tacnodes, ordinary multiple points, or other contacts among its smooth
branches. Other global components may have singular branches.

Fix a missing normal-fibre point z whose unique missing prime maps to a
branch beta of C_i at y. C126 says that on the local orbit O_z the normal
closure of every other target branch meridian acts trivially. Filling those
other branches therefore makes this connected local cover factor through
the complement of beta alone. Van Kampen identifies that filling quotient;
beta is smooth, so the quotient group is Z.

A connected finite Z-cover is a cycle of some length e>=1. Its normal finite
extension over the ball is, in analytic coordinates, exactly

    (u,v) |-> (u^e,v),        beta={first target coordinate=0}. (4)

To justify using (4), this model realizes the same finite etale cover over
the complement of beta; uniqueness of integral normalization identifies
the two normal finite extensions. Filling the other branches has not
introduced ramification there: their inertia was trivial on O_z. The local
prime {u=0} is missing, including e=1. There is no retained prime over beta
in this local germ. Thus z and the missing prime are smooth, and restriction
of (4) to that prime is an isomorphism onto the smooth beta germ.

For a global missing prime M_j dominating C_i, every affine point is covered
by this argument. Hence M_j is a smooth curve, and its finite morphism to
C_i factors through C_i^nu=A1. The resulting map M_j->A1 is finite: its
coordinate ring is finite over C[C_i], and the same finite module generators
generate over the intermediate subring C[t]. It is locally an isomorphism
by (4), so is finite etale. A connected finite etale cover of complex A1 is
trivial (analytification is a finite topological cover of C). Therefore

    M_j ~= A1,           degree(M_j -> C_i^nu)=1.              (5)

If ALL components are immersed, Y is smooth everywhere: retained points
already are smooth, and every missing point is covered by (4). The missing
primes are disjoint by C126 and are the affine lines in (5). Their normal
ramification indices e_j may still exceed one. For J_i the primes mapping
to C_i,

    e_i=sum_(j in J_i)e_j,       sum_j e_j=mu-1.               (6)

The second equality uses Delta_y=0 when every distinguished branch is
smooth, proved by (4). This local zero-defect observation already appears
in the unreviewed T123 packet section 5; the new global strengthening here
is (4)--(6) and its exact application to arbitrary immersed components.

Related literature, not used as a premise: Borisov, “On the Stein
factorization of resolutions of Jacobian self-maps of P2”, Theorem 3.5,
gives degree-one/power-map alternatives for normalized dicritical maps.
The primary PDF was read at that theorem and the stated Stein hypotheses:
https://people.math.binghamton.edu/borisov/documents/papers/ampleramification.pdf
Novelty of the global consequence is unresolved; no new classical claim is
asserted.

## 6. What arbitrary smooth contact cannot contribute

An exact local normal-cover control is useful. For any k>=1 let the target
branches be beta_1={x=0}, beta_2={x-y^k=0}. Over a small ball take the disjoint
union of one identity cover and the two double covers

    (u,v) |-> (u^2,v),       (u,v) |-> (u^2+v^k,v).

Retain the identity copy completely and delete {u=0} in each double copy.
The resulting local source map is etale; the finite normalization has total
degree five. Each branch has retained degree three. Over the contact point
the source count is one and Delta=5-2-2-1=0, independently of k. Its branch
inertias are disjoint transpositions and it satisfies the local C126 tests.
This is a literal analytic local source model, NOT a connected global plane
Keller source. It proves that contact multiplicity alone cannot create an
extra positive local Euler defect for smooth branches.

For the actual root-of-unity (3,5) pair, the reviewed finite singularities
are all nodes. Thus Delta=0, d_1+d_2=mu+1, and every one of the five mutual
nodes has n_y=1. The immersed-component conclusion (5) also applies to every
missing prime of a hypothetical actual source. None of this determines the
six-strand connectors. The C278 S5 numerical control is compatible with
mu=5, two missing indices 2, and (6); it is still not an actual target
representation. It cannot certify or refute based two-meridian generation.

## 7. Exact unresolved implication

The desired universal source-to-core producer is still unproved. One must
construct actual local groups which jointly generate the sheet action AND
satisfy (3), or force new relations using the complete infinity/branch tree.
In the low-contact nodal case there is no Delta slack, so arbitrary repeated
components in a contact-tree core cannot be paid for by the Euler ledger.
This locates the obstacle in based global transport, including infinity.

No marked product, finite classification, universal nodal exclusion, universal
intersecting-union exclusion, or unconditional JC2 conclusion is claimed.

Frozen principal dependency hashes:

    C126 6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065
    C201 1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be
    C202 ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236
    C262 0b32b041313445d8b58aa712246340a92b8e6541f75ac563f74878654b0180fd
    C273 71726712defcafb938db166ea43ff788dcfccba7cfad8485ce40ba398cd7641f
