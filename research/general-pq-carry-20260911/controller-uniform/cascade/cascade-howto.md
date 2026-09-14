# Cascade elimination by pole order for the collapsed residual systems

14 September 2026, chris lane (agent, T9). Tool note, no status change. A
cascade transcript that passes `check_cascade.py` with status `empty` is an
exact emptiness proof of the fixed (m, n) system it was built from, with the
listed units nonzero, and nothing more (AGENTS.md: finite computation !=
universal proof). Nothing here proves r-collapse, H2 or JC2.

Files (all in this directory):

| file | what |
|---|---|
| `laurent_flint.py` | exact Laurent arithmetic in v over Q[unknowns] with python-flint `fmpq_mpoly`; builder of the general (m,n) residual system of `finite-moment-coordinates-all-m.md` (4)+(5); preset `m3-collapsed` = `collapsed_endgame_m3.py`; msolve export |
| `cascade.py` | elimination by pole order (radical and linear pivots, optional two-equation resultant pivot), transcript writer, legacy comparison, msolve probe |
| `check_cascade.py` | SymPy-only re-verification of a transcript from the system definition; `--oracle` moment identity against the actual Jacobian; `--selftest` tampered transcripts must be rejected |
| `transcripts/*.json` | the certificates and the stalled transcripts of the regression below |

Data (not tracked): `~/data/jc2-scratch/m3/cascade/` holds the msolve probe
inputs `*_residual_fp.ms` and outputs.

## 1. The system that is built

`F = s^m + sum_{j<=m-2} D_j(v) s^j`, `u = 1/s`, `S = sum_k c_k F^{k/m}` with
`c_n = 1` and the lower modes `c_k`, `k < n`, `m nmid k`;
`t_l = [s^{-l}] S = [u^{k+l}] (1 + sum_j D_j u^{m-j})^{k/m}` summed over k.
The fractional powers are expanded exactly to the finite u-order needed
(multinomial sums with rational binomials; nothing is truncated that could
contribute).

Moments, `finite-moment-coordinates-all-m.md` (5), computed as
`I_j = -Res_s(T F_s F^{-j/m}) = -( m sum_{l<=m-j} t_l W^{(-j)}_{m-j-l} + sum_i i D_i sum_{l<=i-j} t_l W^{(-j)}_{i-j-l} )`
with `W^{(-j)} = (1 + sum_i D_i u^{m-i})^{-j/m}`; rows (4):
`I_1' = b, I_2' = a, I_j' = 0 (j>=3)`, `a = -kappa/M^2`,
`b = -kappa (w/M - T_0/M^2)`, `M = -v^3`, `w = v + alpha`. Integrated in v
and indexed by the tail, row l (l = 1..m-1, j = m-l) is the Laurent
identity

    Eq_l := (-1/m) ( I_{m-l} - Prim(source_{m-l}) ) - a_l = 0

plus the residue condition `[v^-1] source_{m-l} = 0` (equation id
`(l, "res")`) when it is not identically zero. Every v-coefficient is one
polynomial equation with id `(l, j)` = coefficient of `v^j` in row l. For
m = 3 this is literally `t_1 = a_1 - kappa v^-5/15` and the `t_2` row of
`s-coordinate-reduction.md` section 6.

Preset `m3-collapsed`: the thirteen-parameter family of section 6 (`alpha, H,
z, p1, p0, c0, q2, q1, q0, z0, r1, r0, e0`), `T_0 = F_2/(3M^2)`,
`D_1 = -F_1 v^-3 - F_2^2 v^-12/3`, `D_0 = F_0 + F_1F_2 v^-9/3 + 2F_2^3 v^-18/27`,
lower modes `c_k`, constants `a_1, a_2`, and `kappa`; the same names and
order as `collapsed_endgame_m3.py`.

**Builder check against the legacy script** (`--compare-legacy`): the
unmodified `collapsed_endgame_m3.py` is executed with its output directory
redirected to a temporary directory, and the two equation lists are compared
as sets after normalisation (primitive integer coefficients, positive leading
coefficient). Result: SAME SET, symmetric difference 0, at n = 4 (68
equations), 5 (80), 7 (104) and 8 (116). The two systems are therefore the
same set of polynomials, not merely the same ideal.

**Independent oracle for the moment formula** (`check_cascade.py --oracle`):
with symbolic `D_j(w)` and `G = [F^{n/m}]_+`, the identity
`d/dw I_j = sum_{i>=j-1} K_i W^{(-j)}_{i-j+1}` with `K = J_{s,w}(F,G)` computed
by direct differentiation holds for (m,n) = (3,4), (4,5), (5,6) (3, 6, 10
moments). This checks (3)+(5) against the object they describe with the
checker's own moment computation (u-series product), independent of the
flint double sum.

