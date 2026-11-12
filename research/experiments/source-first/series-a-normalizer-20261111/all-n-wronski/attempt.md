# Equation (III) and Wronski fibres: no Wronski plane in the tested families; the real solutions sorted by real zeros of U follow the ballot numbers

2026-11-11. Written on top of commit `51d06110a`. Author-only: no independent
mathematical review; a readability and consistency check by a fresh reader was
made and its points applied. Notation of
[`../all-n-structure/attempt.md`](../all-n-structure/attempt.md) (called "the
structure note"): solutions (U, K) of exact degree d of

    (III)   3 (K^2 - K - r) = 2 U (r U - r)',   U(0) = K(0) = 1,

split into the sign classes P_+ and P_- by the sign of rho = k_d/u_d
(rho^2 = 2(d+1)/3; u_j, k_j are the coefficients of U, K), each with
m = Catalan(d-1) elements. Conjecture W is that of the structure note: a natural
construction (U, K) -> 2-plane V of polynomials of degree <= d whose Wronskian
T depends only on d and the class, bijective onto a fibre of the Wronski map
(written Wr) over a real T without real zeros.

On the sigma-line (r = sigma^2 - 1/4, tau = sigma + 1/2), Theorem 3 of
`../all-n-geometric/attempt.md` gives polynomials u(sigma), a(sigma) of degree d
(there u(tau) and z(tau); a(sigma) = z(tau)) with U = u(sigma) u(-sigma),
u(sigma) a(-sigma) - u(-sigma) a(sigma) = 2 sigma, 3 a(sigma) a(-sigma) = 2 (rU - r)'
and the normalisations a(1/2) = 0, a(-1/2) = u(-1/2), u(-1/2) u(1/2) = 1 (the
z(1) = 0, z(0) = u(0), u(0) u(1) = 1 of Theorem 3). We write ub = u(-sigma),
ab = a(-sigma) and D = d/dsigma. The pair (u, a) is defined up to the common sign
(u, a) -> (-u, -a); generators that change sign with it are called "odd".

## Verdict

1. **Not achieved.** No construction for Conjecture W was found; W is neither
   proved nor refuted. The target (no solution has U'(0) = -3) is untouched and
   stays proved for d <= 7 only.
2. **Refuted on the data (computed; d = 6, and d = 5 where the test has more
   equations than unknowns; both sign classes).** No member of the families of
   section 1 is the construction of W:
   - no plane through any of 41 named polynomials has a class-independent
     Wronskian, and none of them is a Heine-Stieltjes polynomial of a fixed
     ODE A y'' + B y' + C y = 0 with deg A <= 2 deg y, deg B <= 2 deg y - 1;
   - no plane spanned by two fixed constant-coefficient combinations of the
     generators of seven generator sets (r-line, sigma-line, the SL2 matrix of
     Lemma 1 and its quadratic products; planes of degree <= d and <= d + 1) has
     a class-independent Wronskian of degree 2d - 2;
   - no plane whose two basis elements are fixed polynomial combinations
     alpha_0 + sum alpha_i X_i of X = U, K, U', K' (r-line) or of
     X = u, ub, a, ab (sigma-line, where alpha_0 = 0 because of the sign
     ambiguity), with deg alpha_0 <= d and deg alpha_i + deg beta_j <= 3, has a
     class-independent Wronskian, because at
     d = 6 the only quadratic relations with these coefficient bounds are those
     implied by (III); this covers fixed Riccati equations and fixed first-order
     linear systems for these generators within the same bounds;
   - for each of 363 planes spanned by two named polynomials, some of the 42
     real solutions with d = 3, ..., 6 gives a Wronskian with a real zero, which
     W excludes (apart from four planes of fixed linear polynomials such as
     <1, r>, which do not depend on the solution).

   All tests except the last detect exact null vectors of linear systems; they
   are calibrated on actual Wronski fibres (section 4). The few exact relations
   that the tests found are identities, consequences of Lemma 2, or relations
   on single classes of degree 5 that have no counterpart at d = 6 (items 5, 6).
3. **New numerology, computed (d = 3, ..., 6, both classes).** Sorting the real
   solutions of a class by the number k of real zeros of U gives, for
   k = d, d-2, ...: (1, 1), (1, 2), (1, 3, 2), (1, 4, 5) for d = 3, 4, 5, 6. These
   are the ballot numbers binom(d-1, j) - binom(d-1, j-1), j = (d-k)/2. In
   Wronski fibres over random real T without real zeros (controls computed here)
   the real planes sorted by the covering degree k of f/h on the real
   projective line give exactly these numbers in most trials for d <= 5, and at
   d = 6 in one of three trials (twice (1, 4, 7)); they are the smallest counts
   observed. For every real solution, U, K, u and z have the same number k of
   real zeros, as every real element of a real plane of covering degree k does.
   This is consistent with W and refines its numerology, but it does not single
   out the Wronski map: the same numbers count symmetric Dyck paths by their
   middle height (section 3).
4. **Proved here (elementary).** (a) Lemma 1: writing u = ue(r) + sigma uo(r),
   a = ae(r) + sigma ao(r), the matrix [[uo, ue], [ao, ae]] lies in SL2(C[r]),
   with U = ue^2 - (r + 1/4) uo^2, a ab = ae^2 - (r + 1/4) ao^2,
   S = 2K - 1 = 2 (ue ae - (r + 1/4) uo ao). (b) Lemma 2: on every class,
   k_1 = 1 + 4 u_1/3, k_(d-1) = (2d+1) u_(d-1)/(3 rho), and a - rho u has degree
   <= d - 2 in sigma. (c) Computed for d = 5, 6: these relations, with
   a(1/2) = 0 and a(-1/2) = u(-1/2), are all the linear relations among the
   coefficients of (U, K), resp. (u, a), that hold on a whole class.
5. **One extra exact relation at d = 5 (computed, exact over Q).** On the class +
   of d = 5 there is one quadratic relation among 1, U, K, U', K', U'', K'' with
   coefficients in Q[r] of degree <= 3 that does not follow from (III): it fails
   on the class -, and it was checked in exact arithmetic on the 14 solutions of
   the class + (section 6). Nothing of the kind exists on either class of d = 6
   in the same search space. Unexplained.
6. Similar class-specific relations at d = 5 appear in two more tests (P1+r and
   the sigma-line QR3, section 1), again with no counterpart at d = 6. The
   classes of d = 5 have only 14 elements, so these tests have few more
   equations than unknowns there; the d = 6 results carry the weight.
7. **Remark.** Without a construction the Galois form of W says little: the
   planes over Q(s) with an L_d-rational Wronskian form a variety of dimension
   2d - 2 over L_d (section 5). The count, the Galois group and the real count
   are what a rational point of it with m distinct conjugates and a Wronskian
   without real zeros would show; the sorting of item 3 is not.

**BEFORE/AFTER.** The surviving class of series-A sources is unchanged: no new
case excluded. The new statements restrict nothing; they describe structure of
(III) (Lemmas 1, 2) and exclude candidate constructions.

## 1. Candidates tested

Tests (details in section 4). **A** (Wronski): a common T with
T'(t) y'(t) = T(t) y''(t) at every zero t of every y of the class; this holds iff
y lies in a plane with Wronskian T, and the test is invariant under Moebius
changes of the variable. **HS** (Heine-Stieltjes): common A, B with
A(t) y''(t) + B(t) y'(t) = 0 at the zeros. **P-sets** (Pluecker): constants p_kl
and a polynomial T with sum p_kl Wr(N_k, N_l) = T on every solution of the class;
a plane spanned by two fixed combinations of the generators N_k gives such a
relation. **QR3**: quadratic relations sum c_ij X_i X_j = 0 with fixed
polynomial coefficients, compared with those implied by (III). **QR2**, **LR**:
quadratic resp. linear relations with fixed polynomial coefficients that hold
on one class but not on the union of both. **real**: real zeros of a Wronskian.

A test is passed by an exact null vector: relative Gram eigenvalue below
10^-120; every other eigenvalue in the logs lies between 10^-0.5 and 10^-51.
Entries with fewer equations than unknowns (d = 4 throughout, d = 5 for the
larger sets) are marked "underdetermined" and not used. "Fixed" generators
(powers of the variable) are the same for all solutions, "varying" ones are not.

| # | family | a pass would mean | d = 5 | d = 6 | script, log |
|---|---|---|---|---|---|
| 1-25 | A, HS on y = U', K', (rU)', (rK)', U - rU', K - rK', (U-1)/r, (K-1)/r, H = a ab, H/r, U'', V', g', u', a', (a-u)/(sigma+1/2), a/(sigma-1/2), u -+ ub, a -+ ab, ue, uo, ae, ao (g = U - K, V of the structure note) | A: a plane of degree <= deg y + 1 through y with class-independent Wronskian; HS: y is a Heine-Stieltjes polynomial of a fixed ODE | fail | fail | `single.py` |
| 26-37 | A, HS on the outer parts of U, K, u, z, S (the factor of degree d - 1 left after removing the zero of smallest modulus; for a real solution it has k - 1 real zeros, like the degree-(d-1) element of a W plane, section 3); UK, K^2 - K - r, Wr(U,K), Wr(u,a), K - tau; U(lambda r), K(lambda r), lambda = u_(d-1)/u_d | as above | fail | fail | `single2.py` |
| 38-41 | A (planes of degree <= deg y + 2, i.e. <= d), HS on K - rho U, S - 2 rho U (degree d-1) and rho u - a, rho ub - ab (degree d-2) | as above | fail | fail | `single3.py` |
| 42 | the list of the structure note: U, K, S, U+K, V, g/r, ((rU)' - 1)/r, u, z, tau u, (tau - 1) z | as above | fail | (d <= 5 only) | structure note |
| 43 | real: on the 42 real solutions with d = 3..6, Wr(f, h) for all 210 pairs of 21 named r-line polynomials and all 153 pairs of 18 sigma-line polynomials | W: no real zero of Wr on a real solution | all fail except <1, r>, <1, r+1/4>, <r, r+1/4>, <1, sigma> | (same run) | `real_pairs.py` |
| 44 | P1: r-line, fixed 1, r, ..., r^d; varying U, K, U', K', rU', rK', r^2U'', r^2K'', r^3U''', r^3K''', V, (U-1)/r; planes of degree <= d | plane of two fixed combinations with fixed Wronskian | none | none | `plucker.py` |
| 45 | P1+r: fixed 1, r, r^2; varying U, K, U', K', rU', rK', r^2U'', r^2K'', rU, rK, V, (U-1)/r; degree <= d+1 | as above, in Gr(2, d+2) | class-specific relations with T in <1, r, r^2> only | none | `plucker.py`, `plucker_union.log`, `p1r_d5.log` |
| 46 | P2: sigma-line, u, ub, a, ab and their D, sigma D, sigma^2 D^2, (a-u)/(sigma+1/2), a/(sigma-1/2) with reflections; degree <= d | as above | underdetermined | one combination = 1 (no plane) | `plucker.py`, `nullvec.log` |
| 47 | P2+r: u, ub, a, ab, sigma times each, their D and sigma D; degree <= d+1 | as above | T in <1, sigma> only | T in <1, sigma> only, also on the union of both classes | `plucker.py`, `plucker_union.log` |
| 48 | P3: r-line, ue, uo, ae, ao with r-, r^2-multiples and derivatives; degree <= (d+1)/2 + 1 (a Grassmannian whose Wronski degree is not Catalan(d-1); tested anyway) | as above | underdetermined | T in <1, r> only (from uo ae - ue ao = 1) | `plucker.py`, `nullvec.log` |
| 49 | P4: fixed 1, r; the products of two of ue, uo, ae, ao times 1, r, r^2 (degree <= d) | as above | underdetermined | none | `plucker.py` |
| 50 | P5: fixed 1, ..., r^d; U, K, H, their derivatives and r-multiples, ue^2, ae^2, ue ae, ue ao | as above | underdetermined | none | `plucker.py` |
| 51-52 | QR3 r1: X = 1, U, K, U', K', U'', K''; QR3 s1: X = 1, u, ub, a, ab, Du, Dub, Da, Dab; deg c_00 <= 2d (room for any T of degree 2d - 2), deg c_0i <= d + e, deg c_ij <= e, e = 2, 3 | any plane described in verdict 2, third item; any fixed quadratic law not implied by (III) | e = 3: one new relation on class + (r1; verdict 5), one on each class (s1), all class-specific | none (e = 2, 3) | `qr3.py`, `qr3.log` |
| 53-58 | QR2 r1, r2 (with V, V'), r3 (with (U-1)/r, (K-1)/r), s1, s2 (with D^2), m1 (ue, uo, ae, ao and D): class-specific quadratic relations, deg c_ij <= 2 or 4 | structural only: the coefficient bounds leave no room for a T of degree 2d - 2 | underdetermined or explained | none, or the 12 products of Lemma 2's L_0 (s2) | `qr2.py`, `qr2.log`, `qr2_s2_check.log` |
| 59-62 | LR s1, s2, r1, m1: class-specific linear relations sum c_i X_i = 0, deg c_i <= 8 (fixed linear systems of reflection-differential type) | a fixed linear system | consequences of Lemma 2 | same | `lr.py`, `lr.log`, `lr_show.log`, `span.log` |

"fail": no exact null vector at the stated degree bounds; the smallest relative
Gram eigenvalue lies between 10^-0.5 and 10^-40. Sizes at d = 6 run from 11 or
13 unknowns and 210 or 252 equations (A) to 237 unknowns and 630 equations
(QR2 s2).

Rows 1-41 with deg y < d - 1 (U'', V', ue, uo, ae, ao, rho u - a, rho ub - ab)
cannot lie in a plane of W at all: a plane of polynomials of degree <= d
containing an element of degree < d - 1 has a Wronskian of degree < 2d - 2,
that is, T vanishes at the real point infinity. The tests there concern other
planes and are recorded for completeness.

How the nonzero counts were resolved:

- P2, d = 6: a combination of Wronskians equals the constant 1 on both
  classes. A plane in C[sigma]_(<=6) with constant Wronskian is <1, sigma>,
  which no combination of the odd generators gives; so it is not a plane.
- P3 and P2+r, d = 6: T = 1, r (P3) resp. T = 1, sigma (P2+r). These are the
  identities Wr(x f, g) - Wr(f, x g) = -2 f g applied to uo ae - ue ao = 1,
  resp. to u ab - ub a = 2 sigma (coefficients +-1/2 in `nullvec.log`).
- P1+r, d = 5: two (class +) and three (class -) relations that are neither
  identities nor relations of the union; their T lies in <1, r, r^2> (class -:
  up to an r^3 part of relative size 10^-18 left by the ill-conditioned
  projection), far below degree 2d - 2 = 8. Nothing at d = 6.
- LR: on a class with d = 5, 6 the coefficient vectors of (u, a) span a space of
  codimension exactly 4 (`span.log`), cut out by the two leading-coefficient
  relations of Lemma 2 and a(1/2) = 0, a(-1/2) = u(-1/2). Every linear relation
  valid on a class follows from these four. Example (`lr_show.log`):
  L_0 = Eu(rho u - a) - Eu(rho ub - ab) = 0 with Eu = sigma^2 D^2 - 3 sigma D + 3,
  which kills sigma and sigma^3, hence the odd part of a polynomial of degree
  <= 4 = d - 2.
- QR2 s2, d = 6: the 12 class-specific relations are X_i L_0 for the 12 odd
  generators X_i (products are formed only between generators of equal sign
  behaviour, so 1 * L_0 is not in the search space, and sigma X_i L_0 exceeds
  the coefficient bound). They vanish on the class and are linearly
  independent on the other class (`qr2_s2_check.log`), so they are all.
- QR3 at d = 5, e = 3: the r1 relation of verdict 5 and one s1 relation on each
  class, absent on the union (`qr3.log`). The s1 relations have a constant
  coefficient c_00 of degree 7 modulo the known relations, so as a Wronskian
  relation T would vanish at infinity; they are not of the kind W needs.

## 2. Linear structure of the solution classes

**Lemma 1.** Write u(sigma) = ue(r) + sigma uo(r), a(sigma) = ae(r) + sigma ao(r)
with r = sigma^2 - 1/4. Then uo ae - ue ao = 1, U = ue^2 - (r + 1/4) uo^2,
a ab = ae^2 - (r + 1/4) ao^2, S = 2 (ue ae - (r + 1/4) uo ao), and (III) becomes
3 (ae^2 - (r + 1/4) ao^2) = 2 (r (ue^2 - (r + 1/4) uo^2 - 1))'.

*Proof.* u(sigma) a(-sigma) - u(-sigma) a(sigma) = 2 sigma (uo ae - ue ao), and
U, a ab, S = u ab + ub a are the norms and the trace form of C[sigma] over C[r];
the last line is 3 a ab = 2 (rU - r)'. QED (identities asserted on all data in
`wtools.py`.)

So a solution with the factorisation of Theorem 3 is a matrix
[[uo, ue], [ao, ae]] in SL2(C[r]), up to the sign, subject to the differential
condition of Lemma 1 and the normalisations a(1/2) = 0, u(-1/2) u(1/2) = 1,
which give U(0) = K(0) = 1. Planes built from its entries are rows 48, 49 and
53-58 of the table.

**Lemma 2.** Let d >= 2. On every solution of exact degree d,
k_1 = 1 + 4 u_1/3, k_d = rho u_d and k_(d-1) = (2d+1) u_(d-1)/(3 rho). Where u, a
of Theorem 3 exist, their leading coefficients (in sigma) have the ratio rho
and a - rho u has degree <= d - 2.

*Proof.* The first three are the coefficients of r, r^(2d) and r^(2d-1) in
(III); for the last, the coefficient of r^(2d-1) in U (rU)' is
(2d+1) u_d u_(d-1), and 2d - 1 > d, so 6 k_d k_(d-1) = 2 (2d+1) u_d u_(d-1). Let
mu_j, alpha_j be the coefficients of u, a in sigma. The coefficient of
sigma^(2d-1) in u ab - ub a = 2 sigma is 2 (-1)^(d-1) (mu_d alpha_(d-1) - mu_(d-1) alpha_d),
which vanishes for d >= 2; so alpha_(d-1)/alpha_d = mu_(d-1)/mu_d. Comparing the
coefficients of sigma^(2d) in S = u ab + ub a and U = u ub gives
alpha_d/mu_d = lim S/(2U) = k_d/u_d = rho. QED (checked numerically to 360
digits on all data, `linear_relations.log`.)

**Computed (`span.log`).** For d = 5, 6 the affine span of the coefficient
vectors of (U, K) on a class has codimension exactly 3 (the three relations on
k_1, k_d, k_(d-1)), and the linear span of the coefficient vectors of (u, a) has
codimension exactly 4 (the two of Lemma 2 and a(1/2) = 0, a(-1/2) = u(-1/2)).

## 3. The real solutions sorted by the number of real zeros of U

From `real_types.log` (all 44 real solutions, d = 2, ..., 6) and the controls in
`wronski_real_types.log` (Wronski fibres of Gr(2, d+1) over random real T
without real zeros; 6 trials each for d = 3, 4, 5 with Sage, 3 trials for d = 6
with msolve):

| d | real solutions per class by number k of real zeros of U (both classes alike) | real planes of a Wronski fibre by covering degree k: smallest observed (how often) | ballot numbers binom(d-1, j) - binom(d-1, j-1), k = d - 2j |
|---|---|---|---|
| 3 | k = 3: 1, k = 1: 1 | 1, 1 (6 of 6 trials) | 1, 1 |
| 4 | k = 4: 1, k = 2: 2 | 1, 2 (5 of 6; once 1, 4) | 1, 2 |
| 5 | k = 5: 1, k = 3: 3, k = 1: 2 | 1, 3, 2 (5 of 6; once 1, 5, 2) | 1, 3, 2 |
| 6 | k = 6: 1, k = 4: 4, k = 2: 5 | 1, 4, 5 (1 of 3; twice 1, 4, 7) | 1, 4, 5 |

In a real plane whose Wronskian has no real zero, f/h is a covering of the real
projective line of some degree k, and every real element of the plane has
exactly k real zeros on the projective line (the element of degree d - 1 has
k - 1 finite ones and one at infinity; seen in all controls). On the real
solutions, U, K, u and z all have exactly k real zeros and K/U has degree k as
a map of the real line. The data look as if U, K, u, z were real elements of
the hypothetical plane, but the tests of section 1 exclude this; <U, K> itself
has real critical points on 26 of the 44 real solutions (column Wr(U,K) of the
log). The classes realise the smallest real counts seen in the controls. The
structure note had no control for d = 6; there two of the three trials have
two more real planes of covering degree 2, so 10 is the smallest observed real
count at d = 6, not the typical one.

An equivariant bijection as in W need not preserve k, so the match says more
than the counts, the Galois group and the real count of the structure note: a
natural construction, if one exists, should send k to the covering degree.
The same numbers also count the symmetric Dyck paths of semilength d - 1 by
their height h at the middle (with k = h + 1); so any mechanism that attaches
Dyck paths to the solutions, with complex conjugation acting as reversal and
k as middle height plus one, would produce them as well. Such a labelling
need not be defined over Q (the structure note shows that none by binary trees
is), since only complex conjugation enters.

## 4. Method and calibration

Rows are normalised, columns equilibrated, and the eigenvalues of the Gram
matrix A^H A are computed with python-flint at 640 bits from data accurate to
about 360 digits (`wtools.py`). In the P-sets, generators with a
constant-coefficient linear relation on the class are dropped first; null
vectors with T = 0 are identities, those supported on pairs (fixed, varying)
are linear relations rather than planes, and "genuine" counts the rest. QR3
lists the relations implied by (III) explicitly: r^k (III), r^k (III)' (r1);
sigma^k R1, sigma^k R1', sigma^k R2 with R1 = u ab - ub a - 2 sigma,
R2 = D[(sigma^2 - 1/4)(u ub - 1)] - 3 sigma a ab (s1); it reports how many null
vectors are not in their span ("new").

Calibration: on the 5 planes of a Wronski fibre of Gr(2, 5), with y the element
of degree 3 and yt the element of degree 4, tests A, HS and the P-test find the
exact null vector, also with two unrelated generators added
(`calibrate.log`); the earlier negative result of test A for y = U is
reproduced. For QR3, the 12 real planes of a Wronski fibre of Gr(2, 7) give 21
relations and the same polynomials paired with the wrong partner 7, so the
Wronskian relations and their consequences are found (`qr3_control.log`); on
the solutions QR3 finds exactly the listed consequences of (III) at d = 6.

## 5. What W says without a construction

Let F_s = Q(s), of degree m over L_d (the field generated by the sign of
k_d/u_d). A Gal(Qbar/L_d)-equivariant bijection from P_+ onto the fibre of Wr
over some T in P^(2d-2)(L_d) gives a plane V in Gr(2, d+1)(F_s) with
L_d-rational Wronskian. Conversely the m conjugates of such a V form the fibre
over Wr(V) when they are distinct. These V are the L_d-points of the preimage,
under the finite map Res Wr, of the diagonal P^(2d-2) inside the Weil
restriction Res_(F_s/L_d) P^(2d-2); this preimage has dimension 2d - 2 (it also
contains the L_d-rational planes, whose conjugates coincide). So the count, the
Galois group S_m and the real count are what any such point with m distinct
conjugates and with a Wronskian free of real zeros would show; whether such
points exist was not examined. A useful form of W has to name the construction,
which is what was searched for here.

## 6. The extra relation on the class + of d = 5

`anomaly_d5.log` lists a rational basis (coefficients recognised to 60 digits)
of the relations among 1, U, K, U', K', U'', K'' with coefficients of degree
<= 3 on the 14 solutions of the class + of d = 5: the six relations
r^k (III), r^k (III)' (k = 0, 1, 2) and one more. The extra one, R_5, can be
taken as

    0 = K - 2rK + (2/3) r U' - (4/3) r^2 U' - r K' + 2 r^2 K' - (1/9) r^2 U''
        + (1/6) r^2 K'' - 4 U^2 - (4/3) r U^2 + 4 U K + (14/9) r U U'
        + (8/3) r^2 U U' - (8/3) r U K' - (7/9) r^2 U U'' + (4/3) r^3 U U''
        + (2/3) r^2 U K'' - K^2 + 2 r K^2 + 2 r K K' - 4 r^2 K K'
        - (1/3) r^2 K K'' - (2/9) r^2 U'^2 + (4/3) r^3 U'^2 + (1/3) r^3 U' U''
        - (1/3) r^2 K'^2

(the last relation printed in the log; it contains K'', which no consequence of
(III) in this space contains, so it is not one). `anomaly_exact.py` evaluates
R_5 in the number fields of the two irreducible factors of the eliminant of
g'(0) for d = 5 (msolve parametrization of the structure note, exact for
d <= 5): it vanishes identically on the class + (rho = 2) and not on the class
- (rho = -2) (`anomaly_exact.log`). With coefficient degree 4 it comes with its
multiple r R_5 (`qr2.log`); at d = 6 there is nothing similar with coefficient
degree up to 4 (QR2 r1) or with the bounds of QR3 (e = 3). Whether R_5 is a Wronskian
relation of some plane was not analysed; since it has no counterpart at d = 6
it is not part of a construction uniform in d.

## 7. Files

| file | content |
|---|---|
| `wtools.py` | data loading (U, K, u, a, ue, uo, ae, ao; identities asserted), tests A, HS, P, Riccati, Gram spectra and null vectors |
| `calibrate.py`, `.log` | positive controls on a Wronski fibre; reproduction of the old test A result |
| `single.py`, `single2.py`, `single3.py`, `.log` | tests A and HS (rows 1-41) |
| `real_pairs.py`, `.log` | real test (row 43) |
| `plucker.py`, `run_plucker.sh`, `run_plucker2.sh`, `plucker.log` | P-sets P1-P5, P1+r, P2+r (the last two run with the same loop by hand; the full P1+ and P2+ sets were too slow) |
| `nullvec.py`, `.log` | the null vectors of P2 and P3 at d = 6 |
| `plucker_union.py`, `.log`; `p1r_d5.py`, `.log` | P1+r and P2+r on each class and on the union; the class-specific relations of P1+r at d = 5 |
| `qr3.py`, `run_qr3.sh`, `qr3.log`; `qr3_control.py`, `.log` | QR3 and its control |
| `qr2.py`, `run_qr2.sh`, `qr2.log`; `qr2_s2_check.py`, `.log` | QR2; the 12 relations X_i L_0 |
| `lr.py`, `lr.log`, `lr_show.py`, `lr_show.log` | LR; the relation L_0 |
| `span.py`, `span_rel.py`, `span.log` | linear spans of the classes and their relations |
| `linear_relations.py`, `.log` | Lemma 2 on all data |
| `real_types.py`, `.log`; `wronski_real_types.py`, `wronski_real_types_ms.py`, `wronski_real_types.log` | section 3 and its controls |
| `anomaly_d5.py`, `.log`; `anomaly_exact.py`, `.log` | section 6 |

Inputs: `solutions_d{1..6}.sobj` written by `../all-n-structure/solutions.py`
(section 8 of the structure note); set `WSOLDIR` to their directory.
`anomaly_exact.py` takes the directory of the msolve outputs `g_exact_d5.out`.
Each run takes under two minutes, except P4 at d = 6 and QR2 s2 at d = 6
(about three minutes).

## 8. Limits

- Everything is for d <= 6 and rests on the solution lists of the structure
  note; d = 6 comes from an unverified rational reconstruction.
- The families are finite: generators of bounded order, coefficient degrees
  <= 3 (QR3) and <= 8 (LR). Constructions using integrals, roots of U, a
  spectral variable, a variable other than a Moebius image of r or sigma, or
  operations other than fixed polynomial combinations of the listed generators
  are not covered. The outer parts (rows 26-30) use the zero of smallest
  modulus, which is not defined over Q(s).
- Null vectors are detected numerically (gap from 10^-120 to at most 10^-51).
  Only the relations of Lemma 2 (proved) and R_5 (exact on the class + of
  d = 5) were verified exactly.
- The controls of section 3 are random fibres (6, 6, 6 and 3 trials). No
  literature statement on real Wronski fibres sorted by covering degree was
  checked.
