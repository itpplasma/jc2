# An orbit-index budget with a missing-prime rebate

21 September 2026. Author: GPT-6 Astra Pro, UNION-CORE lane.
**AUTHOR-PROOF; fresh independent review pending. Universal union exclusion OPEN.**
Initial source main: `41532917e118acf92b36458a76da0586e16f6b2e`.
Dependency refresh: `fa51a86f7c9ba8a3c564ae187a7512dd4e6ac45b`.

## 0. Claim and relationship to incoming work

This is a source-faithful replacement for the *fixed-sheet* budget, not a
claim that arbitrary local cores generate. We bound the NUMBER OF ORBITS of
the subgroup they really generate. Inertia indices, rather than missing-sheet
counts, price repeated branch meridians. The number of actual missing prime
divisors supplies a positive rebate. No torsion assertion about the canonical
class, coordinate-degree bound, or deformation across infinity is used.

C/287--288 gives the original full-local-group fixed-sheet budget;
C/284--285 and the forest packet reviewed by C/300 provide actual tube
connectors. Fable's concurrent
`research/final-assembly-20260921/02-multibranch-consumer.md` already prices
unaligned branches after partial forest alignment. That fixed-set extension
is NOT claimed here as new. Our replacement is the orbit-index identity in
section 3, the resulting different budget in section 5, and its explicitly
based common-fibre producer in section 7.

## 1. Exact actual source and reviewed premises

Let F=(P,Q):X=A2_C -> A2_C be polynomial with nonzero constant Jacobian, and
let mu=[C(x,y):C(P,Q)]>1. Let D=union_(i=1)^h C_i be its COMPLETE reduced
nonproper divisor, each actual normalization C_i^nu=A1. Write

    pi:Y -> A2,       X=Y minus M,       M=union_(j=1)^k M_j

for the actual finite normalization and its missing prime divisors. There
are no isolated omissions. The source plane provides the full SNC boundary
with connected rational-homology-sphere plumbing boundary (C/201--202).
The cover over V=A2 minus D has its ORIGINAL transitive action on Omega,
|Omega|=mu. Nothing below passes the Euler identity to a quotient action.

The reviewed C/126 input, from T123/higher-singularities/01 sections 1--3,
gives the following on this SAME source:

* Distinct missing primes do not meet at finite points; each M_j is
  analytically unibranch there, and M_j^nu=A1. Smoothness is not asserted.
* Over a small ball at y, monodromy orbits correspond to points of the normal
  fibre pi^(-1)(y). A retained point gives a singleton orbit. A missing point
  has a unique distinguished analytic target branch. Normal closures of
  meridians of every other target branch act trivially on that orbit.
  In particular different analytic branch-normal groups have disjoint moved
  supports. These are branches, NOT the several transverse-slice punctures
  associated with one singular branch.

For a finite S subset D containing all singular points and the other finitely
many exceptional values used below, put

    d_i = generic actual retained degree over C_i,
    e_i = mu-d_i > 0,
    b_(i,y) = number of analytic branches of C_i at y,
    n_y = #F^(-1)(y),
    Delta_y = mu-sum_i b_(i,y)e_i-n_y >= 0.

The reviewed C/287--288 original-source Euler ledger is

    sum_i e_i + sum_(y in S) Delta_y = mu-1.               (1.1)

S may be enlarged by smooth points of D, with zero Delta. Branch
multiplicities b_(i,y) remain literal throughout. In particular intrinsic
self-intersections are not made component-simple.

## 2. The residue-degree ledger of the actual missing primes

Let i(j) denote the target component dominated by M_j. Normalizing its finite
map gives a finite nonconstant morphism

    h_j : M_j^nu=A1 -> C_(i(j))^nu=A1.

Here is the finiteness argument without assuming M_j smooth. The composite
M_j^nu -> C_i is finite. The normalization parameter of C_i embeds into the
normal coordinate ring of M_j^nu because it is integral over C[C_i]. The
same finite module generators over C[C_i] also generate over the intermediate
ring C[C_i^nu]. Thus the factored map is finite. In coordinates h_j is a
polynomial; let f_j>=1 be its degree. Let a_j>=1 be the normal ramification
index of pi at the generic point of M_j. Define

    ell_i = sum_(j: i(j)=i) f_j,
    w_i = sum_(j: i(j)=i) (a_j-1)f_j = e_i-ell_i >= 0,
    ell = sum_i ell_i.

Indeed generic degree along C_i gives e_i=sum_(j: i(j)=i) a_j f_j.
The symbols a_j, f_j, w_i and mu have different meanings: normal index,
residue degree, permutation index, and original field degree, respectively.