Coefficient ring: `fmpq_mpoly` in `(v, unknowns)`; a Laurent element is
`p / v^k`. FLINT stores an `fmpq_mpoly` as one `fmpz_mpoly` with a single
rational content, i.e. it *is* "fmpz_mpoly with a common denominator" without
a hand-written bookkeeping layer. Build times: n = 11 (152 equations,
2.66 M terms) in 13 s; the legacy SymPy-ring build takes about 12 s already at
n = 8.

## 2. The cascade rules

At each step the most negative v-power p with a live equation is taken.

- (a) radical pivot: an equation `c * U * x^e` (c a nonzero rational, U a
  monomial in the units, x a non-unit unknown) gives `x = 0`.
- (b) linear pivot: an equation `A x + B`, x absent from B, `A = c * U`,
  gives `x = -B/A`; substituted as `A^d E(x) -> sum_e P_e (-B)^e A^{d-e}`, a
  unit multiple of the substituted equation, so everything stays polynomial.
- (c) no pivot at p: by default the search continues upward in pole order
  (`*` in the log marks such a step; the transcript records `lowest_live_vpow`);
  `--strict-lowest` stops at p as the specification says.
- (d) `--resultant`, tried only when (a)/(b) fail at every power: two live
  equations with the same non-unit support {x, y} and
  `Res_y(E1, E2) = c * U * x^e` give `x = 0`, because the resultant lies in
  the ideal (E1, E2) and hence vanishes on their common zeros. This is the
  two-equation cube-face step of `s-coordinate-reduction.md` section 7.
- End: an equation `c * U` (a nonzero constant times a unit monomial) is a
  contradiction, the system has no solution with the units nonzero. If every
  equation reduces to 0 the remaining unknowns are free and the system is
  NOT empty.

Units: `kappa` by default (`kappa != 0` is the chart hypothesis), extended
with `--units a,b`. Every conclusion is "no solution with the units
nonzero". `--set name=value` substitutes a rational before the cascade (used
for the `kappa = 0` control; a set unit is removed from the unit list).

Transcript (JSON): system definition, equation ids, one record per step
(equation id(s), pivot type, unknown, exponent / coefficient / rest / value,
lowest live power, SHA256 of the equation text), result, timings.
Normalisation (division by unit monomials and rational content) is not
recorded because every structural claim is invariant under it.

## 3. Checker

`check_cascade.py transcript.json` rebuilds the system from the definition
named in the transcript with SymPy only (sympy.polys rings for the Laurent
coefficients, sympy.series for the fractional powers, the moments by the
u-series product), checks that the equation ids are exactly the transcript's
and that the normalized coefficient hash (primitive integer coefficients,
positive leading coefficient, SHA256) of every equation equals the one the
flint side wrote into the transcript, so the two builders agree coefficient
by coefficient; then it re-derives every step on its own polynomials: one term of the cited shape
for (a), degree one in x with unit coefficient and the same `-B/A` for (b)
(compared exactly as `B_t A = B A_t`), same support and a monomial
`sympy.resultant` for (d), and a nonzero unit monomial as the final equation.
Output for a passing `empty` transcript: "This transcript is an exact
emptiness proof for the fixed (m,n) = ... system with [units] nonzero, and
nothing more." Any other status: "PASS-PARTIAL ... no emptiness claim."

`--selftest transcript.json` tampers a passing transcript seven ways
(another unknown, wrong exponent, wrong equation id, tampered linear value,
resultant step moved before its enabling substitutions, last step dropped
with emptiness still claimed, final equation replaced by a used one) and
requires every copy to be rejected: all seven are rejected on
`m3-collapsed_n5_res.json`, all four applicable ones on `generic_m4_n5.json`.

## 4. Regression, m = 3 collapsed family

Prediction stated before the runs: every n is empty by the cascade alone
((a)/(b) pivots), with the contradiction at the two leading pole orders of
the two rows (coefficients g_{n+1}, g_{n+2} of section 6).

Actual result. Three modes were run for every n; timings on the same
machine, python-flint 0.9.0, python 3.14, msolve 0.10.1.

