# Hostile screen — family INV-B-fibres (7 proposals)

Screener route, Opus 5, 20 September 2026. `/home/ert/proj/jc2` read READ-ONLY.
Framework `00-framework.md`, filter §4 strict. Greps re-run by me (§8), not copied from
the author — one overturns an author claim. **Verdicts:** EXECUTE 2
(`-1`, `-5`); MERGE 4 (`-2`→S08, `-4`→S07, `-6`→S04, `-7`→S07); PARK 1 (`-3`). No KILL —
no false premise in the family, but three items are already in the repository and one
has no exclusion content.

## 1. INV-B-fibres-1 — A^1-component rigidity — **EXECUTE**

**Proof re-derived independently; correct.** `C` is smooth (`dP` nowhere zero), closed,
abstractly `A^1`, hence an embedded polynomial `A^1`; AMS rectifies it to `{x=0}`. `P-c`
vanishes there to order exactly 1 (order `>=2` gives `dP|_{x=0}=0`), so `P-c=xG` with
`x` not dividing `G`; then `P_y|_{x=0}=0`, `P_x|_{x=0}=G(0,y)`, and
`J|_{x=0}=G(0,y)Q_y(0,y)=1` forces both constant. So `Q(0,y)=lambda y+const`, `d_C=1`,
and the one puncture is a pole of `Q|_C`, so `E_C=0` **directly, without the unreviewed
(FIB)**.

**Hostile checks passed.** Not a detector (passport exclusion). Keller used twice in
named places (submersivity; constancy of `J`). The mutation `F_2=(x,xy^2+y)` (`J=2xy+1`,
same `A^1` fibre, `d_C=2`) shows constancy of `J`, not quasi-finiteness, is
load-bearing. Ledger: the only AMS hit (3906-3908) rectifies a whole **irreducible
fibre** under "all closed fibres irreducible"; the component version is absent and
`blocked_inferences` has no AMS entry.

**Caveat binding on the executor.** The corollary "`E(c)>=sum_i m_i>0`, so no fibre is a
union of lines, so `chi(F_gen)<=0`" is **conditional on (ESC) = seed S02** (unreviewed
(F)). `d_C=1` / `E_C=0` is unconditional.

**Execution task.**
1. Full proof: for a Keller pair, any `c`, every component `C` of `{P=c}` with
   `C iso A^1` has `deg(Q|_C)=1`, one puncture, a pole. Cite AMS at theorem
   level and verify its hypothesis (smooth closed embedded `A^1`).
2. Symmetric `Q`-statement, and: a fibre that is a disjoint union of `A^1`s has
   `mu` = number of components and `E(c)=0`.
3. Controls, commands and output pasted: positive `(x,y+x^3)`; mutation
   `(x,xy^2+y)`; reducible control `P=x(1+xy)` at `c=0` (`{x=0} iso A^1`,
   `{xy=-1} iso C^*`) — check the `A^1` part for every `Q` with `J(P,Q)`
   constant nonzero, or record that no such `Q` exists.
4. Packet separates the unconditional statement from the (ESC)-conditional
   corollary; consumers S04, S08.
5. Check JEL93 / Kaliman at theorem level before any novelty claim.

## 2. INV-B-fibres-2 — Riemann-Hurwitz on Sigma — **MERGE into S08**

**Identity correct, author's sketch is not.** "`Sigma_a^nu -> h_i^nu` unramified" is
**false** at infinite places lying over affine values: etaleness controls only affine
points of `Sigma`. Correct bookkeeping: over affine `xi`, `delta_a = #affine preimages +
sum_{p at inf over xi} e_p`, so `Delta_a = sum_{p at inf over affine values} e_p`; over
infinity of `h_i^nu` the ramification sum is `delta_a - n_inf'`; with `n_a = n_inf' +
n_aff-inf`, Riemann-Hurwitz gives `2g_a-2 = -delta_a + Delta_a - n_a`. An executor
copying the sketch writes a wrong proof.

**Why MERGE.** Already in the repository: `Hurwitz|companion` finds route-ledger
3769-3800, `R30_RETAINED_COMPANION_HURWITZ_RECORD` (packet 188, review 188) — base
change to `D_i^nu`, closure in the finite normalizer, degree `mu-m_i=d_i`, finite
ramification where retained branches meet missing boundary points, infinity as a
separate Hurwitz term, plus own/cross corrections `B-beta` this proposal omits. Packet
189 already derives consequence (ii) more sharply.

**Merged instruction for S08.** Start from 188/189, do not re-derive. Keep only `Delta_a
= sum_{p at inf over affine values} e_p` and `g_a>0 => Delta_a >= 2g_a` as a correction
to 188; heed the `2g_C=R_int+R_inf` infinity warning. The author's own gap (no
`delta>=2` control) is binding.

