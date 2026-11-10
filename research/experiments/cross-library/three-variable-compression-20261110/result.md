# Why the three-variable Keller map does not compress to the plane

2026-11-10. Read base: `52c595df5`. Independent review:
`review.md` (REPAIR; all eight repairs applied; no proof-graph node). Exact
checks: `check.py` (13/13 pass; sympy, rational arithmetic).

Object: the three-variable map T=(a,b,c) of
[control normalization](../../../../docs/control-normalization.md), Theorem C.
Earlier work: [Theorem AS](../../../../docs/all-affine-target-sections.md)
(9 Sep) shows that no affine plane section of this fixed map yields a plane
Keller map of degree greater than one. This packet does not repeat that. It identifies the mechanism of
the map, and proves that no plane Keller map of any origin can have the same
mechanism, with a reason that is specific to the plane.

**Verdict.** (1) The map is the universal simple root of binary cubics; its
source is swept by surfaces each mapped isomorphically into a plane. (2) A
plane Keller map with the analogous property, a field generator whose equation
over C(P,Q) has degree one in P and Q, does not exist for mu>1 (Theorem 1). The
proof needs the Euler characteristic of the plane and Riemann-Hurwitz on P^1.
(3) In every dimension n the nondegenerate class (coefficients g_0..g_n
linearly independent over C) is rigid: it forces mu=3 and n=3 (Proposition 2).
With dependent coefficients this fails: the product of the three-variable map
with an identity has the same generator in every n>=4. So the nondegenerate
mechanism exists in exactly one dimension and degree.

**BEFORE/AFTER.** Shown empty: hypothetical noninvertible Keller sources that
have a field generator of degree one in (P,Q). For the nondegenerate part this
adds no exclusion beyond the library: once steps (b)-(d) are available it
follows from row B13 with Abhyankar-Moh. The degenerate part (a) is
elementary. This class is not one of the recorded
profiles, and none of the survivors listed in PLAN section 2 changes. The
result is a calibration of the three-variable control, not a step on a
surviving profile.

## 1. The mechanism of the three-variable map

Notation: h=1+xy, and

    a=h^3 z+y^2 h(4+3xy), b=y+3x h^2 z+3xy^2(4+3xy), c=2x-3x^2 y-x^3 z.

VERIFIED (`check.py` 1-5; the first three restate Theorem C):

- J(a,b,c)=-2. With t=y+1/x one has g(t)=0 and g'(t)=2/x for
  g(T)=cT^3-2T^2+bT-2a. So the target is the affine space of binary cubics
  with middle coefficient -2, and a source point with x!=0 is such a cubic
  together with a simple finite root t.
- The equation g(t)=0 has degree ONE in (a,b,c). For fixed tau the cubics
  vanishing at tau form the plane Pi_tau: c tau^3+b tau-2a=2 tau^2. The surface
  {t=tau}={x(y-tau)=-1}, isomorphic to C* x C, is mapped isomorphically onto
  Pi_tau minus the line of cubics with a double root at tau.
- The map is affine-linear in z with direction vector (h^3, 3xh^2, -x^3), which
  depends on t=h/x only and is parallel to Pi_t.
- The remaining hyperplane x=0 is the root at infinity. It is mapped
  isomorphically onto the plane c=0, by (y,z) -> (a,b)=(z+4y^2,y). So the map
  is injective on a coordinate hyperplane. (Theorem AS already records this
  component.)
- The discriminant of g is the trace discriminant (C2). In projective terms
  the planes Pi_tau are the osculating planes of the twisted cubic of perfect
  cubes, the branch surface is its tangent developable, and the plane at
  infinity (middle coefficient zero) contains one tangent line of the twisted
  cubic without being an osculating plane. It meets the developable in that
  line and the cuspidal cubic b^3+27a^2c=0.

Completed picture. Let Z be the set of pairs (cubic, root in P^1). It is a
P^2-bundle over P^1 (the root), finite of degree 3 over the P^3 of cubics.
Let H be the preimage of the plane at infinity and R the locus where the
marked root is a double root. Then the source is Z minus (H union R). In the
fibre over tau these are two lines of the plane Pi_tau. They are distinct for
finite tau (fibre C* x C) and coincide for tau=infinity (fibre C^2, which is
x=0).

## 2. The plane has no map with this mechanism

**Definition.** Let F=(P,Q) be a Keller map of C^2 with
mu=[C(x,y):C(P,Q)]. A *linear generator* is a t in C(x,y) with
C(x,y)=C(P,Q)(t) and a relation

    g0(t)+g1(t)P+g2(t)Q=0,  g0,g1,g2 in C[T] without common factor, (g1,g2)!=0.