Let m_y=#(M intersect pi^(-1)(y)), the number of actual missing POINTS.
Set

    eta_y = sum_i b_(i,y)ell_i - m_y.                       (2.1)

**Lemma 2.1 (residue ramification).** eta_y is nonnegative. If S also contains
the images in D of the critical values of all h_j, then

    sum_(y in S) eta_y = ell-k.                            (2.2)

Proof. The finite normalization M_j^nu -> M_j is bijective on complex points,
because every finite analytic germ of M_j is unibranch. Distinct M_j are
disjoint. A point of the normalized target component above y specifies one
of its analytic branches. Consequently

    m_y = sum_j sum_(t in (C_(i(j))^nu)^(-1)(y))
                        #h_j^(-1)(t).

For a polynomial h of degree f, f-#h^(-1)(t) equals the sum of (q-1) over
roots of h(z)-t with multiplicities q. Summing over all finite t counts the
zeros of h' with their multiplicities, so gives f-1, including f=1 where
both sides are zero. Apply this separately to every h_j. Grouping target
normalization points with the same image y changes no multiplicity. This
proves nonnegativity and (2.2). There is no assumed constancy of residue
degrees in a deformed family and no omitted ramification at infinity: the
finite polynomial derivative identity is the entire assertion. QED.

At singular M_j, the bijective normalization is used only to COUNT points;
we do not identify its local ring with a smooth local ring. Adding the
finitely many images needed for (2.2) to S is always permitted.

## 3. Exact local orbit-index excess

For a subgroup H of Sym(Omega), write o(H) for its number of orbits and
I(H)=mu-o(H). For a permutation sigma, I(sigma)=mu minus its number of
cycles, including singleton cycles.

A positive meridian at a smooth generic point of C_i has, for each missing
prime M_j above C_i, f_j cycles of length a_j, and d_i retained singleton
cycles. Missing degree-one cycles are still missing. It follows that

    I(sigma_i)=sum_(j: i(j)=i) f_j(a_j-1)=w_i.              (3.1)

Every positive smooth meridian of C_i is conjugate to this one by an actual
normal-tube path over the connected smooth locus of the TOTAL divisor.
Thus (3.1) applies to the meridians near any of its analytic branches at any
y, in every genuinely based local connector frame.

Fix such a frame at y. Let K_y be the actual full local complement image in
Sym(Omega). Choose one positive smooth meridian sigma_(y,beta) for EACH
analytic branch beta at y, by paths inside the same local ball. Put
A_y^0=<sigma_(y,beta): beta at y>. This notation is a GROUP, not C/287's set
of retained source sheets. By C/126 different chosen branch meridians have
disjoint moved supports; hence their nontrivial cycles do not interact and

    I(A_y^0)=sum_i b_(i,y)w_i.                              (3.2)

The full local orbits correspond to all normal fibre points, giving

    o(K_y)=n_y+m_y,
    I(K_y)=sum_i b_(i,y)e_i + Delta_y-m_y.

Subtract (3.2), using (2.1):

    I(K_y)-I(A_y^0)=Delta_y+eta_y.                          (3.3)

This is valid for arbitrary intrinsic branch singularities and contacts.
It does NOT identify the full local group with the subgroup generated by
one meridian per branch: the entire extra orbit-merging cost of passing to
the full local group is precisely the right side of (3.3).

## 4. Two elementary partition inequalities

**Lemma 4.1.** If H is generated by permutations sigma_1,...,sigma_N, then

    I(H) <= sum_l I(sigma_l).                              (4.1)

Proof. Start with the singleton partition of Omega. A cycle of length q
can join at most q currently distinct blocks, lowering their number by at
most q-1. Adding all cycles of sigma_l therefore lowers the number of
current orbits by at most I(sigma_l). Iterate. QED.

**Lemma 4.2 (relative orbit merging).** Suppose A is a subgroup of both H
and K. Then

    o(H)-o(<H,K>) <= o(A)-o(K)=I(K)-I(A).                  (4.2)

Proof. Each K-orbit is a union of, say, t of the A-orbits. Join these t
blocks using any abstract tree with t-1 edges. Since an A-orbit lies inside
an H-orbit, those edges join the H-orbits exactly as the K-orbit relation
requires, and reduce their number by at most t-1. Summing over K-orbits
proves the inequality. These abstract edges encode equivalence relations;
they are NOT asserted to be transpositions belonging to K. QED.

