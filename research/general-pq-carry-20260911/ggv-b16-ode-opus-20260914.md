# GGV (3.8), B = 16: degree cascade, the residue identity mu3 mu0 = -mu1 mu2, d <= 4 redone, d = 5 all but one chart

14 September 2026 (Opus worker, packet ggv-b16-ode, escalated from the Sonnet note
`ggv-b16-translation-and-ode-sonnet-20260914.md`). Status: **OPEN**, first gap named
below. Reviewed 14 September (GPT Luna, max effort, own oracle from the four
printed ODEs; log `controller-uniform/reviews/ggv-ode-opus.md`): CONDITIONAL-PASS
as a result about the GGV-normalized subsystem (q1(0) = mu3, q1'(0) = 0, q1
monic, d >= 2), with d <= 4 and the d = 5 charts with q4 = 0 as fixed exact
computations; E1, the corrected initial condition (E2), the residue identity
(E4) and the resonance argument (E5) accepted as proved in full; the mu3 = 0 !=
mu2 recurrence sentence in E4 is unsupported as written and not load-bearing.
Scope repair applied at integration: the terminal claim below is to be read for
that normalized subsystem; the monicity normalization is the scaling
E(A/c^2, q1/c, mu0/c^4, mu1/c^3, mu2/c^2, mu3/c) = E(A, q1, mu)/c^4 (reviewer's
oracle), and the edge cases are d = 0 (y (6 mu0 y^2 - 3 mu1 mu3 y + 2 mu2 mu3^2),
no mu0 != 0 branch) and d = 1 (incompatible with q1'(0) = 0). The literal
all-solutions claim of Theorem 2, d = 5 with q4 != 0, d = 6 and general d stay
OPEN; the exact characteristic-zero certificate for d = 5, q4 != 0 is the next
computational item (T9). Nothing here promotes a repository status. Source read from the arXiv TeX
of 1310.8249v3 (`valqui2013.tex`), not from any transcription.

```
TERMINAL CLAIM: GGV Theorem 2's system, equation (3.8) with its initial conditions
  (2), has no polynomial solution (A, q1) with mu0 != 0, for every d = deg q1.
  Minimum deliverable of the packet: d = 5, 6 decided exactly, general-d structure.
ESTABLISHED (this note, checker check_ggv_b16_ode_opus.py, all PASS):
  E1 (3.8) <=> A*(4yA' - 6A + L) = V (Section 1), so A | V.
  E2 the four ODEs of GGV Section 3 imply (3.8) exactly (C2e); the printed third
     initial condition is wrong: polynomiality of p0' gives mu3 A''(0) = -6 mu1,
     without the term -2 mu3 q1''(0) (C2g). The printed condition is STRONGER
     (it forces q1''(0) = 0 when mu3 != 0), so GGV's d <= 4 computations were run on
     an over-constrained system; they are redone here with the correct one.
  E3 the Section 3.1 example has [P,Q] = x^4 y + 2x^3 + 2, i.e. mu0 = 2, not 1
     (C2a); with mu0 = 2 it satisfies (3.8) exactly (C2b). This resolves the
     Sonnet note's B2 discrepancy and the Luna review's "unresolved source typo".
  E4 residue identity (Section 2): every solution of (3.8) with q1(0) = mu3,
     q1'(0) = 0, A(0) = -mu3^2/4 satisfies 6 mu0 = 2 mu2 a_2, i.e.
     mu0 = mu2 A''(0)/6; with E2, mu3 mu0 = -mu1 mu2. Hence mu0 != 0 needs
     mu1 mu2 != 0 when mu3 != 0, and mu3 = mu2 = 0 forces mu0 = 0 (all d).
     GGV's unproved "mu1 = mu2 = 0 => mu0 = 0" follows.
  E5 top-down cascade (Section 3): a = (3 +- 2 sqrt(3d))/(12 - 16d); step
     coefficient alpha_k = 12(a - 1/4) - 4a(4d - k); the only resonance with
     1 <= k <= 2d is d = 3, a = -1/4, k = 6 (a_0 free: the GGV family).
  E6 exact decisions (Section 4): d = 2 (both a), d = 3 (both a), d = 4 (both a)
     with the corrected conditions: only the homogeneous solution and, at d = 3,
     a = -1/4, the GGV family; no solution with mu0 != 0. d = 5: every chart of
     the weighted projective space with q4 = 0 is empty.
FIRST GAP: d = 5, the chart q4 != 0 (q4 := coefficient of y^4 in q1): its four-
  variable system is not decided by the resultant chain within the budget; a
  modular msolve probe returns the basis [1] mod 1073741827 (a probe, not a proof).
  d = 6 not run. General d: no argument beyond E4; see Section 5.
FALSIFIER: a solution of the system of Section 3 with mu1 mu2 != 0 at d = 5 (chart
  q4 != 0) or at d = 6; a solution at any d with mu3 = 0, mu2 != 0, A''(0) != 0.
FORBIDDEN INFERENCES: Groebner over Q (one accidental msolve run over Q happened
  through a flag error, finished in seconds, and is NOT used anywhere; the checker
  computes no Groebner basis over Q); "basis [1] mod p" is not emptiness over Q;
  the GGV normal form is not the literal chart (Sonnet Gap A, untouched here);
  the printed third initial condition must not be used (E2).
CHECK: check_ggv_b16_ode_opus.py, 27 checks, 9 s. Independent oracle: brackets
  [P,Q], the four ODEs, and A = y p1 - q1 p2 + 3 q1^2/4 are computed from GGV's
  definitions; the cascade verifies each linear coefficient by direct extraction.
```

## 0. Setting, notation, what is assumed

GGV (arXiv:1310.8249v3, Theorem 2): with P = x^3 y + x^2 p2 + x p1 + p0, Q = x^2 y +
x q1 + q0 and [P,Q] = x^4 y + mu0 + mu1 x + mu2 x^2 + mu3 x^3, A := y p1 - q1 p2 +
(3/4) q1^2 satisfies

    6 (A - q1^2/4 + mu3 q1/4 - mu2 y/6)^2
      = 4 y A A' + 6 (mu3 q1/4 - mu2 y/6)^2 - mu2 y q1^2 + 3 mu1 y^2 q1 - 6 mu0 y^3.   (3.8)

Their Section 3 also fixes q1(0) = mu3, q1'(0) = 0 (from l_{1,-1}(Q) and c_{3,1} = 0)
and A(0) = -mu3^2/4, A'(0) = mu2. These are consequences of Theorem 1's normal form,
so every genuine B = 16 pair satisfies them; I impose them throughout (they are not
in the printed statement of Theorem 2, which is therefore weaker than what a
counterexample delivers; emptiness of the system WITH them is what B > 16 needs).
d := deg q1, q1 monic; deg A = 2d is forced (Section 3). K = C without loss.

The torus: y -> lambda y with q_i -> lambda^{i-d} q_i, a_i -> lambda^{i-2d} a_i,
mu3 -> lambda^{-d} mu3, mu2 -> lambda^{1-2d} mu2, mu1 -> lambda^{2-3d} mu1,
mu0 -> lambda^{3-4d} mu0 maps solutions to solutions (checked by substitution).
Weights: w(q_i) = d - i, w(a_i) = 2d - i, w(mu3) = d, w(mu2) = 2d - 1,
w(mu1) = 3d - 2, w(mu0) = 4d - 3; the coefficient of y^N in (3.8) has weight 4d - N.

## 1. The factorised form (E1)

Expanding (3.8) and collecting (checker C1, generic polynomials):

    (3.8)  <=>  A * M = V,   M := 4 y A' - 6 A + L,
    L := 3 q1^2 - 3 mu3 q1 + 2 mu2 y,
    V := (3/8) q1^4 - (3/4) mu3 q1^3 + (3/2) mu2 y q1^2 - 3 mu1 y^2 q1 + 6 mu0 y^3.

Consequences. (i) A divides V. (ii) Equivalently (A^2/y^3)' = (V - L A)/(2 y^4):
the ODE is exact up to the factor 1/(2y^4). (iii) At a root c != 0 of A of
multiplicity m, ord_c(A M) = 2m - 1 if ord_c L > m - 1, so V has an odd-order root
there; in the homogeneous case V = (3/8) q1^4 this is GGV's parity argument (their
Section 3.2), which does not extend by itself once mu2 or mu1 is nonzero (V is no
longer a fourth power). I do not use (iii) further.

