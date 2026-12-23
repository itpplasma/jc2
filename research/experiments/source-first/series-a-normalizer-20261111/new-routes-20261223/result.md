# Conjecture C: it fails in characteristic p, the circle of Conjecture E is touched at kappa = 1/2, and (U2) holds on the whole 2-adic disc |kappa|_2 <= 1 for d <= 5

2026-12-23. Author-only, no independent review. Read base `bf1d9ff72`.

**Result.** No candidate proves Conjecture C for all d. Three findings constrain any proof.

1. C fails over the algebraic closures of F_7, F_29, F_83, F_541 and F_1493 (d = 2, 3, 4, 5, 5). A
   proof has to use an absolute value, archimedean or 2-adic (Lemma 1).
2. Write Keller solutions in the chart eps = 1/U'(0), where they stay finite. In this chart the
   Keller set of every degree d (degrees <= d allowed) contains a point over kappa = 1/2: the
   degree-1 solution with U'(0) = infinity (Lemma 2). The circle |kappa - 1/4| = 1/4 of Conjecture
   E is therefore touched in every degree, and a crossing argument has to control this point.
3. For d = 3, 5, statement (U2) holds on all solutions at every tested kappa with |kappa|_2 <= 1 (22
   values). This includes a primitive cube root of unity kappa = omega, where the char-2 obstruction
   (Theorem A) fails (Lemma 3).
   (U2) fails at some kappa with |kappa|_2 = 2. All 28 Keller points of odd degree <= 5 have
   |kappa|_2 > 1. A proof of (U2) therefore has to hold on the 2-adic disc |kappa|_2 <= 1. It cannot
   rest on Theorem A alone.

**BEFORE/AFTER.** The surviving class of series-A sources is unchanged. Series A stays open for
n >= 9 ([degree-eight](../degree-eight/result.md)). C stays exact for d <= 7 and numerical for d <= 10.
Nothing here uses N_d = 1, which is false at d = 7 ([n7-zero-count](../all-n-structure/n7-zero-count.md)).

## Setting

The kappa family is

    (1)  K^2 - K - r = kappa U (rU - r)',   U(0) = K(0) = 1,   deg U = deg K = d,

and (III) is kappa = 2/3. Write alpha = 2/kappa, so that (III) is alpha = 3. Put g1 = U'(0) - K'(0).
A solution is Keller if g1 = 0. The coefficient of r in (1) gives K'(0) = 1 + 2 kappa U'(0), so

    (2)  Keller  <=>  U'(0) = K'(0) = c := 1/(1 - 2 kappa).

Conjecture C: (1) at kappa = 2/3 has no solution with U'(0) = -3. v_2 is the 2-adic valuation with
v_2(2) = 1. Theorem A of the [2-adic note](../all-n-algebraic/attempt.md): (III) has no polynomial
solution in characteristic 2. (U2): for odd d, U has a unique zero rho_1 of smallest 2-adic absolute value. Together with
|rho_1|_2 < 1 it gives |U'(0)|_2 = 1/|rho_1|_2 > 1, so U'(0) != -3.

## Candidates

