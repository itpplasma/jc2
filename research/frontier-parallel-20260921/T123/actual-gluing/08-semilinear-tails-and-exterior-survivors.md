# Semilinear tails and a genuine infinite family of surviving exterior fillings

21 September 2026. Independent T123 AUTHOR-PROOF; fresh review pending.
Source checkpoint c98bfa88725045a932c818320cd9f08effd9bd5b. Changes since
87cac18a concern the other C/geometry lane, PLAN and its graph; none changes
actual-gluing/02--05 or the new global transfer calculation in /07.

This packet completes the cap-parameter analysis of /07 and supplies an
explicit infinite topological control. It does NOT construct a finite cover
of an actual plane-curve complement, a Keller map, or a T1 survivor. Its
purpose is to expose exactly what finite-source gluing still has to rule out.

## 1. All ramification and tail parameters within one cap pattern

Fix the coprime target degrees p,q, put L=p+q, and take any missing cone
order a allowed by /07's six-case list. The canonical corner equation is

    e*a=alpha*L-1, e>=1, alpha>=1.                       (1)

It implies gcd(a,L)=1. Let e0 be the unique integer in {1,...,L-1}
with e0*a=-1 modulo L and set alpha0=(e0*a+1)/L. All positive solutions
of (1), without omission, are

    e=e0+L*k, alpha=alpha0+a*k, k>=0.                    (2)

For a=1, e0=L-1 and alpha0=1. For a>1, 1<=alpha0<a. Positivity excludes
k<0. The identity also makes alpha coprime to a and e.

For an actual nonempty minimal finite tail, /07 gives beta=a modulo alpha,
0<beta<alpha. Its weights are the UNIQUE negative continued fraction of
alpha/beta; uniqueness follows by successively taking ceilings and applying
Euclidean division. This gives the following explicit tail templates:

* a=1: k=0 has the empty tail; k>=1 has the one-entry tail [k+1].
* a>1, k=0: use [alpha0/(a mod alpha0)]^- when alpha0>1, or the empty
  tail when alpha0=1.
* a>1, k>=1:

      alpha/beta=[k+1, negativeCF(a/(a-alpha0))]^-.       (3)

Indeed the first ceiling is k+1, and the next quotient is
 a/(a-alpha0). The suffix is fixed. Thus, for each fixed cap order, there
is one exceptional initial tail and one family with a fixed suffix and
only its FIRST weight growing. There is no need to enumerate all negative
chains or an arbitrary number of large entries.

The root weight b0 is separate: with c0=b0*alpha-beta, its angular lift is
l=(a+c0)/alpha and the corner exponent is e*l. A positive b0 gives the
same cap order a. Source realizability of this boundary data is not asserted.

## 2. The source degree has one aggregate unbounded parameter

Fix the existing cone orders A_i, all missing orders a_j, and the signed
filling determinant epsilon=+1 or -1. Let

    Qcap=product A_i * product a_j,
    K=sum_j k_j.

By /07's transfer determinant,

    mu/(p*q)=sum_j alpha_j/a_j+epsilon/Qcap.

Using (2), all numerical solutions have

    mu=mu0+p*q*K,
    mu0=p*q*(sum_j alpha0_j/a_j+epsilon/Qcap),
    d=d0+(p*q-p-q)*K,
    d0=mu0-sum_j e0_j.                                 (4)

An admissible pattern needs integral mu0,d0 and nonnegative d, as well as
all actual cone/residue conditions. For example, after assigning each
existing cone to the p- or q-cone of the target,

    mu/p-sum_(A_i over p)1/A_i,
    mu/q-sum_(A_i over q)1/A_i

must be nonnegative integers counting the full p- and q-cycles. Their
integrality is unchanged when K increases by one, since mu increases by pq.
The distribution of K among missing caps remains additional data.

Hence the six rows are a finite collection of order/count templates for
fixed p,q, but NOT a bound on mu. Even if one caps every tail's length,
its growing first weight and (4)'s K need not be bounded.

## 3. An actual exterior cover for every k>=0

Use the positive (3,4) torus-knot exterior E with the marked presentation

    pi1(E)=<x,y,h | h central, x^3=h, y^4=h^-1>,
    m=x*y, [h]=12[m].                                  (5)

This is the standard torus-knot presentation u^3=v^4=h with x=u,y=v^-1;
4-3=1 makes m a positively oriented meridian. Thus this is an actual
peripheral convention, not only an abstract group isomorphism.

For every k>=0 we construct a connected degree mu=10+12k cover with h
acting trivially, whose meridian has one cycle of length 6+7k and 4+5k
fixed points. Here is a completely explicit planar combinatorial construction.

Start with the following weighted bipartite tree. Black vertices are
B0,B1,B2,B3, white vertices W0,W1,W2, and only these edges occur:

    B0-W0:2, B0-W1:1, B1-W0:1,
    B1-W2:2, B2-W1:3, B3-W0:1.                          (6)

The black weighted valencies are 3,3,3,1; the white valencies are 4,4,2.
Keep B3 as the distinguished valency-one leaf. To perform one graft,
remove its unique weight-one edge B3-W, introduce four black vertices
b1,b2,b3,b4 and three white vertices w1,w2,w3, and insert

    b1-W:1, b1-w1:2, b2-w1:2, b2-w2:1,
    b3-w2:2, B3-w2:1, b3-w3:1, b4-w3:3.               (7)

This is again a tree. Every new black vertex has valency 3, every new
white vertex has valency 4, and every old valency is unchanged. Repeat k
times. Each graft increases total edge weight by 12, black vertex count
by four, white vertex count by three, and distinct-edge count by seven.

