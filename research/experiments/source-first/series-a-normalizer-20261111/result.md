# Moh's (48,64) series: the normalizer is one explicit surface, and the Keller condition is two equations in one variable

2026-11-11. Read base: `7dc359372`. Independent review of sections 1-7:
[review.md](review.md), REPAIR with three statement-level repairs and one
missing line, all applied here; no invalid step found. Literature:
[literature-check.md](literature-check.md). Additions: [scope-notes.md](scope-notes.md).
Exact checks: `check_model.py`, `verify_reduction.py` (output `check.log`);
`system.sage`, `elim.sage`, `newton_check.sage` (output `compute.log`); control with a
planted solution: `control.sage` (`control.log`).

**Prior art.** The statements below are rediscoveries. The ring of
Proposition 1 is Wright's ring with a1 = 0 (Wright 1997; Cassou-Nogues 2001;
Rodriguez Diaz 2024, who calls it the simplest unknown case of Wright's
conjecture). The cubic and quadratic normal form, the reduction to one
equation in one variable and the cases n = 1, 2, 3 are in Guccione, Guccione,
Valqui (GGV 2017, Theorem 8.12; GGV 2013, Theorem 2 and sections 3.4-3.5),
who derive them from Newton polygons, without the surface, under the
hypothesis that the minimum of gcd(deg P, deg Q) over all counterexamples
is 16; equation (III) below is their section 3.4 with
A = r U, q1 = 2 r beta, mu2 = 1, mu0 = -1. Not found in the literature: the
link between the two, which is the chart of section 3, and what it gives
(scope notes, section 6, author-only): a residue functional that gives the
case of Wright's theorem for a1 != 0 needed here in one line and forces the
relation mu0 mu3 + mu1 mu2 = 0 on GGV's parameters.

**Verdict.**

1. For the boundary data of series A of the
   [pole-count packet](../../cross-library/orevkov-family-pole-count-20261110/result.md)
   (degrees (8(3R-1), 16R), R odd; first member Moh's case (64,48); Heitmann's
   corner (12,4) family) the full normalization A is the coordinate ring of
   one explicit smooth surface, the same for every R:
   `A = C[y, xy, x^2 y, x^3 y - x]`. It is an A^1-bundle over P^1 (a
   Danilov-Gizatullin surface of index 3), and the missing curve E is one
   fibre (Proposition 1).
2. A Keller pair with these data gives polynomials U, V, beta in one
   variable r with

       (I)   U V = 1 - beta^2 - r beta^4,        beta(0) = 0,
       (II)  2 r U' - U + 3 r V + 6 r beta^2 + 1 = 0,

   and deg beta = n = (R-1)/2 (Proposition 4, Theorem 5). Conversely a
   solution gives a pair in A with constant Jacobian, cubic and quadratic
   along the fibres of r, of degrees (8(3R-1), 16R): a counterexample to
   JC2. Its full normalization is A (Lemma F of the review, added by the
   reviewer: A is integral over C[P,Q]; one further fresh-checker pass, no
   other review). So for the data "one missing prime with the valuation of
   section 1, fibre degrees (3,2), degrees (8(3R-1), 16R)" existence of a
   Keller pair is equivalent to solvability of (I)-(II). The equivalence of
   (I)-(II) with the two-variable Jacobian equation is an identity, checked
   symbolically.
3. The system has no solution for n = 1, 2, 3 (exact Groebner bases over Q,
   each under 10 s), and none for n = 4, ..., 7 by Groebner bases over a
   prime field with a lifting argument
   ([higher-n/notes.md](higher-n/notes.md); independent review PASS, n <= 6
   reproduced at another prime). For
   all n it is OPEN; by GGV 2013, Theorem 2, it is, together with the same
   statement for the second kind of normal form (scope notes, section 6),
   equivalent to: the minimum of gcd(deg P, deg Q) over all counterexamples
   is not 16. Narrowed to one conjecture in
   [all-n-geometric/attempt.md](all-n-geometric/attempt.md) and to a
   statement about one 2-adic valuation in
   [all-n-algebraic/attempt.md](all-n-algebraic/attempt.md) (both
   author-only).