This proof is uniform in all finite degrees. The checker tests the partition
inequality and its implementation, not exhaustiveness of Keller sources.

## 5. Based local-core orbit budget

Choose any finite T subset S. Its incidence MULTIGRAPH Gamma has the global
component vertices i, the point vertices y in T, and one edge (i,y,beta)
for every analytic branch beta of C_i at y. Parallel edges are retained.
Choose a forest E of this multigraph. Write

    c_i=sum_(y in T)b_(i,y),
    v_i=#edges of E incident to i,
    u_i=c_i-v_i.

In particular E cannot include two parallel edges. We use v_i for an
incidence count so it cannot be confused with the normal indices a_j.

### 5.1 Actual connectors, including equality of meridians

The normal circle tube P_i over C_i minus Sing(D) is connected and oriented.
For each point y choose a small ball B_y and local basepoint b_y. For each
incidence choose a normal-circle point z_(i,y,beta) close to its branch and
a local path lambda_(i,y,beta): b_y -> z_(i,y,beta) in B_y minus D.

Root every nontrivial tree of E at a component vertex. Choose a tube reference
z_i and a path gamma_i from the global basepoint b to z_i for each root.
On a component-to-point edge, choose an actual tube path g from z_i to the
edge's normal-circle point and set tau_y=gamma_i*g*lambda^(-1). On a
point-to-component edge set z_i to its normal-circle point and
 gamma_i=tau_y*lambda. Continue outwards. Isolated point vertices get
arbitrary tau_y. No vertex is assigned twice because E is a forest.

This is the C/300 forest construction on selected branch incidences; other
branches at the same point impose no additional alignment. It works over
complex moduli with arbitrary contacts because the paths are in the given
smooth complement, not in a real wiring model or in a deformation.

The same paths identify the POSITIVE fibre meridians, not just retained
sets. Indeed the oriented normal circle bundle restricted to an interval
is trivial. Its fibre circles, with the moving basepoint on g, give an
annulus homotopy proving that transport conjugates one positive meridian
to the other. Equivalently the fibre orientation has trivial monodromy.
Thus every aligned occurrence on component i has the identical based
meridian sigma_i. Retained sets also transport by C/284--285, but no
independent rewhiskering is performed here.

Whisker K_y and every branch meridian by this SAME tau_y. Unaligned branch
meridians remain their actual conjugates in that frame; no equality to
sigma_i is assumed for them. All statements below are about these groups.

### 5.2 The orbit bound

**Theorem 5.1.** Put H_T=<K_y:y in T> in the original sheet action. With the
connectors just constructed,

 o(H_T) >= 1+k + sum_(z in S minus T)(Delta_z+eta_z)
                  +sum_(i:v_i=0)w_i -sum_i u_i w_i.        (5.1)

More generally (5.1) holds for ANY fixed connectors for which the stated
aligned meridian equalities have been independently certified. For E empty
it holds with arbitrary connectors, with no changes to their generating
properties.

Proof. The subgroup H^0 generated by all the chosen branch meridians is
generated by at most one sigma_i for every i with v_i>0 and one additional
actual branch meridian for every unaligned incidence. Lemma 4.1 gives

    I(H^0) <= sum_(i:v_i>0)w_i + sum_i u_i w_i.

H^0 contains A_y^0 for every y. Adjoin the full local groups K_y in any
order. The current group always contains A_y^0, so Lemma 4.2 and (3.3)
bound its additional orbit-index cost by Delta_y+eta_y. Hence

    o(H_T) >= mu-sum_(i:v_i>0)w_i-sum_i u_i w_i
                         -sum_(y in T)(Delta_y+eta_y).

Finally (1.1), e_i=w_i+ell_i, and (2.2) give the exact constant

    mu-sum_i w_i-sum_(y in S)(Delta_y+eta_y)=1+k.           (5.2)

Substitution proves (5.1). QED.

A sufficient contradiction to transitivity in degree mu>1 is therefore

 sum_i u_i w_i -sum_(i:v_i=0)w_i
       <= k-1 + sum_(z in S minus T)(Delta_z+eta_z).        (5.3)

The integer k-1, not k, is essential: nontransitivity requires at least two
orbits. There need not be a common fixed sheet. This is a different consumer
from C/287 or the concurrent aligned fixed-set theorem.

### 5.3 Optimal cost within the forest mechanism

