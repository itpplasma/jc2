# A direct nodal-union adapter across an infinity-contact wall

21 September 2026. DISCOVER / AUTHOR PROOF, fresh review required.
Scratch only; no repository or Git operation. No deformation of infinity is
used. The theorem is a target-group adapter with an actual-source consumer.

## 1. Result and exact boundary

Fix coprime integers 2<=r<s. Let D_1,...,D_h be distinct images of polynomial
parametrizations (p_i(t),q_i(t)) with degrees exactly (r,s), in one common
affine coordinate system. Assume the COMPLETE reduced union D is nodal:
each intrinsic singularity is an ordinary node, every mutual intersection
is a transverse node at smooth points of two components, and there are no
triple or intrinsic/mutual collisions. No common coefficient shape or
vertical-translate relation is assumed.

Every parametrization is birational, every projective component has degree
s and one infinity branch at [0:1:0]. Set

    A=s(s-r),  nu=(r-1)(s-1)/2,
    I_ij=I_infinity(D_i,D_j),
    lambda_i=max({0} union {I_ij-A:j!=i}).              (1)

There is ONE simultaneous infinity resolution, including every terminal
boundary-separation center, with

    C_i^2-2nu=r+s-1-lambda_i.                          (2)

Consequently, if every lambda_i<r+s-1, the actual complement group is

    pi_1(C2 minus D)=Z^h.                              (3)

This supplies a source-faithful obstruction without transporting the union:
D cannot be the complete nonproper divisor of a plane Keller source of
degree mu>1. It constructs enough actual cyclic meridian actions; no global
product is guessed from the individual complements.

For h>=2 the positivity condition has the equivalent finite-intersection
form

    I_fin(D_i,D_j)>(r-1)(s-1)  for EVERY pair i!=j.      (4)

The wall example D_1 union D_2 at zero shift has r=3,s=5, I_infinity=16,
lambda=6 and margin 1, so it is covered directly. A new exact root-of-unity
pair below has only five affine mutual nodes and infinity contact 20,
giving margin -3. Thus the numerical hypothesis cannot be omitted merely
because the components and their affine union are nodal. Failure of this
Nori test is not a Keller survivor.

## 2. The common individual resolution type

The reviewed C01/C02 coprime calculation applies to each component. At
infinity, with normalization parameter z=1/t and coordinates (u,v)=(x/y,1/y),
the orders are

    ord_z u=s-r,   ord_z v=s,   gcd(s-r,s)=1.

The single-branch resolution against L_infinity has the same multiplicity
list (m_1,...,m_l) for every component: the subtractive Euclidean list,
including the final multiplicity-one blowup which leaves the branch
transverse to a smooth boundary point. Coefficients may change the positions
of centers and tangent directions, but not this list or its proximity type.
The exact identities are

    sum m_a^2=A=s(s-r),  sum m_a=2s-r-1,
    2*#intrinsic nodes=(r-1)(s-1)=2nu.                  (5)

Construct the union of these individual resolution paths in the infinitely
near point tree. Distinct paths cannot rejoin after separation. While two
branches still occupy a common center, they have traversed the same number
of centers and the same Euclidean stage: equal degree/order pairs give
the same multiplicity and boundary-proximity type at that stage. If their
tangent choices first differ, their paths separate and are thereafter
resolved independently. In particular one branch cannot finish its own
terminal stage while another still sharing that center has an unfinished
different Euclidean stage.

It follows that this initial simultaneous phase charges EXACTLY the list
(m_1,...,m_l) to each component, with zeros for all off-component centers.
Afterwards every strict branch is smooth and transverse to one smooth
boundary component. Some branches may still meet at that boundary point;
the next phase separates them.

## 3. Extra contact is a maximum, with terminal centers included

Noether's local intersection formula writes I_ij as the sum of products of
the two strict multiplicities at all shared centers, plus the final strict
intersection multiplicity. If two branches split during the initial phase,
their shared contribution is at most A and there is no residual meeting.
Conversely, I_ij>A forces them to share the entire individual list; that
list contributes A, and their strict branches still meet afterwards with

    kappa_ij=I_ij-A>0.                                (6)

At a remaining common boundary point choose coordinates with boundary
{x=0}. All branches there have equations y=f_i(x), because each is smooth
and transverse to the boundary. Then kappa_ij=ord_x(f_i-f_j). These actual
power series, not arbitrary pairwise numbers, supply one compatible
contact-cluster tree.

