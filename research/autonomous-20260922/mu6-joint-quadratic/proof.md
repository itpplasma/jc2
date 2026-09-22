# Two one-place curves of intersection two give a common ambient reflection

22 September 2026. AUTHOR-PROOF; independent review pending.
Controller-supplied base: `8f64b9b5b39a5c8edc00d0f447338cb81281fada`.
No claim of a lift of the reflection to the original Keller source.

## Claim and exact scope

Let f,g in C[X,Y] be reduced irreducible polynomials whose projective
zero curves each have exactly one branch at infinity. Assume their finite
intersection number is two. Then

    G=(f,g): A2 -> A2

is finite flat of degree two. Its nonidentity field automorphism extends
to a polynomial involution of the original plane. There are actual
polynomial coordinates x,y on that plane in which the involution is
(x,y)->(x,-y), and

    C[f,g]=C[x,y^2].                                      (1)

If, additionally, the two zero curves have polynomial A1 normalizations,
are immersed with only ordinary finite nodes, and their mutual
intersections are two distinct smooth transverse points, this gives the
joint descriptions in Sections 4 and 5 below.

For the reviewed actual mu=6 Keller profile, lawful target shears then
put C1 into normalization degrees

    (deg x,deg y)=(2m,km),   m>=5 odd, k>=3 odd.           (2)

In these coordinates C1 has (km-1)/2>=7 intrinsic nodes. This is a
necessary restriction, not exclusion of the entire profile. It does not
assert that either component is individually standardizable.

## 1. All joint fibres have the same scheme length

