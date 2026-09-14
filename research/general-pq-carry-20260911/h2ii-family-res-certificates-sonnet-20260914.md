# H2(ii): (Res_4) and (Res_5) decided exactly at (9,13) and (11,16)

Reviewed 14 September (GPT Luna, max effort; log `controller-uniform/reviews/h2ii-res-certs-sonnet.md`): CONDITIONAL-PASS with the certificate step UNSUPPORTED until res4_cofactors.txt and res5_cofactors.txt land and expand against the independently rebuilt generators (the committed msolve outputs record a black-box [1], a fixed-system replay, not a certificate); the fresh construction and the fixed j = 4, 5 builds are proved as computations; the reduction is correctly cited; the conclusion stays fixed at j = 4, 5, never uniform. Wording of the terminal claim corrected at integration. Evidence class: EXACT computation (char-0 unit ideal) with certificates PENDING.

14 September 2026 (Sonnet worker, packet h2ii-family-res-certificates; branch off `chris`).
Status of the terminal claim: **CONDITIONAL on r-collapse, the audited inputs of the two cited
notes, AND the still-running Nullstellensatz cofactor certificate** (msolve char-0 already
confirms the unit ideal for both systems exactly, in under one minute locally each; Singular
`liftstd` for the cofactors -- this project's own standard for what counts as a certificate, not
msolve's black-box claim -- had not finished after 16 minutes of wall time at commit time and is
left running on the clusters, job ids below, for a follow-up fetch). Once the cofactors are
committed and verified, the claim becomes **AUTHOR PROOF at (9,13) and (11,16), conditional on
r-collapse and the audited inputs**, exactly parallel to (5,7) and (7,10) in the equality-endgame
note. Both fixed cases decide **(Res_j) at both roots simultaneously** in one computation, by
treating x as a ring generator satisfying c_4(x)=0 (Q[x]/(c_4), c_4 irreducible for j=4,5) instead
of substituting two separate square roots. Checker `check_h2ii_family_res_certificates.py`
(SymPy only, own construction, 23 checks / 8.0 s default tier, 27 checks / 111 s with `--full`
for j=5; all currently PASS).

```
TERMINAL CLAIM: (Res_4) at (9,13) and (Res_5) at (11,16), decided exactly at both roots x of
  c_4(nu;1,x): the 2j-1 residue constraints R_i (i = 2..2j) in the j free modes gamma, together
  with the saturation "the tail P_1 of [v^-3] I_1 is nonzero" (1 - z P_1 = 0), form a system
  whose emptiness over C is certified by an explicit Nullstellensatz identity verified by exact
  expansion; combined with (Piv_j) (h2ii-family-uniform-fable-20260914.md Theorem 4.1, proved for
  every j) and Theorem 4.3 (h2ii-family-equality-endgame-opus-20260914.md), this gives: under
  r-collapse the residual system at (2j+1,3j+1) has no solution with kappa != 0, for j = 4, 5.
ESTABLISHED (cited with section): h2ii-general-m-endgame-opus-20260914.md (reviewed) secs 3,4,6;
  h2ii-family-equality-endgame-opus-20260914.md (reviewed) secs 1-4 (Definition (Res_j), Theorem
  4.3); h2ii-family-uniform-fable-20260914.md secs 1-4 (Theorem 4.1, (Piv_j) for every j; the free
  set c_(3j),..,c_(2j+2),c_(2j) at both roots); finite-moment-coordinates-all-m.md sec.2. r-collapse
  is a hypothesis throughout, as in every note upstream.
FIRST GAP: the Nullstellensatz cofactor certificate (Singular liftstd, jobs acluster 21750545 /
  scluster 2713947) had not finished at commit time (16 min wall, confirmed still actively
  computing, not stuck); msolve's char-0 `[1]:` result stands as the exact-but-not-yet-certified
  decision until the cofactors land in a follow-up commit. Beyond that: the UNIFORM-IN-j statement
  (Res_j for all j, hence r-collapse's B16 route in general) stays OPEN, unchanged by this note --
  two more fixed points of the family are decided, nothing about the closed form asked for in
  h2ii-family-uniform-fable-20260914.md sec.7.
FALSIFIER: a solution with P_1 != 0 (none found: msolve returns the unit ideal [1] for both
  systems); a construction mismatch against the audited j=2,3 forms (none: exact SymPy equality
  and SHA256 match, section 2); the hostile controls of section "Controls" below.
FORBIDDEN INFERENCES: a mod-p result as the decision (both runs are char 0); a timeout as
  emptiness (neither run timed out: 0.56 s and 39.18 s locally); "verified at j=4,5" as the
  uniform theorem; Groebner bases over Q beyond the packet's own msolve/Singular allowance;
  dropping a lower mode or a root.
CHECK: check_h2ii_family_res_certificates.py: rebuilds the j=4 (and, with --full, j=5) system from
  the definitions independently of check_h2ii_family_uniform_fable.py, cross-checks the j=2,3
  forms against the audited note by SymPy equality and SHA256, regresses Lemma 3.3 (P_1(0)=0),
  self-checks msolve's unit-ideal claim, and verifies the committed cofactor certificate by exact
  expansion when present (PENDING otherwise). 8.0 s default, 111 s with --full; well under the
  10-minute cap either way.
```

