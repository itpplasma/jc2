# Series A, all n: a 2-adic attack. Partial results and the exact point where it stops

2026-11-11. Author-only; no independent review. Checks: `verify_identities.py`
(sympy, output `verify_identities.log`), `reduced_equation_f2.py` (brute force over
F_2, output `reduced_equation_f2.log`), `trop2.sage` (output `trop2.log`).

## Verdict

No proof for all n, and no solution. What is proved, for every n >= 1:

1. **The system has no solution in characteristic 2**, for a one-line reason: the
   eliminated equation (III) becomes the Artin-Schreier equation `K^2 + K = r`, which
   has no polynomial solution. So the obstruction is 2-adic, and a solution over a
   number field must have coefficients that are not integral at 2 (Theorem A).
2. **Theorem B.** In any solution, `max_i |b_i|_2 > sqrt 2` (b_i the coefficients of
   beta, `|2|_2 = 1/2`). The polynomial `K = U - r beta^2` is congruent to 1 on the
   2-adic disc `|r| < rho_G`, where `rho_G` is the radius at which the Gauss norm of
   `r beta^2` equals 2, and `rho_G < 1`.
3. **Theorem C.** The 2-adic Newton polygon of U equals that of `1 + r beta^2`. In
   particular U has an odd number `1 + 2i >= 3` of zeros of minimal 2-adic absolute
   value.
4. The same method applied to (III) alone (g = U - K arbitrary) gives much less
   (Proposition D), as it must, since (III) alone has solutions.

Where it stops. Theorems B and C come from the reduction modulo 2 at one well-chosen
radius ("first order"). At first order the reduced equations are consistent (two
families (S1), (S2), section 4; an explicit consistent example for (III) alone with
`U'(0)` a 2-adic unit, section 5). A contradiction needs the next 2-adic orders, and
their structure is recursive (section 6); I did not close this recursion.

What would finish the proof (section 6). The exact data of the parallel computation
show, for every polynomial solution of (III) of exact degree d <= 5:

    |U'(0)|_2 = 2 for d odd,   |U'(0)|_2 = 2^(-1/2) for d even,