The primary curve inputs are Garcia Barroso--Ploski,
*An approach to plane algebroid branches*,
[arXiv:1208.0913v1](https://arxiv.org/pdf/1208.0913v1):
Theorem 2.2, printed pp9--11, and Theorem 8.4 with Remark 8.5,
printed p32. Their exact statements, hypotheses, and proofs were read.
The permissible characteristic condition on printed p22 is automatic
over C. The pencil theorem says that every translate f-a is irreducible
with one infinity branch, equisingular to that of f; similarly for g-b.
Degree-one polynomials satisfy this directly.

Write d=deg f and e=deg g. The infinity centers of the translates do not
move, since their highest homogeneous parts do not change. If the two
centers differ, every translated pair has no intersection at infinity,
and Bezout gives finite intersection de=2 for every pair.

Suppose instead that their center is the same point O. Let L be the
smooth branch of the line at infinity at O. For branches A,B other than
L, the exact logarithmic contact used here is

    D_L(A,B)=I_O(A,B)/(I_O(A,L) I_O(B,L)),
    D_L(A,A)=infinity.

Theorem 2.2 states its strong triangle inequality; equivalently the two
smallest of the three pairwise contacts are equal. The denominators are
intersection numbers with L, NOT branch multiplicities. Because each
projective curve has just this infinity branch, those denominators are
the projective degrees d or e.

Let A_a be the infinity branch of f-a, and B_b that of g-b. Distinct
members of the f pencil have no finite intersection, so Bezout gives

    D_L(A_a,A_a')=1 for a!=a',
    D_L(B_b,B_b')=1 for b!=b'.

The starting pair has

    D_L(A_0,B_0)=(de-2)/(de)=c<1.

Apply the strong triangle inequality first to A_a,A_0,B_0, then to
A_a,B_0,B_b. The smaller contact must stay c, and hence

    D_L(A_a,B_b)=c for every a,b.                          (3)

The same conclusion when a or b is zero is immediate. Equation (3)
also rules out coincident translated curves: coincidence would give
infinite contact. Thus every translated pair has no common component.
Its infinity intersection is de-2, so its affine intersection is two.
In particular

    dim_C C[X,Y]/(f-a,g-b)=2 for every (a,b) in C^2.        (4)

These are scheme lengths, including nonreduced fibres. The proof does
not assert that translated curves remain rational or nodal.

The same argument proves constant positive finite intersection I in
place of two. Only the quadratic case is consumed below.

## 2. Constant length really gives finiteness here

Equation (4) gives a surjective quasi-finite morphism G and a function
field extension of degree two. For the latter, restrict first to a
nonempty open where a dominant generically finite morphism is finite
flat: its generic rank equals the common closed-fibre length two.

Put A=C[f,g], B=C[X,Y], and let Bbar be the integral closure of A in
Frac(B). It is finite over A: normalization is finite for finitely
generated algebras over C. Moreover Bbar is contained in B, because B
is normal and an element integral over A is also integral over B.
The resulting birational map

    Spec B -> Spec Bbar -> Spec A

has quasi-finite first arrow: its fibres lie in fibres of G. By Zariski's
Main Theorem, a separated quasi-finite birational morphism to a normal
variety is an open immersion. The second arrow is finite of rank two.

The normal surface Spec Bbar is Cohen--Macaulay (Serre S2 in dimension
two). A finite dominant morphism from it to the smooth surface Spec A
is flat by miracle flatness. Thus each of its closed fibres has scheme
length two. The open subscheme Spec B already contains a subscheme of
length two in each such fibre by (4). An open subset of a finite scheme
is a union of its local Artinian components; omitting any point omits a
strictly positive length. No closed point can be omitted. A nonempty
closed complement in a finite-type C-scheme has a closed point, so the
open immersion is surjective. Therefore B=Bbar, proving finiteness and
flatness of G.

The standard algebraic inputs can also be located in the Stacks Project:
[Zariski's Main Theorem, algebraic version](https://stacks.math.columbia.edu/tag/03GS)
and [Lemma 10.128.1, miracle flatness](https://stacks.math.columbia.edu/tag/00R3).
The latter's hypotheses hold locally with dimensions 2=2+0 at closed
points. Its statement and proof were checked; no properness is inferred
merely from a finite special fibre.

## 3. The deck action is an actual ambient reflection

The quadratic characteristic-zero extension Frac(B)/Frac(A) has a unique
nonidentity involution sigma. Integrality is preserved by sigma; since
B=Bbar, sigma preserves B, giving a polynomial automorphism of A2.
Furthermore

    B^sigma=A:                                           (5)

an invariant element belongs to Frac(A), is integral over A, and hence
belongs to the integrally closed ring A.

For polynomial linearization, use the actual amalgamated-product
statement in Stephane Lamy, *A geometric proof of Jung's Theorem*,
[author's English translation](https://www.math.univ-toulouse.fr/~slamy/stock/jung_translation.pdf),
Theorem 2 p1 and Section 4.2 p15, both read at their exact statements and
the latter proof. It gives Aut(A2)=A_aff *_(A_aff intersect E) E, where
E consists of (x,y)->(a x+P(y), b y+c).

Here is the finite-order consequence rather than an assumption of
formal linearizability. In an amalgam, conjugating and shortening ends
reduces any element either to a factor or to a cyclically reduced word
of length at least two. All powers of the latter remain reduced, of
positive increasing length, so it cannot have finite order. Thus sigma
is polynomially conjugate into A_aff or E.

An affine involution has a fixed point by averaging a point and its
image. Translate to it and diagonalize the linear involution. For a
triangular involution first translate y so its second component is b y,
b=+1 or -1 (if b=1, the translation constant is zero). Its first
component is a x+P(y), a=+1 or -1, and

    a P(y)+P(b y)=0.

If a=-1, P(b y)=P(y); the coordinate x'=x-P(y)/2 gives x'->-x'.
If a=1,b=-1, P is odd; x'=x+P(y)/2 gives x'->x'.
If a=b=1 the identity condition forces P=0. Consequently every
nontrivial sigma here is polynomially conjugate to a diagonal sign
involution. The case (-x,-y) is impossible: its invariant ring is
C[x^2,xy,y^2], whose local ring at the origin has dimension two and
cotangent dimension three, whereas (5) is a polynomial ring in two
variables. Up to exchanging coordinates, sigma=(x,-y).

Now (5) proves (1). Thus f=F(x,y^2), g=H(x,y^2), and (F,H) is a
polynomial automorphism of the quotient plane with coordinates (x,v).
This is an equality of actual subrings, not an abstract ring adapter.

## 4. Simultaneous parity and the embedded quotient lines

Write C_i={c_i=0}, with c_1=f,c_2=g, and assume the extra nodal A1
hypotheses in the claim. Each C_i is invariant under sigma. Its quotient
is the corresponding coordinate axis of Spec C[f,g]. The restriction
of the finite flat map to this axis is still rank two, so sigma acts
nontrivially on its function field and its normalization. A nontrivial
involution of A1 has an affine parameter t_i in which it is t_i->-t_i.
Therefore, in the SAME reflection coordinates for both components,

    x|C_i=P_i(t_i^2),  y|C_i=t_i H_i(t_i^2).              (6)

Reynolds averaging makes passage to invariants of B/(c_i) exact.
Indeed an invariant class can be lifted and averaged with its sigma
image; and (c_i) intersect B^sigma=c_i B^sigma because c_i is invariant
and B is a domain. Hence

    (B/(c_i))^sigma=A/(c_i)=C[c_j], j!=i.

On the normalization, c_j is an invariant polynomial of degree two,
since its zero divisor has total degree two. Thus c_j=alpha_i t_i^2+
beta_i with alpha_i!=0. Setting s=t_i^2 gives the exact equality

    C[P_i(s), s H_i(s)^2]=C[s].                          (7)

In particular this pair is an actual polynomial embedding of a line in
the quotient plane. It is stronger than merely having a degree-two
element in C[C_i].

Also C[C_i]=C[t_i^2,t_i H_i(t_i^2)]: (7) recovers t_i^2 from x,y^2,
and (6) gives the reverse inclusion. Immersion and the ordinary-node
condition force H_i(0)!=0 and all roots of H_i simple. Its roots give
exactly the opposite normalization pairs that are identified. Therefore

    delta_i=number of intrinsic nodes=deg H_i,
    deg_t y=2delta_i+1.                                 (8)

All intrinsic nodes of both components lie on the same genuine
coordinate line y=0. No node coordinates are silently identified: an
identification of two distinct opposite pairs would not be an ordinary
node and is excluded by hypothesis.

## 5. The remaining joint almost-square condition

The fixed line R={y=0} maps isomorphically to a polynomially embedded
line in Spec A: in the quotient coordinates (x,v) it is v=0, and (F,H)
is an automorphism. Thus, with z=x on R,

    b_i(z)=c_i(z,0),  C[b_1,b_2]=C[z].                  (9)

Its intersections with C_i comprise one simple point (the fixed point
t_i=0 on the normalization) and delta_i nodes, of intersection
multiplicity two each. To check this directly, H_i(0)!=0 makes y have a
simple zero at t_i=0. At each nonzero simple root of H_i, y has a simple
zero on each of the two node branches. The quotient embedding (7)
ensures P_i' is nonzero there, so the branches are indeed transverse to
y=0. Consequently

    b_i(z)=lambda_i (z-a_i) h_i(z)^2,
    lambda_i!=0, h_i squarefree, h_i(a_i)!=0.            (10)

Finally gcd(b_1,b_2)=1. The fibre G^{-1}(0,0) consists of the two given
distinct transverse points, both of length one. A point on R is a branch
point of the degree-two reflection quotient and would alone contribute
length two to its fibre. Neither mutual intersection can lie on R.

Equations (9)--(10) are a precise joint embedding constraint. They do
not by themselves, in this proof, produce an ambient degree-two
coordinate on one of the original components. Quotient coordinate
changes that alter the axes do not preserve the marked components.

## 6. Actual target descent and the mu=6 consumer

Fix a nodal C_i and put m=deg P_i and n=2delta_i+1>=3. By (7) and the
Abhyankar--Moh line embedding degree theorem, m divides n or n divides
m. The exact primary statement used is Garcia Barroso--Ploski,
Theorem 6.9, printed p24: degrees of a polynomial line embedding divide
one another in characteristic zero. Its embedding hypothesis is (7),
not the generally false assertion that the nodal curve is an embedded
smooth line.

Whenever n divides m, cancel the leading coefficient of P_i by the
actual target automorphism

    (x,y) -> (x-lambda y^(2m/n), y).                    (11)

On the quotient line this replaces P_i(s) by
P_i(s)-lambda(s H_i(s)^2)^(m/n), strictly lowering m. It commutes with
the reflection, leaves y and H_i unchanged, and preserves (7). Iterate.
The process cannot end at m=0: (7) would then say C[s H_i(s)^2]=C[s],
impossible for n>=3. Thus it ends with 0<m<n and m dividing n. Both m
and n are odd, and n=km for an odd k>=3. This gives an actual ambient
degree pair (2m,km), not just numerical semigroup generators.

Now C1 is the labelled ramified component of the reviewed mu=6 profile.
Every change used above is an automorphism of its original target plane.
Postcompose the same original Keller map with it: its determinant
remains a nonzero constant, the function-field degree remains six,
the retained/missing local profile and component labels transport, and
all nodes and the two smooth transverse mutual intersections transport.
For each new projection the generic source genus and pole data must be
recomputed; no old projection genus is held fixed. The reviewed Lemma T
therefore applies to the transformed original source and gives

    2m>=6+g_direction>=6.

As m is odd, m>=3. If m=3, then x|C1=P_1(t^2) with P_1 cubic, and
n=km>=9, delta_1>=4. This is exactly the parity/bitangent situation of
reviewed Corollary E1. Explicitly a nonzero critical value parameter s_0
of P_1 produces two contacts at t=+/-sqrt(s_0); a critical point at zero
produces contact at least four at t=0. The paired points are smooth:
at a root of H_1, (7) forces P_1'!=0. Thus Lemma T(c) forces projection
degree at least seven, contradicting 2m=6. Hence m>=5, proving (2).

No lift of sigma, G, or the quotient automorphism to the original
Keller source was used or constructed. Only genuine target automorphisms
were postcomposed with that source. In particular G itself is not a
Keller map and is not substituted for the source.

## Control, provenance, and next gap

The frozen degree-(6,9) four-node curve with its degree-(2,3) nodal
companion satisfies the geometric theorem. Its deck reflection is the
displayed sign change of the second coordinate after the recorded affine
shear. For C1 it gives m=3,n=9, and it fails precisely the actual-source
bitangent consumer; the geometric theorem must not exclude it. The
ambient-adapter countercontrol stays valid and unchanged.

There is an explicit ring oracle for this control. Put P(u)=u^3-2u,
rho=1/sqrt(3), k=8rho^3, and

    V=y^2-4x^3+4x,  f=x-P(V),  g=V-k.

Then V=g+k, x=f+P(g+k), and
y^2=g+k+4(f+P(g+k))^3-4(f+P(g+k)). Hence the coordinate ring is
explicitly free over C[f,g] with basis 1,y. On the fixed line,

    b_1(z)=z(8z^4-12z^2+3)^2,
    b_2(z)=-4(z-rho)^2(z+2rho).

Exact arithmetic in the existing audit-venv verified these identities,
their coprimality, and the original control parametrization. This checks
the theorem against a separately explicit finite quadratic algebra; it
does not replace the universal proof.

For a negative mutation, discard the second one-place hypothesis. The
pair (x,(x-1)y^2-1) has finite zero-fibre intersection two, but is not
proper: (x,y)=(1+s^-2,s) escapes as s tends to infinity and maps to
(1+s^-2,0). The second zero curve is irreducible with normalization C*,
not A1, and has two places at infinity. Its translated fibre over
(1,-1) is a whole line. Thus the one-place input, not merely the small
special intersection, is doing real work in Section 1.

The source proof and scoped review used here are
`research/unblock-round-20260920/torsion/workers-20260921/RED-mu6-profile/02-result.md`
and its `review-luna-20260922/review.md`, respectively, with SHA256

    bab5c1350c7091362e000f73c393491cb8286b9a3c086589efc2765275ea095d
    9bf96649704cfe3365bd5a7a5e9589c4d61f78554617411ccac24227c718f549

The review's earlier caution about an unverified general semigroup
classification is not bypassed: only the exact embedded-line theorem
is imported here, after constructing its embedding (7).

The next gap is the joint constraint (9)--(10): does that embedded pair
of coprime almost-squares force a standardizable original component, or
otherwise contradict the surviving original-source bounds? This proof
does not answer it. If terminal m=1 is independently obtained for C2,
(6) gives the actual standard presentation needed by the frozen all-genus
section consumer. A common ambient reflection alone is not that adapter.