The relation is irreducible in C[P,Q,T] (degree one in P,Q, content one), so
it is the minimal equation of t and d:=max deg g_i=mu.

**Theorem 1 (PROVED HERE, author-only).** A Keller map of C^2 with a linear
generator has mu=1.

*Proof.* Assume mu=d>=2.

(a) Degenerate relations. If g0,g1,g2 are linearly dependent over C, the lines
L_tau: g0(tau)+g1(tau)P+g2(tau)Q=0 pass through one point q0 of P^2.
If q0 is affine, translate it to 0. Then P g1(t)=-Q g2(t) with g1,g2 coprime
of degree d. Write t=u/v with coprime polynomials u,v and G1,G2 for the
binary forms of degree d. G1(u,v) and G2(u,v) are coprime, because a common
factor divides u^N and v^N. Hence P=-k G2(u,v), Q=k G1(u,v) with a polynomial
k, and J(P,Q) is divisible by k, so k is constant. Then
J(P,Q)=k^2 J_hom(u,v) J(u,v), where J_hom is the Jacobian of the homogeneous
map (-G2,G1), a nonzero binary form of degree 2d-2>=2. J(P,Q) is a nonzero
constant, so J_hom(u,v) is one, and so is each of its 2d-2>=2 linear factors
alpha u+beta v. Then alpha du+beta dv=0, hence J(u,v)=0 and J(P,Q)=0.
Contradiction. If q0 is at infinity, a linear form l=beta P+gamma Q satisfies
l=r(t) with r rational of degree d>=2. A polynomial that is a rational
function of degree d of some t is r1(t1) with polynomials r1 of degree d and
t1. (Proof. Write t=u/v and r=A/B in lowest terms, with binary forms A,B of
degree d. As above A(u,v) and B(u,v) are coprime, so B(u,v) is a nonzero
constant, and so is each of the d linear factors of B. Two non-proportional
factors would make u, v and l constant. Hence B is a constant times the d-th
power of one linear form lambda, and lambda(u,v)=c' in C*. Choose a linear
form lambda' independent of lambda. Then t1=lambda'(u,v)/c' is a polynomial,
t1=m(t) for the Moebius map m(T)=lambda'(T,1)/lambda(T,1), and r1=r o m^-1 has
its only pole at infinity, so it is a polynomial of degree d.) Then dl
vanishes on r1'(t1)=0, contradicting J(l,.)!=0.

(b) The completed surface. Now g0,g1,g2 are independent. Homogenize them to
degree d in tau=[tau0:tau1] and put

    Z={(q,tau) in P^2 x P^1 : G0(tau)q0+G1(tau)q1+G2(tau)q2=0}.

The G_i have no common zero on P^1, so Z is a P^1-bundle over P^1 with fibres
the lines L_tau; it is smooth. The projection pi: Z -> P^2 contracts no curve
(independence), so it is finite of degree d, and the function field of Z is
C(P,Q)(t)=C(x,y). Hence pi^-1(C^2) is the normalization Spec A of the target
plane in C(x,y), and by Zariski's main theorem the source C^2 is an open
subset U of Z. Put T=Z minus U.

(c) Two boundary components. U is affine, so T has pure dimension one. Since
Pic(U)=0 and U has only constant units, the irreducible components of T form
a basis of Pic(Z)=Z^2. So T has exactly two components.

(d) Which ones. T contains pi^-1(line at infinity), whose horizontal part is
the section S_inf (the point at infinity of L_tau). T contains every curve
along which pi is ramified, because pi restricted to U is F and F is etale.
In the chart (tau,Q) with g1!=0, pi is (tau,Q) -> (-(g0+g2 Q)/g1, Q) and

    g1^2 dP/dtau = -(W(g1,g0)+Q W(g1,g2)),  W(f,g)=fg'-f'g

(`check.py` 6). So pi is ramified along the section S_D (the point where L_tau
touches its envelope), and S_D differs from S_inf because the lines are not
all parallel. Therefore T=S_inf union S_D and nothing else. In particular no
fibre lies in T, so: G1,G2 have no common zero on P^1, and pi is not ramified
along any fibre.

(e) Count. By the displayed formula, over a zero tau0 of W(g1,g2) either pi is
ramified along the whole fibre, which (d) excludes, or S_D meets the fibre at
its point at infinity, that is S_D and S_inf meet there. Over other tau they
are disjoint. (At tau=infinity and where g1=0 the same holds by symmetry.)
Hence the number N of points of S_inf cap S_D is the number of distinct zeros
of the homogeneous Wronskian of (G1,G2), a binary form of degree 2d-2
(`check.py` 7), and

    chi(U)=chi(Z)-chi(S_inf)-chi(S_D)+N=4-2-2+N=N.

