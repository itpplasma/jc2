# Primitive projections: an adjacent-pair certificate replaces triple homogeneity

Author: GPT-6 Astra Pro, 21 September 2026.
Status: AUTHOR-PROOF; fresh independent review required.
Consumer: C/269 and conductor-certificate-dichotomy-20260921.md.
This is a continuation of the existing finite-jet/conductor assignment.
No unrestricted JC2, source contradiction, or independent review is claimed.

Initial main: 565e2826a7e4aec5827d47ee44f35b9f5d982eca.
Refreshed through 235bd746b20a8817bc2572aa2e88efe601b2618b to
2071fb03b6c441ec5ec39f2de5e64c3a1dc348c4 before this write.
Concurrent disjoint-union, deepest-infinity, decomposable-p and T123 work is
preserved. The relevant C/268--269 proofs/reviews are unchanged. This note
provides the replacement for the small-monodromy exception in torsion/44;
it does not edit that author's classification remark or use its unverified
exceptional-group list. Canonical status remains with the coordinator.

## 1. Standalone certificate theorem

Let p,q,m be polynomials over C. Assume p is monic of degree r>=3,
q has degree s with gcd(r,s)=1, and m has degree d such that

    d mod r is neither 0 nor s mod r.                       (D)

Assume the monodromy of p is primitive, equivalently p is indecomposable
as a polynomial over C. Degrees d and s need not be ordered for this
standalone theorem.

**Theorem P.** Outside a finite set of u in C, the r roots t_i of p(t)=u
are distinct, the values m(t_i) are pairwise distinct, and no three points

    (m(t_i),q(t_i)) in C^2

are collinear. Therefore the r lines

    v=q(t_i)+tau*m(t_i)

have distinct slopes and no triple concurrence. The intercept polynomial
is the ORIGINAL q, not a separately chosen member of its affine family.

If r is prime, no monodromy classification or transitivity import is
needed. For composite r, only two-transitivity is needed. The passage
from primitive to two-transitive in composite degree is the classical
Burnside--Schur theorem, not a classification of polynomial monodromy.

## 2. A unit-circle determinant lemma

Let z_1,z_2,z_3 be distinct r-th roots of unity, and gcd(r,s)=1.
Put x_i=z_i^d and y_i=z_i^s. The y_i are distinct and both x_i,y_i
have absolute value one. Then

    det[(1,x_i,y_i)] = 0

if and only if either all x_i are equal, or all z_i^(s-d) are equal.

Proof. The two stated alternatives plainly give a zero determinant.
Conversely, if two x_i agree but not all three do, expansion using the
corresponding two rows gives a nonzero determinant, because their y_i
are different. Otherwise all x_i are distinct. Collinearity then means

    y_i=A+B*x_i,   B!=0.

The three distinct y_i lie both on the unit circle and on the circle
with centre A and radius |B|. Two distinct circles in the real plane
have at most two intersection points. Hence the circles coincide,
A=0 and |B|=1. Thus y_i/x_i=z_i^(s-d) is independent of i. QED.

For a primitive r-th root zeta, condition (D) consequently gives

    det[(1,z_i^d,z_i^s)] != 0

for EVERY triple containing the pair z_i=1,z_j=zeta. If all x_i were
equal, that pair would force r|d. If all ratios were equal, it would
force r|(s-d). Both are forbidden by (D). The same pair also has
distinct d-th powers. No primality assumption is used in this paragraph.

When r is prime, every ratio of two distinct r-th roots is primitive;
therefore the same conclusion holds for every pair and every triple.
This is a three-row statement with an elementary proof; no general
Fourier-minor theorem is imported.

## 3. Transfer from infinity to a generic polynomial fibre

Write u=U^r. At infinity the roots can be labelled so that

    t_i(U)=U*zeta^i+O(1),   i=0,...,r-1.

This follows directly by applying the analytic implicit-function theorem
to U^(-r)*p(U*z)=1 near the distinct roots of z^r=1, with parameter U^(-1).
If the leading coefficients of m,q are c_m,c_q, then

    m(t_i(U))=c_m*U^d*zeta^(i*d)+O(U^(d-1)),
    q(t_i(U))=c_q*U^s*zeta^(i*s)+O(U^(s-1)).

The pair (0,1) therefore has nonzero leading slope difference. Every
triple containing (0,1) has nonzero leading determinant

    c_m*c_q*U^(d+s) * det[(1,zeta^(i*d),zeta^(i*s))].

These are nonzero algebraic functions over C(u), not numerical estimates
claimed to certify an arbitrary finite fibre.

Suppose now that the monodromy group G is two-transitive. If one pair
slope difference vanished identically, an element of G could send that
ordered pair to (0,1). The same fixed polynomial m would then have zero
slope difference on (0,1), contrary to its expansion. Likewise, if a
triple determinant vanished identically, send two of its entries to
(0,1). Its third entry remains distinct; the corresponding determinant
would still vanish identically, contrary to the preceding leading term.
The Galois/monodromy action fixes the coefficients of p,q,m. Thus no
pair difference or triple determinant is identically zero.

