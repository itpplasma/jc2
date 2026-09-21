# Forest basing removes repeated component costs from the local-core budget

21 September 2026. **AUTHOR PROOF; independent review required.**
Author: Codex, intersecting-based-core worker. Source inspected at
`09a9dcc0f676ead3d07b7465e78f2243a6c2c343`.
Consumer: PLAN C; C/287--288, with the actual tube transport of C/284--285.
No claim of universal generation or unrestricted JC2 is made.

## 1. Result and exact gain

Choose finitely many **component-simple** points of the complete nonproper
divisor of an actual plane Keller source: at each chosen point there is at
most one analytic branch of each global component. Permit arbitrary
intrinsic unibranch singularities and arbitrary mutual contact. Form the
bipartite graph whose vertices are the global components and the chosen
points, with an incidence edge when a component passes through a point.

If this graph is a forest, one can construct actual common-basepoint
connectors, using normal-tube paths, for which all the chosen local groups
fix a common retained sheet. In fact their common actual-source sheet set
has size at least

    1 + sum_(unselected finite points z) Delta_z.                 (F)

Consequently those local groups cannot generate a transitive action of
degree greater than one. Generation must be proved with THESE connectors.

Unlike C/287's unrestricted-connector budget, this costs each component
deficit e_i only ONCE, however many selected points lie on that component.
Thus every unibranch bad point on a component may be included. A forest
of additional mutual-contact points can join the component cores without
introducing the repeated costs (c_i-1)e_i. No cyclic compatibility condition
is silently imposed: cycles are excluded from the producer below.

## 2. Actual-source notation and reviewed inputs

Let F:X=A2 -> A2 be polynomial Keller, of generic degree mu, and let
D=union_(i=1)^h C_i be its COMPLETE reduced nonproper divisor. Each actual
normalization C_i^nu is A1. Use the finite normalization and original open
source of C/201--202, and the C31/C126 source interfaces consumed by the
reviewed C/287--288. Let d_i be the generic retained degree and
e_i=mu-d_i. Work on the single sheet carrier Omega, |Omega|=mu.

For finite S containing all singularities and all chosen core points, let
b_(i,y) be the number of analytic C_i branches at y and n_y=#F^(-1)(y).
The reviewed exact defect and Euler ledger are

    Delta_y = mu - sum_i b_(i,y)e_i - n_y >= 0,
    sum_i e_i + sum_(y in S) Delta_y = mu-1.                    (B)

Smooth selected points may be added to S, with Delta_y=0. Retained means
actual radial limit in X; a missing sheet of meridian order one is still
missing. The local source sheet set A_y is fixed pointwise by the local
group, has cardinality n_y, and lies in each incident branch's retained
set. In one local frame the incident branch missing sets are pairwise
disjoint, as in C126.

These are source hypotheses already reviewed in C/287--288. This packet
does not use the separate missing-prime normalization assertion in C/291,
does not reconstruct a source from labels, and does not assert Euler
descent to an auxiliary quotient or deformed target.

## 3. Forest basing lemma

Let T subset S be the selected points. Require

    b_(i,y) in {0,1} for every i and every y in T.               (CS)

Let Q have component vertices i, point vertices y in T, and edges i--y
when b_(i,y)=1. Suppose Q is a forest, allowing isolated component vertices.

For every i, remove from C_i the singularities of the total D. Its smooth
locus C_i^o is connected: its inverse image in A1 is the complement of
finitely many points, and normalization is an isomorphism there. Choose an
oriented normal circle tube P_i over this locus, inside A2 minus D.
It suffices to construct tubes over compact neighborhoods of the finitely
many paths below, with small varying radii; no global uniform radius or
trivialization is assumed.

For each y choose a small ball B_y, disjoint from the other balls, and a
basepoint b_y in B_y minus D. For every incidence i--y choose a smooth
point on that analytic branch close to y and a normal-circle point v_iy
in P_i intersect B_y. Choose a path

    lambda_iy: b_y -> v_iy       in B_y minus D.

The local retained set at v_iy is supplied by actual source continuation.
The pathwise retained-transport lemma of C/284--285 applies on P_i:
transport preserves the retained SET, although it may permute its elements.
Its proof only uses the smooth retained cover along C_i^o and therefore
works for a component of a union after deleting every total singularity.

Fix a global complement basepoint b. Root each nontrivial tree of Q at
a component vertex. For a root i choose a reference v_i in P_i and a
path eta_i:b -> v_i in the complement. Traverse the tree outward:

* When i is assigned and its child y is not, choose a tube path
  gamma_iy:v_i -> v_iy in P_i and set

      tau_y = eta_i * gamma_iy * lambda_iy^(-1): b -> b_y.

* When y is assigned and its child component j is not, use v_j=v_jy as
  the reference and set

      eta_j = tau_y * lambda_jy: b -> v_j.

No vertex is assigned twice because Q is a forest. For an isolated
component choose any reference and whisker. This is a literal path
construction in the actual complement, not an assignment of abstract
conjugacy classes. Every incidence has one of the two displayed forms.

Pull the retained set at v_i back along eta_i and call it R_i subset Omega;
put E_i=Omega minus R_i. Then |E_i|=e_i. For an edge i--y, pull the branch
retained set at v_iy back first along lambda_iy, then tau_y. It is exactly
R_i: on a component-to-point edge the remaining path is gamma_iy in P_i,
and on a point-to-component edge this is the definition of eta_i.

