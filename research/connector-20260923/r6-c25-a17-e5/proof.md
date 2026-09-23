# Exclude the marked C_(2,17)(T(2,5)) end at mu=10, e=5

23 September 2026. **AUTHOR-PROOF; independent review required.**
Live input initially `bf734b6c7223728b2f4b0e6940f967868e8c0f0f`,
refreshed through `545c6e364e9bf1fbd8d156c594bd8e5ec5c58463`.
Pre-publication sync: `b2e0b8d4b4901d12be3de01ad050792f79d4bdd7`.
The incoming row8c transport and literature work is preserved. No graph
status is promoted by this author packet.

**Claim.** A plane Keller source at the literal smooth one-prime,
residue-one marked-cap contract cannot have mu=10, normal index e=5,
and target end J=C_(2,17)(T(2,5)). This excludes the recorded first
special-(4,10), I=1 residual with a2=17 and B=10. It does not exclude
all (4,10) ends or all R6.

**Mechanism.** Keep every filled companion piece in the actual source S3.
Its integral homology, the exact outer fibre slope, orbifold Euler
characteristic and permutation roots leave only three necessary
companion records. None can assemble with the distinguished cable.
No low-index subgroup enumeration, transverse-bound guess, row 8c,
or Seifert-fibration uniqueness for a solid torus is used.

**Original carrier.** R=C[P,Q] inside S=C[x,y], Y its actual finite
normalizer, X=Spec S=Y minus M. The cap, all retained tubes and both
fillings are those of this same source. Hypotheses below are necessary
actual-source data, not a sufficiency claim for abstract covers.

## 1. Frozen marked input and the source star

Use the reviewed Bridge B reduction in
`research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/bridge-b-astra/proof.md`,
sections 0--4, and its `review-luna-20260922/review.md`.
The source-to-cap contract is the one supplied by
`research/coord-20260922/w7r3-r6a-cap-si-scope-audit/proof.md`
and its Opus review. We restate every new value and do not transport a
(4,6) framing to this different end.

For m=2, (r,s)=(2,5), a=17, the exact values are

    c_inf=m(r-1)(s-1)+(m-1)(a-1)=24,
    B=ma-c_inf=10,
    pi_*(lambda)=-ell_1-24*m_1, pi_*(m_M)=5*m_1,
    g=gcd(e,B)=5, N=e/g=1, A=B/g=2,
    h_*=2*m_M-lambda.                                 (1)

The target meridian sigma has one five-cycle and five fixed sheets.
Here lambda is the source cap meridian, not the missing normal meridian
m_M. The missing cap has distance two from the lifted cable fibre.

Let C_* be the connected cable lift containing the missing cycle. Central
fibre monodromy has cycle length N=1 on this entire orbit. If k denotes
its retained boundary count, each retained boundary has degree one, so

    0<=k<=5, D_*=5+k,
    1-2b-t-v/2=(k-5)/2,
    4b+2(t-1)+v=5-k.                                  (2)

After the k retained fillings its base has genus b, one missing boundary,
t>=1 outer boundaries and v genuine order-two cones. The missing cap
adds one further genuine order-two cone.

Retain the full inverse image of the companion/cable splice torus. In
the fully filled source S3 these are disjoint embedded tori, with a tree
as incidence graph: collapsing vertex spaces gives a quotient of the
trivial fundamental group onto the graph group. Every cable component
other than C_* has only retained meridian cycles; filling these extends
its cover to an unbranched connected cover of the companion solid torus.
It is a solid torus with a single outer boundary, hence a leaf.
Therefore each companion component has exactly one edge to C_*.

Fill all its attached purely retained leaves and call the result Q_i.
Each Q_i is an actual connected, one-torus-boundary submanifold of S3.
The raw companion covers have total degree ten. No retained leaf is
thrown away in the counting below. This is the same reviewed star
construction used by the concurrent generic-(4,6) extension, with the
companion's Euler characteristic and fibre slope recomputed here.

## 2. Integral homology restrictions

A connected compact orientable W embedded in S3 with t torus boundaries
has H1(W;Z)=Z^t. For t=1, Mayer--Vietoris and the fundamental-class map
give H1(W) torsion-free, H2(W)=0 and b1(W)=1. For general t, each torus
separates, and each complementary component has exactly one torus
boundary (otherwise a boundary torus would be nonseparating). Apply the
one-boundary result to these t complementary pieces and Mayer--Vietoris
along the disjoint union of t tori. Thus

    H1(W) direct-sum Z^t = Z^(2t).

For an orientable Seifert manifold with base genus b, t>0 boundary
components, and cone invariants (alpha_j,beta_j), its abelianization has
free rank 2b+t and relations alpha_j*q_j+beta_j*h=0. If two cone orders
share a prime, reducing modulo that prime gives additional first homology
and hence torsion. This argument is unaffected by the additional free
boundary or handle generators.

Apply this to C_* after its missing filling. It has v+1 order-two cones,
so embedding in S3 forces b=0 and v=0. Equation (2) reduces to

    (k,t)=(1,3), (3,2), or (5,1).                     (3)