Blow up every point where at least two strict branches still meet the
boundary. The chart y=x*y_1 replaces each f_i by f_i/x, with a common
constant subtracted at subsequent centers. It decreases the contact of
each pair in the cluster by one. Components split exactly when their first
different Taylor coefficients appear. Along branch i, this takes exactly
max_j kappa_ij additional centers, with value zero if it meets no other
branch after the initial phase. This maximum is lambda_i in (1).

There is NO omitted final center. If a remaining pair has contact one,
it is already transverse to each other, but both meet the same boundary
point. Its one remaining blowup separates that C--C--E triple. In the chart
above the strict branches meet the NEW exceptional divisor at their distinct
finite slopes; the old boundary's strict transform meets it at the other
chart point. Each branch is transverse to the new boundary, away from every
boundary crossing. Hence no extra blowup beyond kappa_ij is required.
This is also true for a cluster of three or more branches: blowups refine
the Taylor-coefficient partitions until every final branch point is distinct.

Thus each component has total infinity square cost A+lambda_i. The one
resulting full boundary E is SNC and every C_i meets it transversely at a
distinct smooth point. All affine nodes have been left untouched. Therefore

    C_i^2=s^2-A-lambda_i=rs-lambda_i,
    C_i^2-2nu=r+s-1-lambda_i,

proving (2). The use of a maximum, rather than a sum over pair contacts,
avoids charging a common smooth center repeatedly.

## 4. Nori and the actual source action

Use precisely the imported Nori Proposition 3.27 scope checked in C08/C11:
for a reduced nodal divisor C on a smooth projective surface, transverse
to a second divisor E, if C_i^2>2*nodes(C_i) for every component, the kernel
of pi_1(S minus (C union E))->pi_1(S minus E) is abelian. Here nodes(C_i)
counts self-nodes; mutual pair nodes are covered by the nodal-union premise.

Our blowups are all at infinity, and E is the FULL reduced total boundary.
Thus S minus E=C2, while S minus (C union E)=C2 minus D. All the strict
component inequalities hold under (1)'s bound, so Nori makes the whole
actual complement group abelian. Its meridian abelianization is Z^h, one
generator per irreducible component, proving (3).

Here is a direct retained-source adapter. For the actual source action,
the two positive branch meridians of an intrinsic node of D_i are ambient
conjugates of its component meridian m_i. In the now-proved abelian G they
are equal. C126 gives disjoint moved supports for these two actual node
meridians. Equal disjoint supports must be empty, so rho(m_i)=1. Each
component has nu>=1 such nodes by (5). The component meridians generate G,
hence rho(G)=1, contradicting transitivity with mu>1.

In representation-level language alpha_i:Z->Sym(Omega), 1|->rho(m_i),
jointly generate the actual action image and are all trivial. Since the
whole action is trivial, actual retained transports along component branch
paths leave the generic R_i unchanged; the intrinsic-node union identity
of C126 then forces R_i=Omega. This is exactly the nodal cyclic-core
behavior consumed by C166--167, obtained without deforming infinity or
assuming that separate component groups split inside the union group.

The simpler reviewed abelian-complement/C2 source consumer also applies.
Neither route assigns a source to a model curve or to arbitrary finite data.

By Bezout, I_fin(D_i,D_j)=s^2-I_ij. Consequently (2) can also be written

    margin_i=min(r+s-1,
                 min_(j!=i)(I_fin(D_i,D_j)-(r-1)(s-1))).          (7)

For h=1 the inner minimum is +infinity. In a nodal union these affine
lengths simply count mutual nodes; (7) proves criterion (4).

## 5. The original wall is covered on each side separately

Use the corrected Sol control v2, not its erroneous v1 discriminants:

    p_a=t^3+a*t,
    q_a=t^5+(5/3)*a*t^3+(5/9)*a^2*t,
    F_a(x,y)=5*a^6*x-9*a^5*y+135*a^3*x^3+729*x^5-729*y^3.

For a!=0 its image D_a is birational of degree five with exactly four
intrinsic ordinary nodes; the v2 immersion/double-pair proof applies over C.
On D_1 at infinity the normalization coordinates are

    X=z^2+z^4, Y=1+(5/3)*z^2+(5/9)*z^4, Z=z^5.

The homogeneous difference restricted to this normalization is

    F_b^h-F_1^h
      =5*(b^6-1)*X*Z^4-9*(b^5-1)*Y*Z^4
           +135*(b^3-1)*X^3*Z^2.                    (8)