Notation as in the two upstream notes: m = 2j+1, n = 3j+1, nu = n/m, v = w - alpha, F = s^m +
sum_(i<=m-2) D_i s^i, G = sum_k c_k [F^(k/m)]_+, I_i = Res_s(G F_s F^(-i/m)). Free modes
gamma = (c_(3j), .., c_(2j+2), c_(2j)); c_4(nu;1,x) is the quadratic of Theorem 6.2 (general-m
note); (Res_j) asks whether V(R_2,..,R_(2j)) subset V(P_1) at each root x of c_4.

## 1. Own construction, independent of the Fable/Opus checkers

Built fresh from the definitions, not imported from `check_h2ii_family_uniform_fable.py`:

- **Fractional power series.** Phi(u)^a (a = k/m or -i/m) is computed by the logarithmic-derivative
  recurrence r y_r = a sum_(i=1)^r i phi_i y_(r-i) - sum_(j=1)^(r-1) phi_(r-j) j y_j, from
  Phi Y' = a Phi' Y, not the binomial convolution of the Fable checker's `upow`. Verified against
  (1+phi_1 u)^a = sum C(a,r) phi_1^r u^r by hand before use.
- **F_s directly.** F(s) = s^m + sum_i D_i(v) s^i is differentiated in s termwise (F_s = m s^(m-1)
  + sum_i i D_i s^(i-1)); no auxiliary u-series of Phi' is needed (an earlier draft used one and
  was replaced by this simpler, independently-checked route).
