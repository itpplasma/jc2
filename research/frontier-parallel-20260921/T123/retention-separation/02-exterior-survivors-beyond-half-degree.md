# Genuine (3,7) exterior survivors after the collision and retention-atom tests

21 September 2026. CONSTRUCT / FALSIFY; AUTHOR-PROOF pending review.
Initial sources: T123 actual-gluing/07--09 and global-balance/04. Refreshed
main df6d57290ac880d2d0ea8d6aa3e45a644c1a4c11; intervening changes concern
other C geometry and its registries, not these T123 inputs. Universal JC2
and actual-source T1/T2/T3 incompatibility remain OPEN.

## Claim and exact boundary

For EVERY k>=0 there is a connected unbranched cover of the actual positive
(3,7) torus-knot exterior with

    mu=105+21k, d=51+11k, M=54+10k,
    six missing meridian cycles of lengths 9,9,9,9,9,9+10k.    (1)

All other meridian cycles are fixed sheets and are declared retained. The
cover has fibre degree one, planar base and no existing exceptional fibres.
There are explicit regular solid-torus fillings satisfying the canonical
NUMERICAL cap equations and producing S3. For k>=3 the same data satisfy
M<=mu/2 and the two-branch capacity inequality. For the infinite subfamily
k=5+861s, s>=0, its deck group is trivial and its retention atoms are singletons.

These are actual exterior covers and constructed topological fillings, NOT
covers of specified plane-curve complements and NOT polynomial Keller maps.
No actual finite-singularity Euler counts or source T1 are claimed. They
show exactly why the half-degree barrier and atom theorem do not themselves
finish the source-realization problem. The former (3,4) exterior family is
not restored; that different family violates the collision bound.

## 1. Explicit planar seed

The following six oriented face walks define a connected plane graph on
white vertices 0,...,9:

    (0,6,7), (0,7,3,8,4,1), (6,2,5,3,7),
    (0,1,2,6), (1,4,5,2), (3,5,4,8,9,8).                (2)

Every undirected edge occurs twice with opposite orientations; vertex
rotations are single cycles and V-E+F=10-14+6=2. This certifies the sphere
embedding, including the repeated bridge (8,9). Choose the spanning tree

    01,06,12,14,35,37,38,48,89.

Subdivide the other edges 07,25,26,45,67 by white vertices 10,...,14 in
that order. Orient the tree away from root 9, and orient both halves of
each subdivided edge towards its new vertex. For every directed edge
u->v insert one black vertex b, with weights 1 on u-b and 2 on v-b.
Attach one weight-three black leaf to every white vertex, except 9 receives
two such leaves. Place the leaves inside faces indexed 0,...,5 in (2) as
follows:

    white: 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14
    face:  3 3 3 1 4 4 0 0 1 5  0  2  3  4  0.

There are 35 black vertices, all of weighted valency 3, and 15 white
vertices, all of weighted valency 7. Replace each weighted edge by the
specified number of parallel edges, in opposite orders at its ends.
Every extra parallel edge makes a bigon; the six other face cycles have
length 9. Total edge weight is 105, with 51 bigons. Black and white rotations
on edge labels give permutations x,y of types 3^35 and 7^15; xy has type
1^51 9^6. Equivalently these assertions are checked directly from (2) by
the included deterministic code, not by an unrecorded diagram.

## 2. A planar graft proves every k, not just a finite table

Take the weight-one bridge B-W between the black vertex on edge (8,9) and
old white vertex W=9. Remove that edge. Add white w1,w2,w3 and black
b0,...,b6 with the following weighted edges:

    B-w1:1, b0-w1:2, b0-W:1,
    b1-w1:1, b1-w2:2, b2-w2:2, b2-w3:1,
    b3-w1:3, b4-w2:3, b5-w3:3, b6-w3:3.                 (3)

This replaces a bridge by a tree, without changing old weighted valencies.
All seven new black valencies are 3 and all three new white valencies are 7.
Insert it in the face traversing the old bridge. The distinguished bridge
for the next step is b0-W. Thus the operation can be repeated indefinitely.

Each graft adds 21 to total edge weight, 10 to the number of distinct edges,
and 11 bigons. Only the old bridge's face length changes, by 10. Induction
therefore gives

    x:3^(35+7k), y:7^(15+3k), xy:1^(51+11k) 9^5 (9+10k). (4)

Connectivity gives transitivity, and the planar ribbon Euler equation is
c(x)+c(y)+c(xy)-mu=2. The implementation uses disjoint integer ranges for
vertices, including negative new black labels, so labels do not collide
as k grows. An arbitrary fixed finite vertex range would not be valid.

## 3. The actual exterior cover and its constructed sphere filling