Give each edge (i,y,beta) weight w_i>=0. Any alignment forest can be extended
to a spanning forest. Adding an edge on a previously unrepresented component
changes the left side of (5.3) by zero; adding one on an already represented
component decreases it by w_i. Thus a minimum occurs on a spanning forest.
For such a forest F every component with c_i>0 is represented, so the cost is

    tau_w(Gamma) - sum_(i:c_i=0)w_i,
    tau_w(Gamma)= min_F sum_(edge alpha not in F) w_(i(alpha)). (5.4)

It is computed exactly by a maximum-weight spanning forest: total edge weight
minus retained forest weight. Descending-weight Kruskal is optimal. To see
this, if its next connecting edge is absent from an optimal spanning forest,
add it to create a cycle and remove an edge on that cycle crossing the two
current Kruskal components. Such an edge has no greater weight; exchanging
preserves spanning and cannot lower total weight. Induction proves the
claim, including equal or zero weights and disconnected graphs.

If Gamma_s replaces each nonempty parallel-edge class by one edge, then

 tau_w(Gamma)=sum_(i,y) max(b_(i,y)-1,0)w_i +tau_w(Gamma_s). (5.5)

A forest uses at most one edge per class, all those edges having the same
weight; forest choices then correspond exactly to forests of Gamma_s.
Thus (5.5) records intrinsic multibranch cost separately from contact-cycle
cost. This is an optimum ONLY within this forest alignment mechanism;
it is not a theorem that every optimal geometric core has such a forest.
Nor does changing connectors to an optimal forest preserve a previously
proved generation statement.

## 6. Immersed specialization and a decisive control

If every finite analytic branch of every C_i is smooth, the repaired local
cyclic-extension result (C/291--292 and immersed-source-extension/C/299)
gives f_j=1 and Delta_y=eta_y=0. Put k_i=# {j:i(j)=i}. Then

    w_i=e_i-k_i,       sum_i k_i=k,
    mu=1+sum_j a_j.

A spanning-forest core covering all components is obstructed whenever its
sum of unaligned w_i costs is at most k-1. Thus the lack of fixed-set Delta
slack does NOT forbid all repeated appearances: the orbit argument has a
different, source-derived allowance. No positive Delta is assigned to
smooth contact of any order.

Here is an exact control demonstrating the gain. On five sheets take two
component meridians per local point:

    K_0=<(12),(34)>,       K_1=<(12),(35)>.

Both local missing-set pairs have size two and are disjoint, with source-set
labels A_0={5}, A_1={4}, so there is NO common fixed sheet. Use e_1=e_2=2,
f_1=f_2=1, a_1=a_2=2, k=2, w_1=w_2=1 and zero defects. The three aligned
incidences form a spanning tree of the four-cycle: component 1 is identical
at both points, component 2 has one unaligned occurrence. The generated
group has exactly the two orbits {1,2} and {3,4,5}, attaining (5.1).
The original repeated-sheet cost is 2>0; the new orbit cost is 1=k-1.

This is a finite permutation/label control, NOT a Keller realization. Its
purpose is to distinguish the two correct inequalities. Changing the second
pair to (23),(45) gives transitive S5 as in the older C/300 control, but
DESTROYS the aligned meridian equality. With no alignment the cost is 2=k,
and (5.1) gives only one orbit, correctly allowing transitivity. Dropping
the connector condition or replacing k-1 by k would fail this test.

## 7. An actual common-fibre generating producer

The following application supplies generation, rather than assuming it.
Choose ONE polynomial target coordinate pair (u,v) such that projection to u
is finite on the complete D. Equivalently the reduced equation of D is monic
in v after multiplication by a nonzero constant. In normalization coordinates
write C_i:(p_i(t),q_i(t)) with p_i nonconstant. Fix any a in C and put

    T=D intersect {u=a},
    c_i=# {distinct roots of p_i(t)-a}.

These c_i count normalization points, equivalently analytic branches over
all points of T; multiplicities in p_i-a are NOT counted as separate
analytic branches. They remain relevant to the local ramification inside
the full groups K_y. All c_i>=1.

**Lemma 7.1 (based fibre generation).** There are actual connectors for which
<K_y:y in T> is the entire complement group, hence its transitive action.

Proof. Take disjoint sufficiently small balls around the finitely many
points of T. Over a nearby regular value a+epsilon all vertical punctures
of D lie in those balls. This follows by continuity of roots of the fixed
monic equation; equivalently all roots of each p_i-a-epsilon tend to roots
of p_i-a, with their multiplicities. Choose disjoint fibre disks inside the
balls enclosing their clusters. Use stems from one point of that SAME
punctured vertical fibre to the disk basepoints, and use the corresponding
paths inside the balls to define the connectors. Every standard meridian
of the generic vertical fibre then belongs to one of these K_y.