Embed the underlying tree in an oriented sphere. Replace an edge of weight
w by w consecutive parallel edges, with the opposite order at its two
ends. Label the resulting edges. The rotations at the black and white
vertices define permutations x,y of the edge labels. The connected graph
makes their action transitive. Their cycles are exactly

    x: 3^(3+4k) 1,
    y: 4^(2+3k) 2.                                     (8)

Each parallel bundle contributes w-1 bigon faces, hence w-1 fixed cycles
of xy. The underlying tree has one remaining face; its cycle length is
the number of distinct edges. Thus

    m=xy: (6+7k) 1^(4+5k).                             (9)

This also follows from the ribbon Euler identity
 c(x)+c(y)+c(xy)-mu=2. The graph argument proves (8)--(9) for every k;
finite tests are not the reason for that universal claim.

Setting h=identity satisfies (5), so the transitive action defines an
ACTUAL unbranched finite cover of the target knot exterior. At k=0 one
literal pair, listing images of 0,...,9, is

    x=(1,2,0,4,5,3,7,8,6,9),
    y=(3,0,8,9,5,4,2,6,7,1).

Its meridian cycles are (0 4 3 9 2 6),(1),(5),(7),(8). The checker supplies
a deterministic labeling for all grafts. No plane-curve-group computation
or source algebraization is used or implied here.

## 4. The full signed filling really is S3

The covered Seifert base is planar, has b=5+5k boundary circles, and has
exactly two existing exceptional pairs

    (3,-1), (2,1).

They come respectively from the fixed x-sheet and the length-two y-cycle;
N=1 leaves their beta coefficients unchanged modulo their orders. A choice
of boundary sections equal to the primitive lifted positive meridians
has relative integer e_rel=k+1, since the transfer identity gives

    e_rel-(-1/3+1/2)=mu/12.

Designate all 4+5k fixed meridian cycles retained, and the unique remaining
cycle missing. Choose its cap data

    e=6+7k, alpha=1+k, a=1,
    lambda=m_missing-(k+1)h.                            (10)

These satisfy the canonical identity ea=7alpha-1. For k=0 the finite
tail is empty; for k>=1 it has one weight -(k+1). The root-weight/corner
adjunction integers can also be supplied by b0=1 and Section 1, without
asserting that they occur on a polynomial source.

Fill each retained boundary with its positive meridian, and fill the
missing boundary with (10). No new exceptional cone is added. The exact
integral determinant is

    6*(mu/12-(k+1))=-1.

The resulting closed orientable Seifert manifold has base S2 and two
genuine cones. It is therefore a genus-one gluing of solid tori, and this
determinant gives S3. This is a statement about this topological filling,
not just vanishing of H1; the same determinant would not suffice with
three exceptional cones.

The action also has trivial deck group: any commuting permutation must
preserve x's unique fixed sheet, and a deck map of a transitive action
fixing one sheet is the identity. Thus these covers pass the centre/deck
and full abstract sphere-filling conditions, not only a coarse cone test.

## 5. Locate the actual residual: retained-only filling leaves a trefoil

Before attaching the missing cap, fill just the retained meridians. A
Seifert presentation of the remaining one-torus-boundary manifold is

    <q1,q2,h,m0 | h central, q1^3=h, q2^2=h^-1,
                    m0=q1*q2*h^(k+1)>.

Eliminating m0 and h gives

    <s,t | s^3=t^2>, s=q1, t=q2^-1,                     (11)

the nontrivial trefoil group. For example its quotient obtained by also
setting h=1 is C3*C2, so nontriviality needs no coset enumeration.
The missing cap relation is m0*h^(-(k+1))=q1*q2=1. Together with the
cone relations it forces q1=q2=h=1, as expected for the closed S3 filling.

An ACTUAL Keller source would additionally supply the epimorphism from
the exterior group to the global plane-complement group and its finite
singularity relations. Those must make the retained filling of the ACTUAL
source simply connected while keeping the required labels and etaleness.
This construction does not supply that epimorphism, the local source germs,
or those relations. In particular (11) is not asserted to equal pi1(X).
The missing boundary cap relation cannot simply be inserted into T1:
that would confuse the boundary filling with restoring a deleted source
prime inside the affine surface.

A numerical Euler ledger can assign total finite defect Delta=d-1, since
mu-e-Delta=1. This is only an arithmetically consistent value, not a proof
that such finite defects have an actual geometric realization.

This is a genuine obstruction to a proposed shortcut, not a JC2
counterexample: cap count/order bounds, trivial retained deck symmetry,
canonical corner arithmetic and even a topological S3 filling do not by
themselves force mu=1. The finite-source kernel/retained incidence is still
load-bearing. Any successful universal theorem must use it or an additional
actual-source invariant; increasing exterior enumeration cannot fix that.

## Verification and handoff

The companion standard-library checker constructs the covers for k=0,...,80,
checks transitivity and every cycle count, compares integral presentation
determinants with rational transfer, and tests the tail templates and
section changes. It explicitly rejects the wrong missing-slope sign and a
homology-only S3 claim for three cones. Those finite controls are separate
from the all-k tree proof and do not verify the geometric source adapters.

Proposed evidence: T123_SEMILINEAR_CAP_TEMPLATES and
T123_INFINITE_EXTERIOR_SPHERE_CONTROL, both AUTHOR-PROOF pending review.
The actual source-forcing parent stays OPEN. No independent mathematical
review, Lean replay, or whole-repository gate has been performed here.