Use the genuinely marked positive torus-knot presentation

    h central, x^3=h^-1, y^7=h^2, m=(xy)^-1, [h]=21[m].

The exceptional pairs are (3,1),(7,-2); 7-6=1 fixes the positive meridian
convention. Set h to the identity and use (4). Covering-space construction
now gives the claimed connected unbranched exterior cover.

All cone cycles have full lengths 3 or 7, so no genuine inherited cone
remains. Include their order-one pairs in the relative Euler calculation:

    E_rel=(35+7k)-2(15+3k)=5+k=mu/21.

Each fixed meridian boundary is filled by its primitive lifted meridian.
On the five short missing boundaries take e=9,a=1,alpha=1, and on the long
one take e=9+10k,a=1,alpha=1+k. The chosen primitive cap slopes are
lambda_j=m_j-alpha_j h. They satisfy

    e_j a_j=10 alpha_j-1,
    E_fill=mu/21-sum alpha_j=(5+k)-(6+k)=-1.             (5)

Every filling is regular. The closed base is S2 with no cones, and the
filled manifold is the circle bundle of Euler number +/-1, namely S3 by
the Hopf construction. This is not a determinant-only test on an arbitrary
three-manifold. The corresponding local integer tail data can be supplied:
the short caps have empty tails, and the long cap has tail [k+1] for k>=1.
No claim is made that these constructed caps are the caps of an algebraic
source. That additional geometric realization is the point at issue.

## 4. Collision capacity and an infinite atom-separated subfamily

Equation (1) gives

    mu-2M=k-3.

Thus k>=3 passes the irreducible half-degree barrier, unlike the older
(3,4) example. One may formally assign an ordinary two-branch point with
n=k-3, Delta=0, and a unibranch point with n=1, Delta=d-1. Their capacity
identities and the collected Euler equation are numerically consistent.
This is only a ledger: no singular plane curve or local source germs with
those assignments have been constructed.

Now restrict k=5+861s, s>=0, and put e=9+10k. Direct integer arithmetic gives

    10mu-21e=861, 11mu-21d=84,
    gcd(e,mu)=gcd(e,9)=1, gcd(mu,d) divides 4.             (6)

For the first gcd, 861=3*7*41 and e is congruent to 59 modulo 8610, hence
is divisible by none of 3,7,41. For the second size claim, d is congruent
neither to zero modulo 3 nor to zero modulo 7; use the second identity.

A commuting permutation group of a transitive action acts freely. It
preserves the unique long meridian cycle, so its order divides both mu and
e. Thus the deck group is trivial by (6).

Any invariant partition saturated by the retained set R=Fix(m) has common
block size a dividing both mu and d, hence a<=4. Consider a block meeting
the long e-cycle and its orbit under m, of length l dividing e. If l=1,
the whole e-cycle lies in one block, impossible since e>a. If l>1, these
blocks cannot contain retained fixed points. They cannot meet any 9-cycle
either, since then l would divide 9, contradicting gcd(e,9)=1. Hence all
points of this block orbit lie in the long cycle, and a*l=e. Now a divides
both e and mu, forcing a=1. In particular the retention atoms of packet 01
are singletons for this entire infinite subfamily.

The retained-only filling is a Seifert space over a sphere with six holes
and no cones, so its group is F_5 x Z. It is not asserted to equal pi_1(X):
an actual plane-complement kernel and finite singularity attachments are
still missing. One must not insert the missing-cap relations into source T1.

## 5. Verification and exact result

Executed: python check_exterior37.py; Python byte compilation. The checker
constructs k=0,...,25, computes all cycles and atom partitions, and builds
the larger subfamily examples k=5,866,1727 of degrees 210,18291,36372.
The all-k theorem is the graft proof, not extrapolation from those runs.
There are 10001 additional arithmetic checks of (6), wrong-sign controls
and invalid-parameter rejection. At degree 210 the centralizer order is
also computed directly as one. No Sage/GAP, independent mathematical
review, source realization or Lean certification is claimed.

This result blocks the proposed implication that canonical cap arithmetic,
planar sphere filling, trivial deck symmetry, half-degree capacity and
retention separation alone force mu=1. It does not contradict the actual
universal T1/T2/T3 conjecture, whose geometric inputs are not supplied here.
The companion packet 04 even adds a meridional quotient passing abstract
C4 at one degree; it still does not identify an actual plane-curve group.

Proposed author node: T123_EXTERIOR_SURVIVORS_AFTER_COLLISION_AND_ATOMS.
The universal actual-source parent remains OPEN, and the primary C lane's
closed geometric sectors are untouched. The needed new input is an actual
finite-source kernel/retained-branch constraint, not a larger exterior scan.