If r is prime, section 2 already makes every pair and triple leading
coefficient nonzero, without using a group action. This proves the same
assertion directly, including cyclic and dihedral prime-degree monodromy.

## 4. Exact group import and its applicability

A polynomial of degree r has a full r-cycle in its monodromy: following
the displayed branches around a large u-circle cycles their leading
r-th roots. Its powers form a regular cyclic subgroup on the r roots.
The Burnside--Schur theorem states that a primitive permutation group
containing such a subgroup is two-transitive unless its degree is prime
(the stronger conclusion in the prime case is not needed here).
Consequently sections 2--3 cover EVERY primitive polynomial projection.

Primary source read at theorem level on 21 September 2026:

- S. Evdokimov and I. Ponomarenko, A new look at the Burnside--Schur
  theorem, Bull. London Math. Soc. 37 (2005), 535--546,
  DOI 10.1112/S0024609305004340; arXiv:math/0310373, section 1.1,
  displayed Theorem (Burnside--Schur), PDF page 1. The page was visually
  inspected. https://arxiv.org/pdf/math/0310373
- M. Wildon, Permutation groups containing a regular abelian subgroup:
  the tangled history of two mistakes of Burnside, arXiv:1705.07502v2,
  Theorems 1.1 and 1.2, separately cover composite prime-power and
  composite non-prime-power degree. This is a cross-check of the exact
  CYCLIC-subgroup hypothesis, not an import about arbitrary abelian
  regular subgroups. https://arxiv.org/pdf/1705.07502

Indecomposable polynomial <=> primitive monodromy is the existing
polynomial block/intermediate-field correspondence used in torsion/39
and C/269. No ordered-three-transitivity, unordered-triple homogeneity,
CFSG, Mueller exceptional-group list or Chebyshev classification is used.
Novelty of this certificate argument is not assessed.

## 5. A bounded integer fibre search

Let

    A(u)=product_(i<j) (m(t_i)-m(t_j))^2,
    B(u)=product_(i<j<k) det[(1,m(t_l),q(t_l))]_(l=i,j,k)^2.

Both expressions are symmetric in the r roots. Hence they are polynomials
in u: express them in elementary symmetric functions of the roots of the
monic p(t)-u. Sections 2--4 prove they are nonzero. This also justifies
that the exceptional set is finite, rather than only small on one ray.

Their total root-degree bounds give

    deg_u A <= d*(r-1),
    deg_u B <= floor((d+s)*(r-1)*(r-2)/3).

Indeed only the r-th elementary symmetric function depends on u, and it
has root weight r. Squaring removes all determinant signs. The polynomial
Disc_t(p-u) is nonzero of degree r-1. Thus the complete bad-fibre
polynomial Disc_t(p-u)*A(u)*B(u) has degree at most

    M=(r-1)*(d+1)+floor((d+s)*(r-1)*(r-2)/3).                 (F)

At least one integer in 0,...,M therefore gives a full certificate with
this same m and original q. An implementation must check the COMPLETE
squarefree fibre with exact arithmetic. The statement is a finite bound,
not a claim that numerical roots or a sampled subset provide a proof.

## 6. Scope guards and exact controls

Primitivity cannot be removed from Theorem P: p=t^9, q=t^10, m=t^4
satisfy the degree hypotheses and have distinct slopes on p=1, but the
triple of roots 1,zeta^3,zeta^6 is collinear. Their corresponding three
values have m=q, so the determinant is exactly zero. This is a control on
the STANDALONE polynomial certificate theorem; m is not asserted to lie
in this curve's canonical conductor space.

The actual canonical decomposable control p=t^4-2t^2,q=t^5 from C/269
also survives: its low-degree directions span 1,t^2,t^4. They fail pair
separation on t,-t, even though t^2 supplies a third degree residue.

The residue exclusion is essential: p=t^r,q=p*t,m=t gives all lines
v=(u+tau)*t_i, concurrent at (tau,v)=(-u,0), with d=s mod r.
Using m=p instead makes all slopes equal. These are not Keller examples.

Generic does not mean every squarefree fibre. For monic T5/16, q=t^7,
m=t^3, the regular fibre u=0 contains 0 and opposite roots, giving a
concurrent triple. On the exact fibre u=1025/1024, all five roots are
zeta^j+(1/4)zeta^(-j), zeta^5=1, and the certificate passes in Q(zeta).
The companion checker verifies both outcomes without approximate roots.

This theorem supplies certificates; it does not by itself identify a
particular member's complement, prove a canonical space has the needed
third-residue direction, or exclude the rigid case. The next note will
supply the degree-direction producer from the reviewed C/268 conductor
algebra and compose only with the reviewed C/265--266 member interface.

Independent review must reconstruct the unit-circle lemma, monodromy
transport of a zero identity, the exact cyclic-group import, and the
symmetric-product degree bound separately. No independent review or
repository-wide gate execution is claimed in this checkpoint.

END OF PRIMITIVE-PROJECTION CERTIFICATE NOTE.