If b^3!=1, its leading order is 16, coefficient 135*(b^3-1).
A relative vertical shift c replaces Y by Y-c*Z in F_b^h and introduces
the leading term 2187*c*Y^2*Z^3 of order 15 when c!=0.
In particular the finite-good b=2,c=0 control has I_infinity=16,
lambda=6, C_i^2=9, and margin 1. The b=2,c=1 control has I_infinity=15,
lambda=5, C_i^2=10, and margin 2. Each is excluded independently by the
theorem; no transport across their infinity-contact wall is used.

For completeness, finite-goodness at c=0 has an extra short exact check
beyond the squarefree resultant in v2. Put R(t)=F_2(p_1(t),q_1(t)). Then
gcd(R,R')=gcd(R,-9-2187*q_1^2)=gcd(R,-288-2187*q_1^2)=1.
The latter two gcds exclude intersections at an intrinsic node of either
component. Together with squarefreeness they certify nine distinct
transverse mutual nodes at smooth component points.

## 6. Exact boundary: nodal cyclic components with margin -3

Let zeta be a primitive cube root of unity and take D_1 union D_zeta,
with no relative translation. They are distinct, and their equation
difference is particularly simple:

    F_zeta-F_1=-9*(zeta^2-1)*y.

Their affine intersections are therefore y=0 and

    h(x)=x*(729*x^4+135*x^2+5)=0.                     (9)

There are exactly five simple roots: the quadratic in x^2 has nonzero
discriminant 3645 and nonzero constant, and x=0 is a further simple root.
At these points F_(a,y)=-9*a^5 is nonzero for a=1,zeta, so both components
are smooth. Their x derivatives agree and are

    F_(a,x)=5+405*x^2+3645*x^4.

This is 5 at x=0 and reduces to -10*(27*x^2+2) at the quartic roots.
It cannot vanish there: inserting x^2=-2/27 into that quartic gives -1.
Thus the tangent determinant is -9*(zeta^2-1)*F_(a,x)!=0. No intrinsic
node lies on y=0, since F_(a,y) there is nonzero. Hence the COMPLETE union
is nodal, with four self-nodes on each component and five mutual nodes.
Each individual complement is cyclic by C01--02, as required by the task.

In (8) the first and third terms vanish, while its second term has order
20, nonzero leading coefficient -9*(zeta^2-1). Equivalently, Bezout gives
I_infinity=25-5=20. Thus A=10, lambda=10, C_i^2=5 and margin 5-8=-3.
This falsifies a universal contact upper bound from affine nodality.
It does NOT prove the union group nonabelian, construct a finite action
with actual retained source labels, or exhibit a Keller source.

## 7. Frozen inputs, checks, and remaining implication

The math-frontier skill controls this packet's separation of a proved
sufficient adapter from its still-open applicability boundary. Repository
inputs below are under research/frontier-global-20260920/C/; no repository
state is promoted here. SHA-256 content pins:

    C01 382e2294276a3ab379f5776add5e53cc661748fec23088932416be872c825430
    C02 4d4511fb8cedf0a48c313c137e3a45f2f7e4f0fc5687a131de8d72daba52e93d
    C06 0dd66023cc7de2b9f894f522599598f5f5455d22f56183c55fb9ebdc43a1d8fb
    C08 28db56c6d80bddff32025e8dd964554acf2502980aaff88ccbc2b153284698c4
    C11 645832324c61cdabbf5a4f0e303b81fea29ac90bd8c5121ee0645d815ae0218c
    C16 4e19dd9c8d7432cf896538fbf252e201d38e915126f623723761000a381c83c5
    C18 08666e9c0d8ac0a4b382a4427f2bb989d6b9710903ae484cd53970e2421cd238
    C126 6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065

    /tmp/sol-cyclic-union-infinity-control-v2.md
    a56edecedcab4c968ebe1ad3518b5c37e56de2df3a640083fde1f8938694542f

An independent SymPy 1.14.0 exact check (exit 0) verified F_a(p_a,q_a)=0;
gcd(h,h')=gcd(h,27*x^2+2)=1; the three b=2 gcds above; and the leading
orders/coefficient 16/945 at b=2,c=0 and 15/(2187*c) under relative shift.
These are identity/calibration checks, not substitutes for Sections 2--4.
Fresh review should focus on the simultaneous resolution path argument,
the terminal multiplicity-one centers, and the imported Nori scope.

PROVED ADAPTER, pending fresh review: fixed common coprime degree pair,
complete nodal union, every finite pair intersection length >2nu implies
actual complement Z^h and excludes nontrivial Keller source monodromy.
FIRST REMAINING IMPLICATION: obtain adequate jointly generating cyclic
actual actions for nodal cyclic-component unions when some Nori margin
is nonpositive. The root-of-unity pair is an exact target-only test of
that missing mechanism, not a claim that any source condition survives.
