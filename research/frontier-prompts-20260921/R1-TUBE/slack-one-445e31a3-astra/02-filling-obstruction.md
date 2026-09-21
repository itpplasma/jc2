# A uniform filling obstruction at mu=2e, and the I<=1 composition

21 September 2026. GPT-6 Astra Pro.
Status: AUTHOR-PROOF, with an explicit AUTHOR geometric dependency.
No claim of independent review or of unrestricted JC2 completion.

## Contract, exact geometric premise, and provenance

Let 2<=r<s be coprime, put L=r+s, let e>=2, and mu=2e. Suppose an ORIGINAL
Keller source satisfies SP1--SP4 of
../source-equality-04b870fa-astra/one-smooth-prime-cap.md
(blob d0e458e2b18374ae5333b21acf825d74c21951d4 at source pin
445e31a339819ca9c6965733499bef12d0d34c78).

The proposed source-to-cap conclusion concerns the SAME connected exterior cover of the
positive (r,s) torus knot, with fibre degree one, e retained tori and one
missing torus. The retained caps fill primitive meridians m_i. On the
missing torus its actual primitive cap meridian is

    lambda=a*m_0-h,    a=(L-1)/e an integer >=1,               (SC)

and these very fillings give the original source-end S3. The positive
fibre h and positive target meridian m obey [h]=rs[m].

The result of this paper is that this package is IMPOSSIBLE for mu=2e.
SC is not inferred from numerical orders, a new source, or an abstract
filling. The incoming review-luna-79b4c117 FAILS the old marked collar and
cap identification while passing its local algebra. The replacement proof
is 03-marked-collar-repair.md in THIS packet, at AUTHOR-REPAIR status. Until
that replacement independently passes, this paper is a conditional filling
consumer with an author-level source composition. The old producer is not
used as though its failed bridge had passed. No status promotion is made here.

The transfer and degree-free cone identity below credit and reconstruct
T123/actual-gluing/07-global-transfer-and-six-cap-patterns.md
(blob 15ad30cadbd9dff2cec78a9417a75058decd0e2e). We use only its elementary
covering and filling calculation, NOT its broader singular-tail producer.
The new finite-contact source adapter is 01-source-extension.md. The
incoming review-marked-cap-3bacfcbf/review.md (blob
85a88990c735966c2bc6f7b3afc312080229e74a) accepts the marked cap at its
SP1--SP4 scope and finds the consumer algebra consistent, requesting the
explicit Section 3 congruence argument implemented below. The full new
contact-source composition is still not independently reviewed. The
arithmetic elimination below checks all placements of the remaining cones;
merely listing their possible orders would not be an exclusion.

## 1. Exact identities on the actual exterior cover

Write A_1,...,A_t>=2 for its genuine exceptional fibre orders. Each arises
from a cycle of one of the two exceptional target permutations, of orders
r or s; hence each A_i divides r or s and A_i<L. Because the fibre degree
is one, a cycle of length ell over the r-cone gives order r/ell, and similarly
for s. Order-one lifts are retained in all cycle counts, not called cones.

The cap slope in SC is non-fibre. Thus the filled manifold is an orientable
Seifert manifold. Its base genus must be zero: otherwise its fundamental
group surjects onto the nontrivial fundamental group of the closed base
surface. It has at most two genuine cones: quotienting by the fibre gives
the sphere-orbifold group, and any three cone orders >=2 give a nontrivial
triangle group (spherical, Euclidean, or hyperbolic). Additional cone
generators can be killed to obtain such a quotient. In particular

    t + 1_(a>1) <= 2.                                      (1)

If there are exactly two genuine orders A,B, the orbifold group has cyclic
quotient of order gcd(A,B); hence gcd(A,B)=1 is necessary for S3.

Transfer of the positively marked target relation [h]=rs[m] gives

    sum_(all boundary tori) [m_i] = mu/(rs) [h].             (2)