**BEFORE/AFTER.** For n <= 3 unchanged: R = 3 is Moh 1983, R = 5 is inside
the GGHV22 degree list, and GGV 2013 report all three cases as computed
(without details or certificates). What this packet adds for them is an
independent exact computation with an independent review. For
n = 4, ..., 7 (R = 9, ..., 15, degrees up to (352, 240)) the exclusion is
new (separate review PASS); it removes these members of series A under the
entry hypothesis below, and the first kind of normal form with
deg q1 = n + 1 <= 8 in GGV's problem. The entry
hypothesis (one missing prime, v(x) = -1, fibre degrees (3,2)) is taken from
the author-only tree builder of the pole-count packet, for every R including
R = 3; GGV 2017, Theorem 8.12 gives the same normal form, without that
hypothesis, for some counterexample if the minimum of gcd(deg P, deg Q)
over all counterexamples is 16. Unconditional content, after
review: A contains no pair with constant nonzero Jacobian that has degrees
3 and 2 in v, 2 deg_r P != 3 deg_r Q and deg_r Q <= 15; for deg_r P <= 4,
deg_r Q <= 3 the condition 2 deg_r P != 3 deg_r Q can be dropped.

Notation: (x,y) a polynomial frame, J(P,Q) = kappa in C*, A the full
normalization, Y = Spec A, E the missing prime, e its index, mu the
geometric degree; `theta = r d/dr`.

## 1. Entry hypothesis

One missing prime E (one dicritical), e = 2, residue degree one, and in the
frame of the pole-count packet (its section 2, first rule, with Orevkov's
x = 3, a = 1) the valuation of E is

    v(x) = -1,   y = alpha2 t + alpha3 t^2 + w t^3,  t = 1/x,

with w a coordinate on E. The position alpha2 != 0 is the balanced profile
(-1,1), excluded by library row C1 (reviewed); alpha2 = alpha3 = 0 has
e = a - M, excluded by row C2, and directly: then y = 0 is a complete curve
in the surface below, on which P and Q would be constant. So alpha2 = 0,
alpha3 != 0, and after scaling x and y, alpha3 = 1. The profile is
(M,a,e) = (1,2,2).

## 2. The normalizer

**Proposition 1.** Under the entry hypothesis Y is the surface glued from two
planes with coordinates (x,y) and (t,w) by t = 1/x, w = x^3 y - x. It is an
A^1-bundle over P^1 (coordinate x), E is its fibre over x = infinity, and

    A = { f in C[x,y] : f(1/t, t^2 + w t^3) in C[t,w] } = C[y, xy, x^2 y, x^3 y - x].

*Proof.* Y is normal and affine, and its complement of the plane is the single
prime E, so A is the set of polynomials with v_E >= 0, which is the displayed
set. The glued surface V is smooth, contains the plane with complement the
prime {t = 0} of the same valuation, and is affine: it is the complement in
the blown-up projective plane of the proper transform of a conic through the
centre, embedded by the four generators (relations: the 2x2 minors of
`[[y, xy, x^2y - 1],[xy, x^2y, x^3y - x]]`). Two normal affine surfaces with
the same function ring coincide. The generators: with z = x^2 y and
X = x(z-1), weights wt x = 1, wt y = -2, the weight-n part of A is
X^n C[z] for n >= 0 and x^(-m) z^ceil(m/2) C[z] for n = -m < 0. QED

Consequences used below: Y is smooth, Pic Y = Z E, the canonical class is E
(e - 1 = 1), and Y carries the translation x -> x + c and the torus
(x,y) -> (lambda x, lambda^-2 y).

## 3. A second plane chart

Put X = x^3 y - x, z = x^2 y, s = X^2 - z and

    r = s (s+1)^2 / X^2,        v = X / (s+1).

