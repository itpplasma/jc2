# H2(ii): the equality-order endgame on the family (2j+1, 3j+1) under r-collapse

14 September 2026 (Opus worker, packet h2ii-family-equality-endgame; branch off `chris`).
Status of the terminal claim (uniform in j): **OPEN, first gap named in section 8** (the two
fixed-j properties (Piv_j) and (Res_j) of Theorem 4.3, verified exactly at j = 2, 3, not proved
for all j). Proved here for every j (AUTHOR PROOF, unreviewed): the regularity-at-infinity
Lemma 2.1, the graded structure of the next-order system (section 3) and the reduction
Theorem 4.3. Reviewed 14 September (GPT Luna, max effort, own oracle from the
definitions: [v^-5] I_2 = 7 delta^5 (250 x^2 - 125 x + 16)/3125 and [v^-4] I_4 =
-7 delta^4 (5x-1)(5x-2)/125 at (5,7); log `controller-uniform/reviews/h2ii-equality-opus.md`):
CONDITIONAL-PASS under r-collapse, the audited inputs and the two all-j properties, with
two repairs applied at integration (the third exceptional source term at [v^-2] I_1; (Res_j)
defined over every surviving post-pivot constraint); sections 5-6, the (5,7) and (7,10)
exclusions at both roots, proved; (Piv_j), (Res_j) for all j unsupported, next rung of
the ladder. **AUTHOR PROOF at (5,7) and (7,10), conditional on r-collapse and the audited
inputs**: the residual system has no solution with kappa != 0 (sections 5, 6; exact fixed-(m,n)
computations, linear pivots and resultants only, no Groebner basis, no msolve). By AGENTS.md
these two are proofs of the fixed systems they compute and nothing more. Nothing here is
promoted; r-collapse, B>20 and JC2 stay OPEN. Checker
`check_h2ii_family_equality_endgame_opus.py` (44 checks, 10 s, moments from the definition).

```
TERMINAL CLAIM: for every j >= 2, under r-collapse (deg_r F = m in the shifted d=4 chart), the
  residual system I_1' = b, I_2' = a, I_j' = 0 (3 <= j <= m-1) at (m,n) = (2j+1, 3j+1), with
  G = sum_k c_k [F^(k/m)]_+ (every lower mode c_k, k < n, m not | k, retained), has no solution
  with kappa != 0.
ESTABLISHED (cited with section): h2ii-general-m-endgame-opus-20260914.md (reviewed) secs 1-6:
  A = rM + N, N = -v^2 + alpha v + H, the E-bounds, the rows (3.1)-(3.2) and their exact
  right-hand sides (sec. 3), the valuation lemma 4.2, Lemma 4.4, the Key Lemma 4.5, the
  integrality bridge, Theorem 6.2 (on (D1): theta = 0, T_0 = N, J* = {1, j+1}, ord D_1 = 2,
  ord D_(j+1) = 1, lambda = 1/j, x = delta_1/delta_(j+1)^2 a root of c_4(n/m; 1, x));
  finite-moment-coordinates-all-m.md sec. 2 (rows (3)-(5)); m3-weighted-collapse-and-pole-
  endgame.md sec. 5 (the (3,4) model, reproduced in the checker P6 only). r-collapse is a
  hypothesis in every statement below.
FIRST GAP: (Piv_j) and (Res_j) of Theorem 4.3 for all j: that the graded elimination has
  nonzero pivots leaving exactly the modes c_(3j), ..., c_(2j+2), c_(2j) free, and that the 2j-1
  residue forms [v^-1] I_i (2 <= i <= 2j) in those modes vanish only where the tail part of
  [v^-3] I_1 vanishes. Both are exact statements about explicit polynomials in x, n/m; proved
  here only at j = 2, 3 by computation.
FALSIFIER: a common zero of the residue forms at some j on which [v^-3] I_1 has a nonzero tail
  (it would give a candidate residual solution; report at once); a pivot that vanishes at some
  j (the free set grows, the count of section 3 changes); a mechanism failing at (3,4) (the
  (3,4) invariants are reproduced from the definition, P6); the hostile controls (section 10).
FORBIDDEN INFERENCES: dropping lower modes or integration constants (all retained; the lower
  modes are exactly the free parameters, Lemma 3.3 shows they are essential); "nonzero in the
  cases checked" (the j = 2, 3 certificates are not the uniform claim); the cascade
  certificates as proof (used as a control only, P0); truncation without the leading-form bound
  (Lemma 2.1 is that bound at v = infinity; at v = 0 Theorem 6.2 supplies it); Groebner over Q;
  Laurent-in-s steps.
CHECK: check_h2ii_family_equality_endgame_opus.py: P0 Sonnet stall control; P1 Lemma 2.1
  mechanism on random Laurent D with positive powers at (5,7), (7,10), (3,4); P2 leading order;
  P3 elimination (pivots, free set, vanishing at c = 0); P4 residue forms by weighted charts,
  resultants, gcd; P5 the contradiction; P6 (3,4) reproduction; P7 controls.
```

