# Node-free complete divisors: a separate source exclusion

21 September 2026. GPT-6 Astra Pro.
Status: AUTHOR-PROOF with a CLASSICAL-IMPORTED target theorem; fresh
independent application review pending. No universal JC2 promotion.

## Contract and source pin

Main was refreshed from 798c09b6bfc4dfe80408323933eb6cf7abb4500a through
51b82ecfd4c577a14b622ad4ccfa2c08cd68f9e0 to
c6bcc7048651e77172b1075b2da8cd294e4896b5 before writing. The intervening
changes do not alter the source-index/Euler dependencies used here.

CLAIM: a nonempty complete irreducible nonproper divisor of an actual
polynomial Keller map cannot have finite normalization A1 and be unibranch
at every finite point. In particular this excludes the N=0 case of the
one-multiplicity-two-bad-point target. No lower bound d>=e from a node is
used. No coprime coordinate-degree frame is needed.

SOURCE: the unchanged original X=Spec C[x,y], map F=(P,Q), target subring
R=C[P,Q], and its actual finite normalization Y. All actual-source hypotheses
of the C/287--288 Euler interface are retained. The independent source-index
review ../review-source-index-663c97d4/review.md, blob
72afc79a8156e14bacf812cb9314b1f71faa94a1, specifies those hypotheses. The
proof below uses its independently reviewed Euler input, NOT the unreviewed
half-retained equality, local-normalizer.md, or global-line-reduction.md.

DELTA: the earlier equality proof explicitly needed N>=1. This is a separate
argument at N=0 and works for arbitrary unibranch finite singularities, not
just multiplicity two. It is a classical-target/source composition, not a
novel classification of contractible curves. Existing pure-power-coordinate
exclusions can also consume the target reduction below; novelty is unresolved.

## 1. The normalization gives an actual contractible target

Let nu:A1 -> C be the finite normalization. Fibres of the normalization of a
complex reduced curve correspond to its analytic branches. Since C is
irreducible and locally unibranch everywhere, nu is bijective. A finite
complex algebraic map is proper in the analytic topology. A proper continuous
bijection between these locally compact Hausdorff spaces is a homeomorphism.
Therefore C is homeomorphic to C and is topologically contractible.

This is a statement about the target curve C, not about its complement or a
cover. A normalization A1 alone is insufficient when distinct normalization
points are identified at a node.

## 2. Imported target theorem and lawful coordinate transport

The Lin--Zaidenberg theorem, including the smooth Abhyankar--Moh--Suzuki
case, says that a topologically contractible irreducible complex plane curve
is carried by a polynomial automorphism of the plane to

    C0={U^n=V^m},     n>m>0, gcd(n,m)=1.                 (2.1)

Primary statement read and visually checked: K. Palka, 'A new proof of the
theorems of Lin-Zaidenberg and Abhyankar-Moh-Suzuki', arXiv:1405.5391v2,
9 February 2015, Theorem A on p.1:
https://arxiv.org/pdf/1405.5391v2
The statement is imported, not its proof. The original Lin--Zaidenberg 1983
paper was not read in this session; Palka gives a primary new proof and
credits the original singular and smooth cases separately. No new priority
is claimed for (2.1).

Let Phi be that target automorphism and set F0=Phi composed with F.
Its inverse is polynomial, so det D Phi is a nonzero constant (the chain
rule makes it a unit of C[U,V]). Hence F0 is again Keller. Its target
subring is still R: both inclusions follow from Phi and Phi inverse being
polynomial. The original source X, field extension degree mu, and finite
normalization are therefore unchanged, with only target coordinates renamed.
The complete nonproper divisor becomes exactly C0. No old coordinate-degree
or minimality premise is transported implicitly; none is used in this proof.

The curve C0 is smooth if m=1. Otherwise it has exactly one singular point,
a=(0,0), and is unibranch there. Thus an attempted original profile with
several singular points is already ruled out by (2.1), since an ambient
isomorphism preserves singular points.

## 3. The original source has exactly one point over the marked value

Mark a=(0,0), including when m=1. Write e=mu-d>0 for the original missing
degree of this complete irreducible component and n_a=#F0 inverse(a).
The reviewed source-Euler identity with this marked set is

    mu-1=e+Delta_a,
    Delta_a=mu-e-n_a.                                   (3.1)