- **Both roots in one computation.** c_4(nu;1,x) is quadratic with two distinct roots (Theorem 6.2)
  that are irrational for j=3,4,5 (rational only for j=2: (5x-1)(5x-2)). Rather than substitute an
  explicit sqrt(disc) per root (the Fable checker's route), x is kept as a ring generator and every
  reduction modulo c_4 is a hand-written O(#terms) linear recurrence on the ring's own
  (monomial -> QQ) dict: x^k reduces to p_k + q_k x with (p_k,q_k) computed by
  p_k = q_(k-1) p_2, q_k = q_(k-1) q_2 + p_(k-1) from c_4's own coefficients, no sympy Poly/Expr
  call. This decides BOTH roots in a single elimination when c_4 is irreducible (j=3,4,5); the one
  reducible case (j=2) is handled by plain numeric substitution per rational root and used only as
  the cross-check of section 2.
- **kappa resolved before the graded loop.** kappa has torus weight 0 (Lemma 1.1, like x and
  delta) and is not a "new unknown" of any positive degree; it is solved from its own row
  ([v^-5] I_2 = kappa/5) up front, exactly like x, before the degree-graded elimination starts.
  (Omitting this step was the first bug found here; section 4.)
- **Graded elimination.** Equations and unknowns are grouped by the scaled degree of Lemma
  3.1/Prop 3.3 (own `deg_of`/`eqdeg_of`, matching the note's stated formulas, not its code); each
  degree's block is solved by ordinary pivot search and substitution (own loop, not the Fable
  checker's `Elim.run`).

## 2. Cross-check against the audited (5,7)/(7,10) results (j=2, j=3)

At j=2 the own elimination reproduces, at **both** roots x=1/5 and x=2/5, the exact three residue
forms of h2ii-family-equality-endgame-opus-20260914.md sec.5 (`[v^-2] I_2`, `[v^-1] I_3`,
`[v^-1] I_2` at x=1/5; `[v^-1] I_4`, `[v^-1] I_3`, `[v^-1] I_2` at x=2/5), term for term, verified
two ways: exact SymPy equality after expansion, and SHA256 of the canonical (`srepr`'d) expression
against the same hash computed from the note's quoted forms. Free modes [c6,c4] match (Piv_2). At
j=3 the own elimination gives free modes [c9,c8,c6] (matching (Piv_3)) and exactly 2j-1 = 5
leftover forms at weights 8..12, with R_9 = [v^-1] I_5 divisible by c9 as the note's sec.6
predicts (mode-weight parity: only odd powers of c9 can contribute to an odd-weight form since
c6, c8 carry even weight). Both checks are in the checker (P2-P4).

## 3. The j=4 and j=5 systems

Own elimination at j=4 gives free modes **[c12, c11, c10, c8]**, matching the Fable note's j=4
preview exactly, and exactly 2j-1 = 7 leftover forms (rows (8,-1) through (2,-1) in the checker's
labelling, weights 10 through 16), built in 6.3 s. At j=5: free modes [c15,c14,c13,c12,c10],
exactly 2j-1 = 9 forms, built in 66 s (the `--full` tier of the checker). Both free sets match the
uniform prediction "c_(3j),..,c_(2j+2),c_(2j)" of Theorem 4.1 exactly.

The decision system exported to msolve (own converter, self-verified by an independent re-parse
against the source expressions before every run) is: the 2j-1 residue forms, c_4(x) (rederived
here from [v^-4] I_(j+2), not copied from the reviewed note), and the Rabinowitsch saturation
1 - z P_1 with P_1 the (corrected, section 4) tail of [v^-3] I_1. Variables: gamma (j of them), x,
z. Both files committed under `formal/h2ii-family/certificates/` with SHA256:

| file | generators | variables | SHA256 |
|---|---|---|---|
| `res4.ms` | 9 | 6 | `3cb5486b468ab37b11850e0d349bb1c44aa567ed4d11f661bc9f95f350b3767c` |
| `res5.ms` | 11 | 7 | `a948bb721ac1a3e63c8b630e0ba91f919c0866bcddca60b0de4cf189ec7d61c4` |

## 4. Predictions and results, including a real bug found and fixed

Stated before the final run (this section records what was predicted, in the order it happened,
including the one place a prediction was wrong and why, per the evidence discipline of AGENTS.md):

- The own construction would reproduce the reviewed note's leading order exactly at j=2,3
  (kappa(x), c_4(x)): **matched**, first run (section 2 of the checker, P1).
- The own elimination would reproduce the reviewed (5,7) forms exactly at both roots of j=2:
  **matched** exactly, both by SymPy equality and by SHA256 (P2/P3).
- msolve char 0 on the j=4 system, locally, would decide (Res_4) inside the packet's 60 s local
  budget: **first attempt WRONG** -- the exported system was NOT the unit ideal: msolve's `-g 2`
  returned a 222-element reduced Groebner basis (not `[1]`), and the quotient ring's vector-space
  dimension (computed here from the basis's leading-monomial staircase: every one of the six
  variables has a pure power among the leading monomials -- c12^9, c11^8, c10^7, c8^5, x^2, z^4 --
  so the ideal is zero-dimensional by Macaulay's criterion) came out to 676. Read literally this
  is the FALSIFIER: a nonempty variety with P_1 != 0. Before reporting it as such, the explicit
  real solutions were extracted (a second msolve run, solving mode: `[0,[1,[[[0,0],[0,0],[0,0],
  [0,0],<x-interval>,<z-interval>],...]]]]`) and both real solutions had **gamma = 0 exactly**
  (all four free modes zero) -- but Lemma 3.3 (proved in the equality-endgame note and reproduced
  here as a regression, P5) says P_1(0) = 0 identically, so gamma=0 cannot satisfy 1 - z P_1 = 0
  for ANY z. The two objects were inconsistent, which located the bug: `p1()` substituted kappa's
  OWN solved value kappa(x) (from row (2,-5), needed for every other row) into
  `eqs[(1,-3)] = [v^-3]I_1 - kappa/3`, computing `P_1(gamma) - kappa(x)/3` instead of `P_1(gamma)`
  -- a nonzero CONSTANT shift, invisible at j=2,3 in section 2's checks because those checks never
  inspected P_1 away from the audited forms. At gamma=0 the shifted quantity is exactly
  `-kappa(x)/3 != 0`, which is exactly what msolve reported as "z = -3/kappa(x), gamma=0" -- a
  spurious solution of the WRONG system, not a real one. Fixed by excluding kappa from the
  substitution used to build P_1 and cancelling the literal `-kappa/3` term symbolically (section
  1's kappa-first-fix pattern applied a second time, to a different row). After the fix,
  `P_1(gamma=0) = 0` exactly at j=2,3,4 (checker P5, three regression checks), and msolve on the
  corrected `res4.ms` returns `[1]:` (unit ideal) in **0.56 s** and on the corrected `res5.ms` in
  **39.18 s**, both locally, both under the 60 s budget: **(Res_4) and (Res_5) hold at both
  roots.** The stale (buggy) cluster jobs (acluster 21750541/21750543, scluster 2713715) were
  cancelled/discarded before completion of any dependent step; nothing from them is used below.
- Singular `liftstd` for the cofactors: predicted to finish for these small systems (9-11
  generators, 6-7 variables, far smaller than the 69-generator (3,4) collapsed system that did not
  finish in 30 minutes per cas-pipeline-howto.md sec.5); submitted to acluster (job 21750545, j=4,
  6 h/100 GB budget) and scluster (job 2713947, j=5, 6 h/100 GB budget). **WRONG**: neither had
  finished after 16 minutes of wall time at commit time (single-threaded `std` over Q, as
  cas-pipeline-howto.md sec.3 warns is often the slow route; confirmed still actively computing,
  not stuck, via `ps aux` on the compute node -- 99.9% CPU, ~1.3 GB RSS and growing). Left running
  (not cancelled) for the controller or a follow-up worker to fetch with
  `controller-uniform/cas-pipeline/slurm/fetch.sh`-style commands once done; the cofactor files
  and this note's PENDING line should be updated in a follow-up commit, not by re-deriving the
  mathematics. Until then, (Res_4)/(Res_5) stand on the msolve char-0 result (exact for the
  written system: multi-modular over Q with no unlucky-prime dependence, `[1]:` returned in
  0.56 s and 39.18 s) plus this checker's independent self-check re-export, which is weaker than a
  cofactor certificate by this project's own standard (cas-pipeline-howto.md, "What `[-1]` means":
  "not a certificate object... The proof artefact is the cofactor identity `sum c_i f_i = 1`
  verified by expansion in a second engine").

## 5. What this does and does not establish

Combining the fixed-(m,n) decision here with the two proved-for-every-j inputs: (Piv_4), (Piv_5)
hold at both roots (Theorem 4.1, unconditional in j); (Res_4), (Res_5) hold at both roots by the
exact msolve char-0 computation (this note); therefore by Theorem 4.3, under r-collapse the
residual system at (9,13) and at (11,16) has no solution with kappa != 0 -- **CONDITIONAL on
r-collapse, the audited inputs, AND the cofactor certificate landing as predicted** (section 4);
once it does, this is **AUTHOR PROOF at these two fixed pairs**, exactly as (5,7) and (7,10) were
closed by the equality-endgame note. Nothing here decides j >= 6, nor r-collapse itself, nor B>20,
nor JC2. The closed
form of the R_e in j asked for in h2ii-family-uniform-fable-20260914.md sec.7-8 is not attempted;
the first unsupported inference for general j is unchanged from that note: "(Res_j) holds for
every j" has no proof here beyond j=2,3,4,5 individually.

## 6. Controls

- **Abhyankar (1,0)**, C = x^2 y (y+1)^3, D = x y (y+1), J(C,D) = C: no perfect-power step is taken
  anywhere in this note (sections 1-3 are residue calculus, linear algebra over Q[x]/(c_4), and a
  Groebner-basis emptiness decision over Q via msolve/Singular). The only power steps upstream
  (inside Key Lemma 4.5, used by the cited theorems) visibly use J = -kappa(r+w), F_m = M^m,
  gcd(m,n) = 1; this note never reaches the shifted chart, so the control does not apply here
  directly and is inherited, unchanged, from the two upstream notes.
- **Jacobian-zero composition** (kappa = 0): unaffected by this note; the leading row
  [v^-5] I_2 = kappa/5 forces delta = 0 at kappa = 0 (Fable/Opus P6/P7), so no tied configuration
  and no residual system exists there; not re-derived here since it is a property of sections 1-3
  of the upstream notes, unchanged by fixing j.
- **Both roots simultaneously**: by construction (section 1), not by symmetry assumption -- the
  Q[x]/(c_4) computation genuinely covers both roots of the irreducible quadratic in one
  elimination and one msolve/Singular run; j=2's two rational roots were checked individually
  (LinMod) as the audited cross-check, not as a shortcut for j=4,5.
- **The bug of section 4 is itself a hostile control that this note's own construction failed
  and then passed**: a wrong "P_1" produced a nonempty variety at gamma=0 that directly
  contradicted the (proved, audited) Lemma 3.3; the inconsistency was the falsifying signal, and
  the repair is verified by the same regression (P5) now permanently in the checker, at j=2,3,4.
- Completion control f+alpha w, max's finite-row family, the (32,48) near-Keller control, the
  extreme-row control, the automorphisms P=x+y^n, Q=y+P^k: excluded before the residual system as
  in the upstream notes; nothing here changes their status.

## 7. Checker

`check_h2ii_family_res_certificates.py`, SymPy only, no repository imports. Default tier (8.0 s):
P1 leading order at j=2,3 from this construction; P2/P3 j=2 exact reproduction of the audited
(5,7) forms at both roots (SymPy equality + SHA256); P4 j=3 structural checks ((Piv_3), 5 forms,
c9-divisibility); P5 j=4 build (free set, form count, timing) plus the Lemma 3.3 regression
(P_1(0)=0) at j=2,3,4; P6 the (Res_4) msolve self-check (fresh export, `-g 2`, unit-ideal basis)
and the committed cofactor certificate verified by exact expansion (PENDING if not yet committed).
`--full` (111 s total) adds the j=5 build and its own msolve self-check. No Groebner basis is
computed inside the checker over more than the packet's local allowance; no mod-p run is used as
a decision anywhere.

Upstream: h2ii-general-m-endgame-opus-20260914.md (reviewed) secs 3,4,6;
h2ii-family-equality-endgame-opus-20260914.md (reviewed) secs 1-4; h2ii-family-uniform-fable-
20260914.md secs 1-4,7 (Theorem 4.1, first gap); finite-moment-coordinates-all-m.md sec.2. No
claim on r-collapse, H2(i), B>20 or JC2; (Res_4) and (Res_5) are fixed-(m,n) exact computations.
