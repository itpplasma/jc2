# Arbitrary mutual contacts have nonpositive source Euler correction

21 September 2026. DISCOVER / AUTHOR PROOF; fresh independent review needed.
Scratch only, no repository edit or Git operation. Source files are frozen
by SHA-256 in section 7. This extends the C149/C150 source consumer at
EXPLICIT actual-core hypotheses; it does not construct cores in a degenerate
geometric configuration.

## 1. Result and relation to existing T123 work

Let D=D_1 union ... union D_h be a reduced union of distinct ordinary
graph-dual components of degrees n_i>=4. Allow arbitrary mutual contacts:
tangencies of any order, triple or higher points, and intersections at
ordinary intrinsic cusps or nodes of the components. Assume the actual
finite-normalization/retained-label source interface of C31, the boundary
interface reviewed in C126, and the actual jointly generating marked
own-centralizer braid cores specified below. Then a connected source of
degree mu>1 satisfies

    chi(X)<=0.                                          (T)

In particular it cannot be a plane Keller source. Intersection multiplicity
never enters the correction. Analytic branches and distinct GLOBAL
components must still be counted separately.

The local smooth-branch cancellation is already an AUTHOR statement in
T123/higher-singularities/01 sections 4--6. This packet reconstructs the
needed consequence from reviewed C126 sections 1--3, and supplies the new
composition with C149's component-core contributions. In particular it
does not promote the unreviewed remainder of T123 by citation.

At a mutual point p incident with k_p distinct global components, the exact
correction relative to the individual core ledgers is

    C_p=mu*(k_p-1)+n_p-sum_(i:p in D_i) t_(i,p)
       =-sum_(missing y over p) a_y <=0.                (1)

Here n_p is the ACTUAL source fibre cardinality, while t_(i,p) is a
component test count defined in section 2. At a collision of intrinsic
singularities it must NOT be called an actual fibre count for D_i.
If all analytic branches through p are smooth, then C_p=0.

## 2. Exact core and local-path hypotheses

Use G=pi_1(C2 minus D), its transitive action on Omega, and genuine
subgroups B^(i)~=B_(n_i) which jointly generate G. Each has the C149
ordinary literal meridian marking and its full own half-twist centralizer
inside the ACTUAL peripheral group. Thus its retained family R_(i,s) is
well-defined and equivariant for every core half twist s.

Require the following local marking at every intrinsic cusp/node, including
one lying on other components. After ONE common connector to a small local
ball at p, the relevant core meridians are represented by actual local
meridians of D_i, and their retained sets are transported by actual paths
inside that local complement. For a cusp use its two transverse-slice
meridians, both belonging to its ONE analytic branch; for a node use its
TWO analytic branches. Their pairs are simultaneously conjugate in B^(i)
to adjacent/disjoint standard pairs, respectively.

For each i with p in D_i define the following actual-label TEST SET:

    D_i smooth at p:   A_(i,p)=R_(i,p),
    D_i nodal at p:    A_(i,p)=R_(i,p,1) intersect R_(i,p,2),
    D_i cuspidal at p: A_(i,p)=R_(i,p,s) intersect R_(i,p,t).
    t_(i,p)=|A_(i,p)|.                                 (2)

In the smooth case t_(i,p)=d_i, the generic retained degree. In the nodal
case the two labels are analytic branch labels. In the cusp case they are
two slice views of ONE branch, not two branches for an inclusion-exclusion
formula. The local common-frame condition above is what lets C126's orbit
statement act on these tests.

If no other component passes through an intrinsic cusp or node, reviewed
C31/C67/C84--85 identify t_(i,p) with n_p. At a mutual point no such
identification is assumed. In particular this proof does not apply the
source Euler theorem to a fictitious source covering only one component.

The geometric adapter here is stronger than an abstract B_n isomorphism
or a tuple-root peripheral IMAGE. Existence of these actual marked cores
at arbitrary degenerate contacts is a separate geometric question.

## 3. Orbit proof of the local sign

Let beta_1,...,beta_b be the ANALYTIC target branches at p. The actual
local group L_p acts on Omega; its orbits O_y correspond to points y of
the normal finite source Y above p, as reviewed in C126.

If y belongs to X, etaleness gives a retained singleton. Every local
branch test and every A_(i,p) retains this singleton.