Indeed the transfer of m is the sum of its lifted cycle loops, each once;
h has mu one-turn lifts, all homologous to the covered regular fibre.
After imposing the retained meridians and SC, the rational fibre coefficient
is E_fill=mu/(rs)-1/a. A Seifert integral presentation eliminates the cone
variables and missing meridian, with respective pivots A_i and a. Therefore

    |H_1(filled;Z)| = a*product A_i * |E_fill|               (3)

when E_fill!=0. If E_fill=0 the fibre gives nonzero rational homology and
the filling is not S3. Formula (3) is the determinant of the INTEGRAL
presentation (one base relation and the exceptional-fibre relations), not
a deduction of integral homology from a rational relation alone.

There are e+1 boundary components. The orbifold covering Euler identity is

    2-(e+1)-t+sum 1/A_i = mu*(1/r+1/s-1).

Using mu=2e and ea=L-1, this rearranges, as in T123/07, to

    L*E_fill=1-t+sum 1/A_i-1/a.                            (4)

Consequently S3 requires

    L = |a*product A_i * (1-t+sum 1/A_i-1/a)|.             (5)

Every boundary component, including order-one lifts, was counted. No new
source Euler characteristic was assigned to the base-orbifold cover.

## 2. Eliminate a>1 and the zero/one-cone cases

If a>1, (1) leaves t=0 or 1. At t=0, (5) says L=a-1, hence a=L+1,
contradicting a=(L-1)/e<L. At t=1 with existing order A, (5) says
L=|a-A|. Since A<L, the only positive solution is a=A+L, again impossible.

Thus a=1 and e=L-1. If t=0, (5) gives L=0. If t=1 it gives L=A-1<L.
Both are impossible. Only t=2 remains. Denote its genuine orders by A,B:

    A,B>=2, gcd(A,B)=1, C0=AB>=6,
    L=2AB-A-B, e=L-1.                                     (6)

Substituting a=1,t=2 in (4), or using (6), gives

    E_fill=-1/(AB),  mu=rs*(AB-1)/(AB).                    (7)

Thus the sign is fixed; the opposite sign has not been discarded by fiat.
Each of A,B still has its actual origin in the r- or s-cone. We now treat
both possible placements, including the case in which both come from the
same target cone.

## 3. One exceptional lift over each target cone

Relabel A,B so A divides r and B divides s. Write r=A u, s=B v. All cycles
over r except the one giving A have length r; hence

    mu = r*n_r + r/A = A*u*n_r+u.

Likewise mu=B*v*n_s+v. Use the degree equation itself to avoid any
implicit modular cancellation: r+s=A*u+B*v=2AB-A-B and gcd(A,B)=1 give

    B*(v+1)=0 mod A,  A*(u+1)=0 mod B,
    v=-1 mod A,  u=-1 mod B.

These use inverses of B modulo A and A modulo B, not of u or v. Therefore

    u=B j-1, v=A k-1, j,k>=1.

Since r+s=2AB-A-B, necessarily j+k=2, so j=k=1. Thus

    r=A(B-1), s=B(A-1),
    mu=(A-1)(B-1)(AB-1), e=2AB-A-B-1.                     (8)

The equality mu=2e cannot hold. Put U=A-1,V=B-1. If U=1, its two sides
are V(2V+1) and 6V; equality would require V=5/2. The case V=1 is symmetric.
If U,V>=2, their difference is

    UV*(UV+U+V-4)-2U-2V+2
      >= 4(U+V)-2(U+V)+2 > 0.

This proves the contradiction for all integers A,B in this placement,
without a bounded enumeration or an assumption that A=r and B=s.

## 4. Both exceptional lifts over the same target cone

Rename the target cone orders R,S just in this paragraph, allowing R to be
the larger one; {R,S}={r,s}. Both A,B divide R, so their coprimality gives
R=AB u with u>=1. Equation (6) forces

    S=AB(2-u)-A-B>0.

Thus u=1 and S=AB-A-B. Since S is a target cone order, S>=2. By (7),

    mu=S*(AB-1), e=S+AB-1.