## 2. The residue identity (E4): mu0 = mu2 A''(0)/6 and mu3 mu0 = -mu1 mu2

Write A = sum a_i y^i, q1 = sum q_i y^i. The coefficient of y^0 of (3.8) with
a_0 = -mu3^2/4 is (3/8)(q_0 - mu3)^2 (q_0^2 + mu3^2) (C3a); on the GGV branch
q_0 = mu3 it vanishes. Then (C3b-C3e, generic symbolic, d = 4 template; the
identities are degree-independent because only the terms of y-degree <= 3 enter):

- degree 1: -2 mu3^2 (a_1 - mu2);
- degree 2 (with q_1 = 0, a_1 = mu2): -mu3 (mu3 a_2 + 3 mu1), i.e. mu3 A''(0) = -6 mu1
  is FORCED by (3.8) itself when mu3 != 0 (consistent with E2, the corrected
  third condition, and inconsistent with the printed one unless q1''(0) = 0);
- degree 3: 6 mu0 - 2 mu2 a_2, with a_3 and q_3 absent (the coefficient of a_N
  in the degree-N equation is (N - 3) mu3^2, C3e: N = 3 is the resonance at y = 0;
  the equation there is the compatibility condition = the residue of
  (V - L A)/(2y^4) at 0 being zero, by (ii) of Section 1).