| n | eqs | terms | build | (c) strict: steps, stall | default scan: steps, stall | scan + (d): steps, result, cascade time | checker |
|---|---|---|---|---|---|---|---|
| 4 | 68 | 7 754 | 0.02 s | 6, v^-6 row 2 | 8, v^-6 | 8, STALLED (pair contains kappa) | 0.3 s partial |
| 5 | 80 | 25 161 | 0.06 s | 5, v^-10 `z r0^3` | 8, v^-7 | 10, EMPTY, 0.02 s | 0.7 s PASS |
| 7 | 104 | 119 658 | 0.39 s | 5, v^-13 `z r0^4` | 8, v^-9 | 10, EMPTY, 0.07 s | 4.3 s PASS |
| 8 | 116 | 321 298 | 1.1 s | 6, v^-10 | 8, v^-10 | 10, EMPTY, 0.17 s | 13 s PASS |
| 10 | 140 | 1 129 593 | 4.9 s | 6, v^-12 | 8, v^-12 | 11, EMPTY, 0.50 s | 79 s PASS |
| 11 | 152 | 2 657 953 | 12.9 s | 5, v^-19 `z r0^6` | 8, v^-13 | 11, EMPTY, 1.12 s | 187 s PASS |

Transcripts: `transcripts/m3-collapsed_n{N}_strict.json`,
`m3-collapsed_n{N}.json`, `m3-collapsed_n{N}_res.json`. The checker ran on all
six `_res` transcripts (PASS for n = 5, 7, 8, 10, 11; PASS-PARTIAL for n = 4)
and on the stalled and control transcripts (PASS-PARTIAL); in every run the
normalized coefficient hashes of all equations matched, i.e. the SymPy
rebuild reproduces the flint system exactly for n = 4, 5, 7, 8, 10, 11 and
for the generic (4,5) example. The checker's time is dominated by the
SymPy-ring rebuild of the system (about 160 s at n = 11); the step
verification itself is seconds.

What the cascade does, uniformly in n (transcripts):

1. Steps 1-5: radical pivots at the leading poles of row 2,
   `v^-(n+2)(6-rho)` for rho = 0, 1, 2, 3, 4, cutting `q0, q1, q2, p0, p1`
   in this order with exponent n+2 (`C_2 = 0`, then `p_0 = p_1 = 0`; the rho <= 4 regime of
   section 6). The row-1 leading coefficient (g_{n+1}) is never used: it
   vanishes after `q0 = 0`. Only g_{n+2} != 0 enters.
2. Step 6: `r0 = 0`. n even: row 2 at `v^-3(n+2)/2` is `r0^{(n+2)/2}` (a
   pivot the note does not mention; the note's row-1 leading term is
   `z r0^{n/2}`, a product). n odd: row 2 at `v^-(3n+5)/2` is `z r0^{(n+1)/2}`
   (a product, no single pivot, where `--strict-lowest` stops) while row 1 at
   `v^-3(n+1)/2` is `r0^{(n+1)/2}`, the pivot of section 6; the upward scan
   finds it.
3. Steps 7-8: the integration constants `a_1, a_2` are eliminated by the
   linear pivots at `v^0` (rational coefficients; harmless, found by the
   upward scan).
4. The (z, r1) stage. After `r0 = 0` the leading equations of the two rows
   are two binary forms in (z, r1) (weights 1, 2) at adjacent powers, e.g.
   n = 5: `z (3r1+z^2)^2 (9r1+2z^2)` and `81r1^3+162r1^2z^2+63r1z^4+7z^6`.
   Each has nontrivial zeros, so no single-equation pivot exists: **every
   n stalls here under (a)/(b)** (default scan column). The resultant in r1
   of the pair is a pure power of z (`59049 z^21`, n = 5; `z^36`, n = 7;
   `z^45`, n = 8; `z^66`, n = 10; `z^78`, n = 11), so (d) gives `z = 0`,
   then `r1^{...} = 0` is a radical pivot, and for n = 10, 11 one more
   radical pivot `z0^6 = 0` at `v^-6`.
5. The contradiction is always the coefficient of `v^-5` in row 1,
   `kappa/15 = 0`: the source primitive `-kappa v^-5/15` of `t_1` once all
   tail contributions at that order are gone. It is not at the leading pole
   orders.