Define K_y using the local group pi1(B_y minus D,b_y) and the same tau_y.
Pull its actual source set A_y back using tau_y as well. Thus ALL occurrences
of component i at selected points use the single set R_i, and every local
group and source sheet set use the same connector. This proves the lemma.

## 4. Shared-sheet theorem

Use the connectors just constructed. Write I_y={i:b_(i,y)=1}. By the
actual local branch separation, the sets E_i for i in I_y are disjoint
in this frame. Therefore

    B_y^ret := intersection_(i in I_y) R_i,
    |B_y^ret| = mu - sum_(i in I_y) e_i,
    A_y subset B_y^ret,       |A_y|=n_y.

Let V_y=B_y^ret minus A_y. Component-simplicity and (B) give
|V_y|=Delta_y. The exact SET identity is

    Omega minus A_y = (union_(i in I_y) E_i) disjoint_union V_y. (1)

The different V_y need not be disjoint, and E_i,E_j for nonincident
components need not be disjoint. Neither disjointness is required. Taking
unions in (1) counts any repeated E_i once and gives

    |union_(y in T)(Omega minus A_y)|
       <= sum_i e_i + sum_(y in T) Delta_y
        = mu-1 - sum_(z in S minus T) Delta_z.

Its complementary set has the lower bound (F). Every K_y fixes A_y
pointwise, so their generated subgroup fixes this nonempty intersection.
For mu>1 it is not transitive. Hence either of the following geometric
certificates excludes this complete divisor as a Keller nonproper set:

    <K_y:y in T> = pi1(A2 minus D,b),
    <rho(K_y):y in T> acts transitively on Omega.                (2)

The second condition is enough; equality with the full image is stronger.
Both require the forest connectors already used in the source calculation.

This theorem includes C/284's repeated unibranch cores on one component and
C/287's disjoint component partition as special configurations. Unlike the
former it allows arbitrary OTHER finite singularities, because their
nonnegative defects remain in (B). It does not allow a selected intrinsic
multibranch point: two branches of one component cannot both be replaced
by the same R_i.

## 5. Why cycles and independent rewhiskering cannot be discarded

The forest construction is sufficient, not necessary. With cycles, an
unassigned edge closes two already chosen paths; its holonomy is not
automatically in the stabilizer of the required retained set. A separate
marked holonomy proof can extend the theorem, but incidence counts do not.

An exact finite control has Omega={1,2,3,4,5}, two components with
e_1=e_2=2, and two selected mutual points. At the first point choose

    E_1,0={1,2}, E_2,0={3,4}, K_0=<(12),(34)>, A_0={5};

at the second choose

    E_1,1={2,3}, E_2,1={4,5}, K_1=<(23),(45)>, A_1={1}.

At both points missing sets are disjoint, Delta=0, and the local source
count is 1. The scalar ledger is 2+2=5-1. Individual component transports
(123) and (345) take the first missing sets to the second ones. Yet
K_0,K_1 generate S5 and have no common fixed point. The incidence graph
is the four-cycle, so the forest hypothesis fails. Rewhiskering K_1 by
the permutation g with images (5,1,2,3,4) aligns both missing sets with
their first-point values, but changes K_1 to K_0. The aligned generated
group fixes 5 and is intransitive. Alignment has not preserved generation.

This is a permutation/retention control, NOT an algebraic target or a Keller
source. It refutes inference from local cardinalities, component conjugacy,
and scalar Euler alone. It neither refutes (2) for another basing nor says
that every cycle has incompatible holonomy.

The same two local pairs viewed as two intrinsic self-nodes of ONE component
with e=2 and an unselected defect reserve 2 give the scalar ledger 2+2=4.
Their naive collapsed incidence graph is a tree, but b_(1,y)=2. This
separately detects the illegal deletion of (CS); the two local branch views
cannot be identified with one retained set. It is again only a finite-label
control, not a source-realization claim.

## 6. Remaining producer and evidence boundary

The next geometric statement is now precise: choose component-simple
local groups, with a forest of mutual incidences and arbitrarily many
unibranch leaves, and prove their joint generation by actual Zariski--van
Kampen words in the forest tube frame. An ordered clean-corridor certificate
as in C/293 or C/295 can supply (2) once its initial clusters use exactly
these connectors. A connected projection/ramification tree, normal
generation, individual component cyclicity, or arbitrary rewhiskering
does not provide it. No universal producer has been proved here.

`check_forest_local_core_20260921.py` checks the set budget independently
on a finite exact range, the strict improvement over the repeated-cost
bound, and the S5 cycle/branch-multiplicity controls. It does not certify
the geometric tube construction or the universal source theorem.

Frozen logical evidence SHA-256:

    C284 0b8fd3a76e5f10bb5c67e5be6bcb7afd6270934c3f7b97477d3bfcddeadef2b7
    C285 8b660150b97f41c134d3faba158238cc0a92088de52894d516062d6362848bc5
    C287 ec5748361dc1cc66558ca64043289bf564d46aa13a6c20b2f1565b91b468652f
    C288 f4c1140baaa8bc2fdb2399a28952ac213934b7706a53c75d4dc14321559105a7

Only C287 sections 2--4.1, within C288's reviewed scope, are consumed.
No independent review of this new forest extension is claimed. Novelty
beyond its role in the current source programme is unassessed.