and for odd d a single zero of U of minimal absolute value (at `|r|_2 = 1/2`). The
Keller system needs `U'(0) = -3`, a 2-adic unit, and (Theorem C) at least three
minimal zeros. So each of the following 2-adic statements about (III) alone implies
that the system has no solution for all n; each sharpens "Conjecture C" (no solution
of (III) has U'(0) = -3) of the geometric note:

- (U1) for odd d, U'(0) is not a 2-adic unit;
- (U2) for odd d, U has a unique zero of minimal 2-adic absolute value;
- (U3, interlacing) for 1 <= j <= d: `|k_j| < |u_j|` if j = d mod 2 and
  `|k_j| > |u_j|` otherwise (k_j, u_j the coefficients of K, U). This holds in all
  data with d <= 5 and is a theorem for j = d and j = d-1 (Lemma 6.1). At j = 1 and
  d odd it gives (U1).

Notation. `theta = r d/dr`, `L = 1 - 2 theta`. `C_2` is the completion of an algebraic
closure of Q_2, `|.|` its absolute value with `|2| = 1/2`, `m` the maximal ideal of
its valuation ring, with residue field `k` (an algebraic closure of F_2). For
`f = sum f_j r^j` and `rho > 0`, `||f||_rho = max_j |f_j| rho^j` (Gauss norm). U, K
have coefficients u_j, k_j; `g = U - K`.

A complex solution of a system of polynomial equations with rational coefficients
gives one over an algebraic closure of Q, which embeds into C_2. So it suffices to
exclude solutions over C_2.

## 1. Exact forms of the equation (checked: `verify_identities.py`)

(III) is `3 (K^2 - K - r) = 2 U (r U - r)'`, `U(0) = K(0) = 1`. With `g = U - K`:

    (IIIg)  K * LK - K - 3 r = 2 (2 + theta)(K g) - 2 g + (2 + theta)(g^2),
    and if g = r beta^2:   (2 + theta)(g^2) = 4 r^2 beta^3 (r beta)'.

Coefficient of r^m, for all m >= 0 (`[.]_m` = coefficient of r^m):

    (E_m)   3 [K^2]_m - 3 k_m - 3 [m = 1] = (m + 2) [U^2]_m - 2 u_m.

Artin-Schreier form, with `k1 = K - 1`, `Y = U - 1`, for arbitrary g:

    (AS)    k1 + k1^2 = r + (2/3) (1 + Y) (1 + theta) Y.

Parity split, for arbitrary g. Let K_e, K_o, U_e, U_o be the even and odd parts in r,
`C = K_e - 1`, `P = U_e - 1`, `B1 = (r U_o)'/2 = sum_{j odd} ((j+1)/2) u_j r^j`:

    (O)   3 (K_o - r) + 6 C K_o = 4 B1 + 2 (2 + theta)(P U_o),
    (E)   3 K_e C + 3 K_o^2    = 2 U_e (1 + theta) P + 4 U_o B1.

The point of this form: `2 + theta` on odd series and `1 + theta` on even series
multiply each coefficient by an odd integer, so they preserve every 2-adic Gauss norm
coefficient by coefficient.

## 2. Characteristic 2

**Theorem A.** Over a field of characteristic 2 the equation (III) has no polynomial
solution (K, U), and the system (I), (II) has none.

*Proof.* (III) reads `K^2 + K + r = 0`. If deg K = a >= 1 the left side has degree
2a >= 2; if K is constant it has degree 1. For (I), (II) directly: (II) gives
`U = 1 + r V`, then (I) gives `Z + r Z^2 = 1` for `Z = V + beta^2`, impossible for the
same reason. QED

Consequence: if a solution over a number field had all coefficients of U and K
integral at a place above 2, its reduction would solve (III) in characteristic 2. The
work is to control non-integral solutions.

## 3. Gauss norms: the facts used

(F1) `||f h||_rho = ||f||_rho ||h||_rho`.
(F2) For integers a, b: `||(a + b theta) f||_rho <= ||f||_rho`, with equality if
`a + b j` is odd whenever `f_j != 0`. In particular `||L f|| = ||f||`, `||f'|| <= ||f||/rho`.
(F3) The number of zeros of f in `|r| <= rho` is the largest j with
`|f_j| rho^j = ||f||_rho`.
(F4) `rho -> ||f||_rho` is continuous and locally of the form `c rho^j`, j an integer.
(F5) If `|lambda| = rho` and `||f||_rho <= 1`, then `f(lambda t)` has integral
coefficients; reduction modulo m is a ring homomorphism to `k[t]`, and
`theta = t d/dt` commutes with it.

## 4. The Keller system: Theorems B and C

Let (U, V, beta) be a solution over C_2, `n = deg beta`, `K = U - g`, `g = r beta^2`.
Put `B(rho) = ||beta||_rho`, `G(rho) = ||g||_rho = rho B(rho)^2`,
`kappa(rho) = ||K||_rho >= 1`. G is continuous and strictly increasing from 0 to
infinity; let `rho_B`, `rho_G` be the radii with `G = 1`, `G = 2`.

**Proposition 1 (trichotomy).** For every rho > 0 at least one of the following holds:
(a) kappa = 1 and rho <= 1; (b) kappa^2 = rho; (c) kappa <= G/2.

*Proof.* In (IIIg) the three terms on the left have norms kappa^2 (by F1, F2), kappa,
rho, and the right side has norm at most `max(kappa G/2, G/2, G^2/4)` (F2 and
`||4 r^2 beta^3 (r beta)'|| <= G^2/4`). If kappa > 1 and kappa^2 != rho, the left side
has norm `max(kappa^2, rho) >= kappa^2`, so `kappa^2 <= max(kappa G/2, G^2/4)`, which
is (c). If kappa = 1 and rho > 1, the left side has norm rho, so
`rho <= max(G/2, G^2/4)`, hence G > 2 = 2 kappa, which is (c). QED

**Proposition 2.** `kappa(rho) = 1` for all `rho <= rho_G`, and `rho_G <= 1`.

*Proof.* For rho < rho_G, (c) fails because `kappa >= 1 > G/2`. If kappa > 1 somewhere
below rho_G, then kappa > 1 on an interval on which (b) must hold, so
`kappa = rho^(1/2)` on an interval, contradicting (F4). So kappa = 1 on `[0, rho_G]`,
and then (a) holds for all rho < rho_G, which gives rho_G <= 1. QED

**Proposition 3 (reduction at rho_G).** Choose lambda, mu in C_2 with
`|lambda| = rho_G`, `2 lambda mu^2 = 1`, and put `bh(t) = beta(lambda t)/mu`,
`Kt(t) = K(lambda t)`. Both have Gauss norm 1; let `b`, `Kb` in `k[t]` be their
reductions (`b != 0`, `b(0) = 0`, `Kb(0) = 1`) and `lb` the reduction of lambda
(`lb = 0` iff rho_G < 1). Writing `x_e` for the even part,

    (R)    Kb^2 + Kb + lb t = t b^2 (Kb_e + 1) + t^2 b^3 b_e.

*Proof.* In the variable t, `g = t bh^2 / 2` and `(2 + theta)(g^2) = t^2 bh^3 (t bh)'`,
so (IIIg) is `Kt * L Kt - Kt - 3 lambda t = (2 + theta)(Kt t bh^2) - t bh^2 + t^2 bh^3 (t bh)'`
with all terms integral. Modulo m: `L = 1`, `2 + theta = theta`,
`theta(Kb t b^2) = t b^2 (t Kb)' = t b^2 Kb_e` (the derivative of a square vanishes
and `(t f)' = f_e` in characteristic 2), and `(t b)' = b_e`. QED

**Proposition 4 (solutions of (R)).** If `Kb, b` in `k[t]` and `lb` in k satisfy (R)
with `Kb(0) = 1`, `b(0) = 0`, `b != 0`, then `lb = 0` and either

- (S1) b is odd and `Kb = 1`, or
- (S2) `b = e + t e^3` with e even, `e != 0`, `e(0) = 0`, and `Kb = 1 + t^2 e^4`.

*Proof.* Squares are even. The even part of (R) is `Kb^2 + Kb_e = t^2 b^2 b_e^2`, so
`Kb_e = M^2` with `M = Kb + t b b_e`. The odd part is
`Kb_o + lb t = t b^2 (Kb_e + 1) + t^2 b^2 b_o b_e`. Put `tau = t^2`, `b_e = E(tau)`,
`b_o = t F(tau)`, `M_e = 1 + N(tau)` (so `N(0) = 0`, `E(0) = 0`). From
`M_e = Kb_e + t b_e b_o` and `M_o = Kb_o + t b_e^2` the two equations become

    M_o = t W,   W = E^2 (N + 1) + tau F^2 N + lb,
    N^2 + N = tau E F + tau W^2.

Suppose `N != 0`, of degree nu >= 1. The two terms `E^2 (N+1)` and `tau F^2 N` of W
have degrees of different parity, so `deg W = nu + max(2 deg E, 2 deg F + 1)` (at
least one of E, F is nonzero), and `tau W^2` has odd degree
`1 + 2 nu + 2 max(2 deg E, 2 deg F + 1)`, larger than `deg(tau E F)` and larger than
`2 nu = deg(N^2 + N)`. Contradiction. So `N = 0`, and then `E F = (E^2 + lb)^2`. At
`tau = 0` this gives `lb = 0`, hence `E = 0` or `F = E^3`, and
`Kb = M + t b b_e = 1 + t^2 E F`. QED

`reduced_equation_f2.py` confirms this by enumeration over F_2 for deg b <= 7,
deg Kb <= 15: 16 solutions, 15 of type (S1), one of type (S2)
(`b = t^2 + t^7`, `Kb = 1 + t^10`), none with `lb = 1`.

**Theorem B.** In every solution over C_2: `rho_G < 1`, that is
`max_i |b_i|^2 > 2`; `||K - 1||_rho < 1` for `rho < rho_G`; and the reduction of beta
at radius rho_G is of type (S1) or (S2). Type (S2) needs `n >= 7`.

*Proof.* Propositions 2, 3, 4: `lb = 0` means `|lambda| < 1`, and
`G(1) = max_i |b_i|^2 > G(rho_G) = 2`. For rho < rho_G every `|k_j| rho^j` with
j >= 1 is `< |k_j| rho_G^j <= 1`. In (S2), `deg b = 1 + 3 deg e >= 7`. QED

**Theorem C.** `||U||_rho = max(1, G(rho)) = ||1 + r beta^2||_rho` for all rho > 0.
Hence U and `1 + r beta^2` have the same Newton polygon: U has no zero in
`|r| < rho_B` and exactly `1 + 2 i_0` zeros on `|r| = rho_B`, where `i_0 >= 1` is the
largest index with `|b_i| rho_B^i = B(rho_B)`; and for every `rho >= rho_B` the
number of zeros of U in `|r| <= rho` is odd.

*Proof.* `U = K + g`. Where `G < 2`, kappa = 1 (Proposition 2), so `||U|| = max(1, G)`
when `G != 1`. Where `G >= 2`: in cases (a), (c) of Proposition 1, `kappa < G`, so
`||U|| = G`. The radii at which only (b) holds contain no interval (F4), and both
sides are continuous. The zero counts follow from (F3): the largest dominant index
of `r beta^2` at radius rho is `1 + 2 i(rho)`. QED

Remarks.

- n = 1 by hand, without 2-adics: (E_6) gives `3 k_3^2 = 8 u_3^2`, (E_5) gives
  `k_2 (3 k_3 - 7 u_3) = 0` (because `u_2 = k_2`), hence `k_2 = 0`, while (E_1), (E_2)
  force `k_2 = -3`.
- n = 2: the 2-adic tropical curves of the five conditions `u_6 = ... = u_10 = 0` in
  the plane `(v(b_1), v(b_2))` have, among all transversal pairwise intersection
  points, the single common point `(-1/2, -1/2)` (`trop2.log`), which is the case
  `rho_G = 1` excluded by Theorem B. This is consistent with the known result; it is
  not a proof, since overlapping segments of the curves are not examined.
- At radii beyond rho_G with `G^2 > 4 rho`, the first-order reduction of (IIIg) is
  `K = 2 r beta beta_e` modulo terms of norm `< G/2` (beta_e the even part of beta),
  and this is consistent; so the first order gives nothing further there.

## 5. Equation (III) alone, first order

Now g is arbitrary. Let `rho_1` be the smallest absolute value of a zero of U.

**Proposition D.** For every polynomial solution of (III) over C_2: `rho_1 < 1`, and
`||K - 1||_rho < 1` for all `rho <= rho_1`. In particular U is not integral.

*Proof.* For `rho <= min(rho_1, 1)`: `||U|| = 1`, so `||(rU - r)'|| <= 1` and
`||K^2 - K - r|| <= 1/2`. If kappa > 1 the left side has norm kappa^2 > 1. So
kappa = 1 and the reduction of K satisfies `Kb^2 + Kb + lb t = 0`; this forces
`lb = 0` (so `rho_1 < 1`: otherwise take rho = 1) and `Kb = 1`. QED

First order cannot give more. At a radius where `||K|| = 1`, `||U|| = 2` and U is
dominated by odd powers, the reduction of (III) is

    Kb^2 + Kb + lb t = Ub (Pb + Ub_1),

with Ub the reduction of `2 U_o`, Pb the reduction of `U_e - 1`, and `Ub_1` the part
of Ub with exponents congruent to 1 modulo 4. This has the solution

    lb = 1,  Kb = 1 + t + t^2 + t^4 + t^10,  Ub = t^3 + t^5 + t^15,  Pb = 0

(checked in `reduced_equation_f2.py`), in which the linear coefficient of U is
invisible, so `|U'(0)| = 1` is not excluded at this order. If instead Kb is not
constant and Ub has only exponents congruent to 1 modulo 4 or only exponents
congruent to 3 modulo 4, the reduced equation forces `lb != 0`, `Ub = lb t`,
`Kb = 1 + lb t`, that is `|U'(0)| = 2` and radius 1 (compare parities of degrees in
the even part, as in Proposition 4): this is the shape of all solutions of odd
degree d <= 5 in the data.

## 6. The data, and what remains to be proved

Source: `../higher-n/structure_g_padic.log` (exact parametrizations of all solutions
of (III) of exact degree d <= 5, computed by the parallel task with msolve; msolve
reconstructs rationals without a final proof, the log records an exact
re-substitution check). 2-adic valuations `v(u_j)`, `v(k_j)`, j = 1..d:

| d | solutions | v(u_1..u_d) | v(k_1..k_d) |
|---|---|---|---|
| 1 | 2 | -1 | 0 |
| 2 | 2 | 1/2, -1/2 | 0, 0 |
| 3 | 4 | -1, 2, 0 | 0, 1/2, 3/2 |
| 4 | 8 | 1/2, -1/2, 7/4, 1 | 0, 0, 5/4, 3/2 |
| 4 | 2 | 1/2, -1, 1, -3/2 | 0, 1, 1/2, -1 |
| 5 | 16 | -1, 1, -1/2, 2, 1/2 | 0, 1/4, 1, 1, 3/2 |
| 5 | 8 | -1, 21/2, 18, 57/2, 35 | 0, 19/2, 37/2, 55/2, 36 |
| 5 | 4 | -1, 13/2, 10, 33/2, 19 | 0, 11/2, 21/2, 31/2, 20 |

(For d = 4, 5 the log lists valuations per coefficient with multiplicities; the rows
are matched by multiplicity. The statements about `u_1`, `k_1` and about the first
edge of the Newton polygon of U do not depend on the matching.)

Read off:

- `v(k_1) = 0` always; `v(u_1) = -1` for d odd, `1/2` for d even. So
  `g'(0) = u_1 - k_1` has valuation -1 or 0 and is never 0.
- d odd: the Newton polygon of U starts with an edge of length 1 and slope -1: one
  zero with `|r| = 1/2`, all others with `|r| > 1`. By Theorem C a Keller solution
  has at least three zeros on the first edge.
- interlacing (U3) holds in every row.
- The number of solutions of exact degree d is `2 Catalan(d-1)`, with generating
  function `A = 1 - sqrt(1 - 4x)`, which satisfies `A = 2x + A^2/2`. For d = 5 twelve
  of the 28 solutions are 2-adically extremely close to a solution of degree 1 (four
  zeros of U at `|r| = 2^5` or `2^9`). Both facts suggest that solutions of degree d
  are 2-adic gluings of solutions of lower degree at separated scales, which is the
  recursion a proof would have to control.

**Lemma 6.1 (top of the interlacing).** For every solution of (III) of degree d:
`|k_d| = |2(d+1)|^(1/2) |u_d| < |u_d|`, and if `u_(d-1) != 0` then
`|k_(d-1)| = |2(d+1)|^(-1/2) |u_(d-1)| > |u_(d-1)|`.

*Proof.* (E_2d): `3 k_d^2 = (2d+2) u_d^2`. (E_(2d-1)):
`3 k_(d-1) k_d = (2d+1) u_(d-1) u_d`; 3 and 2d+1 are units. QED

This settles (U1) for d = 1 and the analogous statement for d = 2. A downward
induction on j along (E_(d+j)) does not work as it stands: for d = 3, in (E_4)
`6 k_1 k_3 = 12 u_1 u_3 + 6 u_2^2 - 3 k_2^2` the terms `12 u_1 u_3` and `3 k_2^2`
both have absolute value 1/2 and cancel to absolute value `2^(-5/2)`.

How the Keller hypothesis enters at low order: (E_1) is `3 (k_1 - 1) = 4 u_1`, (E_2) is
`3 (k_2 - 2 u_2) = 4 u_1^2 - 3 k_1^2`. If `|u_1| <= 1` then `k_1 = 1 mod 4` and
`k_2 = 2 u_2 - 1 mod 4`: the solution starts like the Artin-Schreier series
`X = 1 + r + r^2 + r^4 + ...` of characteristic 2, and the polynomial K has to leave
this series at some index `2^j`. In the data it leaves at j = 0 (d odd, via
`4 u_1^2 = 3 k_1^2`, hence `|u_1| = 2`) or at j = 1 (d even, via `|u_2| >= sqrt 2`),
never later. For the Keller system `u_1 = k_1 = u_2 = k_2 = -3`, so it would have to
leave at `j >= 2`.

Added later (coordinating task): the exact parametrization for d = 7
(msolve over Q on the cluster, 264 solutions, the same number as the complete
homotopy computation in `../homotopy/`; log
`../higher-n/structure_g_exact_d7_cluster.log`) gives v(U'(0)) = -1 on 216
solutions and -7/6 on 48. So (U1) holds at d = 7, but the uniform value -1 for
odd d, and with it (U2) in the form "one zero of smallest absolute value at
|r| = 1/2", fails: the 2-adic picture at d = 7 has a second type of solution.

## 7. Is Conjecture C (no solution of (III) has g'(0) = 0) within reach?

By the 2-adic route: it is reduced to (U1), a statement on one valuation, with clean
evidence for d <= 5, a proof for d <= 2, and the equations in a form adapted to it
((O), (E): odd-multiplier operators). What is missing is a proof that the
Artin-Schreier tower above is cut at level 0 for odd d. First-order reduction cannot
do it (section 5). The most promising next steps, in order:

1. Prove (U3) or (U2) for odd d by induction along the Newton polygon of U, using
   (O) and (E) at each vertex; the invariant to carry is the parity of the dominant
   index of U together with the ratio `||K_o|| / ||U_o||`, which Lemma 6.1 fixes at
   infinity.
2. Make the gluing recursion `A = 2x + A^2/2` explicit 2-adically (which pairs of
   solutions glue, at which ratio of scales); then `U'(0)` is that of the block of
   smallest scale.
3. Extend the valuation table to d = 6, 7 (2-adic Newton iteration from the
   reductions instead of rational reconstruction) to test (U2), (U3) beyond d = 5.

Not used here, reported by the coordinating task and not checked by me: with a
scaling parameter the conditions are weighted homogeneous; the eliminated equation
is the one left open in Guccione-Guccione-Valqui, arXiv:1310.8249, section 3.4.

## 7a. Outside the unit disc: one parity, and a lower bound

Added by the coordinating task after the sections above. Independent review:
[`review-7a.md`](review-7a.md), verdict REPAIR with no invalid step; its
repairs are applied below, and the repaired text was not reviewed again.
Notation of (AS): `k1 = K - 1`, `Y = U - 1`, `W = (1 + theta) Y`, d = deg U;
`y, w, kappa1` are the Gauss norms of Y, W, k1 at radius rho. A dominant
index of f at radius rho is a j with `|f_j| rho^j = ||f||_rho`. For rho in
the value group `2^Q` choose lambda with `|lambda| = rho` and `c_f` with
`|c_f| = ||f||_rho`; the reduction fb of `f(lambda t)/c_f` is a nonzero
polynomial over k whose exponents are exactly the dominant indices of f, and
the reduction of a product is the product of the reductions (F1, F5).

**Proposition E.** Let (U, K) be a polynomial solution of (III) over C_2.
For every real rho > 1:

1. `kappa1^2 > rho`, y > 1, and `kappa1^2 = y w / 2`;
2. all dominant indices of Y have the parity of d;
3. if d is odd, `w <= y/2`, every even index j has
   `|y_j| rho^j < w`, and `kappa1 <= y/2`; if d is even, `w = y` and
   `kappa1 = y / sqrt 2`.

Consequently `||U - 1||_1 >= 2` for d odd and `>= sqrt 2` for d even, and
`||K - 1||_1 >= 1`.

*Proof.* Fix rho > 1.

(a) Part 1. The coefficient of r in (AS) is `k_1 - 1 = (4/3) u_1`. Suppose
`kappa1^2 <= rho`. Then `|k_1| rho <= kappa1 <= sqrt rho`, so `|k_1| < 1`,
`|k_1 - 1| = 1` and `|u_1| = 4`. Hence `y >= 4 rho`, `w >= |2 u_1| rho = 2 rho`,
and the right side of (AS) has norm `y w / 2 >= 4 rho^2`, while the left side
`k1^2 + k1 - r` has norm at most `max(kappa1^2, kappa1, rho) = rho`.
Contradiction. So `kappa1^2 > rho > 1`; then `kappa1^2` exceeds kappa1 and
rho, the left side has norm `kappa1^2`, and the right side has norm
`max(1, y) w / 2 <= max(1, y) y / 2`. This forces y > 1 and
`kappa1^2 = y w / 2`.

(b) Parts 2 and 3 for rho in `2^Q`. By (a) the reduction of the left side is
the square of the reduction of k1, a polynomial with even exponents only.
So `Yb Wb` has even exponents only. Split `Yb = Yb_e + Yb_o` by parity of
exponents. If `Yb_e != 0`, then w = y and `Wb = Yb_e` (the factor `1 + j` is
odd for even j and even for odd j), so `Yb_e^2 + Yb_o Yb_e` has no odd
exponent, hence `Yb_o = 0`. So at every such rho the dominant indices of Y
have one parity. At a radius where the largest dominant index jumps, the old
and the new index are both dominant (such a radius lies in `2^Q`), so the
parity is constant on rho > 1; for large rho the dominant index is d. For d
odd, `Yb = Yb_o`; split `Wb = Wb_o + Wb_e`; then `Yb_o Wb_e` has odd
exponents only, so `Wb_e = 0`: the norm of W is attained on odd indices
only, where `1 + j` is even. This gives `w <= y/2` and the strict inequality
for even j, and `kappa1^2 = y w / 2 <= y^2/4`. For d even, w = y and
`kappa1^2 = y^2 / 2`.

(c) Parts 2 and 3 for rho outside `2^Q`. There Y and W each have a single
dominant index (two dominant indices i < j would give
`rho^(j-i) = |f_i / f_j|` in `2^Q`), and it is the same at all radii of a
neighbourhood, which contains radii in `2^Q`; apply (b) there.

(d) With part 1: `y > 2 sqrt rho` for d odd and `y > sqrt(2 rho)` for d
even. The statements at radius 1 follow by continuity of Gauss norms. QED

Check against section 6: d = 1, 3, 5 have `max |u_j| = 2`; d = 2 and eight
solutions of d = 4 have `sqrt 2`, two solutions of d = 4 have `2^(3/2)`. The
largest dominant index for rho > 1 runs through 1, 3 (d = 3); 1, 3, 5 for 16
solutions of d = 5 and 1, 5 for the other 12; 2, 4 or 4 alone (d = 4). The
reviewer checked parts 1-3 exactly on all solutions of degree <= 5
(`review_7a_check.py`).

**Corollary.** Let d be odd. The number of zeros of U in the open unit disc,
counted with multiplicity, is odd: it is the smallest dominant index of Y at
radius 1 (as `||Y||_1 >= 2 > 1`), and no even index is dominant there (part 3
and continuity). If this number is 1, then `|U'(0)| = ||U - 1||_1 >= 2`, so
`U'(0)` is not a 2-adic unit. (That a single zero in the open unit disc
gives `|U'(0)| > 1` is elementary and needs neither (III) nor d odd;
Proposition E adds the parity of the count and the bound 2.)

So for odd d Conjecture C follows from: U has exactly one zero in the open
unit disc (a form of (U2)). By Theorem C a Keller solution has at least
three.

**What this does not give.** Proposition E uses radii above 1 only and does
not bound the number of zeros in the open unit disc. The reduction at radius
1 does not either: the example of section 5 has three. The radii between the
first zero circle and 1 are not analysed here. One identity for them: on the
open unit disc `k1 + k1^2 - r = (k1 - X)(1 + k1 + X)` with X the power
series solving `X + X^2 = r`, `X(0) = 0` (integer coefficients, odd exactly
at the powers of 2). If `||K - 1||_1 = 1`, the second factor has no zero
there, and so the index at which the reduction of k1 at radius 1 first
differs from `t + t^2 + t^4 + ...` equals the number of zeros of U plus the
number of zeros of W in the open unit disc (`W(0) = 0` counts). The
hypothesis fails for two solutions of degree 4, where `||K - 1||_1 = 2`.

## 7b. Valuations alone do not suffice (negative results)

Added by the coordinating task; computed, not reviewed. Scripts and logs in
[`tropical/`](tropical/).

1. *Tropical test of (III) in the coefficients of U and K.* Require that in
   every coefficient equation (E_m), m = 1..2d, the minimum of the 2-adic
   valuations of its terms is attained at least twice (all coefficients
   nonzero, valuations in [-40, 40]; `trop_uk.py`). With `v(u_1) = v(k_1) = 0`
   this has no solution for d = 3, 5, and has one for d = 7. With in addition
   `v(u_2) = v(k_2) = 0`, as for a Keller solution, it has none for
   d = 3, 5, 7, and has one for d = 9.
2. *Tropical test of the Keller system in the coefficients b_i of beta*
   (`trop_beta.py`): the conditions u_k(b, 1) = 0, 2n+2 <= k <= 4n+2, with the
   constraint of Theorem B (some `|b_i| > sqrt 2`), on every stratum of
   vanishing coefficients b_1..b_(n-1). No solution for n = 1, 2, 3; for
   n = 4 there are solutions on two strata, one of them unbounded.
3. *The leading parts in characteristic 2 are degenerate.* With lam = 0 (the
   weighted leading parts of `../higher-n/notes.md`, Lemma 1), every condition
   u_k(b, 0), 2n+2 <= k <= 4n+2, is divisible by 4 for all b. The reason is
   that in characteristic 2 the leading-part system has the solution
   U = 1 + r beta^2 for every beta. More precisely (proof by one Newton step,
   checked for n <= 5 in `top_mod8.py`):

       U = 1 + g + 4 (1 + g)(r beta)(r beta)'  mod 8,   g = r beta^2,

   so u_k(b, 0) = 4 [r^2 beta^3 (r beta)']_k mod 8 for the condition indices.
   For odd beta, (r beta)' vanishes mod 2 and the expansion continues at the
   next power of 2. So a characteristic-2 form of Proposition 2 of the
   higher-n note (only the trivial zero of the leading parts mod 2) fails
   for every n.

Since n = 4 (d = 9) is excluded by exact computation, the solutions found in
items 1 and 2 at d = 9 and n = 4 are not realised. Bookkeeping of
valuations, with or without Theorem B, therefore cannot prove the all-n
statement. A proof along this route has to use the leading coefficients
themselves (initial forms) and control the recursion of item 3.

## 8. Limits

- Section 7a was added later by the coordinating task; it was reviewed once
  (`review-7a.md`), and its statements were tested on degree <= 5 only.
- Theorems A, B, C and Proposition D are proved in the text; the computer checks
  cover the identities of section 1 and Proposition 4 in small degree only.
- Sections 6 and 7 rest on the parallel task's data for d <= 5; (U1)-(U3) are
  conjectures.
- No statement here excludes any n beyond n = 1, 2, 3, which are already known.
