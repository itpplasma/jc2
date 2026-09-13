# Adversarial independent review: the two (3,5) corner notes

Reviewer: independent adversarial lane (Opus), 14 September 2026.
Repository `/home/ert/proj/jc2`, branch `chris`, commit `d7aef41`, read only;
no repository file was modified and no state-changing git command was run.
All output is under
`/tmp/claude-1000/-home-ert-proj-jc2/1921d3ff-205c-4b94-934e-be184602f9d8/scratchpad/opus-review-wall/`.

Notes under review:

- **(A)** `research/general-pq-carry-20260911/alpha-greater-than-one-cover-chart-test.md`
  with `check_alpha_greater_than_one_cover_chart.py`
  (SHA256 `a7b64e20…` as recorded in the note).
- **(B)** `research/general-pq-carry-20260911/ggv-corner-tables-beyond-table-two.md`
  with `check_ggv_corner_tables.py`
  (SHA256 `0a12271e…` as recorded in the note).

Primary source: Guccione–Guccione–Valqui, *On the shape of possible
counterexamples to the Jacobian Conjecture*, arXiv:1401.1784v3, read from the
supplied local TeX (`scratchpad/gpt-LA/ggv-v3.tex`).

Provenance note: the branch advanced to `6d20596` while this review ran
(`d7aef41` is still an ancestor). Both reviewed notes, both checkers and
`g2-delta2-higher-root-reduction.md` are **byte-identical** at `d7aef41` and at
`6d20596`; only `PLAN.md` §8 (a T6 literature calibration paragraph) and three
new unrelated files changed. Nothing in this review depends on that drift.

Artifacts produced by this review:

- `review_oracle.py` — 164 independent checks, **all pass**. It imports neither
  supplied checker. Its GGV sieve is validated *against GGV's own published
  tables* (Table 1 in the proof of Prop. 6.5, Table 2 in the proof of Thm. 7.11)
  before being used on anything else; both are reproduced row for row.
- Both supplied checkers were also re-run on this machine and pass
  (`check_alpha_greater_than_one_cover_chart.py`: `PASS: 2726 exact checks`;
  `check_ggv_corner_tables.py`: `FINAL: ALL … CHECKS PASSED`). Passing checkers
  is not the issue; the issue is what the checkers do **not** check.

---

## 0. Headline

1. **Note B is right and note A is wrong about the (3,5) d-range.** The literal
   (3,5) chart is **excluded at d = 3, 4 and 5**; the first surviving degree is
   **d = 6**, with `A_0 = (18,30)`, direction `(2,-1)`, `A_0' = (3,0)`,
   `R = x^3 (x y^2 - lambda)^15`.
