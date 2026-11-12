# Review of the (140,56) packet: computation lens

2026-11-11. Independent, hostile reviewer; computation lens only. The descent
of section 3 (Lemmas 5-8, Theorem 8) was not reviewed as a proof here.

## Verdict: REPAIR (minor; every computed verdict reproduced)

Every COMPUTED claim was reproduced with reviewer code that does not import
the author's scripts:

- Orevkov's enumeration (C1) was reproduced with its own bounds.
- The normal-form systems (C5, C7) were rebuilt in a different formulation.
  They give the same number of free coefficients for every m tried
  (2, 3, 4, 5, 6).
- Each system is the unit ideal over Q in at least one engine the author did
  not use (Macaulay2) or on a system the author did not build (Singular and
  Maple), and modulo two primes in msolve.
- For m = 2, f1 = 0 there is an explicit certificate 1 = sum h_i e_i, checked
  independently with sympy.
- Positive controls report solutions as they must.

Two repairs are needed, both about evidence and not about results:

1. **C3.** `identities.log` shows only that the images of the generators
   under delta_c are polynomials in (x,y). That does not show that they lie
   in A. The claim is true: the reviewer's membership test passes, and a
   one-line argument is given below. The cited check does not prove it.
2. **C8.** The cited `decide.log` contains none of these: the Maple and msolve
   attempts at m = 3, f1 = 1, and the "202 equations". The reviewer's own
   first msolve call on that case stopped at once on a parse error. A
   coefficient divisible by p is rejected, so an unlogged msolve "failure"
   may not be a timeout. The OPEN status itself is reproduced.

The exclusion of (140,56) under (E) and (B) (C6) is computationally sound. It
still depends on the descent (C4), which is author-only.

## Per claim

| claim | verdict | what was reproduced |
|---|---|---|
| C1 | PASS | own enumerator; identity symbolic; all solutions found with bounds independent of the identity |
| C2 | PASS | Lemma 1 on 40 random elements of A; GGHV corner translation |
| C3 | REPAIR | identities true; the evidence for "automorphism of A" is insufficient as cited |
| C4 | PASS (numerics only) | sigma, D = 3m^2, Lemma 8 slope and equality, region consequences; proof not assessed |
| C5 | PASS | both m = 2 systems unit over Q (M2 or Singular + Maple) and mod 2 primes; certificate for f1 = 0; controls |
| C6 | PASS (computational inputs) | inputs C1 and C5 reproduced; conditional on proof review of C4 |
| C7 | PASS | m = 3, 4, 6, f1 = 0: Singular over Q, Maple over Q (m = 4, 6), msolve mod 2 primes |
| C8 | REPAIR | undecided status reproduced; the cited log does not contain the attempts claimed |
| C9 | PASS | labelled conjecture; only its translation part is computational (C2) |

## 1. Orevkov's equations (C1)

`review_computation_orevkov.py` re-implements the conditions that `family.py`
transcribes from Orevkov's (8)-(15). It does not import `family.py`.

- The factorisation deg P = D1 D2 (m x + a), deg Q = R1 D2 (m x + a) holds
  identically after substituting k0 = m x d1 d2 and k1 Dt1 = m x d2 R1 - 1
  (sympy).
- A scan over all N <= 400 gives 6683 solutions, 227 of them with N <= 60.
  The factorisation fails on none.
- The degree-driven search does not use the factorisation for its bounds. It
  uses only deg P >= m x d1 d2 Dt1 and deg Q >= m x d2 R1. Dt2 and S1 are then
  forced. Its output agrees with the scan for all 12 pairs.
- (140,56) has exactly one solution, (N, a, n, S1, D1, D2, k0, k1) =
  (12, 1, 2, 2, 5, 7, 3, 1). Every member with m = 2, ..., 7 has a = 1, n = 2
  and N = 6m. The exchanged pairs have no solutions.

