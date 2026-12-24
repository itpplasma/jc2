# Scope notes to the series A normalizer packet

2026-11-11. Author-only additions to [result.md](result.md) ("the packet"),
kept separate so that the reviewed text stays frozen. One fresh-reader pass
for readability and status labels; no mathematical review.

Scripts and logs: `a1_census.py`, `a1_pattern.py`, `gamma_check.py`,
`prop_case.sage` (all in `scope.log`); `explore_type162.sage`
(`explore_type162.log`); `bridge_check.py` (`bridge.log`);
`residue_functional.py` (`residue.log`); `ggv_resonance.py`
(`resonance.log`); `kindS.sage` (`kindS.log`); `kindS_weighted.py`
(`kindS_weighted.log`); `residue_moments.py` (`residue_moments.log`);
`ggv_general.sage`
(`ggv_general.log`, n = 1 only).

Notation. (x,y) is a polynomial frame of the source plane, E the missing
prime, e its index, A the full normalization, Y = Spec A, all as in the
packet; X = x^3 y - x, z = x^2 y; (r,v) is the chart of the packet's
section 3, and n = deg beta = (R-1)/2 its degree parameter (R odd >= 3 the
index of series A). Status words: VERIFIED = exact script or hand
computation named next to it; INFERENCE = deduction from verified
statements that was not checked independently; HYPOTHESIS = conjectural;
RECALLED = from memory. Orevkov's parameters N, a, n_O (his n), S1, d1, d2,
k0, k1 are those of his Proposition 2.5 as used in section 2 of the
[pole-count packet](../../cross-library/orevkov-family-pole-count-20261110/result.md):
N is the geometric degree, a = -v(x) on the dicritical, n_O the
ramification index e, and k0, k1 the numbers of branches of P = c and Q = c
at the boundary curve V1 that maps onto the line at infinity.

## 1. The normalizer is shared by many more solutions than series A

Proposition 1 of the packet uses only: one missing prime E, a coordinate x
with v_E(x) = -1, index e = 2 (which fixes the degree of the bundle), and
row C1 of the restriction library for the position alpha2 = 0 (review, S1:
residue degree one is not used). In Orevkov's one-dicritical list these are
the solutions with (a, n_O) = (1,2). VERIFIED (`a1_census.py`, on the
author-only enumerator of the pole-count packet, N <= 60): 227 solutions,
124 with a = 1, of which 67 have (a, n_O) = (1,2); the 67 solutions have 53
distinct degree pairs. Series A is 9 of the 67. Examples outside series A,
all with maximal degree above 125: (140,56), (104,156), (224,84), (112,196),
(308,112).

So a Keller pair realizing any of these 67 solutions, or any later solution
with (a, n_O) = (1,2), would lie in the one ring
`A = C[y, xy, x^2 y, x^3 y - x]`, and

    (Q-A)  does A contain a pair P, Q with J(P,Q) a nonzero constant?

is one question for all of them. A positive answer is a counterexample to
JC2; a negative answer removes every counterexample with one missing prime
of index 2 along which a coordinate has a simple pole, in all degrees.

For a = 1 and general index e the same argument gives the A^1-bundle of
degree -(e+1) over P^1 glued by w = x^(e+1) y - q(x), q in the span of
x, ..., x^e, with canonical class (e-1)E; row C1 forces deg q <= e - 1.
As abstract surfaces these are the Danilov-Gizatullin surfaces of index
e + 1 (INFERENCE, literature check section 3). Author-only, not reviewed,
not worked out further.

## 2. The second chart is one elementary automorphism away

In the coordinates (X,z), which are a chart of Y on X != 0, the vector field
X^2 d/dz is a locally nilpotent derivation of A with kernel C[X] (the
fibration X: Y -> A^1, of which E is a section). Its time -1 flow
gamma: (X,z) -> (X, z - X^2) is an automorphism of Y, and

    r = - gamma^* y,      v = - gamma^* x        (VERIFIED, gamma_check.py).