2. **The deciding hypothesis is NOT the active-gcd parity condition** (note B's
   own reconciliation sentence names the wrong cause) **and NOT a minimality
   assumption** (neither note uses one). It is whether GGV's necessary corner
   conditions are applied *only* in the literal coordinates (note A) **or also
   after the weight-(2,-1) Laurent change `(x,y) = (X^2 Y, X^{-1})`** (note B).
   That change is **GGV's own map**: it is exactly the `phi = psi_2 o psi_1`
   used in the proof of **Proposition 6.9** (`impossibles`), where GGV compute
   `en_{1,0}(phi(P)) = (2a-b, a)` for `en_{2,-1}(P) = (a,b)`. Note A never
   applies it; note B does.
   The reason `d = 4` is the *only* disputed value is sharp and worth stating
   on its own: `d = 3` and `d = 5` fall to the literal `L^{(2)}` power test of
   **Prop. 7.8(2)**, which bites exactly when the face is at most an `m`-th
   power, i.e. when `gcd(rho r_0, s_0, e_1..e_t) = 1`. At `d = 4`,
   `A_0' = (2,0)`, that gcd is `gcd(4, e_i) >= 2` for **every** partition the
   face equation allows, so **Prop. 7.8(2) is silent at `d = 4`** — note A's
   own §4 observes this ("its common face root must be a proper power in that
   ring") and then stops. The transfer is the only tool left, and it works.
3. Note A's d=4 statements are **conditionally correct but vacuous**: the
   corner `(12,20)`, its two faces `x^2(T-lambda)^10` and
   `x^2(T-lambda)^8(T-2lambda)^2`, and the (2,3) Laurent systems (116 / 270
   parameters) all describe an **empty case**.
4. Note A's **load-bearing negative result for H5 survives intact**:
   `ord_w F = -3p/2` is independently verified and does **not** depend on `d`
   at all. H5 remains a Laurent-system problem; only its first target corner
   moves from d=4 to d=6.
5. Consequence for `PLAN.md`: H5's concrete seed ("starting with the (3,5)
   corner (12,20), direction (2,-1), faces …, where the complete (2,3) Laurent
   systems (116 and 270 parameters) are already constructed") must be rewritten
   to the d=6 corner `(18,30)` / `R = x^3(xy^2-lambda)^15`. T2's open item
   "reconcile the (3,5) d-range with the wall test's d=4 corner (12,20)" is
   hereby resolved in favour of note B.

---

## 1. The reconciliation, with the deciding hypothesis named

### 1.1 What the two notes agree on

Both notes derive, independently and correctly, for the literal (3,5) chart at
degree `d` (so `B_1 := (1/m) en_{1,0}(P) = (3d, 5d)`, `m = p/d`, `n = q/d`):

- `d = 2` is impossible (Thm. 7.11 with Prop. 6.1(9): `v_{1,1}(B_1) = 16 <= 20`
  forces `A_0 = (4,12)`, whose second coordinate 12 exceeds `5d = 10`).
  GGV Cor. 7.9 (`gcd(3d,5d) = d > 2`) gives the same more cheaply.
- The **chain-divisibility lemma** (Thm. 7.6(3),(7),(8) + Rem. 5.12 + the proof
  of Cor. 7.9, which identifies the last regular corner as
  `A_k = (1/m) en_{1,0}(P)`): if `A_0` is not the top corner then
  `q_0 | d_k | gcd(3d,5d) = d`, `q_k | d`, `q_k` does not divide `q_0`, with
  `q_0 > 2` (6.4(4) + 7.8(4)). That is impossible when `d` is 1, 2, a prime,
  or 4. Hence `A_0 = (3d,5d)` for `d <= 5`; at `d = 6` an off-top corner is
  possible only with `q_0 = 3`.
  *(oracle 2.0.1–2.0.24, 2.1–2.7; note A's P8 and note B's "successor
  divisibility lemma" are the same lemma, and both are correct.)*
- At `d = 3`: the only arithmetic survivor is `A_0 = (9,15)`, `(rho,sigma) =
  (2,-1)`, `A_0' = (2,1)`, `L = 7`. *(oracle 3.6)*
- At `d = 4`: the only arithmetic survivors are `A_0 = (12,20)`,
  `(rho,sigma) = (2,-1)`, `A_0' in {(2,0),(3,2)}`, with `L = 10, 9`.
  *(oracle 3.7 — note A's table and note B's "geometric tuples" table agree
  exactly, and my independent lattice enumeration agrees with both.)*
- `A_0' = (3,2)` at d=4 is excluded by the Prop. 7.8(2) power test (the face
  would have to be a proper power in `L^{(2)}`, forcing all multiplicities even
  against an odd sum 9). *(oracle 3.12–3.13)*
- `d = 3` is excluded by the same power test. *(oracle 3.10–3.11)*

The same test also excludes `d = 5` (both branches `A_0' = (3,1)` and `(4,3)`
have cover power 1) and, at `d = 6`, the branch `A_0' = (5,4)` and the two
off-top corners `(9,12)`, `(15,21)` *(oracle 3.14–3.18, 3.21, 3.23)*.

So the disagreement is **not** in the arithmetic sieve, **not** in the power
test, and **not** in the face classification. It is a single extra step, needed
at exactly one value of `d`:

| d | literal power test (7.8(2)) | verdict before the transfer |
|---|---|---|
| 3 | cover power 1 → applies | excluded |
| 4 | cover power `gcd(4,e_i) >= 2` → **silent** | **survives — the whole dispute** |
| 5 | cover power 1 → applies | excluded |
| 6 | cover power 3 at `A_0'=(3,0)` → silent there | survives |

*(oracle 3.19–3.23)*

### 1.2 The extra step, and why it is legitimate

Note B transforms by

```
(x,y) = (X^2 Y, X^{-1}),   inverse  X = 1/y,  Y = x y^2,   Jacobian = 1
x^i y^j  |-->  X^{2i-j} Y^i        (injective on exponents, no cancellation)
```

This is **not an extra hypothesis invented by note B**. It is literally the map
GGV use in the proof of Prop. 6.9, where they prove for
`en_{2,-1}(P) = (a,b)`:

```
en_{1,0}(phi(P)) = (2a-b, a),
[phi(P),phi(Q)] = 1,
v_{1,-1}(en_{1,0}(phi P)) = a-b < 0,
v_{1,0}(phi P)/v_{1,0}(phi Q) = v_{2,-1}(P)/v_{2,-1}(Q) = m/n     (6.1(3))
v_{1,1}(phi P)/v_{1,1}(phi Q) = v_{3,-1}(P)/v_{3,-1}(Q) = m/n     (6.1(8))
```

i.e. exactly note B's "`v_{1,1}(Ptilde) = v_{3,-1}(P)`, Proposition 6.1(8)
gives the necessary ratio `m/n`; the `(1,0)` ratio is given by 6.1(3); the
inequality `d - 3d < 0` verifies the remaining `(m,n)`-pair hypothesis". Every
clause of note B's justification matches GGV's own proof clause by clause.
*(oracle 4.1–4.6)*

Two further points that make the step airtight:

- **`L^{(1)}` is enough.** `phi(P)` lies in `L^{(1)} = K[x^{±1},y]`, and GGV's
  Def. 4.4 defines a *standard `(m,n)`-pair* precisely as an `(m,n)`-pair with
  `P,Q in L^{(1)}` and `v_{1,-1}(st_{1,0}(P)) < 0`. Props. 6.1, 6.4, 6.5, 6.7,
  7.6, 7.8, 7.11 are all stated for a standard `(m,n)`-pair with no `L`
  restriction; only Prop. 6.9 carries "in `L`", and 7.11's proof invokes it in
  a single row (`A_0 = (8,12)`, `(rho,sigma) = (2,-1)`) that does not occur at
  `v_{1,1}(A_0) = 16`. So no `L`-only result is smuggled in.
  *(oracle 4.9: the only `A_0` with `v_{1,1} = 16` allowed by 6.4(3), 6.7,
  7.8(4) is `(4,12)` — Thm. 7.11 is not even needed at d=4.)*
- **Prop. 5.20's standardising automorphism really is a translation.** Its
  proof's final bullet reads `varphi(x) = x` and `varphi(y) = y + lambda`, and
  the proof reaches that bullet through Props. 5.16/5.18 (Case II.b) or the
  Case III proposition — both of which supply a translation. Note B's reading
  ("Proposition 5.20 standardizes this pair by a translation of `Y` alone") is
  correct.

### 1.3 The d=4 exclusion, spelled out

Literal data: `A_0 = (12,20)`, `A_0' = (r_0,s_0) in {(2,0),(3,2)}`,
`(rho,sigma) = (2,-1)`, `l_{2,-1}(P) = lambda_P R^m` with
`R = x^{r_0} y^{s_0} p(xy^2)`, `deg p = L = 12 - r_0`, `p(0) != 0`
(Prop. 6.4's proof).

1. Under `phi`, `R |-> X^{2 r_0 - s_0} Y^{r_0} p(Y) = X^{d} Y^{r_0} p(Y)`, so
   `l_{1,0}(phi P) = lambda_P X^{4m} (Y^{r_0} p(Y))^m`. *(oracle 4.5)*
2. `(1/m) en_{1,0}(phi P) = (2*12-20, 12) = (4,12)`, `v_{1,1} = 16`.
   *(oracle 4.6)*
3. Prop. 6.5 gives `v_{1,1}(A_0^new) >= 16`; Prop. 6.1(9) gives
   `v_{1,1}(A_0^new) <= 16`. Hence equality, and the only admissible point is
   `A_0^new = (4,12)` (Thm. 7.11 agrees, with `(4,-1)`, `gamma = 3`,
   `en(F) = (3,9)`).
4. GGV's own `st`/`en` convention (Notation 2.9: first and last point of the
   face met when running **counterclockwise** along the boundary of `H(P)`)
   gives the monotonicity
   `v_{1,1}(en_{rho,sigma}(P)) <= v_{1,1}(st_{1,0}(P)) <= v_{1,1}(en_{1,0}(P))`
   for every `rho > 0 > sigma` — I verified this by brute force over 4000
   random lattice supports *(oracle 0.5)*. Therefore
   `B_0^new = B_1^new = (4,12)`: **no right vertical edge**, so
   `l_{1,0}(phi P)` must be a monomial in `Y` after standardisation.
   (Cor. 7.10 gives the same conclusion; its hypotheses `A_0 = (1/m)st_{1,0}(P)`
   and `A_0 = (q,b)` with `q = 4 = denominator(mu)` are both met here.)
5. But `Y^{r_0} p(Y)` has the root 0 with multiplicity `r_0 >= 2` **and** at
   least one nonzero root of `p`, so it has at least two distinct root loci and
   no translation `Y -> Y + lambda` makes it a monomial. **Contradiction.**
   *(oracle 4.10–4.11)*

Equivalent quantitative form, which is how my oracle runs it: standardness
(`v_{1,-1}(st_{1,0}) < 0`, Def. 4.4) forces the translation root to have
multiplicity `e > d`, and step 3–4 force `d + e >= 16`, i.e. `e >= 12`; but
`e <= max(r_0, 3d - r_0) <= 10`. *(oracle 4.12)*

The same machine gives, for the literal (3,5) chart:

| d | transformed endpoint `(d,3d)` | verdict |
|---|---|---|
| 2 | (2,6) | excluded |
| 3 | (3,9) | excluded (also by GGV Prop. 6.9 first clause: `v_{2,-1}(A_0) = d <= 3`) |
| 4 | (4,12) | **excluded** |
| 5 | (5,15) | excluded |
| 6 | (6,18) | **survives**, only with `A_0' = (3,0)`, `A_0^new = (6,15)`, largest multiplicity exactly 15 |

*(oracle 4.7, 4.8, 4.13)*

Note the clean pattern: `v_{2,-1}(A_0) = v_{2,-1}(3d,5d) = d`. GGV's published
Prop. 6.9 already says `d >= 4` for this chart. Note B's argument is the next
step of the *same* published technique and says `d >= 6`.

### 1.4 So which hypothesis separates the notes?

**Not** the active-gcd parity condition. Note A's parity condition (`g = 2`
divides `p` and `q`, hence `d` is even, and `g < d` gives `d >= 4`) only
*removes* odd `d`; it cannot *produce* `d = 4`. Note B's own summary sentence —
"the two lanes' d-ranges differ because of the active-gcd parity condition used
there; reconcile in review" — **misidentifies the cause** and should be
corrected.

**Not** minimality. Neither note assumes GGV degree-gcd minimality; both say so
explicitly, and none of Props. 6.1–6.7, 7.6, 7.8, 7.11 needs it. Only
Rem. 7.14's `B <= 50` and Cor. 7.9's "`B != p`, `B != 2p`" clause refer to the
global minimum `B`, and neither note uses those as an oracle. (Correct — see
the corroboration note in §4.)

**The separating hypothesis is:** *at which corner is the necessary-condition
package evaluated?* Note A evaluates GGV's starting-triple conditions only for
the literal pair in `L = K[x,y]`. Note B additionally evaluates them for the
Jacobian-preserving image in `L^{(1)}` under the weight-`(2,-1)` map — the map
GGV themselves introduce for exactly this purpose. Once `A_0` sits on a
`(2,-1)` face, that image is forced to be another standard pair and its own
`A_0` must again satisfy Props. 6.5/6.7/7.11, which the literal data cannot
supply below `d = 6`.

Put as a one-line rule for the project: **a `(2,-1)` primitive direction is
never terminal — always push it through GGV Prop. 6.9's map and re-apply the
corner package.** Note A stops one step early.

---

## 2. Note A — per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| A1a | cover Jacobian `J_{r,w}(F,G) = -3 kappa w` | **PASS** (oracle 6.11–6.14) |
| A1b | deck action `(r,w) -> (zeta^2 r, zeta^2 w)`, invariance iff `i+j = 0 mod 3` | **PASS** (oracle 6.15–6.16) |
| A1c | primitive cover root is exactly `r = x t^5` (no `B(t)`) | **CONDITIONAL PASS** |
| A2a | `ord_w F = -3p/2` with nonzero leading polar coefficient | **PASS** (oracle 6.2–6.5) |
| A2b | effective root polar: `Rtilde = -4c^3 w^{-3} + 9c^2 r^2 w^{-2} + O(w^{-1})` | **PASS** (oracle 6.6–6.10) |
| A2c | the inference "`P,Q` integral over `C[x,R]` ⇒ transforms in `C[r,w]`" is refuted | **PASS** |
| A2d | `ord_w G = -3q/2` | **CONDITIONAL PASS** |
| A3a | `d = 2` excluded | **PASS** |
| A3b | active `g = 2` forces `d` even | **PASS** (parity only; see §1.4) |
| A3c | "the chain divisibility theorem excludes (9,15)" | **LABELLING ERROR** |
| A3d | `d = 3` excluded | **PASS** (and GGV Prop. 6.9 gives it outright) |
| A3e | **at d=4 the corner is `A_0 = (12,20)`, `A_0' = (2,0)`, direction `(2,-1)`** | **FAIL as a live corner; PASS as a conditional** |
| A3f | exactly two necessary faces `x^2(T-λ)^10`, `x^2(T-λ)^8(T-2λ)^2` | **PASS as a conditional; VACUOUS** |
| A4 | finite Laurent systems at (m,n)=(2,3): rows, term and parameter counts | **PASS (arithmetic); VACUOUS** |
| A5 | the polynomial-only invariant variant is inconsistent | **PASS** (oracle 6.17) |

Details on the non-plain verdicts.

**A1c (conditional).** The exact root `r = x t^5` is deduced from the
repository's Type II root normal form, `g2-delta2-higher-root-reduction.md`
eq. (12) (`D = x^3y^5 - 3c x y^2 + x^2(a3 y^3 + …) + x(b1 y + b0) + d0`, so `D`
has no `y^4` term), plus the strict-slope theorem of
`active-gap-two-finite-source-model.md` §5 with `(A,B,k,E,H) = (1,5,3p,9,2)`,
`M = BH - AE = 1 < 9`. I verified the arithmetic of that application by hand:
the cover substitution `x = eps^9`, `t = eps^{-2} Z` sends `x^a y^b` to
`eps^{9a-6b} Z^{3b}`, and `3p + 9a - 6b >= 0` is exactly the Type II support
half-plane `2b - 3a <= p`. I did **not** re-audit either source theorem; they
are prior PROVED-HERE-scoped repository inputs. I did verify that note A's
displayed `Dtilde` is the exact substitution of (12) (oracle 6.10).

**A2d (conditional).** The `P` side is fully verified. The `G` side is argued
from the common effective-root theorem (`(Q^{2/q})_+ = R + const`) or from
applying the Type II face classification to `Q`; both are scoped repository
inputs, not re-derived here. The claim is plausible and internally consistent,
but it inherits their scope.

**A3c (labelling error).** In note A's summary, "the chain divisibility theorem
excludes (9,15)" is wrong in its own terms: the chain-divisibility theorem
*establishes* `A_0 = (9,15)` at `d = 3`; the exclusion is done later in §4 by
the Prop. 7.8(2) power test. The body is correct; the summary mislabels it.

**A3e/A3f/A4 (vacuous).** These are stated by note A as necessary shapes, not
existence claims — that framing is honest and I do not call them false. But
they are necessary conditions on an **empty** set (§1.3). Everything downstream
built on `d = 4` — the 116/270-parameter systems, the root projections `P_j`,
the residual rows (R), the composition controls `Rstar = L + V_i - x^6y^10` —
computes correctly *(I reproduced note A's 149/319 monomial slots, the row
ranges `-12..20` / `-18..30`, and the 116/270 free-coefficient counts exactly,
oracle 6.18–6.20)* but describes a case that cannot occur.

**A5 (pass, and note the scope).** The fixed-point argument is exact and
exhaustive: for the scalar order-3 action every invariant polynomial minus its
constant has vanishing order `>= 3`, so the Jacobian has order `>= 4`, whereas
`-3 kappa w` has order 1. My oracle re-runs the coefficient argument by
exhausting invariant monomial pairs contributing to `r^0 w^1` and finds none
(6.17). Note A is careful to say this excludes the *polynomial* chart premise
only, not the Laurent family. Correct.

**Face classification (A3f), verified as a conditional.** I re-derived note
A's eigen-equation from scratch:

```
[x y k(T), x^{r0} y^{s0} h(T)] = x^{r0} y^{s0} [ (s0-r0) k h + (rho-hh) T k h' - (rho r0 - hh s0) T k' h ]
```

which at `(r0,s0,hh,rho) = (2,0,1,2)` is exactly note A's
`T k h' - (2k + 4T k' + 1) h = 0` (oracle 5.1). The residue calculation
`a = 4 - 2 mu/(lambda-mu)`, `mu/lambda = (4-a)/(6-a)`, the exclusion of
`a = 4, 6`, and the parity requirement `gcd(4,a,b) > 1` from the `L^{(2)}`
proper-power condition leave exactly `{a,b} = {0,10}` and `{2,8}`, i.e. note
A's `W1` and `W2` with root ratios `3/2` and `2` (oracle 5.13–5.14). The two
eigenform certificates `k1`, `k2` satisfy `[K,W] = W` identically in `lambda`
(oracle 5.11–5.12). Note A's classification is sharper than note B's
preliminary `(10),(8,2),(6,4)` and is correct — on the empty case.

---

## 3. Note B — per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| B1 | (1,4): `d <= 4` excluded, first survivor `d = 5`, `A_0 = (5,20)`, `(5,-1)`, `A_0' = (1,0)`, `en(F) = (4,16)`, `L = 4` | **PASS** (oracle 3.1–3.2) |
| B2 | (1,4) face table: `(4)` free, `(3,1)`: `3t^2-7t+7`, `(2,2)`: `t^2-3t+1`, `(2,1,1)`: `Z^2-3Z+3` | **PASS** (oracle 5.2–5.5) |
| B3 | (1,5): `d = 4,5` excluded; `d = 6` has **both** `(6,30)` and `(6,15)` | **PASS** (oracle 3.3–3.4) |
| B4 | (1,5) lower corner: vertical successor `((6,30),(1,0))`, `d_1 = 3`, `q_1 = 6`, right coefficient `y^{15m} q(y)^{3m}` | **PASS** |
| B5 | (1,5) face tables, `(4,1)` rows and the sextic rows I could re-parametrise | **PASS** (oracle 5.6, 5.7, 5.7b–5.7e) |
| B6 | (3,5): `d = 3,4,5` excluded; `d = 6`: `A_0 = (18,30)`, `R = x^3(xy^2-λ)^15`, `gamma = 15` | **PASS** (oracle 3.9, 4.7–4.8, 4.13, 5.8–5.10) |
| B7 | cubic cover: `R(UV^5,V^{-3}) = U^3(U-λV)^15`, coefficient of `U^17 V` is `-15λ`, not in `C[U^3,V^3]` | **PASS** |
| B8 | chart Jacobian `-kappa w^{beta-2}`; nonzero row `w^2` for `beta=4`, `w^3` for `beta=5` | **PASS** |
| B9 | lower quintic ordinary leading form is the **monomial** `c r^6 w^{15}`, degree 21 | **PASS** |
| B10 | GGV source corrections (`lambda_P` → `lambda_Q` in (R existe); Cor. 7.10 needs Thm. 7.6(**8**), not (6); `pavadass` = Prop. 2.11) | **PASS** |
| B11 | "the two lanes' d-ranges differ because of the active-gcd parity condition used there" | **FAIL (misattribution)** |
| B12 | the (3,5) d=6 "independent geometric tuples" table | **PASS, with an unstated lemma** |
| B13 | the d=6 transformed sieve "gives only primitive corner (6,15)" | **PASS, with a missing sub-case in the write-up** |

Details on the non-plain verdicts.

**B4 (pass, and stronger than stated).** Note B says Thm. 7.6 "forces `d_1 = 3`
and `q_1 = 6`". I re-derived both: `d_1 | D_1 = gcd(6,30,6,15) = 3` and
`q_0 = 3 | d_1` give `d_1 = 3`; and `v_{1,0}(F_1) = rho + sigma = 1` with
`en_{1,0}(F_1) = (p_1/q_1)(6,30)` gives `p_1/q_1 = 1/6`, hence `q_1 = 6`
exactly (the argument pattern of Cor. 7.10's proof). All of 7.6(4),(8) are then
satisfied, so this branch genuinely survives — note B is right to keep it and
right to warn that it must not be replaced by the top corner.

**B10 (pass).** I confirmed both source observations. GGV's eq. (R existe)
prints `\ell_{\rho,\sigma}(Q) = \lambda_P R^n`, which must be `\lambda_Q`
(Prop. 2.1(2b) and Cor. 7.13 confirm). And Cor. 7.10's proof concludes
`q_1 = q_0` and cites Thm. 7.6(**6**) (`q_i ∤ q_j for i>j>0`, vacuous at
`k = 1`); the contradiction actually comes from Thm. 7.6(**8**)
(`q_i ∤ q_0 for all i>0`), which applies because the starting corner is of type
II.b (Rem. 6.3). Note B's catch is correct and is load-bearing for its own d=4
argument.

**B11 (fail).** See §1.4. The sentence should read something like: *"the wall
test's d=4 corner is not excluded there because the wall test evaluates GGV's
corner conditions only in the literal coordinates; applying GGV's own
weight-(2,-1) map of Prop. 6.9 excludes d=4 (and d=5), leaving d=6."* This is
the single sentence in note B that a reader would be misled by.

**B12 (pass, with an unstated lemma).** My raw lattice sieve at (3,5), `d = 6`
returns twelve tuples, not note B's five: the extra ones are
`(6,15),(9,15),(9,21),(9,24),(12,21),(12,30),(15,27)`. They are all killed by a
lemma note B uses but never states: since the regular corners run
counterclockwise from `A_0` to `A_k = (1/m)en_{1,0}(P)` with every intermediate
normal strictly between `(rho_0,sigma_0)` and `(1,0)` (Thm. 7.6(1) + Rem. 5.12),
one has, whenever `A_0 != A_k`,

```
h_0 (V - v) - rho_0 (U - u) > 0,      h_0 = -sigma_0,  A_0 = (u,v),  A_k = (U,V).
```

With `A_k = (18,30)` this leaves exactly `(9,12)` and `(15,21)` off-top, plus
the three `(18,30)` branches — note B's table *(oracle 3.9)*. The conclusion is
right; the lemma should be written down (it is also what makes the d=4 and d=5
transfer arguments airtight).

**B13 (pass, with a missing sub-case).** Note B writes "The same finite sieve
gives only primitive corner `(6,15)`" for the transformed pair at `d = 6`. Its
checker enumerates the box `(4,12)`, but the note's text never says why
`A_0^new = (4,12)` (which Thm. 7.11 explicitly *permits* at `v_{1,1} = 16`) is
excluded. The reason is the same reachability lemma: an edge chain from
`(4,12)` to `B_0^new = (6,e)` needs `1*(e-12) - 4*(6-4) > 0`, i.e. `e >= 21`,
while `e <= 15`. Similarly `(6,12)` and `(5,15)` fall to Thm. 7.11 and `(6,18)`
has no admissible `A_0'`. Conclusion unaffected; the write-up has a hole.

**Two further presentation points.**
- Note B says `l' - a/b > 1` reduces to `1 - 3/gamma > 1` in the `(3,5)` d=6
  off-top cases. That is right: `A^{(1)} = (1,0) + gamma(2/3,1)` gives
  `a = 3 + 2 gamma`, `b = gamma`, so `l' - a/b = 3 - (3+2gamma)/gamma =
  1 - 3/gamma`. The expression looks garbled but is exact *(oracle 3.16)*.
- Note B's `(1,5)` top-corner rows `(3,1,1)` and `(2,2,1)` use a
  re-parametrisation (`C(t)`, `z(t)`, `s(t)`) that I did not attempt to match
  symbol for symbol; I verified `(5)`, `(4,1)`, `(3,2)` and `(2,1,1,1)`
  independently from the moment equations. The remaining two rows are
  **not independently confirmed here** — they rest on note B's own checker.

---

## 4. The polarity claim `ord_w F = -3p/2` — verified against the Type II model

This is H5's load-bearing negative, so I checked it from the model, not from
note A's summary. `g2-delta2-higher-root-reduction.md` §2 eq. (4) and §6 give,
for the actual active-gcd-two Type II family:

```
P_w = [ y (x^2 y^3 - c)^2 (x^2 y^3 - 4c) ]^{p/2},  c != 0,  p even,
support half-plane  2b - 3a <= p  with equality exactly on that face,
D  = x^3 y^5 - 3c x y^2 + x^2(a3 y^3 + a2 y^2 + a1 y + a0) + x(b1 y + b0) + d0,
R  = D^2 - 4 c^3 y + E,  deg_x E <= 5, deg_y E <= 4, 2j - 3i <= 1 on E.
```

Chart: `x = r w^5`, `y = w^{-3}`, so `x^a y^b |-> r^a w^{5a-3b}`.

1. On `2b - 3a <= p` one has `5a - 3b >= (a - 3p)/2 >= -3p/2`, with equality
   **only** at `(a,b) = (0, p/2)` *(oracle 6.4, exhaustive over the half-plane
   for `p = 2,4,6,8`)*.
2. `(0,p/2)` lies on the maximal face (`2(p/2) - 0 = p`), and its coefficient
   in `P_w = R_w^{p/2}` is `(-4c^3)^{p/2} != 0` *(oracle 6.2–6.3)*.
3. Hence `ord_w F = -3p/2` with leading coefficient `(-4c^3)^{p/2}`, verified
   by direct substitution for `p = 2, 4` *(oracle 6.5)*. Since the exponent map
   `(a,b) -> (a, 5a-3b)` is injective, **no other source monomial can cancel
   it** *(oracle 4.4)*.
4. Independently, the effective root itself is polar: with all 23 retained `E`
   coefficients symbolic, `Rtilde = -4c^3 w^{-3} + 9c^2 r^2 w^{-2} + O(w^{-1})`,
   and the lowest `E` cover exponent is `-1`, attained only at `(i,j) = (1,2)`
   — so nothing in `E` reaches `w^{-3}` or `w^{-2}` *(oracle 6.6–6.9)*.

**Verdict: PASS.** `ord_w F = -3p/2` is correct and, crucially, **independent
of `d`**: it uses only the Type II support half-plane and the left face, both of
which are `d`-free. The d-range correction of §1 therefore does **not** weaken
H5's negative result. What it changes is only the *positive* half of note A —
which corner the Laurent systems should be built over.

The identity `y(x^2y^3-c)^2(x^2y^3-4c) = (x^3y^5-3cxy^2)^2 - 4c^3 y` that
carries the `-4c^3` is verified symbolically *(oracle 6.1)*, as is the left-face
chart image `w^{-6m}(r^2 w - c)^{4m}(r^2 w - 4c)^{2m}`.

### Corroboration from GGV Remark 7.14 (used only as corroboration)

GGV's unproved list `X` of admissible `A_0` for `B <= 50` contains
`(5,20)`, `(6,15)`, `(6,30)` and `(18,30)` — **all four** of note B's answers —
and contains **neither** `(9,15)` (note A's d=3) **nor** `(12,20)` (note A's
d=4) **nor** `(15,25)` (d=5) *(oracle 7.1–7.6)*. For the literal (3,5) chart
`gcd(v_{1,1}(P), v_{1,1}(Q)) = 8d`, which is `<= 50` exactly for `d <= 6`, so
Rem. 7.14 is in range for every disputed case. This is a perfect independent
match with note B and a perfect mismatch with note A.

**Scope caveat, stated as both notes state it:** Rem. 7.14 is explicitly
unproved by GGV ("we submit without proof"), and its `B <= 50` refers to the
**global** minimum degree-gcd over all counterexamples, not to the pair at
hand. It is corroboration, never an oracle. Both notes are correct to refuse it
as an exclusion mechanism; neither uses it. The exclusion in §1.3 stands on
proved statements alone.

---

## 4b. Naming warning: two different things are called "the d=4 corner"

This must not be misread. In both notes `d` is the literal chart parameter with
`A_0 = (alpha d, beta d)`. The repository's own **"d=4 corner"** — PLAN R2/R3,
`ggv-literal-chart-corner-theorem.md`, `chart-polygon-consequences.md`, the
(2,3)/(2,5)/(2,7) certificates, `one-problem-newton-polygon-statement.md`,
blockers H1/H2/H3 — is the **alpha=1 chart `(1,3)` at `d = 4`**, i.e. GGV's
corner `A_0 = (4,12)`, `(rho,sigma) = (4,-1)`, `gamma = 3`, `H = r(r-lambda w)^3`.
Nothing in this review touches it. I ran it as an explicit hostile control:

- `(1,3)`, `d = 4` **survives** my sieve, with exactly
  `A_0 = (4,12)`, `(4,-1)`, `A_0' = (1,0)`, `en(F) = (3,9)`, `L = 3` —
  GGV Thm. 7.11's own exception *(oracle 3.C1)*;
- its primitive direction is `(4,-1)`, **not** `(2,-1)`, so GGV Prop. 6.9's
  transfer does not apply to it at all *(oracle 3.C2)*;
- `(1,3)` at `d <= 3` and `d = 5` have no corner, as GGV require *(oracle 3.C3)*.

The exclusion of §1 is specific to charts whose primitive direction is `(2,-1)`,
which among the charts in play means the **alpha>1 Type II `(3,5)` chart** of
blocker **H5** and nothing else.

---

## 5. Scope caveats

1. **Necessary conditions only.** Everything in §1–§3 classifies *necessary*
   starting-corner and face data. Nothing here constructs a Keller pair,
   excludes a Keller pair, or touches JC2. `d = 6` "surviving" means "not yet
   excluded by the quoted GGV package plus the face identity", nothing more.
2. **`d >= 7` is untouched.** My oracle shows `d = 7` survives the `(2,-1)`
   transfer *(printed in Part 4)*. Note B claims nothing above its stated
   ranges, and neither do I. For note A's actual Type II lane `d` is even and
   `> 2`, so the transfer plus parity give `d >= 6`, with `d = 6` first.
3. **Conditional repository inputs.** `r = x t^5`, `ord_w G = -3q/2`, the
   Type II root normal form (12), the support half-planes `2b-3a <= p` and
   `2a-b <= p`, and the strict-slope theorem are inherited from
   `g2-delta2-higher-root-reduction.md` and
   `active-gap-two-finite-source-model.md`. I audited their *use*, not their
   *proofs*.
4. **The `(2,-1)` transfer is direction-specific.** `(x,y) = (X^2 Y, X^{-1})`
   has Jacobian 1; the analogous map for `(rho,-1)` with `rho != 2` has
   Jacobian `X^{rho-2} != 1` and is **not** a Keller-preserving change. So this
   exclusion technique applies to `(3,5)` (direction `(2,-1)`) and **not** to
   the `(1,4)` and `(1,5)` charts (directions `(5,-1)`, `(6,-1)`, `(3,-1)`).
   Note B's `(1,4)`/`(1,5)` results therefore rest on the plain sieve and are
   correspondingly weaker evidence than the `(3,5)` result — they could still
   be cut down by some other admissible transfer that neither note searched
   for. Neither note claims otherwise, but the asymmetry should be recorded.
5. **Two unverified rows.** Note B's `(1,5)` top-corner rows `(3,1,1)` and
   `(2,2,1)` were not re-derived here (§3, B5 note).
6. **Finite computation is not a universal proof.** Per `AGENTS.md`: every
   statement here is about the fixed charts `(1,4)`, `(1,5)`, `(3,5)` at the
   stated finite `d` ranges. No zero stratum was dropped: internal face
   coefficients are carried as factored multiplicities including `e_i = 0`
   entries, and the `E`/chart coefficient systems keep every retained slot.

---

## 6. Overall verdicts

### Note A — `alpha-greater-than-one-cover-chart-test.md`

**Verdict: the negative result stands; the positive target is void.**

- The wall test's *conclusion* — the cyclic cover gives a Laurent chart, not a
  polynomial one, so H5 is a Laurent-system problem — is **correct and
  independently confirmed**. `ord_w F = -3p/2` and the compulsory
  `-4c^3 w^{-3}` in the effective root are exact; the refuted inference
  (integrality over `C[x,R]` ⇒ regularity at `w=0`) is genuinely refuted; the
  polynomial-only variant is genuinely inconsistent. This is the durable part
  and it does not depend on `d`.
- The note's GGV item 3 and everything built on it (items 4 and 5's system
  construction, §5–§7 of the lane text) target `d = 4`, which is **impossible**.
  The mathematics there is correct as conditionals; the case is empty.
- Recommended status: keep as **AUTHOR PROOF, controller-reviewed, scope
  corrected** for items 1, 2 and 5; mark item 3's `d = 4` corner and item 4's
  Laurent systems **SUPERSEDED / VACUOUS — see the d=6 corner**; fix the
  summary's "chain divisibility theorem excludes (9,15)" mislabel.
- Blacklist the failed inference precisely (per `AGENTS.md`): *"a primitive
  direction `(2,-1)` may be treated as terminal without pushing it through GGV
  Prop. 6.9's map `(x,y) = (X^2Y, X^{-1})` and re-applying Props. 6.5/6.7/7.11
  to the image."* Do not blacklist the area — the cover-chart analysis itself
  is sound.

### Note B — `ggv-corner-tables-beyond-table-two.md`

**Verdict: sound; two write-up defects, no mathematical defect found.**

- Every corner, direction, `A_0'`, `en(F)`, `delta_F`, `q_0`, `L`, face-root
  equation and chart weight that I could re-derive matched, including the four
  `(1,4)` rows, four of the six `(1,5)` top rows, both `(1,5)` lower rows, the
  `(3,5)` d=6 face and its `[F,R] = R` certificate, the cubic-cover
  non-descent, and the chart Jacobian `-kappa w^{beta-2}`.
- Defect 1 (must fix): the reconciliation sentence blames the active-gcd parity
  condition. It is the `(2,-1)` transfer. See §1.4 for replacement wording.
- Defect 2 (should fix): two lemmas are used but not stated — the corner-chain
  reachability inequality `h_0(V-v) - rho_0(U-u) > 0`, and the exclusion of
  `A_0^new = (4,12)` at `d = 6`. Both are supplied in §3 (B12, B13) and are
  checked in `review_oracle.py`.
- Recommended status: **QUOTED-CHECKED + PROVED-HERE at the stated scope,
  controller-reviewed**, after the two write-up fixes. The `(3,5)` d-range
  result is strong enough to be treated as settled for `d <= 6`.

### Project actions

1. `PLAN.md` §3 **H5**: replace the `(3,5)` corner `(12,20)`, direction
   `(2,-1)`, faces `x^2(T-λ)^10` / `x^2(T-λ)^8(T-2λ)^2` and the
   "complete (2,3) Laurent systems (116 and 270 parameters)" by the d=6 corner
   `A_0 = (18,30)`, `A_0' = (3,0)`, direction `(2,-1)`,
   `R = x^3(xy^2 - λ)^15`, `gamma = 15`; cover leading form `U^3(U-λV)^15` of
   degree 18. Keep the Laurent-character statement (`ord_w F = -3p/2`) as the
   reason H5 is a Laurent problem — it is unaffected.
2. `PLAN.md` §4 **T2**: the open item "reconcile the `(3,5)` d-range with the
   wall test's d=4 corner (12,20)" is **closed**: d=4 is excluded; note B's
   table is the correct one. The remaining T2 items (coordinate sum 40, one
   SymPy certificate per row, both branches) are unaffected.
3. `docs/proof-graph.yaml`: the node behind note A's d=4 corner data should be
   demoted/marked superseded; the node behind note B's corner tables can carry
   the review.
4. Re-do the smallest `(3,5)` Laurent system at `d = 6`. Note the new sizes:
   with `p = 6m`, the chart rows are `-9m .. 15m` (the analogue of note A's
   `-6m .. 10m` at `p = 4m`), the ordinary cover degree bound is `18m`, and the
   deck congruence `i + j = 0 mod 3` is unchanged. The smallest admissible
   `(m,n)` is again `(2,3)`, now with original degrees `(96,144)`.

---

## 7. Reproduction

```bash
cd /tmp/claude-1000/-home-ert-proj-jc2/1921d3ff-205c-4b94-934e-be184602f9d8/scratchpad/opus-review-wall
python3 review_oracle.py            # 164 independent checks, all pass
```

`review_oracle.py` imports neither supplied checker. Its parts:

| Part | Content |
|---|---|
| 0 | GGV `st`/`en` conventions; brute-force proof of the boundary monotonicity lemma |
| 1 | independent starting-triple sieve, validated by reproducing GGV Table 1 and Table 2 exactly |
| 2 | Thm. 7.6 chain-divisibility: when `A_0` must be the top corner |
| 3 | literal-chart sieve for `(1,4)`, `(1,5)`, `(3,5)`, `d = 1..8`, with the reachability lemma, the Prop. 7.8(2) power test, the cover-power computation that shows the power test is silent at `d = 4`, and the `(1,3)` d=4 hostile control |
| 4 | the `(2,-1)` transfer (GGV Prop. 6.9's own map) and the transformed sieve, `d = 2..7` |
| 5 | the face equation `[F,R] = R` re-derived, its moment form, and both notes' face tables |
| 6 | Type II cover chart: polarity `ord_w F = -3p/2`, `Rtilde` poles, Jacobian chain, deck action, fixed-point obstruction, chart slot and parameter counts |
| 7 | Rem. 7.14 corroboration and its scope |

The supplied checkers were also re-run and both pass; they were not used as
inputs to any conclusion above.