**Proposition 2 (VERIFIED, check_model.py).**
(a) r is a polynomial of degree 16 in (x,y), equal to rho + 1 for the pencil
polynomial rho of `pencil_A.log`, position alpha = (0,1).
(b) (r,v) are birational coordinates with inverse X = v + r v^3,
z = X^2 - r v^2, x = X/(z-1), y = z (z-1)^2 / X^2.
(c) y, xy, z, X are polynomials in (r,v), so A is contained in C[r,v]; and
r, rv, rv^2, rv^3 + v lie in A. Hence the plane with coordinates (r,v) is
the complement in Y of a curve E' (the pole curve of v, {s = -1}, a
component of the fibre r = 0), and `A = C[r, rv, rv^2, rv^3 + v]`.
(d) dx^dy = (r v^4 + v^2 - 1) dr^dv. In this chart E is the quartic
j0 := r v^4 + v^2 - 1 = 0.
(e) r: Y -> A^1 is an A^1-fibration with fibre coordinate v; E meets the
general fibre in four points.

**Lemma 3 (membership).** If f = f3 v^3 + f2 v^2 + f1 v + f0 with f_i in C[r]
lies in A, then f3(0) = f2(0) = 0 and f3'(0) = f1(0). If the degree in v is
at most 2, then f2(0) = f1(0) = 0.