Their equality mu=2e would imply

    (S-2)(AB-3)=4.                                        (9)

Here AB>=6 and S>=2. The only possible positive divisor AB-3 of 4 that is
at least three is 4, which would give AB=7. This is impossible for A,B>=2.
The possibility S=2 also fails (9). This treats the remaining placement.
Together Sections 2--4 prove the claimed uniform filling obstruction.

## 5. Composition for every coprime source with I<=1

Let the complete irreducible nonproper divisor have finite A1 normalization,
coprime finite birational polynomial coordinate degrees 2<=r<s, and I<=1,
with all original-source interface hypotheses retained.

If I=1 and there is any multibranch point, 01-source-extension.md excludes
triple-or-higher points and a cusp meeting a smooth branch, and supplies
SP1,SP3,SP4 for every remaining two-smooth-branch contact order. SP2 is the
stated original coprime frame. The explicit marked-collar and disk repair in paper 03 supplies an
author proof of SC on that SAME source. Sections 1--4 contradict mu=2e. This covers any number of
ordinary nodes, tacnodes or higher smooth-branch contacts, and their complex
moduli. No realification or independent rewhiskering was used.

If I=0 and a multibranch point exists, (3) of the first paper gives
mu=e+1. At a point with b>=2 smooth branches the defect is zero, so
n_y=mu-b e<=1-e<0, using the complete-irreducible gate e>=2. This is impossible.

Finally, if no multibranch point exists, finite normalization A1 is a
proper bijection, hence a homeomorphism to C in the complex topology.
The separate source proof node-free-exclusion.md applies. For clarity its
classical target import and source suffix are as follows. Palka's Theorem A
(Lin--Zaidenberg, including Abhyankar--Moh--Suzuki) takes a contractible
irreducible plane curve to U^n=V^m by a polynomial target automorphism,
with coprime n>m>0. This changes neither the source nor target subring.
The marked origin then has exactly one original source point by Euler:
C minus origin and A2 minus C both have Euler characteristic zero. An etale
inverse section at that point fixes a local sheet. Positive weighted radial
scaling identifies a small complement at the origin with the entire global
complement, so that sheet is globally fixed. Connectedness forces mu=1,
contradicting nonempty complete missing support. The smooth case m=1 is
included by marking a smooth origin. No node inequality is used here.

Primary statement checked in this continuation: Karol Palka,
'A new proof of the theorems of Lin-Zaidenberg and Abhyankar-Moh-Suzuki',
arXiv:1405.5391v2 (9 February 2015), Theorem A, HTML introduction,
https://arxiv.org/html/1405.5391v2 . Only the exact theorem statement is
imported, not a claimed re-proof of its minimal-model argument. The full
original-source composition is also recorded in
../source-equality-04b870fa-astra/node-free-exclusion.md,
blob 477c1dc34ecbdbf5dc4078cb9a020c13ca451f91.

Thus this is a full AUTHOR candidate exclusion of the stated I<=1 coprime
sector, not merely a contact criterion whose existence is left unproved.
Its cap-producing dependency is explicitly author-level, and the new
contact adapter and this composition require fresh review. No review label
from the scalar source identity certifies that geometric dependency.

## 6. First remaining implication and promotion rule

The universal assigned R1 producer is not proved. This packet's residual is
intrinsic excess I>=2 (as well as reducible support and special infinity
outside this lane's stated frame). The immediate review gate is paper 03's
replacement of the failed SC marked collar and relative disk-cap bridge.
Until a fresh reviewer accepts that replacement, retain the valid
contact-unrestricted equality, Kummer normalization and arithmetic consumer
without promoting their source composition. The node-free argument is
separate and does not depend on SC.

Do not widen SC to several missing primes or a singular finite normalizer.
Do not infer I<=1 from canonical conductor rigidity. Keep the parent's exact
R1 definition and source passport; the conductor inequality alone is not R1.
Novelty: transfer and sphere-pattern calculus credit T123/07; node-free
classification is classical. Novelty of the source-contact extension and
this elimination/application is unresolved.