Hence on every solution with mu3 != 0: mu0 = mu2 a_2/3 = mu2 A''(0)/6 and, with
a_2 = -3 mu1/mu3, mu3 mu0 = -mu1 mu2. When mu3 = 0: q_0 = 0 and a_0 = 0, mu1 = 0
(third condition), and if also mu2 = 0 then a_1 = 0 and the degree-3 coefficient
is 6 mu0 (C3f), so mu0 = 0. When mu3 = 0 != mu2 the reduced equation (divide by
y^2 after A = y A1, q1 = y^2 Q2) has coefficient (2 - 4N) mu2 for the N-th
unknown, no resonance for N >= 1, and the y^1 coefficient gives mu0 = mu2 a_2/3
again with a_2 free (derived by hand, not separately checked in the file; it is
the mu3 -> 0 limit of C3d).

So mu0 != 0 requires mu2 != 0 and (mu3 != 0 => mu1 != 0). This is the exact
content of GGV's unproved sentence "mu1 = mu2 = 0 forces mu0 = 0", now proved for
all d, and it is the genuine obstruction that replaces the tautological "S - mu2 y/6
is a square" of their Section 3.4 (Luna review, correct).

## 3. The top-down cascade (E5), general d

Degree 4d: 6 (a - 1/4)^2 = 8d a^2 with a := a_{2d}, so a = (3 +- 2 sqrt(3d))/(12 - 16d)
(C4a); d = 3 gives a in {-1/4, 1/12}. Degree 4d - k, 1 <= k <= 2d: the new
unknown a_{2d-k} enters linearly with coefficient

    alpha_k = 12 (a - 1/4) - 4 a (4d - k)

(verified in the cascade code by direct extraction of the coefficient at every
step, d = 2..5, both a), and for k <= d the new q_{d-k} enters linearly with
coefficient -6 (a - 1/4) != 0 through -q1^2/4 in the square. alpha_k = 0 iff
a = 3/(4(k + 3 - 4d)); with a as above this needs 2 sqrt(3d) in Z, i.e. d = 3t^2,
and k = 4d -+ 6t; k <= 2d forces t = 1: the only resonance is d = 3, a = -1/4,
k = 6 (a_0 free), C4b for d <= 12, and the displayed argument for all d. mu3, mu2,
mu1, mu0 enter linearly at weights d, 2d - 1, 3d - 2, 4d - 3 with constant
coefficients 3(a - 1/4), (3/2 - 2a), -3, 6.

Free parameters after the cascade: q_2..q_{d-1}, mu3, mu2 (q_0 = mu3, q_1 = 0
imposed); a_0..a_{2d-1} determined, mu1 (weight 3d - 2 > 2d for d >= 3) and mu0
(weight 4d - 3) determined by the equations at those weights. Remaining
constraints: the 2d - 2 equations at weights 2d + 1..4d other than those two,
plus the three initial conditions (A(0) = -mu3^2/4, A'(0) = mu2, mu3 A''(0) =
-6 mu1). Total 2d + 1 weighted-homogeneous equations in d unknowns of weights
(1, 2, ..., d - 2, d, 2d - 1): overdetermined by d + 1. Sign symmetry: the two
values of a are Galois conjugate over Q(sqrt(3d)) when 3d is not a square, so the
solution sets are conjugate; the checker keeps s = sqrt(3d) symbolic with
s^2 = 3d and tests nonvanishing of constants at both embeddings.

## 4. Exact decisions (E6)

Weighted-homogeneous system => cover weighted projective space by the charts
"lowest-weight nonzero unknown = 1" (torus, K = C), plus the all-zero point
(the homogeneous solution A = a y^{2d}, q1 = y^d, mu = 0). Each chart is solved by
linear substitution (constant coefficients only), pairwise resultants, univariate
gcd, and back-substitution; "inconsistent" means a nonzero constant at both
embeddings. No Groebner basis over Q anywhere.

- d = 2 (a = -3/20 -+ sqrt(6)/10): A'(0) = mu2 reads (c - 1) mu2 = 0 with c != 1,
  so mu2 = 0, then everything collapses: only the homogeneous solution (C5).