## 3. INV-B-fibres-3 — polar carries a unit — **PARK**

**True and trivial.** On `Gamma={P_y=0}`, `J=P_x Q_y=1`, so `P_x` is a unit of
`O(Gamma)`; principal divisors have degree 0; one place at infinity forces
`P_x|_{Gamma_0}` constant.

**Why parked.** The dichotomy follows from `{P_x=P_y=0}=empty` alone — a **P-only**
hypothesis; `Q_y=1/P_x` merely names the inverse of an already invertible function.
Framework §4: P-only arguments are killed by Briançon's critical-point-free polynomial,
which satisfies the dichotomy too. The standing control `P=x(1+xy)` (`P_y=x^2`,
`Gamma_0={x=0}`, `P_x|=1`) already realizes case (i) for a critical-point-free
non-variable `P`, so case (i) excludes nothing. The missing step — "(i) and (ii) jointly
impossible for a Keller pair" — is a universal forcing statement, i.e. a detector.

**Reopen condition.** (R3a) exact computation on Briançon's polynomial plus a Bezout
argument turning `Gamma_0 subset {P_y=0} cap {P_x=lambda}` into a bound on `deg Q` (not
`deg P`); or (R3b) a statement using `Q` beyond `Q_y=1/P_x` — `Q_x|_{Gamma_0}` is not
fixed by `J=1` and is the only pair-content left. Either way re-check the three polar
`blocked_inferences` first.

## 4. INV-B-fibres-4 — puncture budget at infinity — **MERGE into S07**

**Arithmetic checked, right.** `sum_p max(a_p,b_p)=deg` verified on `xy=c`, `y=x^2`,
`y^2=x^3`; the escaping-place count `r sum_i m'_i T_i` follows from the framework local
model at `I=1`; the chain `sum_i m'_i T_i <= K - mu/(Krs)`, `k <= K-1`, `mu <= (1-1/K)
deg P deg Q` is valid algebra given its inputs.

**Why MERGE.** Every non-trivial input is (ESC) = seed **S02**, and the output is an
inequality chain from Jelonek + Chau + Heitmann + (ESC) + the plane-curve genus formula
— verbatim the scope of **S07**.

**Merged instruction for S07.** Add `T_i = sum_{j: h_j=h_i} f_j` as an explicit column —
the one new ingredient, since the repository's degree bounds use `m_i = sum_j e_j f_j`
but never `T_i` alone. Require (a) (ESC) marked CONDITIONAL throughout; (b) the `T_i=1`
case checked against `JEL93-T15` read from `docs/literature-statements.yaml`, not
memory; (c) control `G_2=(xy,y^2)` recomputed and pasted; (d) `mu <= (1-1/K) deg P deg
Q` stated as a bound only.

## 5. INV-B-fibres-5 — `x dy` exact on every fibre component — **EXECUTE**

**Verified and sharpened; strongest item in the family.** `d(Q dP)=-dx^dy` and `d(x
dy)=dx^dy`, so `Q dP + x dy` is closed on `A^2`; the polynomial de Rham complex of
`C[x,y]` is exact in degree 1, so it is `dR`, `R` polynomial. On a component `C` of a
fibre of `P`, `dP|_C=0`, hence `x dy|_C=d(R|_C)` with `R|_C` **regular**: the class of
`x dy` in `H^1_dR(C)=Omega^1(C)/dO(C)` (dimension `2g_C+n_C-1`) vanishes.

**EXACT-COMPUTATION (run by me), `screen_invB_period.py`, sympy 1.14.0:**
```
$ python3 screen_invB_period.py
LHS-RHS numerator reduced mod (Y^2-(x^3+ax+b)) = 0
=> x dy = (3/5) d(xy) - (2/5)(a x + 3b/2) dx/y   on C   : True
```
On `C: y^2=x^3+ax+b` (smooth, `g=1`, one place at infinity, `dim H^1_dR=2`, basis
`dx/y`, `x dx/y`) this gives `[x dy] = -(2a/5)[x dx/y] - (3b/5)[dx/y]`, **nonzero unless
`a=b=0`** (the singular cusp). So no smooth plane cubic in Weierstrass position is a
fibre component of a Keller `P`. Here `n_C=1`, so the `R17` residue conditions are
**vacuous** and the whole obstruction is the `2g` period part — settling the author's
novelty question: `R17_LIOUVILLE_RESIDUE_INVARIANT` (proof-graph 691) is `Res_gamma(x
dy)=0`.

**Not a detector.** A computable obstruction on one curve with its embedding, biting
where the repository is open: route-ledger 3753 excludes genus 1 only *after* importing
Kaliman's irreducible-fibre theorem and a finite nonvertical direction, by a different
mechanism (`Omega^1=B dQ`), and records genus `>=2` as open. The period obstruction
needs neither import and works componentwise.