If y is missing, C126 supplies exactly one missing analytic source branch.
Its finite image is one target analytic branch beta_j(y), belonging to one
global component D_o(y). For every other target branch beta_l,

    R_l intersect O_y=O_y,                              (3)

and its branch-normal subgroup acts trivially on O_y. This is the full
reviewed retained-label statement, not an inference from commuting images.

In particular, if i!=o(y), EVERY test in (2) retains the whole O_y. For
a cusp this includes both slice views: their actual local connector paths
act in L_p and preserve O_y, so transporting a full-orbit retained set
leaves it full. The same reasoning handles both branches of a nodal D_i.
Consequently

    |A_(i,p) intersect O_y|=|O_y| for i!=o(y),
    a_y:=|A_(o(y),p) intersect O_y|>=0.                 (4)

The numerical term mu*(k_p-1) in (1) decomposes as
sum_y (k_p-1)|O_y|. A retained singleton contributes
(k_p-1)+1-k_p=0. A missing orbit contributes

    (k_p-1)|O_y|-[(k_p-1)|O_y|+a_y]=-a_y.

Summing proves the exact formula (1). It requires no mutual transversality,
no distinct tangents, no local braid presentation, no guessed branch
independence and no normal generation for the global source stabilizer.

## 4. Smooth-branch contacts cancel exactly

Suppose beta_j(y), the branch owning a missing orbit O_y, is smooth. By
C126 all other branch-normal subgroups act trivially on O_y. Filling
the other branches gives the local group quotient

    L_p / <<meridians of beta_l, l!=j(y)>>
         ~=pi_1(B minus beta_j(y))~=Z.                  (5)

For completeness, the filling kernel is exactly that normal closure:
loops in the filled complement can be perturbed off the additional curves;
a nullhomotopy disc can be made transverse to their smooth loci and avoid
their finitely many singular/intersection points. Removing small discs
around its intersection points expresses its original boundary as a
product of conjugate branch meridians. Thus (5) does not assume a product
local group. The complement of one smooth local branch has cyclic group.

The action on O_y is transitive, so its cyclic meridian acts as one cycle.
If |O_y|>1, it has no fixed sheet and hence no retained sheet. If |O_y|=1,
the normal local degree-one section is missing along this branch, so its
unique sheet fails the branch test. In both cases

    R_j(y) intersect O_y=empty.                         (6)

If the owning component is smooth, A_(o(y),p) is this retained test. If
it has an intrinsic node, A_(o(y),p) is contained in this test. Thus a_y=0
whenever the owning analytic branch is smooth. The possible negative
corrections in (1) are therefore supported only on missing germs owned
by intrinsically cuspidal branches of the ordinary components.

In particular C_p=0 for arbitrary contacts among smooth branches, even
if they are tangent to arbitrarily high order or form a triple/higher
point; this also covers smooth branches arising from intrinsic nodes.
It is enough for (T) to retain C_p<=0 at cuspidal collisions.

## 5. Exact global ledger and the core intersection bound

Let P be the finite set of mutual points, and I_i the intrinsic singular
set of D_i. Put r_i=n_i-1, v_i=binom(r_i-1,2) and beta_i=(r_i-1)^2.
Define the component CORE contribution using (2):

    E_i=mu*v_i+(1-beta_i)*d_i+sum_(p in I_i) t_(i,p).    (7)

This is numerical bookkeeping from the actual core test sets. Even when
p is shared with other components, pair conjugacy and equivariance give
the same standard adjacent/nonadjacent intersection counts as in C149.
Thus, for an Artin chain of r_i retained tests and its missing-test count
s_i(x), the reviewed double-counting identity remains

    E_i=sum_(x in Omega) Q(s_i(x)),
    Q(s)=(s-1)(s-2)/2.                                 (8)

Each D_i has an intrinsic ordinary node since n_i>=4. Its two analytic
branch retained complements are disjoint by C126, WHETHER OR NOT other
components pass through the same point. The assumed actual core paths and
equivariance transport this to every nonadjacent standard pair. Hence
s_i(x)<=2, and exactly as in reviewed C149/C150,

    E_i=|T_i|,  T_i=intersection_a R_(i,a)
              subset Fix(B^(i)).                       (9)

Here beta_i counts distinct normalization points over intrinsic component
singularities: a cusp contributes one and a node two. A singular point
of the whole union is not a new normalization point if it is already
counted in I_i.