*Proof.* Near E' use the coordinates (X, sigma = s+1): r = (sigma-1) sigma^2 / X^2,
v = X/sigma. With wt v = 1, wt r = -2 the part of f of weight k > 0 is
v^k Phi_k(r v^2) and equals (X/sigma)^k Phi_k(sigma - 1); regularity at
sigma = 0 for all X means (t+1)^k divides Phi_k(t). For k = 3, 2 the part is a
single monomial, for k = 1 it is v (f1(0) + f3'(0) r v^2) (or v f1(0)). QED

## 4. The fibre degrees

The general fibre of r in Y is a line with coordinate v, and v has its pole
on the section at infinity of the fibration, the curve Z(3,4) of the
pole-count packet. That packet computes the pole orders of (P,Q) there as
(3,2). So

    P = A3 v^3 + A2 v^2 + A1 v + A0,   Q = B2 v^2 + B1 v + B0,   A_i, B_j in C[r],

and by Proposition 2(d) the Keller condition is

    J_(r,v)(P,Q) = kappa (r v^4 + v^2 - 1).                        (K)

The degrees (8(3R-1), 16R) give deg_r P = (3R-1)/2 and deg_r Q = R: on the
line at infinity of the (x,y)-plane r has a pole of order 16 and v a zero of
order 4, and a weight 16 i - 4 j with j <= 3 determines (i,j), so the
(x,y)-degree of P is max_j (16 deg A_j - 4j), attained by a single monomial.
In particular 2 deg_r P != 3 deg_r Q.

## 5. Newton polygon step

**Proposition 4.** Let P, Q in A be cubic and quadratic in v, satisfy (K) and
2 deg_r P != 3 deg_r Q. Then A3 = a r and B2 = b r with a b = -kappa, and
(deg_r P, deg_r Q) = (3n+1, 2n+1) for an integer n >= 1.

*Proof.* The coefficient of v^4 in (K) is 2 A3' B2 - 3 A3 B2' = kappa r, and
A3(0) = B2(0) = 0 by Lemma 3. Comparing leading terms, either
deg A3 + deg B2 = 2, hence both are linear, or (deg A3, deg B2) = (3t, 2t)
with t >= 1.

Suppose the second. For a direction sigma = (a,b) with a, b > 0 and generic,
the leading forms of P and Q are monomials r^i1 v^j1, r^i2 v^j2, and the
leading form of the right side of (K) is kappa r v^4. So either
i1 j2 = i2 j1, or (i1+i2, j1+j2) = (2,5); the latter forces (j1,j2) = (3,2),
so the monomials are the top right vertices (deg A3, 3), (deg B2, 2), whose
first coordinates sum to 5t, not 2. Hence the leading vertices are
proportional for every generic sigma in the open quadrant. Two consecutive
leading vertices of one polygon are never proportional (their edge would lie
on a line through the origin), so the two chains change vertices at the same
directions and the ratio is constant. It is 3/2 near sigma = (0,1), hence
deg_r P = (3/2) deg_r Q, contrary to the hypothesis.

So A3 = a r, B2 = b r, -a b = kappa. Now the top right vertices are (1,3) and
(1,2), not proportional, and they are leading near sigma = (0,1). At the first
direction where a leading vertex changes, both change (a vertex proportional
to (1,3) or (1,2) inside the polygons does not exist), to proportional
vertices (i,j), (i',j') with j <= 2, j' <= 1 and parallel edges. The cases
j' = 1 give (i',j') = (0,1) or the direction (1,0); the first contradicts
B1(0) = 0, the second gives deg_r P = deg_r Q = 1, which a direct computation
excludes (it is the case beta = 0 of Theorem 5). So both new vertices lie on
the r-axis, the right sides are single edges from (1,3) to (deg_r P, 0) and
from (1,2) to (deg_r Q, 0), and parallelism is 3 (deg_r Q - 1) = 2 (deg_r P - 1). QED

For series A, deg_r Q = R, so n = (R-1)/2. VERIFIED independently for R = 3
(`newton_check.sage`; the reviewer's `review_s6_direct.sage` does the same
without normalizing the top coefficients): with general supports and the
conditions of Lemma 3, the ideal of (K) is the unit ideal.

## 6. Reduction to one variable

**Theorem 5.** Polynomials P, Q in C[r,v] of the form

    P = a r v^3 + A2 v^2 + A1 v + A0,   Q = b r v^2 + B1 v + B0,   A2(0) = B1(0) = 0,

satisfy (K) with kappa = -a b if and only if there are polynomials U, V, beta
in C[r] with beta(0) = 0 and

    (I)   U V = 1 - beta^2 - r beta^4,
    (II)  2 r U' - U + 3 r V + 6 r beta^2 + 1 = 0.

Then B1 = 2 b r beta, and in the coordinate w = v + beta(r):
Q = b r w^2 + C0 with C0' = -b V, and P = a r w^3 + A2~ w^2 + a U w + A0~ with
(theta - 1) A2~ = 2 a r beta and b r A0~' = A2~ C0' + a b beta (2 r beta^2 + 1).
Every such pair lies in A. If deg beta = m >= 1, then deg U = 2m+1 and
deg V = 2m; beta = 0 is impossible. The degree m of beta equals the n of
Proposition 4 (deg_r Q = 2n+1): the point (m+1, 1) of B1 = 2 b r beta lies in
the Newton polygon of Q, under the edge from (1,2) to (2n+1,0), so m <= n;
and B0 = C0 + b r beta^2 with deg C0 = 2m+1 gives 2n+1 <= 2m+1
(review, S5).

*Proof.* The coefficient of v^3 in (K) is a (1 - 3 theta) B1 + 2 b (theta - 1) A2 = 0;
its r-coefficient gives B1'(0) = 0, so beta := B1/(2 b r) is a polynomial
vanishing at 0 and (r,v) -> (r, v + beta) is a triangular automorphism
preserving dr^dv. In the coordinate w the right side of (K) is
kappa (r (w-beta)^4 + (w-beta)^2 - 1) and Q has no linear term. The
coefficients of w^3 and w^1 are the two displayed linear equations, always
solvable in polynomials. The coefficients of w^2 and w^0 are

    b (2 theta - 1) A1~ - 3 a r C0' = -a b (6 r beta^2 + 1),
    A1~ C0' = a b (r beta^4 + beta^2 - 1),

which are (II) and (I) for U = A1~/a, V = -C0'/b. Conversely, for any
U, V, beta the pair built by these formulas satisfies
J - kappa j = a b (dI + dII w^2) with dI, dII the defects of (I), (II)
(VERIFIED, `verify_reduction.py`), and satisfies the conditions of Lemma 3,
which with Proposition 2(c) is membership in A. Degrees: in (II) the terms
have degrees deg U, deg V + 1, 2n + 1, and deg U + deg V = 4n + 1. For
beta = 0, (I) gives U = V = 1 and (II) reads 3r = 0. QED

Equivalent forms. Eliminating V: with g = r beta^2 and K = U - g,

    3 (K^2 - K - r) = 2 U (r U - r)',                                (III)

so the question is: is there a polynomial U with U(0) = 1 such that the root
g of 3 g^2 - 3 (2U - 1) g + (U^2 - U - 3r - 2 r U U') = 0 is r times the square
of a polynomial vanishing at 0? For given beta, (I)-(II) has exactly one power
series solution U (the recursion divides by 1 - 2k), with coefficients u_k in
Q[beta_1..beta_n]; a polynomial solution exists iff u_k = 0 for
2n+2 <= k <= 4n+2 (`elim.sage`). Equation (III) alone has polynomial solutions
(U,K) in every degree tried; the square condition is what fails.

## 7. Exact computation

**Proposition 6 (VERIFIED, compute.log).** For n = 1, 2, 3 the ideal of
(I)-(II) in the coefficients of U, V, beta over Q is the unit ideal, in the
full form (`system.sage`: 8, 13, 18 unknowns) and in the elimination form
(`elim.sage`: 3, 5, 7 conditions in 1, 2, 3 unknowns). For n = 1 by hand:
u_4 = 9 (4 b - 87)/35 and u_5 = 2 (11 b - 276)/7 with b = beta_1^2 have no
common zero.

n = 4 did not finish in 110 s in either form (coefficient growth). With the
weighted order and reduction modulo p it is decided for n <= 7 in
[higher-n/notes.md](higher-n/notes.md).

## 8. What does not obstruct

The following balance for every n, so the obstruction is not numerical:
the edge of the Newton polygons in the direction (1,n) carries a Belyi
function of degree 3R with passport [R^3; ((3R-1)/2)^2, 1; 5, 1^(3R-5)], which
exists (a tree with five edges and multiplicities 1, R-1, (R+1)/2, (R-1)/2, R);
the mixed volume of the two polygons is 6n + 3 = 3R = mu; the Euler count
gives 6n cusps on the image of E; the critical points of Q on E count
8n + 3 = deg(Q|E) - 1; the fibre Q = C0(0) is the line {r = 0} (mapped
isomorphically onto a target line, through two points of E) plus the
hyperelliptic curve r w^2 = integral of V, and Riemann-Hurwitz for P on the
latter balances. All of these are author computations by hand, not scripted.

## 9. Limits

- Entry hypothesis: one missing prime, v(x) = -1, the pole orders (3,2) and
  the degrees come from the tree builder of the pole-count packet. For series
  A it is validated there only through Orevkov's determinant relations, for
  every R including R = 3 (the member compared with his figures belongs to
  series B). The reviewer found the polygons of Proposition 4 to reproduce
  the builder's pole orders on all boundary curves for R = 3, 5, 7; neither
  proves the other. Sections 2, 3, 5, 6 do not
  depend on it; they prove: no pair in `C[y, xy, x^2y, x^3y - x]` that is
  cubic and quadratic along the fibres of r, with
  2 deg_r P != 3 deg_r Q, is a Keller pair, for n <= 3.
- The proportional case (deg A3, deg B2) = (3t, 2t), where
  2 deg_r P = 3 deg_r Q, is not treated.
- Other fibre degrees, and so the general question whether A contains a
  Keller pair at all, are not treated. A pair in A with J = kappa would be a
  counterexample to JC2.
- All n: open.

## 10. Archive search

The ring equality of Proposition 1 was already in the repository:
`research/a1-20260922/cassou-ring-scope/01-primary-adapter-audit.md`
(scoped independent pass recorded there) shows that every simple-pole chart
has Cassou-Nogues' ring description after a shear. My first search, for the
surface's name only, missed it.

`grep -rIl -i -E 'danilov|gizatullin'` hits five files outside this folder.
Two concern rulings of the normalizer:
`research/coord-20260922/bb1-r8c-bezout-size-dup/proof.md` (A^1-fibration
arguments on Y; it leaves open the case of trivial Makar-Limanov invariant,
which is the case of this surface) and
`research/coord-20260922/bp1-normalizer-ruling-pilot/` with
`docs/full-normalization-ruling.md` (a linear source coordinate extends to
Y -> P^1; x: Y -> P^1 here is an instance). Library row
C17 (single missing prime, simple pole) records a non-vanishing collar class
and no exclusion; W16_RAMIFIED_POLE_TERMINAL_REDUCTION leaves the mixed
terminal chart R open, which contains this profile (q = 1, e = 2). Rows C1 and
C2 are used in section 1. The explicit ring, the chart (r,v) and the system
(I)-(II) were not found in earlier packets.