Notation as in the reviewed note: v = w - alpha, M = -v^3, s = M r + N, F = s^m + sum_(i<=m-2)
D_i s^i, u = 1/s, ord = pole order at v = 0, deg = degree in v, wt(D_i) = m - i. Throughout
m = 2j+1, n = 3j+1, j >= 2, nu = n/m.

## 1. The next-order system on the family

By Theorem 6.2 of the reviewed note, every solution on (D1) has theta = 0, so T_0 = N and
(2.1)-(2.3) hold; D_1 has ord exactly 2 with leading coefficient delta_1, D_(j+1) has ord exactly
1 with leading coefficient delta := delta_(j+1) != 0, x := delta_1/delta^2 is a root of
c_4(nu; 1, x) = C(nu,2) x^2 + 3 C(nu,3) x + C(nu,4), and by the integrality bridge every other
D_i has ord(D_i) < (m-i)/j strictly, i.e. (the bounds are integers)

    ord D_0 <= 2,   ord D_i <= 1 (2 <= i <= j),   ord D_i <= 0 (j+2 <= i <= 2j-1),   D_(2j) = 0.

The system consists of (R) the rows I_1 = kappa(-v^-1 - alpha v^-2/2 + v^-3/3 - alpha v^-4/4
- H v^-5/5) + a_1, I_2 = kappa/(5 v^5) + a_2, I_i = a_i (3 <= i <= 2j), integrated termwise from
sec. 3 of the reviewed note (b = kappa(v^-2 + alpha v^-3 - v^-4 + alpha v^-5 + H v^-6) has no
v^-1 term), with I_i computed from the definition Res_s(G F_s F^(-i/m)); (D) the descent
condition F_0 = N^m + sum_i D_i N^i in C[v] (identity (2.2)); (B) the bounds above. Unknowns:
the Laurent coefficients of the D_i, alpha, H, kappa, the lower modes c_k (k < n, m not | k,
c_n = 1), the constants a_1..a_(2j). The system is a relaxation of the residual system: the
degree bounds deg_w E_k <= 3m-4 are automatic once Lemma 2.1 holds (E_k/M^k = sum_i C(i,k)
N^(i-k) D_i has ord <= 2 < 3k for k >= 1), and any further descent structure of the chart is not
imposed. Emptiness of the relaxation implies emptiness of the residual system.