Apply it to each Q_i. Its inherited cones have orders only 2 or 5;
retained meridional fillings are regular and add no genuine cone. Thus
its base has genus zero, with a2,a5 each either zero or one, and

    chi_orb(Q_i)=1-a2/2-4*a5/5.                       (4)

## 3. The exact outer slope controls each companion degree

On the target splice torus use positive meridian m0 and preferred
longitude ell0. The two actual fibres are

    h_C=17*m0+2*ell0,   h0=10*m0+ell0.

Put d=9*m0+ell0. The pair (d,h_C) is an integral basis of determinant
one, and

    m0=2*d-h_C,  h0=3*d-h_C.                          (5)

Since rho(h_C) is identity on C_*, an outer boundary orbit of degree
L_i is exactly one L_i-cycle of rho(d). Its companion fibre h0 acts as
d^3, not as d. Consequently

    q_i=gcd(L_i,3) in {1,3}, n_i=L_i/q_i.              (6)

The raw connected companion cover has central fibre degree n_i on every
sheet, by centrality and transitivity on that component. If r_i is its
number of attached purely retained leaves, each leaf has degree n_i:
its meridian m0 acts trivially, and h0=10*m0+ell0 acts as its transitive
longitude. Thus its total degree is

    D_i=L_i+r_i*n_i=n_i*(q_i+r_i).                    (7)

The meridional filling of such a leaf is regular for the lifted h0
fibration: the target intersection is n_i and the boundary covering
index is n_i. Its base therefore gains one ordinary disk. The raw base
covers D2(2,5), whose Euler characteristic is -3/10. Hence

    chi_orb(Q_i)=-3*(q_i+r_i)/10+r_i
                =(-3*q_i+7*r_i)/10.                  (8)

Equating (4) and (8) gives the exact integer equation

    7*r_i=10+3*q_i-5*a2-8*a5.                        (9)

This keeps both the number and sheet degrees of every retained leaf.

## 4. Three necessary companion records

For q=1, (9) has just r=0, (a2,a5)=(1,1). Then D=L=n and the central
fibre in this transitive D-sheet action is a single D-cycle. The torus
knot group has presentation <x,y | x^2=y^5=h0>. A root of a full D-cycle
commutes with it and so is one of its powers. Its square and fifth root
can both exist only if gcd(D,10)=1. Together with 3 not dividing L and
D<=10, the only remaining values are

    (L,n,q,r,D)=(1,1,1,0,1), (7,7,1,0,7).             (10)

For q=3, (9) has just r=2, (a2,a5)=(1,0), hence D=5n and L=3n.
Since D<=10, n is 1 or 2. For n=2 the central fibre has five two-cycles;
such a permutation cannot be a square, because squaring any even cycle
produces two equal-length cycles. This contradicts x^2=h0. Thus only

    (L,n,q,r,D)=(3,1,3,2,5)                           (11)

remains. These are necessary records, not claims of source realizability.
Indeed the arithmetic (L,D)=(7,7) need not satisfy every peripheral relation;
retaining a superset is legitimate for the contradiction.

## 5. No source assembly

The star decomposition requires simultaneously

    sum_i L_i=5+k, sum_i D_i=10, number of i=t.         (12)

All possibilities in (3) fail using (10)--(11):

* k=5,t=1: the sole D must be ten, but D is only 1,5 or 7.
* k=3,t=2: the only two permitted D-values summing to ten are 5+5.
  Both then have L=3, so sum L=6, not the required 8.
* k=1,t=3: every permitted D is odd; three of them cannot sum to ten.

This excludes every actual marked cover at (1), and proves the claim.
The proof has exhausted integer possibilities symbolically; no bounded
computation is being substituted for this exhaustion.

## 6. Source application, controls, and remaining review

For the recorded R6(b) source with degree-(4,10) normalization, I=1 and
a finite multibranch point, the reviewed contact-unrestricted source
entrance supplies mu=2e, smooth Y and sole residue-one M=A1. At the
specified special end j=3, CAP-SI gives a=2*2*5-3=17. At e=5, all of
(1) therefore holds. This closes that exact first residual candidate
at author level. It does not impose j=3 on other (4,10) curves.

`check_c25_e5.py` reconstructs the cable equation and raw orbifold/root
constraints and finds zero global assemblies. A distinct finite-group
oracle constructs five transitive degree-five T(2,5) representations with
one 3-cycle and two fixed peripheral sheets. Thus the local q=3 record
really survives local tests; the contradiction comes from the complete
source assembly, not an accidental local over-exclusion. The slope lattice
and an explicit two-cone torsion presentation are checked independently.

Review must reconstruct the actual cap admission, (5) with its factor
three, the star's one-boundary companion property, and the regularity of
all retained fillings. No independent review was performed by the author.
The geometry/source interfaces inherit their own reviewed scopes; if one
is narrowed, sections 2--5 remain a conditional marked-cover exclusion.

No general R6(b), I>=2, arbitrary residue degree, multi-prime or singular
source contract, R7 or JC2 conclusion follows. The argument uses the actual
three-dimensional boundary of a plane source, not a dimension-free
Jacobian implication. No historical novelty claim is made.
