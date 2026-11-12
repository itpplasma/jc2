# Conjecture D for equation (III): the margin is a first-order effect of the far zeros of U, and sqrt(3)/2 is one point of a family that degenerates at a single parameter value; not proved

2026-11-11. Written on top of commit `51d06110a`. Author-only: no independent
mathematical review; a fresh reader checked readability, the numbers against
the logs and the identities of sections 2-3, and its points are applied.
Scripts and logs: section 8.

Notation as in [`../all-n-structure/attempt.md`](../all-n-structure/attempt.md)
("the structure note"). A solution of exact degree d is a pair of polynomials
U, K of degree d with U(0) = K(0) = 1 and

    (III)   3 (K^2 - K - r) = 2 U (r U - r)'.

u_j, k_j are the coefficients of r^j in U, K; g1 = U'(0) - K'(0) = u_1 - k_1.
The class "+" or "-" of a solution is the sign of k_d/u_d. The degree-1
solutions are U = 1 - r/r1^0 with g1 = h, where h = +sqrt(3)/2,
r1^0 = 0.178633 in class "+" and h = -sqrt(3)/2, r1^0 = 2.488034 in class "-".

**Conjecture D** (structure note, section 6, where the smallest g1 of class "+"
was seen to decrease like sqrt(3)/2 + 0.68/d). Every solution with d >= 2 has
|g1| > sqrt(3)/2. It implies g1 != 0, which is Conjecture C of
[`../all-n-geometric/attempt.md`](../all-n-geometric/attempt.md) ("the
geometric note") and would settle series A for all n.

Throughout,

    Q := 4 g1^2 - 3,    margin := |g1| - sqrt(3)/2,

so Re Q > 0 implies D (|g1|^2 >= Re g1^2 > 3/4), and the "sector observation"
of the structure note is that arg Q is small for every solution.

Data: all 2 Catalan(d-1) solutions of exact degree d for d = 3, ..., 10, 13832
in total, computed by the homotopy-continuation solver of `../homotopy/`
(complete by count, residuals 1e-16, not certified). `load.py` reads them from
the directory `SOLDIR` (a session scratch directory; point it to a copy).

## Verdict

1. **Open.** Conjecture D is not proved for any infinite set of degrees. It
   holds for every computed solution (d <= 10), and for d <= 6 also on the
   solution sets recomputed here from msolve's rational parametrizations
   (`kappa_family.log`, kappa = 2/3), which are not certified either.
2. **Proved (elementary identities, symbolic checks in
   `verify_identities.log`).**
   - Q = k_1^2 - (4/3) u_1^2 = 2 u_2 - k_2 for every power-series solution.
     For a real solution, D says |k_1/u_1| > 2/sqrt(3).
   - At the top end the analogous ratios are fixed exactly:
     (k_d/u_d)^2 = 2(d+1)/3 and (k_(d-1)/u_(d-1))^2 = (2d/3)(1 + 1/(4d(d+1))).
     So for real solutions D is the bottom member of the family
     (k_j/u_j)^2 > 2(j+1)/3, j = 1, ..., d-1, whose top member is this
     identity.
   - Replace 2/3 by kappa: K^2 - K - r = kappa U (rU - r)'. Every solution
     satisfies 2 kappa g1^2 - 1 = (2 kappa - 1)(k_1^2 - 2 kappa u_1^2); the
     degree-1 solutions (kappa != 1/2) have g1 = +-(2 kappa)^(-1/2); at
     kappa = 1/2 every solution has g1 = -1.
   - An exact split Q = A + B (section 3) in which A is the first-order
     contribution of the zeros of U other than the smallest one.
3. **Mechanism (derived to first order, checked on all data).** When the
   zeros of U other than the smallest are far from the origin, the solution
   near r = 0 is the degree-1 solution of its class perturbed by these far
   zeros rho. To first order Q = lambda eps, where eps is the sum of 1/rho and
   lambda_+ = 3.116, lambda_- = 1.384 are fixed by the degree-1 solution. Both
   are positive, so to first order the sign of Re Q is the sign of Re eps. On
   all 13832 solutions Re A > 0 and |B| <= 0.44 Re A; at the extremal
   solutions (smallest margin in their class) |B| <= 0.007 Re A
   (`mechanism.log`, part 1). In every class and degree the solution with the
   smallest |Q| is the one with the largest |r2/r1| (r1, r2 the two zeros of U
   of smallest modulus; part 1b); at d = 10 its far zeros lie
   on a closed curve to the right of the origin at |r| between 0.31 d^2 and
   0.72 d^2 (class "+"), where |U| is about sqrt(|r|).
4. **Computed, new: the constant sqrt(3)/2 is not intrinsic.** By the identity
   in 2, the analogue |g1| > (2 kappa)^(-1/2) of D holds exactly when
   (2 kappa - 1) Q_kappa, Q_kappa = k_1^2 - 2 kappa u_1^2, points away from
   -1 enough. The computation (d <= 6, eleven values of kappa) shows that
   Q_kappa stays near the positive axis (Re Q_kappa > 0 at every tested kappa
   for d <= 5; two exceptions at d = 6), so the factor 2 kappa - 1 decides:
   the analogue of D holds at every tested kappa > 1/2 and fails at every
   tested kappa < 1/2, already for d = 2. D at kappa = 2/3 is thus the
   kappa > 1/2 side of the degenerate point kappa = 1/2.
5. **Large d, computed only.** For the extremal solutions d times the margin
   rises from 0.645 to 0.697 (class "+") and falls from 0.00247 to 0.00207
   (class "-") for d = 3..10. The first-order formula gives its limit as
   lambda mu/(4 sqrt(3)) with mu = lim d eps, but d eps is still drifting
   (1.50 to 1.57 and 0.0126 to 0.0104), so the limits are not determined.

**Effect on series A.** None. No case is newly excluded; the exclusion stays at
n <= 7.

![zeros and Q](conjecture_d.png)

*Figure.* (a) The zeros of U of the extremal solutions at d = 10: the far zeros
of class "-" (all but the smallest zero), divided by 149, fall on those of
class "+". (b) |Q| against the first-order prediction |lambda eps| for all 9724
solutions of degree 10; the line is |Q| = |lambda eps|.

## 1. What the conjecture compares

With p = sum 1/r_i over the zeros of U, g1 = -1 + p/3, and D says that p avoids
the closed disc of radius 3 sqrt(3)/2 around 3. The degree-1 solutions are on
its boundary: p = 1/r1^0 = 5.598 (class "+") and 0.402 (class "-"). Every
computed solution has one zero r1 of smallest modulus near r1^0, and its other
zeros rho ("far zeros") satisfy |rho/r1| >= 1.84 in class "+" and >= 5.57 in
class "-" (d <= 10, `mechanism.log`, part 1b). So p = 1/r1 + eps,
eps = sum 1/rho, and two things move p: eps itself and the shift of r1 that the
far zeros cause. Section 3 computes their sum to first order.

## 2. Identities

Write the equation of the kappa family as
K^2 - K - r = kappa U (rU - r)' (kappa = 2/3 is (III)), and note
[U (rU - r)']_m = sum over i + j = m, j >= 1, of (j+1) u_i u_j.

**(E1)** The coefficients of r and r^2 give k_1 = 1 + 2 kappa u_1 and
k_2 + k_1^2 = kappa (3 u_2 + 2 u_1^2). Hence, with
Q_kappa = k_1^2 - 2 kappa u_1^2 and g1 = u_1 - k_1 = (1 - 2 kappa) u_1 - 1,

    Q_kappa = 3 kappa u_2 - k_2,     2 kappa g1^2 - 1 = (2 kappa - 1) Q_kappa.

At kappa = 2/3: Q = 4 g1^2 - 3 = k_1^2 - (4/3) u_1^2 = 2 u_2 - k_2. At
kappa = 1/2: g1 = -1 for every solution, and Q_(1/2) = 1 + 2 u_1.

These identities hold for every power series U with K defined by the equation;
they use none of the information that U and K are polynomials. So no inequality
for Q can follow from finitely many low coefficients alone; it must come from
the truncation at degree d.

**(E2)** The coefficient of r^3 gives
k_3 + 2 k_1 k_2 = kappa (4 u_3 + 5 u_1 u_2), hence (k_1 != 0)

    Q_kappa = kappa (3 - 5 u_1/(2 k_1)) u_2 + (k_3 - 4 kappa u_3)/(2 k_1).

At kappa = 2/3, where k_1 = -3 - 4 g1, the factor is
2 - 5u_1/(3k_1) = (1 + 3 g1)/(3 + 4 g1).

**(E3)** Degree 1, kappa != 1/2: g1 = +-(2 kappa)^(-1/2) and Q_kappa = 0. The
class-"+" degree-1 solution has U'(0) = 1/(sqrt(2 kappa) - 2 kappa), which
tends to infinity as kappa -> 1/2; at kappa = 1/2 only the other one exists.

**(E4)** For exact degree d >= 2, the coefficients of r^(2d) and r^(2d-1) give
k_d^2 = kappa (d+1) u_d^2 and 2 k_d k_(d-1) = kappa (2d+1) u_d u_(d-1), so

    (k_(d-1)/u_(d-1))^2 = kappa d (1 + 1/(4 d (d+1)))   (if u_(d-1) != 0).

*Proofs:* direct comparison of coefficients; `verify_identities.py` checks
(E1)-(E3) for generic coefficients and (E4) for d = 2..9.

So for a real solution at kappa = 2/3, D is the case j = 1 of
"(k_j/u_j)^2 > 2(j+1)/3 for 1 <= j <= d-1", whose case j = d-1 is (E4) and
whose case j = d is an equality. On all 544 real solutions with d <= 10 every
case holds (`chain.log`; the smallest value of 3(k_j/u_j)^2/(2(j+1)) - 1 is
2.3e-3, attained at j = d-1). For non-real solutions the natural relaxation
Re((k_j/u_j)^2 3/(2(j+1)) - 1) > 0 fails at d = 10, j = 7 (six non-real
solutions of class "-"); since for them the case j = 1 is not D anyway, this
does not touch D. Whether the real family can be propagated from j = d-1 down
to j = 1 was not examined.

## 3. The mechanism: the degree-1 solution perturbed by far zeros

Write U = (1 - r/r1) V(r), V = product over the far zeros of (1 - r/rho) =
1 - eps r + e2 r^2 - ..., with e2 the second elementary symmetric function of
the 1/rho. Then u_1 = -1/r1 - eps and u_2 = eps/r1 + e2. Inserting this into
(E2) at kappa = 2/3 gives the exact split

    Q = A + B,   A = ((1 + 3 g1)/(3 + 4 g1)) eps/r1,
                 B = ((1 + 3 g1)/(3 + 4 g1)) e2 + (3 k_3 - 8 u_3)/(6 k_1).

**First order.** If the far zeros are large and K also has one small zero
and otherwise large ones, then e2, u_3 and k_3 are of second order in the far
zeros, g1 tends to h and r1 to r1^0. So

    Q = lambda eps + (second order),
    lambda = (1 + 3h)/((3 + 4h) r1^0) = 3.1160 (class "+"), 1.3840 (class "-").

Both values are positive. To first order, then, Re Q has the sign of Re eps,
the real part of the sum of the reciprocal far zeros. The shift of r1 is part
of this: at d = 10, 1/r1 - 1/r1^0 = +0.33 eps in class "+" and -1.6 eps in
class "-", so in class "-" p = 1/r1 + eps moves towards 0, away from the disc.
The margin of class "-" is about 340 times smaller than that of class "+"
because its far zeros are about 150 times farther out and
lambda_-/lambda_+ = 0.44.

This is a first-order expansion, not a proof: nothing proves that the
remainder B is smaller than A, or that Re eps > 0. The expansion is accurate
only when the far zeros are far; for the solutions whose second zero is close
to the first it is only qualitative (|Q/(lambda eps)| up to 1.95).

**Check on all data** (`mechanism.log`, parts 1 and 1b; d = 3..10, 13832
solutions):

| quantity | class + | class - |
|---|---|---|
| min Re A (d = 10) | 0.50 | 1.4e-3 |
| max \|B\|/Re A over the class | 0.06 (d = 3) to 0.44 (d = 10) | 0.04 to 0.35 |
| \|B\|/Re A at the extremal solution | 0.006 (d = 3) to 0.003 (d = 10) | 0.004 to 0.002 |
| min Re eps (d = 10) | 0.157 | 1.04e-3 |
| max \|arg eps\|/pi (d = 10) | 0.099 | 0.114 |
| max \|arg A\|/pi, max \|arg Q\|/pi (d = 10) | 0.102, 0.119 | 0.113, 0.113 |
| \|Q/(lambda eps)\| (d = 10) | 1.03 to 1.95 | 0.95 to 1.00 |

In every class and degree the largest |B|/Re A occurs at the solution with the
closest second zero (|r2/r1| = 1.84 in class "+", 5.57 in class "-", d = 10),
where Q is far from 0 (|Q| = 39.4 and 0.077). At the extremal solutions A
gives Q to better than 1 %. The sector observation is thus the statement that
arg eps is small. The zeros of U are not confined to the right half-plane
(|arg r_i| up to 0.785 pi at d = 10, `halfplane.log`), so Re eps > 0 is not a
zero-by-zero statement.

**Real solutions** (`signs.log`). For every real solution (d <= 10),
(-1)^j u_j > 0 for all j, and (-1)^j k_j has the sign of the class. For class
"-" this gives u_2 > 0 > k_2, hence Q = 2u_2 - k_2 > 0: D for real class "-"
solutions would follow from this sign pattern, which is unproved. For class "+"
the pattern does not decide the sign of 2u_2 - k_2.

## 4. The extremal solutions

`mechanism.log`, part 2 (extremal = smallest margin in its class):

| d | class +: margin | d times it | d eps | Q/(lambda eps) | class -: margin | d times it | d eps | Q/(lambda eps) | scale ratio |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0.2149 | 0.645 | 1.500 | 1.074 | 8.23e-4 | 0.00247 | 0.01260 | 0.982 | 120 |
| 6 | 0.1135 | 0.681 | 1.547 | 1.043 | 3.68e-4 | 0.00221 | 0.01114 | 0.993 | 138 |
| 8 | 0.0860 | 0.688 | 1.554 | 1.033 | 2.65e-4 | 0.00212 | 0.01066 | 0.995 | 145 |
| 10 | 0.0697 | 0.697 | 1.569 | 1.027 | 2.07e-4 | 0.00207 | 0.01041 | 0.996 | 149 |

The scale ratio is the ratio of the geometric means of the far zeros of the
two classes.

**Three zones.** (i) For |r| of order 1 the solution is the degree-1 solution:
r1 = 0.1741 to 0.1770 against r1^0 = 0.1786 (class "+"), 2.530 to 2.498
against 2.488 (class "-"). (ii) Farther out, U is close to U'(0) r times a
slowly decreasing factor V, and |U| exceeds sqrt(|r|); at r = r2/2 (half the
second zero) only by a factor 1.6 to 2.2 for d <= 10, so this zone is not yet
well developed. (iii) The far zeros lie on one closed curve that does not
surround the origin; at d = 10 it crosses the positive axis at the real far
zero (31.2 in class "+") and again near 75, and the moduli of the far zeros
lie between 0.31 d^2 and 0.72 d^2 (class "+") and between 46 d^2 and 108 d^2
(class "-"). On this curve |U| is about sqrt(|r|): between angularly
consecutive far zeros |U|/sqrt(|r|) lies in [0.59, 1.06] (class "+") and
[0.60, 1.09] (class "-") at d = 10, nearly the same in both classes
(part 3). At the zeros themselves K(rho)^2 - K(rho) = rho, so |K| is also about
sqrt(|r|) there.

**Why the two classes have the same far zeros up to scale.** Where |U| and
|K| are of order sqrt(|r|) and |r| is large, the terms -3K and the -1 inside
(rU - r)' are smaller by a factor of order |r|^(-1/2), and (III) reduces to

    3 (K^2 - r) = 2 U (r U)'.

This equation is invariant under r -> c r, U -> sqrt(c) U, K -> sqrt(c) K, and
under K -> -K, which exchanges the classes (k_d/u_d changes sign). So the far
zones of the two classes can be one solution of this equation at two scales,
which is what panel (a) of the figure shows (agreement to plotting accuracy
after division by 149). If the far zone were a fixed profile
U = sqrt(c) F(r/c) and joined zone (ii) only through U ~ U'(0) r = -r/r1, then
sqrt(c) F'(0)/c = -1/r1 would give c proportional to r1^2, and the ratio of
scales would be (r1^-/r1^+)^2 = 194. The observed ratio grows from 120 to 149
for d = 3..10; the data are compatible with a slow approach to 194 but do not
show it.

**Margin of order 1/d.** With the far zeros at |r| of order d^2, eps is of
order d/d^2, which gives a margin of order 1/d. The first-order formula gives
d times the margin -> lambda mu/(4 sqrt(3)) with mu = lim d eps. The data
(d eps = 1.50 to 1.57 and 0.0126 to 0.0104) do not fix mu. The limiting far
zone (the shape of the curve, mu, and how its scale grows with d) was not
derived.

## 5. Deformation of the constants

`kappa_family.py` computes all solutions of K^2 - K - r = kappa U (rU - r)' of
exact degree d <= 6 from msolve rational parametrizations, with every solution
checked against the equation (relative residual <= 1e-195). Here "relative
margin" is the minimum over the solutions of |g1| sqrt(2 kappa) - 1 (at
kappa = 2/3 this is margin/(sqrt(3)/2)). Summary of `kappa_family.log`:

| kappa | 1/4 | 2/5 | 9/20 | 1/2 | 11/20 | 3/5 | 2/3 | 3/4 | 1 | 3/2 | 3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| relative margin, d = 2 | -0.11 | -0.31 | -0.56 | 0 | 4.9e-4 | 9.3e-4 | 1.5e-3 | 2.1e-3 | 3.5e-3 | 5.5e-3 | 8.6e-3 |
| relative margin, d = 6 | -0.84 | -0.53 | -0.90 | 0 | 1.4e-4 | 2.7e-4 | 4.3e-4 | 6.0e-4 | 1.0e-3 | 1.6e-3 | 2.5e-3 |

The number of solutions is 2 Catalan(d-1) in every case except kappa = 1/4,
d = 3 (three, one is at infinity) and kappa = 1/2, d = 1 (one, by (E3)).

For every tested kappa > 1/2 the analogue of D holds for d = 2..6; for every
tested kappa < 1/2 it fails, at every d = 2..6. By (E1),
2 kappa |g1|^2 = |1 + (2 kappa - 1) Q_kappa|: on solutions with Q_kappa near the
positive axis the sign of 2 kappa - 1 decides whether |g1| exceeds the
degree-1 value, and what the computation adds is that Q_kappa does stay near
the positive axis. So sqrt(3)/2 = (2 kappa)^(-1/2) at kappa = 2/3 is not a
special constant; D is the kappa > 1/2 side of the degenerate point
kappa = 1/2, where every solution has g1 = -1.

Two further facts limit what a continuation argument in kappa can use.

- Re Q_kappa > 0 holds for all tested kappa and d <= 5, but fails at d = 6 for
  kappa = 2/5 (Q_kappa = -0.24 +- 4.18i, u_1 = 11.1 +- 2.1i) and
  kappa = 11/20 (Q_kappa = -1.4e4 +- 1.8e3i, u_1 = 14 +- 352i); in both cases
  a conjugate pair of class-"+" solutions (`kappa_check.log`). At
  kappa = 11/20 the analogue of D still holds, since
  |1 + (2 kappa - 1) Q_kappa| is large there.
- Class-"+" solutions pass through infinity as kappa moves from 1/2 to 2/3.
  For d = 1 this is (E3). For d = 2 the eliminant is
  (48 kappa^2 - 25 kappa) u_1^2 + 48 kappa u_1 + 12, and at kappa = 25/48 one
  solution has u_1 = infinity; it has g1 near -1 for kappa slightly above 1/2
  and g1 = 1.153 at kappa = 2/3. The class-"-" solution stays finite.

For a branch of solutions that stays finite as kappa decreases to 1/2,
2 kappa |g1|^2 = |1 + (2 kappa - 1) Q_kappa| with Q_kappa -> 1 + 2 U'(0)
evaluated at kappa = 1/2. So for kappa slightly above 1/2 the analogue of D
holds on that branch if Re(1 + 2 U'(0)) > 0 at kappa = 1/2, and fails if
Re(1 + 2 U'(0)) < 0. On the kappa = 1/2 equation, Re(1 + 2 U'(0)) > 0 holds for
every solution of degree 2..6 (minimum 2.95e-3, |arg| <= 0.048 pi). It is the
cleanest form of the phenomenon found here, but it was not proved either.

## 6. What failed

- Re((k_j/u_j)^2 3/(2(j+1)) - 1) > 0 for all j < d and all (also non-real)
  solutions: false at d = 10, j = 7 (section 2). For real solutions the
  family holds on the data.
- Zeros of U in the right half-plane: false for d >= 5.
- Re(k_1^2 - 2 kappa u_1^2) > 0 for every kappa: false at d = 6.
- A pole-and-residue version of the first-order argument. The geometric note
  (Theorem 3) writes psi = (K - tau)/U, with r = tau^2 - tau, as a constant
  plus simple poles, and g1 = 1 + psi'(0). Treating all poles but the one of
  the smallest zero as a slowly varying background needs two first-order
  parameters, not one: the background has a quadratic term of the same order
  as its linear term. The coefficient form of section 3 is the one that closes
  at first order.
- The asymptotic theory of the far zone. The scale-invariant equation of
  section 4 describes the far zone only approximately: after the rescaling
  U -> U/sqrt(c) the normalization U(0) = 1 becomes U(0) = c^(-1/2) -> 0, but
  the equation has no polynomial solution with U(0) = 0 (at r = 0 it would
  force K(0) = 0 and then -3 = 0), so the far zone is not literally one of its
  polynomial solutions. The limit d -> infinity (shape of the curve, mu,
  growth of its scale) was not derived.

## 7. What would prove D

Each of the following, for all d, would give D or a part of it.

- (P1) Re A > |B| for every solution, i.e. a lower bound for
  Re((1 + 3 g1)/(3 + 4 g1) eps/r1) and an upper bound for the second-order
  remainder. For d <= 10 the data give |B|/Re A <= 0.44, but this bound grows
  by about 0.05 per degree, so as stated (P1) probably fails near d = 20 for
  the solutions with a close second zero; those have a large margin, and a
  proof would have to treat them separately. Near the extremal solutions
  |B|/Re A <= 0.007.
- (P2) For real solutions: the sign pattern of section 3 gives D in class
  "-"; the family (k_j/u_j)^2 > 2(j+1)/3 of section 2 gives D in both classes.
- (P3) Re(1 + 2 U'(0)) > 0 for every solution of degree >= 2 of the
  kappa = 1/2 equation, together with control of the branches from
  kappa = 1/2 to kappa = 2/3; the class-"+" branches pass through infinity
  (section 5).

None of these is proved.

## 8. Files

| file | content |
|---|---|
| `load.py` | reads the solution files (directory `SOLDIR`), sign class, zeros of U |
| `verify_identities.py`, `.log` | (E1)-(E4) with sympy |
| `mechanism.py`, `.log` | split Q = A + B on all solutions; closest second zeros; extremal solutions; size of U and K in the far zone |
| `chain.py`, `.log` | (k_j/u_j)^2 against 2(j+1)/3 for all j, all and real solutions |
| `halfplane.py`, `.log` | arguments of the zeros of U and K |
| `signs.py`, `.log` | sign patterns of the coefficients of the real solutions |
| `kappa_family.py`, `.log` | all solutions of the kappa family, d <= 6, eleven values of kappa, via msolve |
| `kappa_check.py`, `.log` | the solutions with smallest Re Q_kappa and smallest relative margin, kappa = 1/2, 2/5, 11/20, 2/3, d = 6 |
| `make_figure.py`, `.log`, `conjecture_d.png` | the figure |

Each script runs in under two minutes, except `kappa_family.py` at d = 6
(about one minute of msolve per value of kappa; run in groups in parallel).
`kappa_family.py` and `kappa_check.py` take a scratch directory for the msolve
files as argument.

## 9. Limits

- The solution sets for d <= 10 are numerical and complete only by count; the
  msolve parametrizations used for the kappa family are rational
  reconstructions without a final proof. Nothing here is certified.
- The first-order expansion of section 3 is a formal expansion; its use as an
  explanation rests on the agreement with the data, not on an error bound.
- The large-d statements of section 4 rest on d <= 10, where the zones are not
  well separated. Solutions for d = 11..13 are being computed with the solver
  of `../homotopy/` and were not available.
- The kappa family was tested at eleven rational values of kappa and d <= 6.
