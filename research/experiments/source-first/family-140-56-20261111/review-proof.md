# Proof review: (140,56) in Wright's ring

2026-11-11. Independent hostile review, proof lens. Read base: the packet as
found (`result.md` and scripts, uncommitted). Reviewer files:
`review_proof_orevkov.py` / `.log` and `review_proof_rerun.log`.

## Verdict: REPAIR

The headline exclusion (C6) does not follow as stated. **The first invalid
step** is the claim that mu = 12 "follows from (E) through Orevkov's equations
for maps with one dicritical" (Verdict 1 and section 1.1). Orevkov's equations
(8)-(15) are derived in section 2.4 of jci-e (p. 11) under three hypotheses:

1. the source boundary has a single dicritical component D~;
2. the branching curve D = f(D~) has exactly **two characteristic pairs at
   infinity**;
3. condition (*): some component of the target boundary has exactly one
   non-contracted component in its preimage. This is also what makes
   N = m1 n1 the topological degree.

(E) supplies at most hypothesis 1. Even that identification ("one missing
prime of the normalization means one dicritical") is asserted without a
source. Hypotheses 2 and 3 are not addressed anywhere in the packet. An
earlier audit had already flagged this restriction:
`research/jobs/W16_BRIDGES/global-constant-field-adapters/all-prime-adapter-coverage/global-source-low-multiplicity-orevkov-audit-20260926.md`,
section 2. Without them, Lemma 8 gives only mu <= 12, and the packet itself
says that the cases mu < 12 are not treated (section 6).

**Repaired C6:** no Keller pair of degrees (140,56) satisfies (E), (B) and
mu = 12. Orevkov's census supplies mu = 12 only under hypotheses 2 and 3
above, in addition to (E).

With mu = 6m taken as a hypothesis, I re-derived the descent (Lemmas 1-8,
Theorem 8) and found no false step. Lemma 8 has three unsupported steps. I
repaired them below, and each repair uses only what the packet already proves.
I checked the encoding of the finite systems against Theorem 8 line by line.
I reproduced every finished Singular run, both controls, the identities and
the Orevkov census. The census is faithful to Orevkov's printed system: an
independent solver agrees for every N <= 40.

## Claims

| claim | verdict | reason |
|---|---|---|
| C1 | REPAIR | Computation reproduced, and an independent solver of the printed system agrees with `family.py` (91 solutions, N <= 40). The label "one-dicritical equations" overstates the scope: these are Orevkov's section 2.4 equations, which also assume hypotheses 2 and 3. Orevkov's p. 13 sentence (four sub-100 solutions = Moh's four cases) conflicts with the printed system: it gives (72,48) and (96,72), not (75,50) and (84,56). So the census describes the printed system, not "every one-dicritical map". |
| C2 | PASS | Lemma 1 re-derived: X^a z^k has leading monomial x^(3a+2k) y^(a+k) for both weights. The map (a,k) -> (3a+2k, a+k) is unimodular, so no cancellation occurs, and the weights are a+3k and 4a+3k. The translation of F11 (p. 25: A0 = (7,21), A'0 = (1,0), m_G = 2) is checked. |
| C3 | PASS | J(X,z) = x^4 y - x^2 = x^2(z-1), so (K) holds. A equals the stated sum in both directions: products of z(z-1)/X and z(z-1)^2/X^2 give exactly the bound ceil(j/2). The chart Jacobian was re-derived by hand, kappa(z'-1-cX^2)/(z'-1) = kappa j_c. identities.log reproduced. |
| C4 | REPAIR | No false step, but three gaps in Lemma 8 (below). Lemma 6 should conclude from p_i > 0 (finiteness) instead of the "logarithm" remark. |
| C5 | PASS | Both m = 2 systems give [1] over Q (slimgb: 0.0 s and 4.4 s). The controls are non-unit. The encoding matches Theorem 8 (section 3 below). Maple was not re-run. |
| C6 | REPAIR | As above: add mu = 12, or Orevkov's hypotheses 2 and 3, as a hypothesis. |
| C7 | PASS | m = 3, 4, 6 with f1 = 0 give [1] over Q. The claim states mu = 6m explicitly. The AFTER table of result.md omits this hypothesis and must add it. |
| C8 | PASS | Consistent with decide.log. Not re-run. |
| C9 | REPAIR | "Equivalently" is too strong. If the frames coincide, (B) follows. But (B) can hold in the frame of A without the frames being equal. Replace it with "(B) would follow if GGHV's normalized frame were the frame of A". |

## 1. Orevkov's census (C1, C6)

- The degree identity deg P = D1 D2 (mx+a), deg Q = R1 D2 (mx+a) follows
  algebraically from (16), k0 = m x d1 d2 and k1 D~1 = m x d2 R1 - 1. Since
  gcd(D1, R1) = 1 is (8), with_degrees() enumerates everything that
  family.solutions() can return for the given degrees.
- `review_proof_orevkov.py` solves (8)-(15) as printed on pp. 12-13. It does
  not use the derived relation m1 = m x d1 d2 R1 and checks both halves of
  (14) at the end. The result is identical to `family.py` for N = 1..40. The
  (140,56) solution satisfies every printed equation, and k1' = 2 > 0.
- The degree pairs below 100 are (64,48), (72,48), (96,72) and (99,66). An
  independent review in the sibling packet `survivors-125-150-20261111`
  reached the same result. The census is therefore a faithful census of the
  printed system. What remains questionable is its meaning for a Keller pair
  outside Orevkov's three hypotheses, not the enumerator itself.
- The identification of Orevkov's a and n with v_E(x) = -1 and index 2 comes
  from the tree rules of the pole-count packet (author-only, built for
  S1 = 1). The (140,56) solution has S1 = 2. After the repair, C6 no longer
  needs this identification.

## 2. The descent (C4)

Re-derived and correct: Lemma 4 (columns, homothety on the arc with
Delta_w >= (28m-6) rho - 2 sigma, roots of degree 3), Lemma 5 (it holds for
every c; the u- and t-polynomials of degrees m and 2m with leading coefficient
mu_Q account for all 3m roots, and the chart (t,w) is the open set {z != 0}
of Y, which contains the point of E), Lemma 6 (P restricted to {Q=c} is
finite of degree mu, all places lie over X = infinity, pi' = [P,Q]/Q_z) and
Lemma 7 (Euler identity, the h-argument giving k_g(4m-1)/m < 1, and
u^(e-1) dividing X^2). I also verified the slope formula of Lemma 8:
sigma_(C_j)(sigma_C) = sigma_C, so F(sigma_C) = binom(m e_C, 2) sigma_C, and
the slope is positive for r > 0.

Gaps in Lemma 8, with repairs:

- **(A) The equality direction and the base case.** The proof applies Lemma 7
  at s = sigma_C. That needs Delta = 0 there, so v(P) must be attained at the
  P-vertex, and it needs the first split of C to lie at or above sigma_C.
  Neither is argued. Repair: if v_s(P) exceeded r v_s(Q), then Delta > 0, so
  l P = lambda R^(3m-1) and l Q = lambda' R^m, which gives v(P) = r v(Q), a
  contradiction. Hence Delta(sigma_C) = 0 and [lP, lQ] = -kappa c1 X. If C
  split first below sigma_C, then l_(sigma_C) Q would be the monomial
  X^(a_C) Z^(m e_C), and Lemma 7 would force m e_C <= 1. So every cluster
  splits first at a level >= sigma_C, with equality exactly in the Lemma 7
  case.
- **(B) The P-vertex of a child,** (r a_j, (3m-1) e_j), is asserted without
  proof. Repair: at the split level s* > sigma_C we have Delta > 0, so
  l_(s*) P = lambda R^(3m-1) with l_(s*) Q = lambda' R^m. Recentring at the
  child's coefficient gives the vertex.
- **(C) The whole set has no common centre a priori.** The vertex (-2m, 3m)
  is formal, and a split at level 3 (different X^3 coefficients) must enter
  the slope argument as s* = 3. Repair: Delta_(1,3) > 0 (Lemma 4.2), and at
  the children's centres lambda_j X^3, with lambda_j != 0 by Lemma 4.3,
  v_(1,s)(J) = 1 for s <= 3. The argument then applies unchanged.

Consistency check (not a proof): 3m = 1 mod the denominator of
sigma = 2m/(3m-1). So the equality case consists of one root below level
sigma plus full Galois orbits, as Lemma 7 allows, for m = 2..7.

## 3. Theorem 8 and the finite systems (C4, C5, C7)

Checked against `normal_form.sage`:
- {x^j y^i : j <= 2i} spans C[y, xy, x^2y] (columns <= 0), and X^a z^l with
  a >= 1 spans the columns >= 1. The sum is direct, and A is the sum of the
  two. The y-leading monomials are distinct, so the listed elements form a
  basis of {f in A : deg_y f <= d}. The omitted constant does not matter.
- The region bounds: (3m-1)a + 2mk <= 2m attains a + k = m only at
  (-2m, 3m) for m > 1, and similarly for P. The shift by f1 X keeps
  v_(1,1). The fixed top part equals X^(-2d) (z - f1 X)^(3d) exactly.
- The shift direction is right: in the chart z' = z + (c1 X - f2) X^2, the
  roots lie at f1 X + O(X^sigma). The Keller equation in the chart is
  kappa j_c with c = c0 + c1 X. The torus x -> lambda x, y -> lambda^-2 y
  scales (c1, f2, f1) by (lambda^-3, lambda^-2, lambda^-1). So the cases
  f1 = 0 (with c1 = 1) and f1 = 1 (with c1 free and invertible) are
  exhaustive.
- Notation: "mu_Q" denotes both the coefficient of X^(7m) and the
  coefficient of column -2m. In general these are different numbers. Only the
  second one is normalized, so this is harmless, but it should be renamed.

## 4. BEFORE/AFTER and win gate

The AFTER rows "(140,56), (E), (B): removed" and "28(3m-1,m), m = 3, 4, 6,
(E), (B_m), f1 = 0: removed" must add mu = 6m. The unconditional COMPUTED
statement about A (no Keller pair in A has the normal form of Theorem 8 for
m = 2) stands. After the repair, the win gate is met only for the narrower
class (140,56) + (E) + (B) + mu = 12. The descent now has this independent
review, but it is not yet accepted. Still open: mu < 12, and (E), (B) and
Orevkov's hypotheses 2-3 for an actual counterexample.

Not checked: the Maple and msolve runs, the runs that did not finish, GGHV's
frame normalization, the ring equality of row F25 (taken from its review),
and whether (E), (B) and mu = 12 can hold together.