**Constant translation.** F -> F + e (e constant) preserves J(F,G), the top forms, descent and
the bounds, shifts D_0 by e and changes the modes by c_(k') -> sum_i C((k'+im)/m, i) e^i
c_(k'+im). So d_(0,0) := [v^0] D_0 is normalized to 0; this is the "lawful constant translation"
of the m3 note (its removal of lambda_1). Nothing else is normalized.

## 2. Regularity at infinity (all coprime m < n)

**Lemma 2.1.** Let m >= 3, n > m, gcd(m,n) = 1, D_0..D_(m-2) Laurent polynomials in v, and
suppose the moments I_1, ..., I_(m-1) of G = sum_k c_k [F^(k/m)]_+ (c_n = 1) have no positive
powers of v. Then no D_i has a positive power of v: every D_i lies in C[v^-1].

Proof. Suppose some D_i has positive degree and put mu := max { deg D_i/(m-i) : D_i != 0 } > 0,
J*_inf := { i : deg D_i = (m-i) mu }, delta^inf_i := [v^((m-i) mu)] D_i for i in J*_inf (nonzero)
and 0 otherwise, F_inf(z) := z^m + sum_i delta^inf_i z^i. For a monomial prod D_i^(e_i) of weight
W = sum e_i (m-i): deg <= sum e_i deg D_i <= W mu, with equality in the second step iff every i
with e_i > 0 lies in J*_inf; so for P weighted homogeneous of weight W with constant
coefficients, deg P(D) <= W mu and, when W mu is an integer, [v^(W mu)] P(D) = P(delta^inf)
(Lemma 4.2 of the reviewed note with deg in place of ord, same proof). The mode-k moment
I_i^((k)) is weighted homogeneous of weight k + m - i (sec. 4 there), hence deg I_i^((k)) <=
(k+m-i) mu, and for k < n this is < (n+m-i) mu because mu > 0. So deg I_i <= (n+m-i) mu and, when
(n+m-i) mu is an integer, [v^((n+m-i) mu)] I_i = I_i^((n))(delta^inf), the top-mode moment of
F_inf. F_inf is monic of degree m without z^(m-1) term and J*_inf is nonempty, so Key Lemma 4.5
(through Lemma 4.4, which is where gcd(m,n) = 1 enters) gives an index i with I_i^((n))(delta^inf)
!= 0, and by the integrality bridge such an index has (n+m-i) mu integral. For it,
deg I_i = (n+m-i) mu > 0, contradicting the hypothesis. QED

On the family the right-hand sides of (R) are in C[v^-1], so Lemma 2.1 applies: together with
(B) every D_i is a polynomial in 1/v with at most three coefficients:

    D_0 = d_(0,-2) v^-2 + d_(0,-1) v^-1,             D_1 = x delta^2 v^-2 + d_(1,-1) v^-1 + d_(1,0),
    D_i = d_(i,-1) v^-1 + d_(i,0)  (2 <= i <= j),     D_(j+1) = delta v^-1 + d_(j+1,0),
    D_i = d_(i,0)  (j+2 <= i <= 2j-1).

At m = 3 this is the "U, V polynomials in z = 1/v" step of the m3 note sec. 5, proved there by
the growth of the product identity; Lemma 2.1 is its all-m form. The system is now a finite
polynomial system: 3j+4 Laurent coefficients minus the two leading ones and d_(0,0), plus alpha,
H, kappa, 3j-1 modes, 2j constants.

## 3. The graded structure

**Scaled degree.** deg d_(i,p) := (m-i) + jp, deg c_k := n-k, deg H := 1, deg alpha := j+1,
deg a_i := n+m-i, deg delta = deg kappa = deg x := 0. Then (Lemma 3.1) the coefficient of v^-q in
I_i is homogeneous of degree (n+m-i) - jq: a monomial of I_i^((k)) has wt = k+m-i, so its
coefficient at v^-q is a product of d_(i',p') with sum (m-i') = k+m-i and sum p' = -q, of degree
(k+m-i) - jq, and c_k adds n-k. The descent equations [v^-2] F_0 = H x delta^2 + d_(0,-2) and
[v^-1] F_0 = sum_i H^i d_(i,-1) + sum_i i H^(i-1) alpha d_(i,-2) are homogeneous of degrees 1
and j+1. The rows are homogeneous except for exactly two terms of the right-hand side of I_1:
kappa/3 at v^-3 (degree 0 in an equation of degree 2j+1) and -kappa at v^-1 (degree 4j+1); they
come from -kappa w/M and kappa T_0/M^2 with w -> v, T_0 -> -v^2, i.e. from the shape of J and
of A alone (P7). The alpha- and H-terms of I_1 are homogeneous, with one
exception found by the review and corrected at integration: the v^-2 coefficient
of the row I_1 carries the source term -alpha kappa/2 of degree j+1 in a row of
degree 3j+1, so there are three exceptional source terms, not two; that row is
unused by the elimination below and introduces no new variable at its degree,
so it is removed from the homogeneous-pivot assertion of Proposition 3.3 and
retained as a separate nonhomogeneous constraint.

**Lemma 3.2 (degree-0 equations).** The equations of degree 0 are [v^-4] I_(j+2) = 0 and
[v^-5] I_2 = kappa/5; the first is c_4(nu; 1, x) delta^4 times a nonzero constant and the second
determines kappa as a nonzero multiple of delta^5 at each root x (P2). (This is Theorem 6.2 of
the reviewed note in these coordinates. The row I_(j+2) carries the leading equation because
(n+m-i)/j is an integer exactly for i = 2 and i = j+2; at j = 2 it is I_4 = I_(m-1).)

**The elimination (Proposition 3.3).** Fix a root x. Process the degrees e = 1, 2, ... in order.
At degree e the new unknowns are d_(j+1-e,-1) (1 <= e <= j+1, with d_(0,-2) at e = 1),
d_(2j+1-e,0) (2 <= e <= 2j), c_(n-e) (1 <= e <= 3j, e != j), H (e = 1), alpha (e = j+1), a_i
(e = n+m-i); the equations of degree e are [v^-q] I_i with i = 2-e mod j (two rows, i and i+j,
with q and q-1) and the descent equations at e = 1, j+1. Every equation of degree e is linear in
the new unknowns with coefficients of degree 0, i.e. monomials in delta with coefficients in
Q(x). Solving the homogeneous equations of degree e for the new unknowns (never the two
inhomogeneous rows) and substituting, one obtains: (a) every solved unknown as a polynomial in
the not-yet-solved parameters with coefficients in Q(x)[delta, 1/delta], homogeneous of its
degree, hence vanishing when all free parameters vanish; (b) the equations of degree e whose
linear part vanishes after the pivots as constraints. The count is: at e = 1 four unknowns and
three equations, at 2 <= e <= j-1 three and two, at e = j+1 four and three, otherwise as many
equations as unknowns through e = 2j+1 (where d_(0,0) is absent, so c_j is the only unknown of
[v^-3] I_1 and [v^-2] I_(j+1)), then two equations per degree against one unknown for
2j+2 <= e <= 3j, two against none at e = 3j+1, and one constraint per degree for
3j+2 <= e <= 4j+1 (the rows [v^-1] I_i, i = j..1, against a_i). So if every pivot is nonzero,

    (Piv_j)  the free parameters are exactly c_(3j), ..., c_(2j+2), c_(2j)   (j of them),

and the constraints are the 2j-1 residue rows [v^-1] I_i (2 <= i <= 2j), the row [v^-2] I_1,
and the two inhomogeneous rows [v^-3] I_1 = kappa/3, [v^-1] I_1 = -kappa: 2j+2 constraints on
j free modes and delta, of which delta is fixed by kappa. (P3 verifies (a), (b) and the free set
at j = 2, 3, both roots.) (Piv_j) is a property of finitely many explicit numbers in Q(x) for
each j; it is not proved for all j here (section 8).

**Weights.** In the weight grading wt d_(i,p) = m - i, wt c_k = n - k, wt delta = j,
wt kappa = 5j, wt H = wt alpha = 1, all equations are homogeneous except the same two terms.
Hence the solved unknowns and the constraints are weight-homogeneous in (free modes, delta)
except that the two inhomogeneous constraints are (weight 5j+1 form) - (constant) delta^5.
Dehomogenizing at delta = 1 (a torus action with t^j delta = 1 exists over C), a solution of
the system with delta != 0 is the same as a point gamma of the free modes with: every homogeneous
constraint H_k(gamma, 1) = 0, and P_1(gamma,1) delta^(1/j) = kappa_1, P_2(gamma,1) delta^(1/j)
= kappa_2 for the two inhomogeneous rows (P_1 the tail part of [v^-3] I_1, kappa_1 = kappa/3
at delta = 1; P_2, kappa_2 = -kappa likewise). In particular P_1(gamma, 1) != 0 is necessary.

**Lemma 3.3 (the lower modes are essential).** Under (Piv_j), on the stratum where all lower
modes vanish every solved unknown vanishes (by (a)), F = s^m + delta v^-1 s^(j+1) + x delta^2
v^-2 s exactly, and I_1 of this configuration is identically zero (its monomials have weight
5j+1, but D_1^a D_(j+1)^b has weight j(2a+b), never 5j+1 for j >= 2; P5b checks it from the
definition), so [v^-3] I_1 = kappa/3 fails. Dropping the lower modes would therefore prove the
claim in one line; they cannot be dropped.

## 4. The reduction theorem

**Definition ((Res_j)).** Let x be a root of c_4(nu; 1, x) and assume (Piv_j). The residue
forms are the 2j-1 polynomials R_i(gamma) := [v^-1] I_i restricted by the elimination
(2 <= i <= 2j), at delta = 1, in the free modes gamma = (c_(3j), ..., c_(2j+2), c_(2j)); they are
weighted homogeneous with weights n - k; (Res_j) is understood, after the review's
correction at integration, with the residue forms taken as EVERY surviving post-pivot
constraint (at (j,x) = (2,1/5) the checker uses [v^-2] I_2 after [v^-1] I_4 is consumed
as a pivot, so the uniform definition must include such rows, not only [v^-1] I_i).
(Res_j) holds at x if on every common zero of the
R_i the tail part P_1 of [v^-3] I_1 vanishes identically.

**Theorem 4.3 (reduction; AUTHOR PROOF).** Let j >= 2 and assume r-collapse and the audited
inputs. If (Piv_j) and (Res_j) hold at both roots x of c_4(nu; 1, x), then the residual system
at (2j+1, 3j+1) has no solution with kappa != 0.

Proof. By Theorem 6.2 a solution has the tied configuration of section 1 with x one of the two
roots and delta != 0 (kappa != 0 forces delta != 0 by Lemma 3.2). By Lemma 2.1 and (B) the
unknowns are as in section 2. By Proposition 3.3 with (Piv_j), every unknown other than the free
modes is a homogeneous polynomial in them, and the residue rows are the constraints R_i = 0.
Dehomogenize at delta = 1: gamma is a common zero of the R_i, so by (Res_j) P_1(gamma, 1) = 0,
while the inhomogeneous row [v^-3] I_1 = kappa/3 requires P_1(gamma,1) delta^(1/j) = kappa/3
!= 0. Contradiction. QED

The two rows [v^-2] I_1 and [v^-1] I_1 are not used. The mechanism is the cascade tool's
"kappa/15 = 0 at v^-5 of row 1" at m = 3 (cascade-howto.md sec. 4, item 5): the source
coefficient of -kappa w/M at [v^-3] I_1 meets a tail that the residue rows have emptied.

## 5. (5,7): the worked case (j = 2, nu = 7/5)

Roots: c_4 = (7/625)(5x-1)(5x-2), x in {1/5, 2/5}; kappa = 7 delta^5/625 (x = 1/5),
42 delta^5/625 (x = 2/5) (P2; the leading row [v^-5] I_2 = kappa/5 is, times -1/5, exactly the
stall equation of the cascade worker, P0). Unknowns after Lemma 2.1: d_(0,-2), d_(0,-1), d_(1,-1),
d_(1,0), d_(2,-1), d_(2,0), d_(3,0), alpha, H, c_1, c_2, c_3, c_4, c_6, a_1..a_4, delta.
Degrees: 1: d_(0,-2), d_(2,-1), H, c_6 (equations [v^-5] I_1, [v^-4] I_3, [v^-2] F_0);
2: d_(1,-1), d_(3,0); 3: d_(0,-1), d_(2,0), alpha, c_4 ([v^-4] I_1, [v^-3] I_3, [v^-1] F_0);
4: d_(1,0), c_3; 5: c_2 ([v^-3] I_1 inhomogeneous, [v^-2] I_3); 6: c_1; 7: none ([v^-2] I_1,
[v^-1] I_3); 8..11: a_4..a_1.

x = 1/5. The elimination gives H = 4c_6/7, d_(0,-2) = -4 c_6 delta^2/35, d_(2,-1) = -2 c_6
delta/7, d_(1,-1) = -32 c_6^2 delta/49, d_(3,0) = -60 c_6^2/49, alpha = 20(49 c_4 - 20 c_6^3)/
(343 delta), d_(0,-1) = -4 delta (49 c_4 - 44 c_6^3)/343, d_(2,0) = -10(49 c_4 - 26 c_6^3)/343,
c_3 = 16 c_6 (49 c_4 - 25 c_6^3)/343, d_(1,0) = -60 c_6 (7 c_4 - 6 c_6^3)/343, c_2 = 8 c_6^2
(539 c_4 - 304 c_6^3)/2401, c_1 = 4(343 c_4^2 + 700 c_4 c_6^3 - 564 c_6^6)/2401, free c_6, c_4
(P3). Constraints (delta = 1):

    [v^-2] I_2:  (16/84035) c_6^3 (539 c_4 - 338 c_6^3),
    [v^-1] I_3:  -(32/117649) c_6^4 (343 c_4 - 230 c_6^3),
    [v^-1] I_2:  -(48/823543) c_6^2 (2401 c_4^2 - 3528 c_4 c_6^3 + 1324 c_6^6),
    [v^-3] I_1 - kappa/3:  (58800 c_4 c_6^2 - 38400 c_6^5 - 16807)/4501875,

and [v^-2] I_1, [v^-1] I_1 (unused). If c_6 != 0 the first two give 539 c_4 = 338 c_6^3 and
343 c_4 = 230 c_6^3, incompatible since 539*230 - 343*338 = 8036 != 0. So c_6 = 0, all three
residue forms vanish identically (surviving locus {c_6 = 0}, c_4 free), and the inhomogeneous
row reads -16807/4501875 = -kappa/3 = 0. Contradiction. (The form at v^-2 of I_2 appears in
place of [v^-1] I_4 because the latter was consumed as the pivot of c_1 at x = 1/5; the count of
section 3 is unchanged.)

x = 2/5. H = 29 c_6/42, d_(0,-2) = -29 c_6 delta^2/105, d_(2,-1) = -19 c_6 delta/42, ...,
free c_6, c_4. Residue forms (delta = 1):

    [v^-1] I_4:  -(99574272 c_4^2 - 66157056 c_4 c_6^3 + 9026267 c_6^6)/196036848,
    [v^-1] I_3:  -c_6 (9061258752 c_4^2 - 6779291904 c_4 c_6^3 + 1502458385 c_6^6)/57634833312,
    [v^-1] I_2:  -c_6^2 (720320283648 c_4^2 - 657973862784 c_4 c_6^3 + 198585892637 c_6^6)/33889281987456.

Chart c_6 = 1: the quadratic forms Q_1 = [v^-1] I_4 and Q_2 = [v^-1] I_3 / c_6 in A = c_4 have
Res_A(Q_1, Q_2) = 26310997583296/1962371317204369449 != 0, so no common zero; chart c_6 = 0:
Q_1 = -(32/63) c_4^2 forces c_4 = 0. Only gamma = 0 survives, where [v^-3] I_1 - kappa/3 =
-14/625 = -kappa/3. Contradiction. So (Piv_2), (Res_2) hold at both roots and Theorem 4.3
gives: **under r-collapse the residual system at (5,7) is empty** (AUTHOR PROOF at (5,7)).

## 6. (7,10): the same structure (j = 3, nu = 10/7)

c_4 = (5/2401)(147 x^2 - 84 x + 11), x = (6 +- sqrt 3)/21; kappa = 10 delta^5 (27 +- 10 sqrt 3)/
7203; everything lives in Q(sqrt 3)[delta, 1/delta]. Unknowns after Lemma 2.1: 13 Laurent
coefficients (minus 2 leading, minus d_(0,0)), alpha, H, c_1..c_6, c_8, c_9, a_1..a_6, delta.
The elimination (P3, 1.5 s per root) has every pivot nonzero and leaves free c_9, c_8, c_6
(degrees 1, 2, 4), as (Piv_3) predicts; all 23 solved unknowns vanish at c = 0. Constraints:
the five residue forms [v^-1] I_i, i = 2..6 (weights 12, 11, 10, 9, 8 at delta = 1, 18 to 32
terms each), [v^-2] I_1, and the two inhomogeneous rows. Chart split (P4): c_9 = 1: pairwise
resultants in c_6, then the gcd in c_8 over Q(sqrt 3) is 1; c_9 = 0, c_8 = 1: gcd in c_6 is 1;
c_9 = c_8 = 0: a nonzero constant times a power of c_6. Only gamma = 0 survives, where
[v^-3] I_1 - kappa/3 = -kappa/3 = -(30/2401 +- 100 sqrt 3/21609) delta^5 (P5). Both roots.
**Under r-collapse the residual system at (7,10) is empty** (AUTHOR PROOF at (7,10)).

## 7. The (3,4) model in this language

At j = 1 the family member (3,4) has theta != 0 (T_0 = N + t/v, tie {0,1}), outside the setting
of section 1, but the mechanism is the same: Lemma 2.1 is the "U, V polynomials in z" step, the
two invariants of the m3 note sec. 5 are the moments I_2 = -(4bc/3 + lambda_1 b + 2 lambda_2 c)
and I_1 = 4b^3/27 + lambda_2 b^2/3 - 2c^2/3 - lambda_1 c from the definition (P6, with the
note's sign convention J = -I_1' s + I_2'), the constant translation removes lambda_1, and the
final Bezout certificate E, P is verified (P6). The m3 endgame closes with the z^6, z^5 rows
of the I_1 identity, i.e. the leading and next-to-leading orders; on the family the closing
rows are the residue rows and [v^-3] I_1 instead. No general-m step is taken from the m3 note.

## 8. First gap

The terminal claim needs (Piv_j) and (Res_j) for every j >= 2 at both roots of c_4(nu; 1, x),
nu = (3j+1)/(2j+1). Both are statements about explicit polynomials with coefficients in Q(x):

- (Piv_j): the degree-0 coefficients of the new unknowns in the equations [v^-q] I_i of each
  degree (products of binomials C(k/m, .) evaluated at the tied configuration z^m + delta z^(j+1)
  + x delta^2 z, whose fractional powers are series in u^j) are nonzero, and the rank drop at
  degree 2j+1 is exactly the one of the constant translation. The next-order system is written
  in section 3 for general j; its coefficients have not been put in closed form.
- (Res_j): the residue forms R_i = [v^-1] I_i (2 <= i <= 2j) in the j free modes have no common
  zero off the locus where the tail of [v^-3] I_1 vanishes. At j = 2, 3 the forms have only the
  trivial zero (up to the {c_6 = 0} locus at (5,7), x = 1/5). A uniform proof would need the
  R_i in closed form. The natural route: the part of R_i linear in the free modes comes from
  the mode-k moments of the tied configuration alone (I_i^((k)) at z^m + delta z^(j+1) + x
  delta^2 z, a series in u^j), so a triangular structure in the modes, in the style of Key Lemma
  4.5, may force the modes to vanish one by one; whether the nonlinear terms respect it is not
  known. Not attempted: the first unsupported inference for general j is exactly "the R_i have
  no nontrivial common zero".

Everything before Theorem 4.3 is proved above for every j; nothing here decides j >= 4.

## 9. Predictions and results

Before any computation: the next-order system would be an overdetermined polynomial system
closing by a Bezout-type certificate as at (3,4) (result: it closes by the residue rows plus one
source coefficient; no Bezout identity in a ratio of tied coefficients is needed, the analogue
of X is absent because the tie is fixed by c_4 = 0 at degree 0); the free parameters would be
tied-coefficient ratios (result: they are the lower modes c_(3j), .., c_(2j+2), c_(2j), and the
tied coefficients are fixed at degree 0); the count would be overdetermined by two (result:
2j+2 constraints on j modes, i.e. by j+2, of which only the residue rows and [v^-3] I_1 are
needed). Not predicted: Lemma 2.1 (the exploration first carried the positive powers with the
degree bounds 3m-4-3i and found the top coefficients killed one by one by the cascade at
v = infinity, as in the Sonnet transcript's steps 9-20; the Key Lemma kills them all at once);
the rank drop at degree 2j+1 (the constant translation; predicted "linear pivot", found rank 1,
explained, then normalized d_(0,0) = 0); (5,7) at x = 2/5 gives an irreducible pair of
quadratic forms while x = 1/5 gives forms with c_6 factors and a surviving locus. Sonnet stall
control: matched exactly (P0). Every prediction P0-P7 of the checker header matched in the run.

## 10. Controls

- Abhyankar (1,0), C = x^2 y (y+1)^3, D = x y (y+1): J(C,D) = C (P7). The only power step is
  Lemma 4.4 inside Key Lemma 4.5 (Lemma 2.1 and Theorem 6.2), which uses gcd(m,n) = 1 visibly,
  and it is applied to F_inf and F_loc, objects that exist only through the rows with their
  right-hand sides from J = -kappa(r+w) and the top r-row F_m = M^m. The control never
  reaches the shifted chart.
- Jacobian-zero composition (kappa = 0): the degree-0 row [v^-5] I_2 = kappa/5 forces delta =
  0 (P7), so no tied configuration exists and Theorem 4.3 asserts nothing; the residue rows
  alone (kappa absent) are satisfied by c = 0, as they must be, since the contradiction lives
  in the source coefficient kappa/3 (Lemma 3.3).
- Completion control f + alpha w, max's finite-row family, the (32,48) near-Keller control,
  the extreme-row control, the automorphisms P = x + y^n, Q = y + P^k: all excluded before the
  residual system as in sec. 10 of the reviewed note; nothing here changes their status.
- Cascade certificates (Sonnet, generic mode at (5,7), (7,10)): used only as the control P0 on
  the leading row; their systems are looser (T_0 free), their stall is at the same v^-5 row.

## 11. Checker

`check_h2ii_family_equality_endgame_opus.py`, SymPy only, 44 checks, 10 s. The moments are
computed from the definition (G = [S]_+ as a polynomial in s with every mode, F_s F^(-i/m) as a
u-series, coefficient of s^-1) for symbolic Laurent coefficients; the rows and the descent
condition are imposed as stated in section 1; the elimination is a sequence of exact linear
pivots over Q[sqrt 3, delta, 1/delta] (relations s3^2 = 3, delta * delta^-1 = 1 reduced by
division, no Groebner basis); the decision uses sympy resultants and univariate gcds. P0-P7 as
in the header; predictions written before the run; every result matched.

Upstream: h2ii-general-m-endgame-opus-20260914.md (reviewed) secs 1-6, 10;
finite-moment-coordinates-all-m.md sec. 2; s-coordinate-reduction.md secs 1-3, 6;
m3-weighted-collapse-and-pole-endgame.md sec. 5 (reproduced, not used);
controller-uniform/cascade/cascade-howto.md (control only). No claim on r-collapse, H2(i),
B>20 or JC2; the (5,7) and (7,10) results are conditional on r-collapse and are fixed-(m,n)
exact computations.