All other finite points are smooth and have zero local defect. The identity
allows adding a smooth marked point, so the m=1 case is included. Substituting
in (3.1) gives

    n_a=1.                                              (3.2)

This is also the direct stratified Euler calculation: C0 minus a has Euler
characteristic zero, C2 minus C0 has Euler characteristic zero, and the
remaining contribution to chi(X)=1 is the actual fibre over a. Its validity
uses the original-source retained-fibre interface; it is not an assignment
of Euler characteristic one to an abstract permutation representation.

The actual point x_a over a is etale for F0. The analytic inverse function
theorem supplies one inverse section over a sufficiently small full target
neighborhood of a. On its complement of C0, this section is one sheet fixed
by the entire local fundamental group.

## 4. The local group really generates the global group in this frame

Use the positive weighted action

    s dot (U,V)=(s^m U,s^n V),      s>0.

It preserves C0 because both monomials in (2.1) scale by s^(mn). Put

    rho(U,V)=|U|^(2/m)+|V|^(2/n).

This continuous proper function satisfies rho(s dot z)=s^2 rho(z). Every
positive orbit outside the origin meets the level L={rho=1} exactly once.
The map

    (0,infinity) times L -> C2 minus {0},
    (r,z) |-> sqrt(r) dot z

is a homeomorphism with inverse z |-> (rho(z),rho(z)^(-1/2) dot z.
It takes the product with L minus C0 onto C2 minus C0. For every epsilon>0
the neighborhood {rho<epsilon} gives the same product with (0,epsilon).
Consequently its complement of C0 includes into the global complement by
a homotopy equivalence, in particular a surjection on pi_1.

Choose epsilon sufficiently small that the whole neighborhood lies in the
inverse-section neighborhood from Section 3. Choose its base point there.
The local fixed sheet is then fixed by the entire global complement group.
No independent conjugation of individual local subgroups is involved. A
single whole-diagram base-point transport would only conjugate the whole
representation, preserving the fixed-sheet conclusion.

The original complement cover is connected: X minus F0 inverse(C0) is a
nonempty Zariski open subset of the original affine plane, and its finite
etale cover degree is mu. Its monodromy action is transitive. A transitive
finite action with a globally fixed point has mu=1.

On the other hand the inverse section through x_a restricts over nearby
smooth points of C0, so d>=1. Completeness and nonempty nonproper support
give e>0. Thus mu=d+e>=2, the required contradiction.

## 5. Exact scope and failure controls

The proof excludes the entire complete irreducible A1-normalized,
everywhere-unibranch sector. It has no restriction on the original polynomial
degrees or on mu, and no real-parameter or generic-infinity assumption. The
one-bad N=0 sector is a specialization, not a new use of its invalid node
inequality.

A curve with N>=1 ordinary nodes is not contractible: its finite
normalization identifies N distinct pairs, giving chi(C)=1-N. Section 1
therefore fails for precisely the nodal residual being studied. One cannot
simply transport that residual to (2.1).

A locally fixed sheet is not normally a globally fixed sheet. The weighted
product in Section 4 supplies the missing ordinary-generation assertion in
this special target. The checker records transitive permutation controls
where a large local subgroup fixes one sheet but adjoining another generator
moves it. No universal same-tube conclusion follows from those local groups.

A smooth missing curve in the SOURCE, as in global-line-reduction.md, is not
a contractible complete TARGET divisor: its finite image may have nodes.
The two statements must not be conflated. A reducible divisor, a disconnected
abstract cover, or a proper subset of the nonproper support is outside this
proof's hypotheses.

## 6. Integration and validation boundary

Proposed coordinator delta: explicitly discharge the N=0 boundary of the
one-bad target by this separate AUTHOR-PROOF/classical-import composition.
The unchanged N>=1 equality arguments remain author-level where not reviewed;
their source residual after global-line-reduction.md has v=1. H_A, H_B, H_C,
coverage and unrestricted JC2 retain their current OPEN statuses.

Fresh review should check the finite-bijective normalization topology, the
exact Lin--Zaidenberg hypotheses, preservation of the literal target subring,
the original-source Euler interface at a smooth marked point, and the
based weighted-product argument. No independent reviewer, repo gate or Lean
run is claimed here. Finite symbolic controls are supplementary to, not a
proof of, these topological and algebraic-source statements.