- d = 3, a = -1/4 (resonance): chart q2 = 1 inconsistent; chart mu3 = 1: mu2 = 0,
  a_0 = -1/4, q2 = 0: the GGV family A = -(y^3 + mu3)^2/4, q1 = y^3 + mu3,
  mu0 = mu1 = mu2 = 0; charts mu2 = 1 and a_0 = 1 inconsistent (C5).
  d = 3, a = 1/12: all charts inconsistent (C5).
- d = 4 (a = -3/52 -+ sqrt(3)/13): charts q3 = 1 (resultants in mu3, univariate
  gcd in q2 of degree 0 at both embeddings), q2 = 1, mu3 = 1, mu2 = 1: all
  inconsistent (C6a, 2 s). This reproduces GGV's d = 4 emptiness, now for the
  correctly weakened system.
- d = 5 (a = -3/68 -+ sqrt(15)/34): charts q3 = 1 (q4 = 0), q2 = 1, mu3 = 1,
  mu2 = 1: all inconsistent (C6b). Chart q4 = 1: after mu2 is eliminated linearly,
  three unknowns (mu3, q2, q3) with degrees (4, 6, 10) in ten equations; the
  iterated resultants blow up (first elimination gives bivariate polynomials of
  degree ~100) and the exact decision is NOT reached. msolve mod 1073741827 on
  this chart returns the basis [1] in 3 s (PROBE line of the checker; on a single
  prime this is evidence, not a proof: bad primes are finite but unknown).
- d = 6: not run (time box).

Predictions vs. results. Predicted: d <= 4 reproduces GGV, d = 3 family found: as
predicted. Not predicted: (a) the printed third initial condition is wrong (E2);
(b) the Section 3.1 example has mu0 = 2 (E3); (c) the residue identity E4 is a
one-line consequence of the y^3 resonance and settles GGV's unproved claim;
(d) sympy's `solve` on the d = 4 reduced system did not return in 100 s (the
chart method then decides it in 2 s); (e) sympy's algebraic-field resultants
failed (PSLQ nan) on d = 4, which is why s is kept symbolic.

## 5. What it would take to close all d

The obstruction is now precise: a solution with mu0 != 0 has mu2 != 0, and with
mu3 != 0 also mu1 != 0 and mu3 mu0 = -mu1 mu2. The cascade of Section 3 shows the
system is overdetermined by d + 1 with only the d = 3 resonance; every constraint
lives at weight > 2d. A general-d proof needs an identity of low weight: the
natural candidate is the second exact form (A^2/y^3)' = (V - L A)/(2y^4)
integrated against the behaviour at infinity (no resonance there, so the formal
Laurent solution at infinity is unique for each a, and polynomiality is the
vanishing of its negative-power coefficients), or a root-parity argument on
A | V refined by the multiplicities of L. Neither is carried out here. For fixed
d the remaining work is the chart q_{d-1} != 0, which needs a sparser elimination
(e.g. eliminating mu3 through A'(0) = mu2, which is also linear in mu3) or a
modular-lifted certificate.

## First gap

d = 5, chart q4 != 0 of Section 4: undecided exactly (mod-p probe says empty).
d = 6 not run. General d: no mechanism beyond E4. Named exactly: the inference
"the resultant chain of the chart q_{d-1} = 1 terminates with a nonzero constant"
is not established for d = 5.

## Controls

- Abhyankar weight-(1,0) control (C = x^2 y (y+1)^3, D = x y (y+1), dC^dD = C dx^dy):
  no "leading coefficient is a perfect power" step is made; the only leading-
  coefficient statement is 6(a - 1/4)^2 = 8d a^2, a scalar equation. Satisfied
  by abstention. The other AGENTS.md controls act on the repository chart, not on
  GGV's (A, q1) framework; they do not enter (packet CHECK (d)).
- GGV's explicit d = 3 solution: recovered by the cascade as the unique chart
  mu3 = 1 solution at a = -1/4 (C5), and its (P,Q) has [P,Q] = x^4 y + t x^3 (C2c).
- Homogeneous family A = a y^{2d}, q1 = y^d, mu = 0: the all-zero point of every
  weighted chart, present for every d and both a (Section 4).
- finite computation != universal proof: d <= 4 and the d = 5 charts are fixed-d
  facts; the only all-d statements are E1, E2, E4, E5 (proved symbolically with
  generic coefficients, degree-independent by inspection of which y-degrees enter).
- literature theorem != verified applicability: GGV's iff is used only in the
  direction "counterexample => solution with the Section 3 normalisation".
