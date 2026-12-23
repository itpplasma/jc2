# The Keller locus of the kappa family lies in the disc |kappa - 1/4| < 1/4 for d <= 6

2026-12-11. Computed, author-only, not proved. Notation as in
[`../conjecture-d/attempt.md`](../conjecture-d/attempt.md).

The kappa family is

$$
  K^2 - K - r = \kappa\, U\,(rU - r)', \qquad U(0)=K(0)=1, \qquad \deg U,\deg K \le d, \tag{1}
$$

and (III) is kappa = 2/3. A solution is **Keller** if g1 = U'(0) - K'(0) = 0.
At kappa = 2/3 this is U'(0) = -3, so Conjecture C says that kappa = 2/3
carries no Keller solution. By (E1), g1 = (1 - 2 kappa) u_1 - 1, so a Keller
solution has

$$
  u_1 = k_1 = \frac{1}{1 - 2\kappa}. \tag{2}
$$

**Computation.** Adjoin (2) to the coefficient equations of (1) and treat kappa
as an unknown. The system is zero-dimensional. `ms.py` writes it, msolve
computes a rational parametrization, and `roots.py` evaluates kappa at every
root of the eliminating polynomial (60 digits). For d <= 4 Singular
elimination (`gen.py`) gives the same set: 25 kappa - 12 at d = 2, an
irreducible cubic and octic added at d = 3, 4.

| d | Keller kappa values (cumulative) | max \|kappa - 1/4\| | max Re kappa | min Re(1/kappa) |
|---|---|---|---|---|
| 1 | 0 | - | - | - |
| 2 | 1 | 0.2300 | 0.4800 | 2.083 |
| 3 | 4 | 0.2270 | 0.4790 | 2.087 |
| 4 | 12 | 0.2290 | 0.4790 | 2.088 |
| 5 | 37 | 0.2314 | 0.4813 | 2.077 |
| 6 | 112 | 0.2334 | 0.4833 | 2.069 |

Root lists: `roots_d4.txt` to `roots_d6.txt`.

**Conjecture E.** Every Keller solution of (1) of any degree has
Re(1/kappa) > 2, equivalently |kappa - 1/4| < 1/4.

- E implies Conjecture C with margin: kappa = 2/3 has Re(1/kappa) = 3/2. Any
  bound Re(1/kappa) > 3/2 suffices.
- The boundary is natural: at kappa = 1/2 every solution has g1 = -1 exactly
  (E1), and the extreme Keller values approach 1/2 from inside as d grows.
- E agrees with the earlier observation that the analogue of Conjecture D
  holds at every tested kappa > 1/2 and fails for kappa < 1/2.
- By (2), E says that a Keller solution has Re U'(0) > 1.

**Open.** No proof of E. The approach of the extreme values to 1/2 is slow
(Re(1/kappa) - 2 = 0.069 at d = 6), so the data do not exclude a crossing of
the circle at large d. Crossing would require passing through kappa = 1/2,
where the Keller set contains the degree-1 point with U'(0) = infinity (the only one for d <= 6)
([new-routes Lemma 2](../new-routes-20261223/result.md)), or through another point of the circle
Re(1/kappa) = 2. A proof needs to show that this circle carries no Keller
solution in any degree. Combined with a continuity or count argument, this
would exclude the whole region Re(1/kappa) <= 2, including kappa = 2/3.