| # | route | closest earlier idea | first unproved implication | falsifier run | outcome |
|---|---|---|---|---|---|
| 1 | algebra valid in every large characteristic: identities with bounded denominators, certificates uniform in d, Wronski or Schubert counts, irreducibility modulo a fixed prime | [structure](../all-n-structure/attempt.md) sections 2-4, [Wronski](../all-n-wronski/attempt.md) | C holds over every algebraically closed field of characteristic != 2, 3 | Keller system over GF(p), 5 <= p <= 1600, d <= 5 | REFUTED, Lemma 1 |
| 2 | closed form for the norm of g1 over all solutions | `../higher-n/structure_g_norm.py` | the norm is an explicit product of small primes | existing eliminants | REFUTED: the norms contain the primes 5737 (d = 3) and 503818960624080989 (d = 4), `../higher-n/structure_g_exact.log` |
| 3 | 3-adic analogue of the 2-adic route | 2-adic note section 2 | v_3(g1) is bounded above uniformly in d | reduction mod 3, existing 3-adic slopes | REFUTED: mod 3, (III) reads U (rU - r)' = 0 and leaves K free. v_3(g1) = 3 on two solutions with d = 5 (`../higher-n/structure_g_exact.log`) |
| 4 | minimum principle for Re Q_kappa, Q_kappa = K'(0)^2 - 2 kappa U'(0)^2 | [Conjecture D](../conjecture-d/attempt.md) (P3) | Re Q_kappa is harmonic without poles on a kappa-domain around 2/3 and positive on its boundary | eliminant at d = 2 | REFUTED: (48 kappa^2 - 25 kappa) U'(0)^2 + 48 kappa U'(0) + 12 = 0 has a root U'(0) -> infinity at kappa = 25/48, between 1/2 and 2/3, where Q_kappa has a pole. Re Q_kappa < 0 at kappa = 11/20, d = 6 (`../conjecture-d/kappa_check.log`) |
| 5 | Riccati or Abel linearization | Wronski note, tests QR3 and HS | (1) maps to a fixed linear ODE whose polynomial solutions are the solutions | existing tests | AUTOMATIC: with Phi = rU, (III) is the Abel equation Phi (Phi' - 1) = (3/2) r (K^2 - K - r). Its forcing contains the unknown K. Fixed Riccati equations and linear systems within the tested degree bounds are refuted by QR3 and HS, recursions from lower degrees by the Galois groups (structure note, Corollary 2) |
| 6 | fixed Schwarzian or monodromy of psi = (K - tau)/U = z/u, r = tau^2 - tau (u, z of [geometric note](../all-n-geometric/attempt.md) Theorem 3) | structure note section 4, test (A) | the Schwarzian of psi does not depend on the solution | test (A) on the plane spanned by u, z | REFUTED: a fixed Schwarzian fixes the critical points of psi, which test (A) excludes |
| 7 | continuity in kappa across the circle of Conjecture E | [Keller locus](../kappa-keller-locus/result.md) | a deformation along which Keller points move, with no Keller point on the circle | Keller system in the chart eps = 1/U'(0), d <= 5 | PARKED: kappa = 1/2 carries a Keller point in every degree (Lemma 2). For fixed d the Keller points are isolated, and no deformation parameter is known |
| 8 | 2-adic region of (U2) in kappa | 2-adic note section 7a, n7-zero-count | (U2) for all kappa with \|kappa\|_2 <= 1 | (U2) on all solutions, 22 values of kappa, d = 3, 5 | SURVIVES, see the 2-adic region below |
| 9 | gluing recursion A = 2x + A^2/2 as a degeneration | 2-adic note section 6, structure note sections 3, 5 | degree-d solutions split into blocks at separated scales | the kappa data below | merged into 8. For v_2(kappa) >= 0 and d = 3, 5 the innermost zero of U is the zero of the degree-1 solution of the same kappa, and the other zero radii do not depend on kappa. At d = 7, kappa = 2/3, a 48-element orbit has its innermost zero at v_2(r) = 7/6 instead of 1, so the split is not exact there |

## Lemma 1 (C in characteristic p)

Over F_p the following polynomials satisfy (III) identically, with U'(0) = K'(0) = -3 and nonzero
leading coefficients (`verify_char_p.py`, integer arithmetic).

| p | d | U | K |
|---|---|---|---|
| 7 | 2 | 1 - 3r + 5r^2 | 1 - 3r + 6r^2 |
| 29 | 3 | 1 - 3r + r^2 + 12r^3 | 1 - 3r + 5r^2 + 23r^3 |
| 83 | 4 | 1 - 3r + 65r^2 + 46r^3 + 79r^4 | 1 - 3r + 50r^2 + 77r^3 + 9r^4 |

Groebner bases (`char_p_keller.sage`) give Keller solutions of exact degree 5 over the algebraic
closures of F_541 and F_1493. There are none for the other primes 5 <= p <= 1600 at d <= 5, and none
for 5 <= p <= 400 at d = 6. At each of these primes some root g1 of the eliminant has positive p-adic
valuation. For d = 3, 4, 5 they divide the numerator of the norm of g1.

Consequence. Let S be a finite set of primes. An argument valid over every algebraically closed field
of characteristic outside S proves C at d = 3 only if 29 is in S, and at d = 5 only if 541 and 1493
are in S. A Wronski or Schubert model may still describe the solutions. C cannot follow from such a
model by an argument of this kind. The 2-adic route is not affected, because characteristic 2 has no
solution of (III) at all (Theorem A).

## Lemma 2 (Keller chart)

For a Keller solution put c = U'(0), eps = 1/c = 1 - 2 kappa, rho = c r, Ut(rho) = U(rho/c),
Kt(rho) = K(rho/c). Since d/dr = c d/drho, (rU - r)' = (rho (Ut - 1))', r = eps rho and
2 kappa = 1 - eps, equation (1) becomes

    (3)  2 (Kt^2 - Kt) - 2 eps rho = (1 - eps) Ut ((rho Ut)' - 1),   Ut'(0) = Kt'(0) = 1.

kappa = 2/3 is eps = -1/3, kappa = 1/2 is eps = 0, and Conjecture E reads |eps - 1/2| < 1/2.
At eps = 0, (3) is the scale-free equation

    (4)  2 (K^2 - K) = U ((rU)' - 1).

U = K = 1 + r solves (4): (rU)' - 1 = 2r, and both sides equal 2r + 2r^2. So
(eps, Ut, Kt) = (0, 1 + rho, 1 + rho) solves (3) in every degree d >= 1. QED

Computed (`eps_chart.log`, `a0_check.log`, `eps_msolve_parse_d5.log`):

- (4) with U'(0) = 1 has no other solution for d <= 6 (radical of the ideal over Q).
- eps = 0 is a root of the eliminant of (3) in eps of multiplicity 2, 5, 10 for d = 2, 3, 4.
- All Keller points with d <= 5 have 0 <= Re eps <= 0.594 and |Im eps| <= 0.0134. eps = -1/3 is not
  among them. Through kappa = (1 - eps)/2 the extreme values agree with the independent computation of
  the Keller locus in the kappa chart.

So the Keller locus meets the circle of Conjecture E at eps = 0 in every degree, with multiplicity
above 1 for d = 2, 3, 4. The point has U'(0) = infinity, so no polynomial solution of (1) at
kappa = 1/2 is Keller, but a continuity argument has to control branches through U'(0) = infinity.

## Lemma 3 (characteristic-2 reduction for |kappa|_2 <= 1)

If U, K and kappa are 2-adically integral, (1) reduces to

    (5)  K^2 + K + r = lambda U (U_e - 1)

over a field k of characteristic 2, with lambda the residue of kappa and U_e the even part of U,
because (rU - r)' = sum over j >= 1 of (j+1) u_j r^j and j + 1 is odd exactly for even j.

(a) For lambda in {0, 1}, (5) has no solution with U(0) = K(0) = 1.
(b) For lambda not in F_2 and s = sqrt(lambda), U = 1 + r^2/(lambda + s), K = 1 + r + s r^2/(lambda + s)
solve (5).

*Proof.* (a) lambda = 0 is Theorem A. Let lambda = 1. Squares are even, U_e (U_e - 1) is even and
U_o (U_e - 1) is odd. With K_e = 1 + C, U_e = 1 + P, the even and odd parts of (5) are

    (6)  C^2 + C + P^2 + P = K_o^2,
    (7)  K_o + r = U_o P.

M = C + P is even with M(0) = 0, and (6) says M^2 + M = K_o^2. If M != 0 the left side has degree
2 deg M, divisible by 4, while a nonzero right side has degree 2 deg K_o = 2 mod 4. So M = 0 and K_o = 0.
Then (7) reads r = U_o P, but U_o P = O(r^3), since U_o = O(r) and P = O(r^2).
(b) Put c' = lambda + s, nonzero. Then U_o = 0 and U_e - 1 = r^2/c', so the right side of (5) is
lambda r^2/c' + lambda r^4/c'^2. With s^2 = lambda the left side is r^2 (1 + s/c') + lambda r^4/c'^2,
and 1 + s/c' = lambda/c' because c' + s = lambda. QED

Every rational kappa with |kappa|_2 <= 1 has residue 0 or 1. kappa = omega, a primitive cube root of
unity, has residue outside F_2 (checked in `kappa_omega_u2.log`, v_2(omega - 1) = 0).

## The 2-adic region of (U2)

All solutions of exact degree d of (1) at fixed kappa (msolve parametrization over Q), grouped into
Gal(Qbar_2/Q_2)-orbits. (U2) holds when every orbit has a simple innermost zero of U. Summary of
`summarize_u2.log`, `outer_radii.log`, `kappa_omega_u2.log`:

| v_2(kappa) | alpha = 2/kappa tested | d = 3 | d = 5 | innermost zero v_2(r) |
|---|---|---|---|---|
| 11, 6, 4, 2 | 1/1024, 3/32, 1/8, 1/2 | holds (alpha = 1/2 only) | holds | (1 + v_2(kappa))/2 |
| 1 (alpha odd) | 3, 1, 5, 7, -1, 11, 1/3, at d = 5 also 9, 13, 15, 19, -5, 5/3, 3/7 | holds | holds | 1 |
| 0 | 2, 6, 6/5 (d = 5), kappa = omega | holds | holds | 1/2 |
| -1 | 4, 12, 20, 28 | holds | fails at 12, 28 | - |
| -2, -3 | 8, 16 | fails | fails | - |

For every row with v_2(kappa) >= 0 the zero radii of U other than the innermost one are the same as at
kappa = 2/3: (-1/2, 2) at d = 3, and (-1/4, 2), (-1/2, 2) on 16, (-5, 4) on 4, (-9, 4) on 8 solutions at
d = 5. The innermost radius (1 + v_2(kappa))/2 is that of the degree-1 solution, whose U'(0) solves
(4 kappa^2 - 2 kappa) U'(0)^2 + 4 kappa U'(0) + 1 = 0. On every orbit the residual of (1) vanishes to the
working precision of 1500 or 3000 2-adic digits. A control with kappa perturbed by the factor 1 + 2^20
gives residual valuation 22.

Keller side (`keller_alpha_2adic.log`, `eps_msolve_parse_d5.log`, v_2(kappa) = v_2(1 - eps) - 1):

| d | new Keller points | v_2(kappa) |
|---|---|---|
| 2 | 1 | 2 |
| 3 | 3 | -1, -2 |
| 4 | 8 | 2, 0, -6 |
| 5 | 25 | -1, -2, -9/2 |

**Statement E_2** (2-adic analogue of Conjecture E). For odd d every Keller point of (1) has |kappa|_2 > 1.

E_2 implies C, since |2/3|_2 = 1/2. It holds for d = 3, 5. It follows from (U2) together with
|rho_1|_2 < 1, both for all |kappa|_2 <= 1: a Keller point with |kappa|_2 <= 1 has |1 - 2 kappa|_2 = 1,
hence |U'(0)|_2 = 1 by (2), while (U2) gives |U'(0)|_2 = 1/|rho_1|_2 > 1. Even degrees have Keller
points with |kappa|_2 <= 1 (table), as expected since (U2) concerns odd d.

The data constrain a proof of (U2) in three ways.

- Its hypothesis can be |kappa|_2 <= 1, and it has to break somewhere on |kappa|_2 = 2.
- At kappa = omega the char-2 reduction has solutions (Lemma 3b), yet (U2) and |rho_1|_2 < 1 hold.
  Theorem A therefore cannot be the only input. Proposition D of the 2-adic note derives
  |rho_1|_2 < 1 from Theorem A, and its proof extends to |kappa|_2 < 1 only.
- For d <= 5 and v_2(kappa) >= 0 the outer zero radii do not depend on kappa. If this persists for
  odd d, (U2) on |kappa|_2 <= 1 says that the outer zeros all lie in |r|_2 > |rho_1|_2.

## Surviving candidates, ranked

1. **Route 8, (U2) on |kappa|_2 <= 1.** First open step: (U2) at kappa = 2/3 for odd d >= 9, by an
   argument valid for all |kappa|_2 <= 1 that does not rest on Lemma 3a alone. Next test, beyond the
   two-minute budget here. It runs msolve over Q at d = 7 with 264 solutions per kappa, and the
   kappa = 2/3 run needed a cluster job:

       NPREC=1500 sage alpha_u2.sage 7 1 5 2 1/8
       python3 eps_msolve.py 7 > eps7.ms && msolve -P 1 -t 28 -f eps7.ms -o eps7.out && sage eps_msolve_parse.sage eps7.out

   The first tests (U2) and the kappa-independence of the outer radii at d = 7. The second tests E_2 at
   d = 7.
2. **Route 7, continuity in kappa.** Parked. Reopening needs a deformation parameter in which Keller
   points move, and control of the branches through eps = 0 (Lemma 2).

## Open

- C for d >= 8. (U2) at kappa = 2/3 for odd d >= 9, and on |kappa|_2 <= 1 for odd d >= 7. E_2 for
  odd d >= 7.
- Uniqueness of the solution 1 + r of (4) for all d (computed for d <= 6).
- Whether the set of characteristics in which C fails is infinite (one or two new primes per degree
  for d <= 5).

## Files

| file | content |
|---|---|
| `char_p_keller.sage`, `.log` | Keller solutions of (III) over GF(p), 5 <= p <= 1600, d <= 5, and p <= 400, d = 6 |
| `char_p_points.sage`, `.log`, `verify_char_p.py`, `.log` | explicit points of Lemma 1, independent check |
| `eps_chart.sage`, `.log` | (4) and the eps eliminant of (3) for d <= 4 |
| `a0_check.sage`, `.log` | (4) has only U = K = 1 + r for d <= 6 |
| `eps_msolve.py`, `eps_msolve_parse.sage`, `eps_msolve_parse_d5.log` | Keller points at d = 5 via msolve |
| `keller_alpha_2adic.sage`, `.log` | 2-adic valuations of Keller eps and kappa, d <= 4 |
| `alpha_u2.sage`, `.log`, `summarize_u2.py`, `.log`, `outer_radii.py`, `.log` | (U2) in the kappa family, d = 3, 5 |
| `kappa_omega_u2.sage`, `.log` | (U2) at kappa = omega and the char-2 example of Lemma 3b |

Each run takes under two minutes except `a0_check.sage` at d = 6 (70 s). The msolve parametrizations
are rational reconstructions without a final proof. Lemma 1 rests on exact finite-field arithmetic.