So, under the packet's entry hypothesis, series A pairs become cubic and
quadratic in x after the single automorphism gamma: (P o gamma^-1, Q o gamma^-1)
is a pair in A with Jacobian kappa (x^4 y - x^2 + 1) in the frame (x,y).

Y has at least two kinds of A^1-fibrations over the line: those like y
(special fibre with multiplicities 1 and 2; E lies in it, or meets the
general fibre 4 times after gamma), and those like X (special fibre
reduced, E a section). RECALLED, not checked, source not located: a theorem
of Flenner, Kaliman and Zaidenberg that the Danilov-Gizatullin surface of
index m carries exactly m - 1 conjugacy classes of A^1-fibrations over the
line; for index 3 it would say that these two kinds are all.

## 3. Other fibre degrees along r

Write P = sum A_i(r) v^i, Q = sum B_j(r) v^j for P, Q in A, of degrees p, q
in v (the fibre coordinate of r). The coefficient of v^(p+q-1) in
J_(r,v)(P,Q) = kappa (r v^4 + v^2 - 1) shows p + q >= 5, with a
non-degenerate top coefficient exactly when p + q = 5.

- (p,q) = (4,1) and (1,4) are impossible (VERIFIED by hand): membership in A
  forces A4 to vanish to order 2 at r = 0 (the weight-2 part
  v^2 (A2(0) + A4'(0) r v^2) must be divisible by (1 + r v^2)^2) and
  B1(0) = 0, so A4' B1 - 4 A4 B1' = O(r^2) cannot equal kappa r.
- (p,q) = (3,2) and (2,3): excluded for n <= 3 in the packet (reviewed) and
  for n <= 7 in `higher-n/` (author-only), under 2 deg_r P != 3 deg_r Q;
  open beyond.
- Brute force with general supports and the membership conditions only
  (VERIFIED, `prop_case.sage`): no solution with
  (deg_r P, deg_r Q) <= (3,2), (4,3), (5,3), which includes the first
  proportional case (3,2). (6,4) did not finish in 100 s.
- p + q >= 6: the leading coefficients satisfy A_p^q = c B_q^p; not treated.

## 4. A pattern in the 67 solutions: one chart type per solution (HYPOTHESIS)

For a polynomial c(X) of degree d the flow delta_c: (X,z) -> (X, z + c(X) X^2)
is an automorphism of Y (gamma is c = -1). In the chart delta_c^*(x,y) the
curve E has equation 1 - c(X) x^2 (x^2 y - 1) = 0, of degree 3d + 4 in the
fibre coordinate x (VERIFIED by hand). So for a pair in A with fibre degrees
(p,q) in that chart, p + q - 1 >= 3d + 4, with a non-degenerate top
coefficient exactly when p + q = 3d + 5.

VERIFIED numerically (`a1_pattern.py`): for 66 of the 67 solutions the
number k = gcd(deg P, deg Q)/4 is of the form 3d + 4, and
(p,q) := S1 (k0,k1) satisfies p + q - 1 = k, with p divisible by 3 and
q = 2 mod 3. The exception is (1144,208), the only one with d2 = 2. Types
(d;(p,q)) that occur: (0;(3,2)) nine times (series A), (1;(6,2)) thirteen
times, (1;(3,5)) three times, then d up to 10.

HYPOTHESIS, not proved: each such solution is, in the chart delta_c with
deg c = d, a pair with fibre degrees (p,q) and non-degenerate top
coefficient, as series A is for d = 0. If so, (Q-A) for this class splits
into one family of one-variable systems per type (d;(p,q)), each of the kind
of Theorem 5, and each needing an argument for all degrees. That Orevkov's
(k0,k1) are the fibre degrees is checked for consistency only, for series A
with R = 3, 5, 7 (packet, section 9).

In the published lists these are known families: the degrees 28(3m-1, m)
of type (1;(6,2)) are family F11 of the corner (7,21) in Guccione, Guccione,
Horruitiner, Valqui 2017 (exchanged), and (140,56) is one of the 34 pairs
with maximal degree at most 150 that their list leaves; 28(4,7), 28(7,12),
... of type (1;(3,5)) are their F10, Heitmann's (3k+1, 5k+2) (literature
check, follow-up). EXPLORATORY (`explore_type162.sage`, with a
planted-solution control): for type (1;(6,2)) at its lowest level, degrees
(140,56), with the supports that the hypothesis predicts (P under the edges
(0,2)-(2,6)-(5,0), Q under (1,2)-(2,0), exponents (i,j) of y^i x^j) and
c1 = 1, the Jacobian equation
J(P,Q) = kappa (1 - c0 x^2 (z-1) - x^3 (z-1)^2) has no solution, with and
without the membership conditions. This excludes nothing until the normal
form is proved for that family.

## 5. What a proof of (Q-A) would need

Not done. HYPOTHESIS: the relevant charts are the planes delta^*(x,y) for
automorphisms delta of Y, and a pair is governed by its fibre degrees in
these charts; series A sits at the chart gamma with fibre degrees (3,2),
where the top form is non-degenerate. Missing: a descent that brings an
arbitrary pair in A to such a chart, or a classification of the charts with
non-degenerate top form; and an all-degree argument for even one type.

## 6. Prior art, and a dictionary between the two literatures

Notation for this section only. GGV = Guccione, Guccione, Valqui. Their
constants mu0, ..., mu3 are not the geometric degree mu; their polynomials
A(y), q1(y) are not the ring A. In the dictionary (x,y) are GGV's variables,
which for mu = (mu0,mu1,mu2,mu3) = (-1,0,1,0) are the packet's (v,r), and
(xt,yt) is the frame of the packet up to the sign of y.
W(a1,a2) := C[y, xy, x^2 y + a1 x, x^3 y + a1 x^2 + a2 x] is the ring of the
affine A^1-bundle over P^1 with base coordinate x and transition
w = x^3 y + a1 x^2 + a2 x at x = infinity; its complement curve is the fibre
t = 1/x = 0, on which w is a coordinate. "Tangent position" means a1 = 0,
"secant position" a1 != 0 (the fibre is the tangent, resp. a secant, of the
conic of Proposition 1 at the blown-up point).

The [literature check](literature-check.md) shows that the main statements
of the packet are published, in two bodies of work that do not cite each
other.

- Surface side. The ring of the packet is W(0,-1) (Wright 1997, read in
  full in section 8; Cassou-Nogues 2001, Theorem 1). Wright conjectures that no
  ring of this kind contains a Keller pair and proves it for a1 != 0; for
  m = 3 that is the position alpha2 != 0 excluded by row C1 in section 1 of
  the packet. Rodriguez Diaz (2024, preprint) states that a normalization
  with one missing prime is the Danilov-Gizatullin surface of index 3 and
  calls a1 = 0 "the simplest unknown case of Wright's conjecture". This is
  question (Q-A).
- Polygon side. Series A is Heitmann's corner (12,4) family. GGV 2017,
  Theorem 8.12: if the minimum of gcd(deg P, deg Q) over all counterexamples
  is 16, then some counterexample yields P6 cubic and Q6 quadratic in x with
  [P6,Q6] = j := x^4 y + mu3 x^3 + mu2 x^2 + mu1 x + mu0, mu0 != 0. GGV 2013
  reduce this to one Abel equation (3.8) with conditions (3.9), which for
  mu3 = mu1 = 0 is, with A = r U, q1 = 2 r beta, mu2 = 1, mu0 = -1, equation
  (III) of the packet (VERIFIED by hand). They report computer solutions
  for deg q1 = 2, 3, 4, which are n = 1, 2, 3, all with mu0 = 0 (and, in
  their degree convention, mu1 = mu2 = 0), could not do deg q1 = 5, state
  without proof that mu1 = mu2 = 0 implies mu0 = 0, and conjecture that
  every solution has mu1 = mu2 = 0, which would give a minimal gcd above 16.

So Propositions 1, 4, 6 and Theorem 5 of the packet are rediscoveries, and
R = 7 is not a new exclusion. Not found in the literature searched: the link
between the two sides. It is the chart (r,v) of the packet's section 3, and
it gives a dictionary.

**Dictionary.** VERIFIED (`bridge_check.py`): for every mu with mu0 != 0
the map

    (x,y) -> (xt, yt) = ( x/j ,  -j^3/x^4 + G(j/x) ),
    G(I) = I^4/mu0 - (mu1/mu0) I^3 - mu2 I^2 - (mu0 mu3 + mu1 mu2) I,

has polynomial second entry (degree 16) and Jacobian j; along E = {j = 0},
with t = 1/xt, yt = g1 t + g2 t^2 + (g3 - 1/x) t^3 + ... with
(g1,g2) = (-(mu0 mu3 + mu1 mu2), -mu2); and for mu = (-1,0,1,0) this is the
chart (v,r) of the packet. Hence a pair (P6,Q6) with [P6,Q6] = j has
Jacobian 1 in the coordinates (xt,yt), in which E is a prime with
v(xt) = -1 of index 2 in position (alpha2,alpha3) = (g1,g2). INFERENCE:
the plane (xt,yt) is then the chart of the surface of W(a1,a2) with (a1,a2)
proportional to (mu0 mu3 + mu1 mu2, mu2), and GGV's pair is the given
Keller pair read in the second chart (x,y) of that surface (not checked
against their construction, whose composite the literature check computed).

**Membership.** GGV's normalization and (3.9) give q1(0) = p2(0) = mu3 and
p1(0) = mu2 (literature check, follow-up F4, their inference; I checked
q1(0) = p2(0) = mu3 from A(0) = -mu3^2/4). These are the conditions for
P6 = x^3 y + x^2 p2 + x p1 + p0 and Q6 = x^2 y + x q1 + q0 to lie in
W(mu3, mu2).

**A residue functional.** Author proof, spot-checked on six random pairs
(`residue_functional.py`). For P, Q in W(a1,a2) the form P dQ is regular on
the surface. On the plane, J(P,Q) dx^dy has the primitive
theta_J = -(integral of J dy) dx, and P dQ - theta_J is closed, hence
exact. Along the complement curve, in the coordinates (t,w) with x = 1/t,
y = w t^3 - a1 t - a2 t^2, the coefficient of dt/t in theta_J (its residue;
a polynomial in w) is therefore zero. For J = sum c_ik x^i y^k this
coefficient is

    Lambda(J) = sum_(i,k) c_ik/(k+1) * [coefficient of t^(i+1) in (w t^3 - a1 t - a2 t^2)^(k+1)],

so Lambda(J(P,Q)) = 0 identically in w for all P, Q in W(a1,a2). Two
evaluations:

- Lambda(1) = -a1: a ring W(a1,a2) with a1 != 0 contains no Keller pair.
  This is the case m = 3 of Wright's Theorem 3.3, and the case of one
  missing prime with M = 1, e = 2 of row C1.
- Lambda(x^4 y + mu3 x^3 + mu2 x^2 + mu1 x + mu0)
  = -a1 mu0 - a2 mu1 + w (mu2 - a2): a pair in W(a1,a2) with this Jacobian
  has a2 = mu2 and a1 mu0 + mu1 mu2 = 0.

Consequences for GGV's problem:

1. Every solution of (3.8), (3.9) satisfies mu0 mu3 + mu1 mu2 = 0. Two
   derivations: the functional with the membership paragraph (INFERENCE as
   far as that paragraph is); and, for mu3 != 0, directly from (3.8) as
   transcribed in the literature check: its orders y^2 and y^3 give
   A''(0)/2 = -3 mu1/mu3 and then 6 (mu0 mu3 + mu1 mu2)/mu3 = 0 (VERIFIED,
   `ggv_resonance.py`; the coefficient of y^3 does not contain A'''(0),
   which stays free). For mu3 = 0 GGV note mu1 = 0. The relation is not
   stated in GGV 2013. It is the vanishing of the class of dP^dQ in the
   second de Rham cohomology of the surface, which has rank one.
2. With mu0 != 0 the remaining normal forms are of two kinds. Kind T:
   mu3 = mu1 = 0, mu2 != 0 (the packet; the complement of the chart (x,y) is
   in tangent position). Kind S: mu3 != 0, mu0 = -mu1 mu2/mu3, mu1 mu2 != 0
   (complement in secant position). Kind S is not covered by the packet:
   there B1(0) = mu3 != 0 and the shift of Theorem 5 is not polynomial. For
   mu2 = 0 the relation gives mu3 = 0, hence mu1 = 0 and j = x^4 y + mu0;
   by the dictionary this is the position (0,0) of section 1 of the packet,
   where the surface contains a complete curve (INFERENCE through the
   dictionary; GGV state the exclusion without proof).
3. By GGV 2013, Theorem 2 (the minimum of gcd(deg P, deg Q) over all
   counterexamples is 16 if and only if (3.8), (3.9) has a solution with
   mu0 != 0), "the minimal gcd exceeds 16" is equivalent to: no solution of
   kind T, that is of (I)-(II), for any n, and none of kind S. Kind S:
   reported by GGV for n <= 3 without certificates; recomputed here exactly
   over Q for n <= 3: mu1^4, mu1^8, mu1^14 lie in the ideal of the
   conditions for n = 1, 2, 3, so every polynomial solution has mu1 = 0 and
   hence mu0 = 0 (VERIFIED, `kindS_weighted.py`, which orders by the weights
   of the scaling y -> t y; `kindS.sage` for n <= 2; a degenerate family
   with q1 constant and mu2 != 0, such as P6 = x Q6,
   Q6 = x^2 y + mu3 x + mu2, has mu0 = mu1 = 0). For n = 4 (deg q1 = 5, where
   GGV's computation did not finish), d mu1^21 = sum h_k f_k with an integer
   d != 0 and integral h_k, checked exactly over Z and independently, so
   again mu1 = mu0 = 0 (`kindS-certificate/result.md`). All of these
   computations set q1''(0) = 0, which GGV's printed (3.9) forces but its
   derivation from (3.5), (3.6) does not give (same note). With q1''(0)
   free, n = 1, 2, 3 are exact and independently checked (mu1^6, mu1^12,
   mu1^19), and n = 4 is open.

**Higher moments of the functional give nothing more (VERIFIED,
`residue_moments.py`).** For a Keller pair every form
phi(P,Q) dP^dQ with phi a polynomial is exact on the surface, so the class
lambda(h) of h dx^dy in the second de Rham cohomology vanishes for all h in
C[P,Q], not only for h = 1. In the chart (r,v) of the packet lambda is the
residue along the complement of that chart and sees only the monomials
r^a v^c with c >= 2a - 1; on the generators,
lambda(r^a) = lambda(r v^2) = 0, lambda(r v) = 1/6, lambda(r v^3 + v) = 1/2
(same values from the chart (x,y)). For the pair of Theorem 5,
lambda(Q) = 0 identically and lambda(P) = (a/6)(U'(0) + 3), which is the
first-order condition U'(0) = -3 of the geometric note. But lambda(h)
depends only on finitely many Taylor coefficients at r = 0, and the system
(I)-(II) has a power series solution at r = 0 for every beta; on it
lambda(P^i Q^k) = 0 for all i + k <= 3 (exact, beta of degree 1 and 2). So
these conditions are consequences of the equations at r = 0 and do not see
that the solution must be a polynomial.

## 7. Leads for the all-n statement (not proofs)

Notation: (III) is 3(K^2 - K - r) = 2 U (rU - r)' with U(0) = K(0) = 1 and
g = U - K; the Keller system is (III) with g = r beta^2, beta(0) = 0.

**A weaker statement that would suffice.** With U = 1 + r f, K = 1 + r k,
(III) reads 3(k - 1 + r k^2) = 2(1 + r f)(2f + r f'), so
g'(0) = -1 - U'(0)/3 (VERIFIED by hand). The Keller system needs
g = O(r^3). Data of the computation (`higher-n/structure_g_*.log`, d <= 5,
author-only): (III) alone, with g an arbitrary polynomial without constant
term, has 2 Catalan(d-1) solutions of exact degree d (2, 2, 4, 10, 28), and
on none of them g'(0) = 0. So it would suffice to prove: every polynomial
solution of (III) has g'(0) != 0. For d <= 3 all solutions are real, with
g'(0) = +-0.866; 1.153, -0.867; 1.479, 1.081, -0.869, -0.867.

**A 2-adic pattern.** On all computed solutions of odd degree d (1, 3, 5)
the 2-adic valuation of g'(0) is -1, for even d (2, 4) it is 0. The Keller
case has d = 2n+1 odd.

**Why the prime 2 (VERIFIED by hand, elementary).** The equation is
U (U - 1 - 2 r U' - 6 g) = 3 (lam r - g - g^2), lam = 1; the substitution
r -> c r gives the same equation with lam = c. If U and g have 2-integral
coefficients, reduction modulo 2 gives (U - g)^2 + (U - g) = lam r, an
Artin-Schreier equation, which has no polynomial solution unless lam = 0
modulo 2. Hence no polynomial solution of (III) is 2-integral. Rescaling r
until U and g become integral (lam = c of positive valuation rho, minimal)
one gets K = 1 modulo the maximal ideal, a nonzero reduction of g, and, for
the Keller system, K congruent modulo 2 to the algebraic function
X = (1 + sqrt(1 + 4 lam r))/2 (the series 1 + lam r - lam^2 r^2 + 2 lam^3 r^3
- ..., Catalan coefficients). For rho < 1/2 the next layer gives
K - X = 2 lam^2 r^2 (1 + r b^2) modulo higher valuation, b the reduction of
the rescaled beta; since deg K = 2n+1 this forces deg b <= n - 1. I could
not close the argument: the top coefficients of beta are then invisible at
this scale, and a multi-scale (Newton polygon) analysis is needed.
Control to respect: for the constants (c1,c2) = (-121/3, -88/3) in place of
(3,6) in (II) a solution with n = 1 exists (`higher-n/controls.log`), and
its reduction modulo 2 is the same; the factor 2 on the right of (III)
exists only for c2 = 2 c1, so a 2-adic proof has to use that form.

## 8. Wright 1997 read in full, and the torus weight on A

Added 2026-12-23. Source: D. Wright, Illinois J. Math. 41 (1997) 589-605,
doi:10.1215/ijm/1256068982, now read in full (local copy in `literature/`).
Script `wright_weight_check.py` (`wright_weight_check.log`).

**What the paper proves.** Theorem 3.1 (p. 597) is the ring description
quoted in the literature check. Conjecture 3.2 (pp. 599-600) and
Theorem 3.3 (p. 600, the case a1 != 0) are as quoted. The m = 2 case is
also Theorem 1.3 (Kumar, Murthy, Nori, unpublished, sketch pp. 592-593).
The remark on p. 601 names m = 3, a1 = 0, the ring
C[Y, XY, X^2 Y, X^3 Y + X] (the packet's A after (X,Y) = (-x,-y)), as the
simplest unresolved case, and suggests the grading deg X = -1, deg Y = 2.
Theorem 4.3 (p. 603): a JC2 counterexample gives a normal affine V
containing the plane U, with F = V - U a rational curve with normalization
A^1, F the set-theoretic fibre of a map V -> P^1, and a map V -> A^2 that is
etale on U. With smooth integral closure, V is smooth and F = A^1. Whether
F is a reduced fibre, which would make V an A^1-bundle, is left open there.

**Both published proofs use one obstruction, and it vanishes for a1 = 0.**
Let omega = dX ^ dY. A Keller pair gives kappa omega = d(p dq) with p dq
regular on V, so omega is exact on V. Theorem 3.3 shows that omega is not
exact when a1 != 0: on p. 601,

    X dY = -a1 X'^-1 dX' + (a form regular along F),                  (8.1)

so the primitive X dY has a simple pole along F, while a regular function
h with X dY - p dq = dh cannot produce one. The sketch of Theorem 1.3 shows
the same non-exactness by the grading. For the packet's ring (t = 1/x,
w = x^3 y - x, y = t^3 w + t^2) one gets
x dy = (3 t w + 2) dt + t^2 dw, regular on V, so omega = d(x dy) is exact
and neither argument applies. What is left of this approach is
x dy - p dq = dh with h in A, which holds for every candidate pair and
excludes nothing by itself.

**Torus weight.** In the packet's frame wt x = 1, wt y = -2, z = x^2 y,
X = x(z - 1). The graded pieces are A_n = X^n C[z] for n >= 0 and
A_-m = x^-m z^ceil(m/2) C[z] (packet, Proposition 1), and

    J(x^a F(z), x^b G(z)) = x^(a+b+1) (a F G' - b F' G)               (8.2)

(VERIFIED, script, for -3 <= a, b <= 3).

**Lemma W (author-only, proof by hand, not reviewed).** Let P, Q in A have
no constant term and J(P,Q) = kappa in C*. Let a, b (a', b') be the largest
(smallest) weights occurring in P, Q. Then

    a' < 0 < a,   b' < 0 < b,   a + b >= 0,   a' + b' <= -2,           (8.3)

and there are W in A_d, W' in A_-d' with d = gcd(a,b), d' = gcd(a',b')
and constants c_i with

    P_a = c1 W^(a/d),  Q_b = c2 W^(b/d),  P_a' = c3 W'^(-a'/d'),  Q_b' = c4 W'^(-b'/d').   (8.4)

Proof.
1. No homogeneous pair with weight sum -1 has J = kappa. Up to exchanging
   the two entries a >= 0 > b,
   so b = -(a+1), F = (z-1)^a f, G = z^k g with k = ceil((a+1)/2) >= 1, and
   J = a F G' + (a+1) F' G by (8.2). For a = 0, J = F' G vanishes at z = 0.
   For a >= 2, F(1) = F'(1) = 0 and J vanishes at z = 1. For a = 1,
   J = F G' + 2 F' G has degree deg F + deg G - 1 >= 1 with leading
   coefficient (deg G + 2 deg F) lc(F) lc(G) != 0.
2. The top weight of J(P,Q) is at most a + b + 1 and its weight-0 part is
   kappa, so a + b + 1 >= 0. Equality would make J(P_a, Q_b) = kappa,
   excluded by step 1. Hence J(P_a, Q_b) = 0. In the same way
   a' + b' + 1 <= -1 and J(P_a', Q_b') = 0.
3. J(x^a F, x^b G) = 0 means a F G' = b F' G. For a > 0 > b this gives
   G^a F^-b constant, so F is constant, but (z-1)^a divides F. For a = 0,
   b != 0 it gives F' = 0, but F = P_0 is nonzero without constant term.
   So at the top both weights are positive or both are 0, and at the
   bottom both are negative or both are 0.
4. Top weights a = b = 0 put P, Q in the sum of the A_n with n <= 0, which
   is C[y, xy, x^2 y], so J(P,Q) is divisible by y. Bottom weights both 0
   put P, Q in C[z, X], so J(P,Q) is divisible by J(z, X) = -x^2 (z-1).
   Both contradict J = kappa, which gives (8.3).
5. For a, b > 0, a F G' = b F' G gives F^b = c G^a, so F = c1 H^(a/d),
   G = c2 H^(b/d). Since (z-1)^a divides H^(a/d), (z-1)^d divides H and
   W = x^d H lies in A_d. At the bottom z^ceil(-a'/2) divides H^(-a'/d'),
   so H has order at least d'/2 at z = 0 and W' = x^-d' H lies in A_-d'.
   QED

If a divides b, Q - (c2/c1^(b/a)) P^(b/a) is a Keller pair whose top weight
in the second entry is smaller. The bottom weight of P^(b/a) can lie below
b', so it is not shown that such steps end in a pair whose top exponents
a/d, b/d are both at least 2.

What did not follow. Lemma W excludes no Keller pair: (8.3) and (8.4) are
the usual leading-form statements of a Jacobian pair, now for a grading
with polynomial coefficients in z. The first unproved implication is from
(8.4) with coprime exponents >= 2 at both ends to a contradiction. It has
to use the divisibility of A_n by (z-1)^n for n > 0, the only condition in
the description of A that is not a support condition in the monomials of
x and z.