The Wronskian is the ramification divisor of the direction map
delta=[G1:G2]: P^1 -> P^1, of degree d by (d). A point of ramification index e<=d is
a zero of the Wronskian of multiplicity e-1<=d-1<2d-2, so N>=2. But chi(C^2)=1. Contradiction. QED

**What the proof uses.** Flatness enters in (c) and (e): Pic=0, constant
units and chi=1 for the source plane. The Jacobian condition enters in (a), in
(b) through quasi-finiteness of F, which the open immersion needs, and in (d)
through S_D in T. The non-Keller map (t,Q) -> (-Qt-g0(t),Q) has the linear
generator t and source C^2; there T=S_inf union (fibre over infinity), S_D
stays inside the source, and the proof correctly stops at (d).

**Geometric reading.** Every zero of the Wronskian gives a fibre of t that is
a full affine line, mapped by F isomorphically onto a line. Riemann-Hurwitz
forces at least two such fibres, while the Euler characteristic of the plane
allows exactly one. Independently, Abhyankar-Moh and Gwozdziewicz (library row
B13) forbid even one for mu>1. Theorem 1 does not need B13.

## 3. Rigidity in every dimension

**Proposition 2 (PROVED HERE, author-only; not independently checked).** Let
F: C^n -> C^n be a Keller map, n>=2, with a generator t of the function field
over C(F1..Fn) satisfying g0(t)+sum g_i(t)F_i=0, the g_i of degree at most
d=mu>=2, without common factor and linearly independent over C. Then d=3 and
n=3.

*Proof.* As in (b)-(d): Z is a P^(n-1)-bundle over P^1, smooth, finite of
degree d over P^n, and C^n=Z minus T with T of exactly two components, namely
H=pi^*(hyperplane at infinity) and the ramification divisor R, both
irreducible and reduced, with no fibre in either. With F the fibre class,
Pic(Z)=ZH+ZF, H^n=d, H^(n-1)F=1 and K_Z=-nH+(d-2)F, so
R=K_Z+(n+1)H=H+(d-2)F. The pair (H,R) is a basis of Pic(Z) only if d-2=+-1.
d=1 contradicts independence, so d=3. Independence of n+1 polynomials of
degree at most 3 gives n<=3, and Theorem 1 excludes n=2. QED

For n=3 the g_i span all cubics, Z is the incidence variety of section 1, and
chi(Z minus (H union R)) is the number of fibres in which the two lines
coincide. A plane contains at most one tangent line of a twisted cubic, so
this number is 0 or 1, and it is 1 exactly for a plane at infinity that
contains a tangent line and is not an osculating plane. This matches the known map; a classification of
which such choices give C^3 is not claimed.

## 4. Answer to the question

The three-variable map works because a pencil of surfaces in the source is
mapped isomorphically into planes, with one member (x=0) mapped onto a whole
plane. In the plane the same construction gives a pencil of curves mapped
into lines, and the direction of the line is then a map P^1 -> P^1 of degree
mu. It must ramify at two or more points, each of which produces a full line
in the source, and the plane has room for exactly one. In three variables the
corresponding coincidence, two lines in a plane becoming equal, is a
codimension-two event that no Hurwitz count forces to repeat. It happens once.

## 5. What does not follow

- No statement about plane Keller maps whose generators all have equations of
  degree >=2 in (P,Q). For a general generator the fibres are mapped to
  curves, the completed surface has Picard rank above two, and (c)-(e) give
  the known boundary-class and Euler identities (library rows F1, G6).
- No new mechanism for the open profiles. The count in (e) is the
  Suzuki-type Euler identity for the pencil t, already listed in PLAN
  section 5; it is decisive here only because the fibres are lines.
- The degenerate case of Proposition 2 (dependent g_i) is treated only for
  n=2. For n>=4 that case is nonempty (product with an identity).

## 6. Archive search

`rg -i 'twisted cubic|osculating|tangent developable|universal root|binary cubic'`
over `docs` and `research`: hits concern binary-cubic models of other objects;
none identifies the control map with the universal root or states Theorem 1.
`proof_context.py ideas` with the same terms: no match. Both proof graphs and
the restriction library contain no row on field generators. Related recorded
facts: Theorem AS (plane sections, with x=0 as the only A^2 component), B13,
and the archived note that the three-dimensional control is injective on a
line yet noninvertible (C63:C_20260923_ROW8C_NQ_LINE_INJECTIVITY_H19_FLOOR).