n = 4 differs: after `r0 = 0` the pair at `v^-6` (row 2) and `v^-5` (row 1)
already contains kappa (the source order 5 meets the tail order),
`40z^6+360z^4r1+972z^2r1^2+648r1^3+243 z kappa` and
`40z^5+300z^3r1+540 z r1^2+243 kappa`; their resultant in r1 is
`(243 kappa + 40 z^5)(177147 kappa^2 + 14580 kappa z^5 + 100 z^10)` up to a
constant, not a monomial (the branch `r1 = 0`, `z^5 = -243 kappa/40` survives
this pair and is left to the remaining nine equations). The cascade stops with
11 equations in 10 unknowns. msolve probe on that residual, mod 32003,
`-g 2`: reduced basis {1} in 0.0 s (a probe, not a proof). The Q-emptiness of
the full n = 4 collapsed system is the existing msolve result quoted in
`s-coordinate-reduction.md` section 6 (`[-1]` over Q and over F_32003), not
rerun here. No Groebner basis over Q was computed in this work.

Probes on the stalled residuals of the default-scan column (mod 32003, 60 s):
empty in 0.0 s (n = 4, 5, 7), 0.1 s (n = 8), 30 s (n = 11); timeout at
n = 10. Probes only.

### Differences from the prediction

- "Empty by the cascade alone": false for every n with the (a)/(b) rules,
  in both the strict and the scanning variant. The single-equation cascade
  stops at the (z, r1) pair for every n; the two-equation resultant step
  (d), the cube-face lemma of section 7, is needed once, after which the
  cascade finishes for n = 5, 7, 8, 10, 11.
- n = 4 is not finished even with (d): the kappa source collides with the
  tail at order 5, and the endgame is an algebraic case analysis over the
  remaining 11 equations, not a pivot cascade.
- The contradiction is at `v^-5` of row 1 (`kappa/15`), not at the leading
  pole orders; the leading orders supply the first pivots (g_{n+2} only).
- For even n the pivot `r0 = 0` comes from row 2 (`r0^{(n+2)/2}`), a cleaner
  statement than the product `z r0^{n/2}` of section 6.

### kappa = 0 control (must not be empty)

`--set kappa=0 --resultant` at n = 4 and n = 5: the cascade eliminates
`q0, q1, q2, p0, p1, r0, a1, a2, z, r1, z0` (11 steps) and then every
equation is 0: status `exhausted-consistent`, remaining unknowns
`alpha, H, c0, e0, c_k` free. This is the family `B = c0, C = e0`,
`F = A^3 + c0 A + e0`, a polynomial in `A = rM + N`, for which `J(F, G) = 0`
holds, as it must. Without (d) the control stalls at the (z, r1) pair
(status `stalled`). No contradiction is claimed in either mode, as required.

## 5. Generic mode

    python3 cascade.py --m 4 --n 5 --pole-bounds "0:-6..0,1:-4..0,2:-2..0" --t0-bounds -2..0 --no-probe

builds `D_j = sum_{i=lo..hi} d{j}_{i} v^i` (negative i written `m`, e.g.
`d0_m6`), `T_0 = sum T0_i v^i` (default `T_0 = 0`), the lower modes, `a_l`,
`alpha`, `kappa`, and prints the tails at their leading pole orders and the
leading equation of each row before running the cascade. The example gives
33 equations, three radical pivots (`d0_m6, d1_m4, d0_m5`), four linear
pivots with unit coefficient (`T0_m2, T0_m1, T0_0, alpha`, coefficients
`-kappa/28` etc.), the three `a_l` pivots, and stalls at `v^-8`; its
transcript passes the checker
(PASS-PARTIAL). With symbolic D_j the system is not expected to be empty.

## 6. Command line

    cascade.py --preset m3-collapsed --n N [--resultant] [--strict-lowest]
               [--units kappa,...] [--set name=q] [--compare-legacy]
               [--print-tails] [--no-cascade] [--no-probe] [--write-msolve]
               [--max-steps K] [--transcript path] [--data-dir dir]
    cascade.py --m M --n N --pole-bounds "j:lo..hi,..." [--t0-bounds lo..hi] [...]
    check_cascade.py transcript.json [...]   [--oracle] [--selftest]

`--write-msolve` writes the full system as msolve input (Q and F_32003, with
`eta*kappa-1`) to the data directory; the residual of a stalled run is always
written, and probed with `msolve -g 2` mod 32003 for 60 s when under 1 MB.
Transcripts go to `transcripts/<label>.json`, label = preset, n, `_strict`,
`_res`, `_<set>` suffixes.

## 7. What this is not

Not a proof for any n outside the six computed; not a proof of the collapse
hypothesis; not a replacement of the uniform argument of section 6, whose
missing half is exactly the uniform version of the (z, r1) resultant step and
the n = 4 case analysis. Nothing in `PLAN.md` or the proof graph is changed by
this note.