The union Euler correction instead uses k_p, the number of DISTINCT GLOBAL
components through p. Identifying these components at p subtracts k_p-1
from their sum of Euler characteristics, regardless of contact order or
the number of branches inside any one component. Thus

    chi(C2 minus D)=1-h+sum_i v_i+sum_(p in P)(k_p-1).

Let J_i count mutual points where D_i itself is smooth. Its smooth stratum
in the full union has Euler characteristic 1-beta_i-J_i. At a point of
I_i outside P, C31 gives n_p=t_(i,p). Substituting into the ACTUAL full
source Euler identity and collecting terms now gives exactly

    chi(X)=-mu*(h-1)+sum_i E_i+sum_(p in P) C_p
          =-mu*(h-1)+sum_i |T_i|-sum_(p in P)sum_(y missing) a_y.
                                                            (10)

Every term is evaluated on Omega; nothing has descended to a root or block
quotient. Since the B^(i) jointly generate G, a sheet in all T_i would be
globally fixed. Transitivity with mu>1 excludes that, so

    sum_i |T_i|<=mu*(h-1).

Equation (10) and a_y>=0 prove chi(X)<=0, which is (T).

## 6. Exact limits and useful checks

The smooth-contact correction uses k_p=b_p only when each incident global
component is smooth there. At a node of D_1 also lying on smooth D_2,
k_p=2 but b_p=3. Equation (1) is then

    C_p=mu+n_p-t_(1,p)-d_2;

using 2mu in place of mu would double-count the intrinsic node already
included in E_1. The orbit proof gives zero because all three analytic
branches are smooth. This is the required normalization-point distinction.

As a consistency check, a retained singleton contributes zero for every
k_p, tangency order and intrinsic branch count. A missing orbit of size m
owned by one smooth branch contributes zero as well: its owner test is
empty and the other k_p-1 component tests each contribute m. These are
checks of the orbit formula, not claimed Keller sources or finite-action
counterexamples.

If local pair tests on a cusp-owned orbit generate its full filled-cusp
monodromy image, then their common retained intersection is also empty:
they would otherwise fix a sheet of a nontrivial transitive orbit; a missing
singleton fails the retained test. Under that ADDITIONAL local generation
property, a_y=0 there too. The nonpositive theorem deliberately needs only
the actual local-path hypothesis in section 2, not this strengthening.

The first unresolved geometry is precisely production of the jointly
generating actual cores, full own-centralizer retention, and common local
branch/slice paths in the given degenerate union. C149's separated-polydisc
construction does not by itself provide them at a tangency or cusp collision.
No constant-topology transport through a singularity-changing parameter is
inferred here. Fable retains that geometry classification; T123 retains
the general end/boundary programme.

## 7. Frozen evidence and handoff

All hashes are SHA-256 of the files read; no new Git revision is claimed.

* C31 local source-Euler/normalization:
  `426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`.
* C126 reviewed branch separation, §§1--3 only:
  `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`.
* C149 generating-core Euler author packet:
  `d73aec3eb5138982cdca2934442c853ad80f43d585187e1c8068d7424d142f11`.
* C150 independent review of its §§1--4:
  `0f42687df1efa07c1705980e68e056628e3ff957bb527b5e136ffd97e3ea8779`.
* T123/higher-singularities/01, source of the previously author-level
  arbitrary-contact branch budget reconstructed here:
  `2a871f323347a6389a026b7ae11ee23964342f169a0ed5a40394cc0d89a15a87`.

MODE / RESULT: DISCOVER; exact nonpositive mutual correction (1) and
conditional extension of C149 to arbitrary mutual contacts of ordinary
components. Smooth-branch tangencies and multiple points cancel exactly.
Novelty is unresolved; the local branch budget originates in T123.

FIRST GAP: no gap in the stated source consumer is claimed; fresh review
must reconstruct the common-frame orbit argument and the k_p-versus-b_p
ledger. Actual marked-core existence at degenerate intersections remains
the explicit external premise, not a theorem of this packet.

NON-CLAIMS: no product group, factorization, source Euler descent, C4
descent, geometry classification, unreviewed T123 promotion, numerical
enumeration, topological-cover source realization or unrestricted JC2
conclusion. No computation, repository gate or Lean check was run.

NEXT DISTINCT ACTION: independently review this frozen source consumer;
pass its exact local-path contract to the existing geometry lane.