For completeness the generic vertical fibre surjects on the affine
complement group. Over the u-line minus the finite discriminant set the
projection is a punctured-line bundle. Over a disk in the base containing
all discriminant values, all its roots stay bounded by monicity. A constant
v value outside that bound defines a section. The bundle group is generated
by generic-fibre loops and lifted base loops; restoring each discriminant
fibre kills its base loop using this section and imposes only fibre
relations. One may use successively larger disks; every compact loop lies
in one. No extra generator remains at infinity of the AFFINE base line.
This proves the usual monic affine van Kampen surjection with the specified
stems. The local groups therefore generate, in these exact connectors. QED.

Apply Theorem 5.1 with E EMPTY. This keeps the fibre connectors unchanged:

  1=o(rho(G)) >= 1+k+sum_(z in S minus T)(Delta_z+eta_z)
                                  -sum_i(c_i-1)w_i.

**Theorem 7.2 (necessary inequality for every finite coordinate fibre).**
Every actual nontrivial source at this scope must satisfy, for EVERY such
coordinate projection and EVERY a,

    sum_i(c_i-1)w_i >= k+sum_(z in S minus T)(Delta_z+eta_z). (7.1)

Consequently the strict failure of (7.1) excludes the source. This is an
all-member geometric criterion, not a finite enumeration. The hypotheses
need neither coprime degrees nor immersion. It covers distinct points of
the same fibre and arbitrary complex contact, and preserves the original
source, degree, infinity germs, and local groups. It does not claim that an
arbitrary divisor has a fibre violating (7.1).

**Corollary 7.3 (two-point fibres with simple missing inertia).** Suppose all
components are immersed, every missing normal index a_j is at most two,
and some finite coordinate fibre has c_i<=2 for every component, with c_i=1
for at least one component. Then the complete divisor is impossible for
mu>1.

Proof. Here f_j=1 and w_i is the number of index-two missing primes over C_i;
index-one missing primes contribute to k_i but not to w_i. In particular
0<=w_i<=k_i. Since every component of the COMPLETE D is dominated by at
least one missing prime, k_i>=1. The fibre with c_i=1 contributes zero;
every other component contributes at most k_i. Therefore
sum_i(c_i-1)w_i<=k-1, contradicting (7.1). QED.

This is uniform in coordinate degrees, number of components, original mu,
complex coefficients, all smooth-branch contacts and self-intersections.
The bound a_j<=2 and the displayed common-fibre hypothesis are explicit
RESTRICTIONS, not consequences proved for arbitrary Keller sources.

For example the two finite birational immersions

    C_1: (t^3,t^5+t),
    C_2: (s^2(s-1)^2,s^5+s)

have c_1=1,c_2=2 over u=0 and meet at (0,0). Birationality follows because
the function-field degree of a parametrization divides both coprime
coordinate degrees (3,5) or (4,5). The two derivatives of each pair never
vanish together: for C_2 the possible zeros of p_2' are 0,1,1/2, where q_2'
is nonzero. This is a target calibration only; Corollary 7.3, not this
example, is the all-degree theorem. No actual source is exhibited and no
unconditional exclusion of this target for indices greater than two is
asserted by this packet.

## 8. Boundary, dependencies, and independent review request

The new general orbit bound is an AUTHOR proof. Its generic-point inertia
calculation, residue ramification total, local-orbit excess, literal tube
meridian equalities and partition merging need fresh independent review.
The common-fibre theorem includes its generating paths; general forest cores
still need a same-frame based generation producer. High-inertia/common-fibre
survivors and arbitrary nongraph unions remain OPEN. In particular a large
numeric cycle cost is failure of this sufficient obstruction, not evidence
of a Keller counterexample.

No smoothness, local-complete-intersection property, or exact source volume
form is used to infer torsion of K_Y. The canonical-class alternative is not
consumed. No component is deleted from the complete divisor, and there is
no source replacement by a generic deformation. Retired controls C/186--190,
C/278--279, and C/297 remain intact; the already excluded primitive-cube-root
(3,5) pair is not replayed as new progress.

Primary repository dependencies are C/201--202; T123/higher-singularities/01
sections 1--3 and C/126; C/287 sections 2--4.1 and C/288; C/284--285 and the
forest packet/C/300. The immersed specialization uses C/291--292 and
immersed-source-extension/C/299, not the unrepaired older section 5.
The scalar polynomial-derivative and partition arguments are proved above;
no external classification or computer enumeration is a universal premise.
Novelty beyond this repository interface is UNRESOLVED.