Scope: this reproduces the enumerator's transcription. It does not reproduce
Orevkov's paper, which is not available locally. The identification N = mu,
and the step from (E) to one dicritical, are not computational and were not
checked.

## 2. Identities (C2, C3)

`review_computation_checks.sage` checks the following.

- dX ^ dz = x^2 (z-1) dx ^ dy.
- Lemma 2(b), checked for d <= 4. The span of products of the four generators
  of degree <= d has the claimed dimension (d+1)^2 + d(d+1)/2. Elements of
  y-degree <= d inside the span of products of degree <= d+2 add nothing.
- Lemma 3, for c = (1,3), (3,1), (-7,9). The images of y, xy, x^2 y and
  x^3 y - x under delta_c lie in A; this is a span-membership test, not
  polynomiality. Also J_xy(x',y') j_c(x',y') = 1.
- Lemma 1. On 40 random elements of A, three quantities agree: the
  (-2,7)-weight with the (1,3)-weight, the degree with the (4,3)-weight, and
  the leading forms and their coefficients.
- GGHV's F11 corner points (2,0) and (14,42) with m_G = 2 become y^2 and
  x^42 y^14. These are (a,k) = (-4,6) and (14,0), both of (1,3)-weight 14.

Repair for C3. Replace the polynomiality check with a membership check, or add
this argument. delta_c fixes X and sends z to z + c(X) X^2. It therefore maps
X^-j (z-1)^j z^ceil(j/2) C[z] into the sum of the columns -j + 2i + t,
for i, t >= 0. The factor (z-1)^(j-i) and the power z^(ceil(j/2)-l) still
satisfy the divisibility that Lemma 2(b) requires in each of these columns.
The same holds for delta_(-c).

## 3. The normal-form systems (C5, C7, C8)

`review_computation_nf.sage` builds the systems differently from
`normal_form.sage`:

- P and Q are Laurent polynomials in (X, w), with w = z' - f1 X. Their support
  is the lattice points of the region of Theorem 8, with columns a >= -2d.
- Membership in A is imposed through the column divisibility of Lemma 2(b),
  in the coordinate z'.
- The coefficient of X^-2d w^3d is set to 1 (mu = 1).
- The Keller condition is the Laurent bracket [P,Q]_(X,w) =
  kap ((w + f1 X - 1) X^-2 - c0 - c1 X). It follows from (K) and
  z' = z + c(X) X^2. The author's equation is J_(x',y')(P,Q) - kap j_c, which
  equals x'^2 (z'-1) times this bracket equation. Multiplication by
  x'^2 (z'-1) is injective, so both coefficient sets generate the same ideal
  even though the equation counts differ.

Free coefficients (P, Q): (19, 3) for m = 2, (31, 5) for m = 3, (40, 6) for
m = 4, (52, 8) for m = 5 and (61, 9) for m = 6. These are the author's numbers
in every case.

Allowing columns down to -2d-4 (m = 2) or -2d-3 (m = 3, f1 = 1) adds no free
coefficient. So the restriction to y-degree <= d loses nothing.

Results (each run capped at 115 s; "-" means no result within the cap):

| m | case | M2 over Q | Singular over Q | Maple over Q | msolve mod 65521 | msolve mod 1073741789 |
|---|------|-----------|-----------------|--------------|------------------|-----------------------|
| 2 | f1 = 0 | unit, 0.6 s | (certificate) | | unit, 3.5 s | unit, 4.1 s |
| 2 | f1 = 1 | - | unit, 1.4 s | unit, 0.8 s | unit, 4.3 s | unit, 3.6 s |
| 3 | f1 = 0 | - | unit, 0.9 s | - | unit, 77 s | unit, 108 s |
| 4 | f1 = 0 | - | unit, 0.1 s | unit, 2.9 s | unit, 29 s | unit, 17 s |
| 6 | f1 = 0 | - | unit, 0.2 s | unit, 11 s | unit, 64 s | unit, 59 s |
| 3 | f1 = 1 | | - | | - | - |
| 5 | f1 = 0 | | - | | unit, 39 s | - |
| 7 | f1 = 0 | the reviewer's generator did not finish within 115 s | | | | |