**Execution task.**
1. Prove exactness in full, including vanishing of `H^1` of the *polynomial*
   de Rham complex of `C[x,y]` (not "A^2 is contractible").
2. Define `Ob(C) := [x dy] in H^1_dR(C)`; it must vanish for every component of
   every fibre of `P` and `Q`, and only `n_C-1` of its `2g_C+n_C-1`
   coordinates are `R17`.
3. Extend the computation to `y^2=f_3(x)`, `y^2=f_4(x)` (`g=1,n=2`) and
   `y^2=f_5(x)` (`g=2`); paste commands and output; report where `Ob=0`.
4. Decide: **does `Ob(C)=0` for a smooth affine plane curve with one place at
   infinity force `g_C=0`?** Prove it or exhibit a counter-curve; either is a
   result.
5. Is `Ob` automorphism-invariant as a class, or only up to the `R17` scaling
   `delta` (`X dY - delta x dy` exact)?
6. Controls: positive `P=x` (`H^1=0`); mutation, a non-Keller pair where
   `Q dP + x dy` is not closed; the elliptic curve as negative control.
7. Consumers S08 (genus column) and S12. Do NOT claim genus-`>=2` closed.

## 6. INV-B-fibres-6 — passport-region enumeration — **MERGE into S04**

Seed **S04** is literally this enumeration with the constraint list spelled out. It
consumes idea 4 (→S07) and idea 1's (ESC)-conditional corollary, so it cannot run before
S02 and S07. Merged instruction for S04: keep the list, tag each row's provenance
(established / (F)-conditional / imported), and run the enumeration twice, with and
without the (F) constraints, so its dependence on unreviewed identities is visible.
Quote `no_fixed_degree_result_unrestricted_jc2` and
`fixed_degree_f2_exclusion_would_not_settle`: a nonempty region is not evidence for a
counterexample, an empty sub-region is a sector filter only.

## 7. INV-B-fibres-7 — singularity budget of `h_i` — **MERGE into S07**

Classical genus formula on Chau's parametrization: `sum_{affine} delta_p = (m'_i
s-1)(m'_i s-2)/2 - delta_infinity`. The author's own caveat is decisive:
`delta_infinity` is not determined by `(r,s,m'_i)`, so this is an upper bound only, and
the "decisive test" merely re-verifies the classical genus formula on toy
parametrizations — it tests nothing about Keller pairs. S07 already names the
plane-curve genus formula. Merged instruction: carry it as the `S_F` singularity column
with `delta_infinity` a named unknown; do **not** reuse it as a node exclusion
(`chau_polynomial_parametrizations_common_point_at_infinity` is REFUTED as a closer; the
`d_0,d_c` control saturates these counts).

## 8. Greps I re-ran (evidence)
- `abhyankar|rectif|AMS|affine[- ]line`, route-ledger: 108, 212, 1429, 2796,
  3892, 3906-3908, 4037, 4365; only 3906-3908 is AMS, whole-fibre under "all
  closed fibres irreducible" → idea 1 unblocked.
- `Hurwitz|companion` (the grep the author omitted): 3769-3800+,
  `R30_RETAINED_COMPANION_HURWITZ_RECORD` 188/189 → idea 2 already present, in
  stronger form. Decisive finding of §2.
- `x dy|liouville|R17`: one unrelated route-ledger hit (71); proof-graph 687-697
  gives `R17` = `Res_gamma(x dy)=0`, residues only. `period|de Rham`: 2370-2448,
  2612, 2958, 3533, 4171 are all target-tube / target-complement / at-infinity,
  none a source-fibre de Rham class → idea 5 unblocked.
- `jelonek`, route-ledger: **zero hits** (bound only in
  `docs/literature-statements.yaml`) → idea 4's bound never transcribed.
- `polar.*unit|P_x.*unit`: 1125, 1126, 1273, all `q=3 (2,3;2)` local budgets →
  idea 3 parked on exclusion-content grounds, not ledger grounds.
- `blocked_inferences` from `proof-graph.yaml:7618`: three polar entries
  (idea 3); `finite_punctures_imply_brieskorn_coherence` and
  `aggregate_residue_replaces_individual_punctures` are local-cokernel/pole-
  ladder and do not cover idea 5's global class;
  `chau_polynomial_parametrizations_common_point_at_infinity` (idea 7);
  `no_fixed_degree_result_unrestricted_jc2` (idea 6); the `2g_C=R_int+R_inf`
  infinity warning (idea 2).

## 9. What this screen does NOT claim
Nothing here closes or advances JC2. Idea 1's unconditional part may be classical; idea
5's genus-1 exclusion holds only in Weierstrass position (embedding-dependent) and
whether `Ob(C)=0` forces genus 0 is OPEN; every (ESC)/(FIB)-dependent consequence stays
conditional on unreviewed seed S02.