**Certificate (m = 2, f1 = 0).** Singular's `lift` gives 15 nonzero cofactors
in 4 s. sympy confirms that sum h_i e_i = 1 exactly. Files:
`review_computation_cert_m2_f10_equations.m2`,
`review_computation_cert_m2_f10_cofactors.txt` and
`review_computation_verify_cert.py`. For m = 2, f1 = 1, `lift` gave no result
within 115 s, so that case rests on two independent Groebner computations
over Q.

**Controls.** Both controls must report a solution, and do.

- kappa = 0 (kap*kinv = 1 replaced by kap = 0). The family contains genuine
  members Q = R^2, P = R^5. For f1 = 0, R = y. For f1 = 1,
  R = X^-2 (w^3 - 2w^2 + w) + X^-1 (1 - w), solved by hand and checked to lie
  in A, the region and the normalisation. Both systems are non-unit: f1 = 0
  in M2 over Q and msolve at two primes; f1 = 1 in msolve at two primes.
- Planted. The right side is kap [P0, Q0] for a random member. The system is
  non-unit in M2 over Q and msolve at two primes.

**Lifting.** A Groebner basis [1] over Q means the ideal is the unit ideal
over C, so there is no complex solution. The normalisations mu_P = mu_Q = 1,
f1 = 1 (or c1 = 1 when f1 = 0) are reachable over C by scaling and by the
torus x -> lambda x, y -> lambda^-2 y; under this torus f1 scales by lambda
and c1 by lambda^3. The results modulo p are corroboration only.

**Observation for the proof review.** At m = 2 the systems with c1 = 0 are
also unit modulo 65521, for both f1 = 0 and f1 = 1. So the m = 2 exclusion
does not appear to need c1 != 0 from Lemma 8. This is evidence modulo one
prime, not a proof.

**C8.** m = 3, f1 = 1 gives no result within 115 s in msolve at two primes and
in Singular over Q, which agrees with the author. m = 5, f1 = 0 is unit
modulo 65521 (39 s, reviewer formulation), but gives no result modulo
1073741789 or over Q. The case stays undecided over Q.

Also missing from `decide.log`: which runs used `std`, and any Maple or msolve
runs for m = 3, f1 = 1. The equation count 202 for that system appears
nowhere in the logs.

## 4. Numerical content of the descent (C4)

`review_computation_numerics.py` checks the following.

- sigma = 2m/(3m-1) for a = -2m and e = 3.
- binom(3m,2) sigma = 3m^2.
- 3m(2+2m) - 2D = 6m gives D = 3m^2.
- Delta on the arc (Lemma 4.2) is (28m-6) rho - 2 sigma.
- For m = 2..7 and every split of e_C <= 3, the slope in Lemma 8 is positive,
  and the bound equals binom(m e_C, 2) sigma_C at s* = sigma_C.
- In the regions of Theorem 8, (-2d, 3d) is the only point of (1,1)-weight d
  and the only point of (1,3)-weight 7d. So the top y'-part and the pure
  3m-th-power face follow from the region.

The logic of Lemmas 5-8 (ends at infinity, the pole count, the Galois and
cluster arguments) is not computational. It needs the proof review.

## Files

All outputs are in `review_computation_runs.log`.

- `review_computation_orevkov.py`: section 1.
- `review_computation_checks.sage`: section 2 and the control members.
- `review_computation_nf.sage`: the system generator; modes `keller`, `kap0`,
  `planted`, and the cases f1 = 0, f1 = 1, and c1 = 0.
- `review_computation_run.sh`: runs all solvers on one system.
- `review_computation_numerics.py`: section 4.
- `review_computation_cert_m2_f10_*` and `review_computation_verify_cert.py`:
  the certificate.
