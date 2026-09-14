# Independent adversarial review: the m=3 author proofs (notes 1 and 2)

14 September 2026. Reviewer: independent Opus lane, read-only on
`/home/ert/proj/jc2` at branch `chris` (`716b838`, targets `e1f477a` and
`716b838`). All reviewer artifacts are under
`/home/ert/data/jc2-scratch/opus-review-m3/`. **No repository file was read
into an import, no repository file was modified, and no status is promoted
here. JC2 remains OPEN.**

Targets

1. `research/general-pq-carry-20260911/finite-moment-coordinates-all-m.md`
   (+ `check_finite_moment_coordinates.py`)
2. `research/general-pq-carry-20260911/m3-weighted-collapse-and-pole-endgame.md`
   (+ `check_m3n4_weighted_certificate.py`, `check_m3n4_scalar_input.py`)

Method: every load-bearing step was re-derived with my own SymPy code. The
parametrizations were **retyped** from the notes; nothing is imported from the
supplied checkers or from any repository module. My oracle is
`review_oracle.py` (driver) plus `oracle_part1..part9`; logs in `logs/`.
`python3 -B review_oracle.py` reports `TOTAL INDEPENDENT EXACT CHECKS: 2544`
and `ALL PARTS PASSED` (about 25 minutes; `logs/review_oracle_full.log`).

Reviewed content, pinned by SHA256 (unchanged since `716b838`; the branch head
has since moved to `cbe86ae`, which touches only `PLAN.md` and
`docs/hard-blockers-20260914.md`):

```
bfcbbae948d8eb597f9c8bd13f40c7882b73def0a222ec5002bf9c674d9f9536  finite-moment-coordinates-all-m.md
e8e409a5e875b57ad9820d966f015cc7916958999c849b88593457f8a87972ee  m3-weighted-collapse-and-pole-endgame.md
84f18cc0c3f0e0760dc3930ab8cbe044c402dba1dc714abe2d12414ae7d2056a  check_finite_moment_coordinates.py
2cbddcee928d7167622b862fd8466d96ab38df37cc9e7151dbc6ede54baf0172  check_m3n4_weighted_certificate.py
fe080fa287744312ff245de59884094e41c04aac1115fa9e15558d8f375a89c9  check_m3n4_scalar_input.py
```

Independent exact-check counts (each part imports nothing from the lane):

| part | what it checks | checks |
|---|---|---|
| 1 | `F^(4/3)`, `F^(5/3)` expansions, the weight lattice and every inequality | 27 |
| 2 | the section-3 weight table from the FULL 57-parameter form | 275 |
| 3 | cube-face lemma, `wt(G)=nD`, the first exposed Newton edge | 377 |
| 4 | note 1 for `m=2..12`, the triple root, section 4 (no-gap, pole cases) | 1524 |
| 5 | tied-pole identities and the section-5 endgame identities | 165 |
| 5b | the (3,4) collapsed system from scratch, decided by Groebner | 9 |
| 6 | hostile controls | 67 |
| 7 | the P11 scalar identity from the full form, both charts, 10 seeds | 33 |
| 7b | `t_1(0) = -(2/81) E` | 26 |
| 8 | end-to-end: the real weight-25 obstruction of the n=4 lemma | 22 |
| 9 | end-to-end: the real weight-34 obstruction of the n=5 lemma | 19 |
| | **total** | **2544** |

---

## 0. Bottom line

**No invalid step was found in either note.** Every load-bearing claim I could
reduce to an exact computation or an exact argument checked out, including the
parts the supplied checkers explicitly do *not* verify (the cube-face lemma
implications behind the section-3 table, the first-exposed-edge argument, the
uniform pole cases, and the emptiness of the (3,4) endgame system).

Beyond checking every ingredient, I ran the section-2 lemma **end to end** on a
concrete `(A,B,C)`: the real `J(F,G)` does carry the predicted weight-25
obstruction, its face equals the predicted
`(3/a_w) M^2 [D M R' - q_0 M' R]` exactly, and the obstruction vanishes on the
triple-root degeneration. And I re-derived the whole (3,4) collapsed endgame
system from scratch and computed a Groebner basis: it is the **unit ideal**,
which independently confirms both note 2 section 5 and the controller's msolve
result.

Two findings worth recording:

* **(F1, in the notes' favour)** The note-2 section-4 "finite no-gap lemma" is
  a strict improvement over the controller's route in `s-coordinate-reduction.md`
  section 6, which needed `g_(n+1), g_(n+2) != 0` checked numerically for
  `n < 400`. The no-gap lemma removes that numerical input with a two-line
  Wronskian proof valid for every `n` coprime to 3. This is the single most
  valuable new piece of mathematics in the two notes.
* **(F2, a reproducible correction to one sentence)** Note 2 section 1 says the
  numerator equation gives `E = 0` "with all letters on the right evaluated at
  `r=0`". Taken literally that is false: `N_1 = r^2 t_1` and `N_1(0) = 0`
  **identically**, for every choice of the 57 parameters. The true statement is
  `[r^2] N_1 = t_1(0) = -(2/81) E`, which I verified exactly
  (`oracle_part7b_E.py`). The conclusion `E = 0` is correct; only the
  localisation of the equation is misstated.

Beyond that, the defects are presentational: several load-bearing hypotheses
are used without being stated. They are listed in section 6 with exact
repairs. None of them is wrong; all of them are needed for the proof to be
readable as a proof.

---

## 1. The supplied checkers (run once, recorded)

| checker | result | exit |
|---|---|---|
| `check_finite_moment_coordinates.py` | `PASS: 275 exact identities, including every m=2..10 moment row.` | 0 |
| `check_m3n4_weighted_certificate.py` | `PASS: 130 exact face, support, differential and ideal checks.` | 0 |
| `check_m3n4_scalar_input.py` | `PASS scalar W0 input, reconstructed from independent finite binomial extraction` | 0 |

Logs: `logs/checker_finite_moment.log`, `logs/checker_m3n4_weighted.log`,
`logs/checker_m3n4_scalar.log`.

What the supplied weighted checker does **not** check (its own comment says so
for the first item):

* the cube-face implication at each table weight (`cut()` verifies the face and
  then simply *sets* the coefficients to zero);
* the first-exposed-edge argument for `deg_r F = 3` (only `deg_r F <= 5` and two
  degree bounds are asserted);
* `wt(G) = 4D` with `deg Gamma = 12` (assumed);
* `L >= a_w + 2 b_w` from `W(0) != 0` (asserted, not derived);
* section 4's pole cases for general `n` (only a finite range `n = 4..14`);
* the emptiness of the collapsed (3,4) endgame system (only the two final
  coefficient identities and the Bezout certificate).

My oracle covers all of these.

---

## 2. Note 1 — finite moment coordinates for every m

Verdict: **CORRECT** at the stated scope. Verified independently for
`m = 2..12` (pairing), `m = 3..9` (triangularity), `m = 2..8` (r-adic moments).

| claim | verdict | how verified |
|---|---|---|
| (1) `d_w(G F_s F^q) - d_s(G F_w F^q) = F^q J(F,G)` | correct | symbolic product rule with abstract `F,G` |
| (2) `d_w Res_s(G F_s F^q) = Res_s(F^q J(F,G))` | correct | `Res_s d_s = 0` on Laurent series; coefficient extraction commutes with `d_w` |
| (3) the `m-1` moment equivalence | correct | the pairing matrix `P_(j,k) = Res_s(F^(-j/m) s^k)` (`j=1..m-1`, `k=0..m-2`) satisfies `P_(j,k) = 0` for `k < j-1`, `P_(j,j-1) = 1`, and also `P_(j,j) = 0`; so it is unit triangular with `det = 1`, verified for `m = 2..12`. The extra vanishing at `k = j` is exactly what `F^(-j/m) = s^(-j)(1+O(s^(-2)))` buys. No generic coefficient is inverted. |
| (4) `I_1'=b, I_2'=a, I_j'=0 (j>=3)` | correct | `Res_s(F^(-j/m)(as+b)) = b delta_(j,1) + a delta_(j,2)`, verified `m=2..12` |
| (5) `I_j = -m t_(m-j) + poly(D_i, t_1..t_(m-j-1))` | correct | the coefficient of `t_(m-j)` is exactly `-m`; `I_j` is free of every `t_l` with `l > m-j`; verified `m=3..9` with symbolic `D_i, t_l` |
| `Res_s(S F_s F^(-j/m)) = 0` for `j<m` | correct | every `F_s F^((k-j)/m)` with `k >= 0, j <= m-1` is `m/(k-j+m)` times an `s`-derivative; the exceptional index `k = j-m < 0` is absent. Verified for all `m=3..7`, `k <= 3m+1`, `j<m`. |
| section 3: `A_1' = b/M - a T_0/M^2`, `A_2' = a/M^2` | correct | `[r^-1]F^(-1/m) = 1/M`, `[r^-2]F^(-1/m) = -T_0/M^2`, `[r^-1]F^(-2/m) = 0`, `[r^-2]F^(-2/m) = 1/M^2`, verified `m=2..8` with symbolic `M(w), T_0(w)` and arbitrary lower rows |
| triple root for every `m` | correct | residue of `1/M^2` at a simple root is `-M''/(M')^3`; `M''` is a nonzero linear form (3 distinct roots impossible); `M''(beta) = 4c(beta-alpha) != 0` in the (2,1) pattern; triple root has the rational primitive `-1/(5c^2 v^5)` |
| the `m=2` caveat on (3) | correct **and load-bearing** | at `m=2`, `Res_s(F^(-1/2)(q_1 s + q_0)) = q_0`: an `s`-linear `K` is **invisible** to the single moment, so (3) genuinely fails and the `H_0` row must be retained. For `m>=3` the `j=2` row does see it. |

Scope notes that the note itself gets right and that I confirm:

* section 3 does **not** use the high-row normal form: it needs only
  `deg_r F = m` and `J_(r,w)(F,G) = a r + b`. That is why it is an all-`m`
  statement.
* the conclusion is necessary, not sufficient; nothing here produces r-collapse.
* "integrability" here means precisely: in the moment coordinates `I_j` the
  `m-1` residual rows read `I_j' = (prescribed)`, and the `I_j` are explicit
  polynomials in `D_i, t_l` whose dependence on the `t_l` is unit-triangular.
  That is proved for all `m`; it is **not** the same as solving the rows in a
  descent ring, and the note does not claim that.

---

## 3. Note 2 section 1 — the `W(0) != 0` input

Verdict: **CORRECT, with the localisation misstated (F2).**

Independently reconstructed from the FULL 57-parameter literal form (and from
the sheared form), with `T = tail_w(F^(4/3) + lambda_2 F^(2/3))` and
`N_i = [w^(6-i)] A^2 T` (`oracle_part7_fast.py`, `oracle_part7b_E.py`):

* **The exact identity holds**, as an identity in all parameters, in both
  charts and for every random seed tested:
  `81 (3 N_7(0) + N_4(0) W) = W (W^2 (4U + 2aW + 3 lambda_2) - 18 Z^2)
   + (2U + 4aW) E`, `E = 18UZ + 18VW + 2W^3 + 18aWZ + 27 lambda_2 Z`,
  with `W,U,Z,V` the `r=0` values of the digit polynomials.
* **`E = 0` comes from `[r^2] N_1`, not from `N_1(0)`.** I derived a closed
  formula for `t_1 = [w^-1](F^(4/3) + lambda_2 F^(2/3))`, validated it on 24
  random exact instances against the Laurent computation, substituted
  `K = rY - A_2 W`, `L = rX - A_2 Z` (which cancels the `1/r` pole) and got
  `t_1(0) = -(2/81) E` exactly. Since `N_1 = r^2 t_1`, `N_1(0) == 0` for every
  parameter choice and the content of `N_1 = 0` at the lowest order is exactly
  `E = 0`.
* With `E = 0`, the right side is divisible by `W`, so `kappa != 0` forces
  `W(0) != 0`. **No factor is divided out and no branch is discarded** — the
  note's claim on this point is correct.

Caveat retained: `nu_1 = -N_4(0)` and `kappa = 3 N_7(0) + N_4(0) W` are the
`r=0` specialisations of the P4/P5 numerator equations of
`chart-system-m3-reduction.md`, which are AUTHOR PROOF upstream (206 identities
+ 286-step provenance replay). I re-derived the *identity* but not the P4/P5
numerator system itself; that remains an inherited dependency of the (3,4)
result and should stay named as such.

---

## 4. Note 2 section 2 — the two-digit principal-pole lemma (n=4)

Verdict: **CORRECT.** This is the principal review target and it survives.

Re-derived independently (`oracle_part1_expansions.py`, `oracle_part5_n4endgame.py`):

* **First nonpolynomial terms of `F^(4/3)`**: `(4/9) BC/A`, `-(4/81) B^3/A^2`,
  `(2/9) C^2/A^2`, of weights `L+K-D`, `3L-2D`, `2K-2D`. Confirmed with the
  exact binomial coefficients; the truncated series cubes back to `F^4` to the
  expected order.
* **The four minimal omitted types** `(2,1),(4,0),(1,2),(0,3)` are exactly the
  minimal elements of the remaining lattice, with weights `2L+K-3D`,
  `4L-4D`, `L+2K-4D`, `3K-5D`. Each is `< q_0 = max(3L-2D, 2K-2D)`, and every
  further type subtracts one of the positive deficits `2D-L`, `3D-K`. The four
  inequalities reduce exactly to `L<2D` and `K<3D`:
  `(1,2)` and `(4,0)` to `L<2D`; `(0,3)` to `K<3D`; `(2,1)` by the two-case
  split `K <= 2L-D` / `K > 2L-D`. Verified symbolically and on the full
  integer grid `D<=39`.
* **The lower fractional mode** `lambda_2 F^(2/3)` has top nonpolynomial weight
  `max(K-D, 2L-2D)`, and `max(K-D, 2L-2D) < q_0` whenever `q_0 > 0` and `L > 0`.
  Verified.
* **The angular operator.** The weighted-leading Jacobian at tail weight `q` is
  `(3/a_w) s^(3D+q-a_w-b_w) M^2 [D M R' - q M' R]`. Its vanishing gives
  `R = c M^(q/D)`, which is a *proper* rational function only when `D | q` and
  `q < 0`. So the only resonances are `q in {-D, -2D, ...}`; with `q_0 > 0`
  there is none. **This is why the lemma insists on `q_0 > 0`, and why the n=5
  lemma of section 3b insists on `q > -D`.** Verified.
* **"Divide by the COMPLETE A before extracting the next weight."** This step
  is correct and it is the subtle one. The proper part of `BC/A` is exactly
  `P/A` with `P = rem_w(BC, A)`, `deg_w P <= 2`. Its top weight is
  `wt(P) - D` with coefficient `P_*/M != 0` (because `deg P_* <= 2 < 3 = deg M`).
  If `wt(P) - D > q_0` the angular argument at that weight contradicts the
  prescribed Jacobian weight; hence `wt(P) <= D + q_0`, and therefore at weight
  exactly `q_0` the `BC/A` contribution is `P_*/M`, i.e. **at most a simple
  pole**. Expanding `1/A` first would produce `1/M^(j+1)` at weight
  `wt(P)-D-j` and destroy the bound — the note's warning is exactly right.
* **Untied case.** At `q_0` the double-pole coefficient at a root `alpha` is
  proportional to `B_*(alpha)^3` (or `C_*(alpha)^2`); a nonzero polynomial of
  degree `<= 2` cannot vanish at three distinct roots.
* **Tied case `3L = 2K`.** Then `L+K-D > q_0` always (the difference is
  `D - L/2 > 0` by `L<2D`), so the higher-weight simple-pole coefficient
  `rem(B_* C_*, M)/M` must vanish, i.e. `M | B_* C_*`, i.e. `B_* C_* = 0` at
  every root. The double-pole cancellation at `q_0` gives `9 C_*^2 - 2 B_*^3 = 0`
  there (I recomputed the constants: `-(4/81) b^3 + (2/9) c^2 = 0` multiplied by
  `-81/2`). With `E = bc`, `H = 9c^2 - 2b^3`, the identities
  `b^4 = (9cE - bH)/2`, `c^4 = (c^2 H + 2 b E^2)/9` hold exactly, and an
  independent Groebner oracle confirms `b^4, c^4 in (E,H)`. So `B_* = C_* = 0`
  at all three roots and `B_* = 0`, contradiction.
* **The double-pole multiplier.** `D M d/dv - q_0 M'` multiplies the order-two
  principal part by `-(2D+q_0) M'(alpha)`, verified by an independent limit
  computation (`lim x^k (D M R' - q M' R) = -(kD+q)` for `k=1,2,3`). After
  multiplication by `M^2` the value at `alpha` is `-(2D+q_0) M'(alpha)^3 rho_2`,
  nonzero; a simple pole contributes only to `rho_1`.

**End-to-end confirmation (`oracle_part8_endtoend.py`).** Ingredient checks can
hide a wrong conclusion, so I also ran the lemma on a concrete instance at
`(a_w,b_w) = (3,2)`: `A = -r w^3 + r^3` (face `1 - v^3`, `disc = -27`),
`B = r w^2` (`L = 7 < 18`, `B_* = v^2`), `C = 0`, so `q_0 = 3L-2D = 3 > 0`.
Building the actual `G = [F^(4/3)]_+ + lambda_2 [F^(2/3)]_+` over `C(r)` and
computing `J_(r,w)(F,G)` exactly:

* the Jacobian's weights are `{25, 18, 14}` — it **does** carry a nonzero part
  of the predicted weight `3D + q_0 - a_w - b_w = 25`, which is far above
  `wt(r+w) = 3`, so `J != -kappa(r+w)`;
* that weight-25 face is `4 v^2 (2v-1)(4v^2+2v+1)/9`, which equals the predicted
  `(3/a_w) M^2 [D M R' - q_0 M' R]` with
  `R = -(4/81) proper(B_*^3/M^2) = -(4/81)(2v^3-1)/M^2`, up to the expected
  overall sign `-1` (from `J(F,G) = -J(F,T)`). The angular-operator formula is
  therefore confirmed as an identity, not just as a plausible leading term;
* on the degeneration `e = 0` (face `-v^3`, `disc = 0`, triple root) the
  weight-25 part **disappears** (weights `{18, 14}`). The lemma is not
  vacuously excluding everything: squarefreeness of the face is exactly what
  produces the obstruction, which is why the chain has to branch on
  `e, b, f != 0` and continue on the zero strata.

Scope gap in the *statement* (see repair R3): the lemma requires `L > 0`, i.e.
`B` nonconstant. `B = 0` and `B` a nonzero constant are **not** covered by the
lemma as written. At `n=4` this is harmless because `W(0) != 0` forces
`L >= a_w + 2 b_w > 0`; at `n=5` section 3b handles both explicitly. The
statement should say so.

---

## 5. Note 2 section 3 — the weight table, and `deg_r F = 3`

Verdict: **CORRECT.** Rebuilt from the full 57-parameter form
(`oracle_part2_faces.py`, 275 checks; `oracle_part3_fast.py`, 377 checks).

**The cube-face lemma.** At a weight where `wt(F) = 3D` and `wt(G) = nD` with
`gcd(3,n)=1`, and where `7D - a_w - b_w > wt(r+w) = max(a_w,b_w)`, the top
Jacobian must vanish:
`3 D Phi Gamma' - n D Phi' Gamma = 0`, so `Gamma^3 = c Phi^n`, so
`3 mult_Gamma = n mult_Phi`, so `3 | mult_Phi`, so `Phi = Q^3`. If
`Phi = M^3 + M B_* + C_*` with `deg B_*, deg C_* <= 2` then
`deg(Phi - M^3) <= 5`, and two distinct negative-monic cubic cubes differ in
degree at least six (`Q^2+QM+M^2` has degree 6 with leading coefficient 3), so
`Q = M`, hence `M B_* + C_* = 0`, hence `B_* = C_* = 0` (degrees `>= 3` versus
`<= 2`). All verified symbolically.

**The full table replayed from the 57-parameter form**, with the accumulated
substitutions applied in the note's order. For each of the 21 weights I checked
`wt(A) = D`, `face(A) = M`, `wt(B) <= 2D`, `wt(C) <= 3D`, `wt(F) = 3D`,
`face(F)` equal to the listed expression, `deg B_* <= 2`, `deg C_* <= 2`,
`M` negative-monic of degree 3, the Jacobian weight excess, and that the
resulting linear system forces exactly the listed coefficients to vanish:

```
 (9,8) D=33 face(F)-M^3 = V11              -> V11=0
 (8,7) D=29                X9 v            -> X9=0
 (7,6) D=25                Z8 v^2          -> Z8=0
 (6,5) D=21                M*U7            -> U7=0
 (5,4) D=17                M*Y5 v          -> Y5=0
 (9,7) D=30                V10             -> V10=0
 (4,3) D=13                M*W4 v^2 + X8 v -> W4=X8=0
 (7,5) D=22                Z7 v^2          -> Z7=0
 (3,2) D= 9  M=e-v^3       M*U6 + V9       -> U6=V9=0
      branch e!=0: L=17<18=2D, K=26<27=3D, L>=7, q_0>=3, disc(M)=-27 e^2
 (8,5) X7 | (5,3) Y4 | (7,4) Z6 | (9,5) V8
 (2,1) D= 5  M=-v^3+b v    M*(W3 v^2+U5)+X6 v -> W3=U5=X6=0
      branch b!=0: L=9<10, K=14<15, L>=4, q_0>=2, disc(M)=4 b^3
 (9,4) V7 | (7,3) Z5 | (5,2) Y3 | (8,3) X5
 (3,1) D= 6  M=f-v^3       M*U4 + V6       -> U4=V6=0
      branch f!=0: L=11<12, K=17<18, L>=5, q_0>=3, disc(M)=-27 f^2
```

All of `L < 2D`, `K < 3D` and the lower bounds `L >= a_w + 2 b_w` (from
`W(0) != 0`, since `[r w^2] B = W_0` **exactly**) are confirmed, and they are
stratum-robust: `L < 2D` and `K < 3D` hold for the generic parameters and hence
for every substratum, while `L >= a_w+2b_w` needs only the single monomial
`r W_0 w^2`. `q_0 >= 3 L_min - 2D` is `3, 2, 3 > 0` at the three branch
weights, and the section-2 weight excess `3D + q_0 - a_w - b_w > max(a_w,b_w)`
holds at each.

Order matters and is correct: `e r^3` has weight 6 > 5 = D at `(2,1)` and
`b r^2 w` has weight 7 > 6 = D at `(3,1)`, so the `(2,1)` and `(3,1)` faces are
only `-v^3 + b v` and `f - v^3` **after** the earlier branches have closed.
My replay respects the order.

After the whole table: `A = r M(w) + N(w)` with `M = -w^3+aw^2+dw+g`,
`N = -w^2+aw+h`; `deg_r F = 5`; `deg_w(F_3 - M^3) <= 5` and
`deg_w(F_2 - 3M^2 N) <= 5`.

**The first-exposed-edge argument.** `deg_r F <= 5` after the table is
load-bearing (if `deg_r F` could reach 6, the endpoint `i* = 6` *is* divisible
by 3 and the argument collapses). The surviving support with `r`-degree `>= 4`
is `(4,0..5)` and `(5,0..2)`. For every nonempty subset of those points (255
subsets checked), the first exposed upper edge from the fixed vertex `(3,9)`
has far endpoint of `r`-degree in `{4,5}`, never a multiple of 3. For each such
endpoint the dual weight `(a_w,b_w) = ((9-j*)/g, (i*-3)/g)` is a **positive**
integer pair, `wt(A) = D = a_w + 3 b_w` with `face(A) = -v^3`,
`7D - a_w - b_w > max(a_w,b_w)`, and the weight-`3D` face of `F` carries a
nonzero `M B_* + C_*`; the cube-face lemma then contradicts. Hence
`deg_r F = 3`. (I route the argument through the cube-face lemma rather than
through the note's "a cube's vertices have coordinates divisible by three",
which would need the edge face to be a cube in `C[r,w]`, not just `Phi(v)` a
cube in `C[v]`; see repair R6. The conclusion is the same and stronger: the
lemma forces `face(F) = -v^9`, a single monomial, so no second endpoint can lie
on the face at all.) Verified endpoint by endpoint:

```
 (4,0)->(9,1) D=12 | (4,1)->(8,1) D=11 | (4,2)->(7,1) D=10 | (4,3)->(6,1) D=9
 (4,4)->(5,1) D= 8 | (4,5)->(4,1) D= 7 | (5,0)->(9,2) D=15 | (5,1)->(4,1) D=7
 (5,2)->(7,2) D=13
```

**`wt(G) = nD` with `deg Gamma = 3n`, leading coefficient `(-1)^n`.** This is
used everywhere and is **never stated** in note 2. It is true: the weight-`nD`
part of `F^(n/3)` is `Phi^(n/3) = M^n (1 + eps)^(n/3)` with
`eps = (M B_* + C_*)/M^3 = O(v^(-4))`, so the polynomial part is
`M^n + (degree <= 3n-4)`. Verified abstractly and on a concrete non-degenerate
`(M, B_*, C_*)` for `n = 4,5,7,8`.

---

## 6. Note 2 section 3b — the n=5 pole lemma

Verdict: **CORRECT.**

* **(N5).** The only `A^(-1)` types of `F^(5/3)` are `B^3/A` and `C^2/A`, with
  coefficients `-5/81` and `5/9`; the next type is `B^2 C/A^2` with `-5/27`.
  Confirmed exactly.
* **Untied case `3L != 2K`.** The unique highest proper term is a simple pole at
  weight `max(3L,2K) - D`; all other types of `F^(5/3)` (`2L+K-2D`,
  `L+2K-3D`, `4L-3D`, `3K-4D`, ...) and all lower modes (`F^(4/3)`: `L+K-D`,
  `3L-2D`, `2K-2D`; `F^(1/3)`: `L-D`, `K-2D`) are strictly below, by `L<2D`,
  `K<3D` and `max(L,K)>0`. Its numerator is `rem(B_*^3, M)` (or
  `rem(C_*^2, M)`), nonzero because `M` is squarefree of degree 3 and
  `0 != B_*` has degree `<= 2`. Weight `> -D` avoids the only proper-rational
  resonance, and `2D + max(3L,2K) - a_w - b_w > 2D - a_w - b_w > max(a_w,b_w)`
  at `(3,2),(2,1),(3,1)`.
* **`L >= a_w` for a nonconstant `B`.** True and checkable from the shape of
  `B = rW w^2 + (rY - (ar-1)W) w + U`: if `W != 0` the monomial `r W_i w^2`
  gives weight `>= a_w + 2b_w`; if `W = 0` the `w`-coefficient is `rY`, giving
  `>= a_w + b_w`; otherwise `U` must be nonconstant, giving `>= a_w`. Combined
  with `5 a_w > 6 b_w` at all three weights, this gives
  `q = 7L/2 - 2D > -D`, which is exactly what keeps the cascade out of the
  resonance window.
* **Tied case `3L = 2K`, `L>0`.** The combined simple-denominator numerator
  (`B^3/A`, `C^2/A` from the top mode, `BC/A` from `lambda_4 F^(4/3)`,
  `B/A` from `lambda_1 F^(1/3)`) has top weight `3L`, and its vanishing mod `M`
  gives `9 C_*^2 - B_*^3 = 0` at every root (constants recomputed). The next
  double pole is `B^2 C/A^2` at `q = 7L/2 - 2D`; every other non-simple term of
  every mode is strictly below (each comparison again reduces to `L<2D`).
  `2D + q = 7L/2 != 0`, so `B_*^2 C_* = 0` at every root. With `E = b^2 c`,
  `H = 9c^2 - b^3`: `b^7 = 9E^2 - b^4 H` and
  `c^6 = (b^2 E^2 + H(9c^4 + c^2 b^3))/81`; verified exactly and by Groebner.
  So `b = c = 0` at all three roots, `B_* = 0`, contradiction.
* **Both digits constant** gives `F in C[A]` and `J = 0`, excluded by
  `kappa != 0`. A single constant digit is covered by the untied case.
* **End-to-end confirmation (`oracle_part9_n5_endtoend.py`).** On
  `A = -r w^3 + e r^3`, `B = r w^2`, `C = 0` at `(3,2)` (so `L = 7`,
  `q = 3L-D = 12 > -D = -9`), with the real
  `G = [F^(5/3)]_+ + lambda_4 [F^(4/3)]_+ + lambda_1 [F^(1/3)]_+`: for `e = 1`
  the exact `J_(r,w)(F,G)` carries a nonzero part of the predicted weight
  `3D + q - a_w - b_w = 34`, equal to
  `(3/a_w) M^2 [D M R' - q M' R]` with `R = -(5/81) rem(B_*^3, M)/M`, up to the
  expected sign. For `e = 0` (triple root, `rem(B_*^3, -v^3) = 0`) the weight-34
  part **disappears**. Note also that the `lambda_4` mode does contribute at
  weight 25 in both cases — strictly below 34, exactly as the lemma requires.
* **The cube-face cuts are `n`-independent** because `gcd(3,n)=1` is all the
  multiplicity step uses. Correct.

---

## 7. Note 2 section 4 — the uniform collapsed endgame

Verdict: **CORRECT, and it does cover `n = 5`.** (`oracle_part4_fast.py`,
1524 checks.)

* **`A` has `r`-degree at most one.** Correct: with `deg_r F = 3` and
  `[w^9] F = -r^3`, the normalised rows `-[w^j]F / r^3` have `r`-degree `<= 0`,
  so every coefficient of `[F^(1/3)]_+ = -r w^3 (1 + ...)` has `r`-degree `<= 1`.
  In the descended parametrization this is `b = e = f = 0`, i.e. `A = rM+N`
  with `N = -w^2 + aw + h` — the same recorded `N`.
* **Tschirnhausen completion.** `s = Mr + T`, `T = F_2/(3M^2)`, `R = F_1/M`,
  `b = R - 3T^2`, `c = F_0 - TR + 2T^3`, `F_0 = c + Tb + T^3`. Verified.
  `J_(r,w) = M J_(s,w)` and `M J_(s,w) = -kappa(r+w)` reproduce the source.
* **(7).** For `m=3` the moment relations are `I_1 = -3 t_2`, `I_2 = -3 t_1`
  exactly (no `D`-polynomial correction), so `3 t_1' = kappa/M^2` and
  `3 t_2' = kappa(w/M - T_0/M^2)`; with `M = -v^3`, `w = v+alpha` these are
  `tau_1' = kappa/(3v^6)` and
  `tau_2' = -(kappa/3)(T/v^6 + (v+alpha)/v^3)`, and
  `tau_1 = a_1 - kappa/(15 v^5)` has pole order **exactly** five.
* **The finite no-gap lemma.** `W = d f p' - n f' p` is a polynomial equal to
  `-(d f (tail)' - n f' (tail))`, which has degree `d - ell - 1` where `ell` is
  the first nonvanishing tail index, with leading coefficient
  `d(n+ell) tau_ell`. I verified this degree/leading-coefficient structure on 43
  `(d,n)` pairs up to `d = 7`. Hence `ell >= d` forces `W = 0`, `p^d = f^n`,
  and `d | mult_f` by `gcd(d,n)=1`, so `f = (z-t)^d`; for a depressed cubic,
  `f = z^3`. I also confirmed directly, for every `n < 40` coprime to 3, that
  `tau_1 = tau_2 = 0` on `z^3 + b_2 z + c_3` forces `b_2 = c_3 = 0`.
* **`T` with pole order `k >= 2`.** `b, c` have exact pole orders `2k, 3k`
  (using `ord_pole R <= 3 < 2k`), the local cubic is
  `sigma^3 - 3t^2 sigma + 2t^3 = (sigma-t)^2(sigma+2t)`, all monomials of a
  fixed tail index have the *same* pole order `k(n+i)`, so the leading
  coefficient of `tau_i` is `[sigma^(-i)] f^(n/3)` up to a nonzero factor
  `t^(n+i)`. `k(n+1) > 5` and `k(n+2) > k+5` for all `n >= 4, k >= 2`, so both
  must vanish, so `f` is a cube, so `t = 0`. Contradiction.
* **`T` regular.** `b, c` have pole orders `l, <= l`. For odd `n` the unique
  largest pole of `tau_1` is the pure `b^((n+1)/2)` term of order `l(n+1)/2`
  (uniqueness verified: for even `N = n+1` the unique maximiser of `a+beta`
  on `2a+3beta = N` is `(N/2, 0)`), and `l(n+1) = 10` has no solution with
  `l in {1,2,3}`, `n` odd `>= 5`, `gcd(3,n)=1`. For even `n`, `tau_1` has order
  `<= ln/2`, and if that reaches 5 then `tau_2`'s pure-`b` pole `l(n+2)/2 > 5`
  exceeds its bound. So `T` has a simple pole.
* **`R` pole order three** is excluded by the same pure-`b` uniqueness
  (`3(n+1)/2 > 5` odd, `3(n+2)/2 > 6` even). Hence `b, c` have pole bounds
  `2, 3`, and `c_3 + t b_2 + t^3 = 0` with `t != 0` forbids `b_2 = c_3 = 0`.
* **`n >= 5`.** `n+1 > 5` and `n+2 > 6`, so both leading local tail coefficients
  vanish and the no-gap lemma gives `b_2 = c_3 = 0`. **Contradiction. This does
  cover `n = 5` (6 > 5 and 7 > 6).** For `n = 4` the two orders TIE with the
  bounds (`5 = 5`, `6 = 6`) — which is exactly why section 5 exists.
* All the pole-order arithmetic was verified for every `n < 6000` coprime to 3,
  and the "lower modes are strictly smaller" claim is immediate (`mode j`
  contributes at `j + i < n + i`, or `k(j+i) < k(n+i)`, or
  `l(j+1)/2 < l(n+1)/2`).

---

## 8. Note 2 section 5 — the `n = 4` equality-order endgame

Verdict: **CORRECT, and independently confirmed to be the unit ideal.**
(`oracle_part5_n4endgame.py`, 165 checks; `oracle_part5b_n4_system.py`.)

Re-derived from scratch (`G` recomputed from the binomial projections, not
copied):

* `G = [F^(4/3)]_+ + lambda_2 [F^(2/3)]_+ + lambda_1 [F^(1/3)]_+`
  `= s^4 + (4b/3 + lambda_2) s^2 + (4c/3 + lambda_1) s + 2b^2/9 + 2 lambda_2 b/3`
  and `J_(s,v)(F,G) = -I_1' s + I_2'` with the two stated invariants. Verified.
* The translation `F -> F + gamma` shifts `[F^(4/3)]_+` by `(4 gamma/3) s`, so
  `gamma = 3 lambda_1/4` absorbs `lambda_1` exactly and leaves `lambda_2`
  untouched. Verified.
* `I_1 = (4/3) U V` with `U = b + 3 lambda_2/2`, `V = c`; `I_1' = kappa/v^6`
  integrates to `UV = A_0 - 3 kappa/(20 v^5)`, so `u_2 v_3 = -3 kappa/20 != 0`.
* Boundedness of both invariants at `v = infinity` is correct: `I_2' = O(v^-2)`
  because `T ~ -v^2`; if `U` grew, `4b^3/27` would dominate while `V` decayed,
  and conversely.
* Polynomiality of `F_0 = V + T(U - beta) + T^3` at `z^3, z^2` gives
  `v_3 + t u_2 + t^3 = 0` and `v_2 + H u_2 + t u_1 + 3H t^2 = 0`; with
  `X = u_2/t^2 != 0` this is `v_3 = -t^3(1+X)` and, with the `z^4` product
  equation, `v_2 = u_1 t (1+X)/X`.
* `[z^6]`: `4u_2^3/27 - 2v_3^2/3 + kappa t/6 = 2 t^6 (X+3)(2X^2-3)/27`, so
  `E(X) = 0`.
* `[z^5]` combined with the `[v^-2]` polynomiality equation, with **no division
  by `X+3`**, gives exactly `u_1 P(X)`, `P = X^4 + 6X^2 + 18X + 9`.
* `A_0 = 0` forces `U, V` to be monomials, so `I_2` has only even powers of `z`
  and no `z^1` term, contradicting `[z^1] I_2 = -kappa != 0`. `A_0 != 0` forces
  `u_1 != 0` (else the `z^4` and `z^2` product equations kill `v_2` and `v_0`
  and hence `A_0`).
* The Bezout certificate `U(X) E + V(X) P = 1` is exact, and an independent
  Euclidean `gcd(E,P) = 1` confirms it (`E` has roots `-3, +-sqrt(6)/2`; `P`
  shares none).

**Independent emptiness check.** I assembled the whole endgame system from
scratch — 14 equations (`[z^1..z^5] UV`, `[z^1..z^6] I_2`, `[z^1..z^3] F_0`) in
the 12 unknowns `u_0,u_1,u_2,v_0..v_3,H,alpha,t,kappa,lambda_2` — and computed
a Groebner basis with the saturation `eta*kappa - 1`. **The basis is `[1]`: the
system is empty for `kappa != 0`.** It is empty even without imposing `t != 0`.
This is an independent confirmation of section 5 and agrees with the
controller's msolve result.

---

## 9. Hostile controls

(`oracle_part6_controls.py`, 67 checks.) Every step was tested against the
controls named in `AGENTS.md` and in the m=2 note. **No step excludes a
legitimate control.**

| control | behaviour | conclusion |
|---|---|---|
| Jacobian-kernel `G in C[F]` (`G = F^2`, `F^3`) | `J(F,G) = 0`; `wt(G) = k wt(F) != 4D` at `(3,2),(2,1),(9,8),(4,3)`; the corresponding `n in {6,9}` has `gcd(3,n) = 3` | the cube-face lemma **cannot** be applied; `gcd(3,n)=1` is load-bearing. Exhibited explicitly: `F = A^3 + r^9` at `(3,2)` has face `M^3 + 1`, **not** a cube, while `J(F,F^2) = 0`. |
| `F = A^3 + beta A + gamma` (constant digits) | `wt(F) = 3 wt(A)` and `face(F) = face(A)^3` at every table weight | survives every weighted cut; `L = K = 0` puts it outside section 2's `L>0` hypothesis, and section 3b treats it explicitly |
| m=2 `n=5` witness `A = r(r-w)^3-(w-r)^2`, `B = r(w-r)+1/3`, `F = A^2+B`, `G = P_5-(5/24)A` | reproduced from scratch: `J(F,G) = 5 r^2/8`, and `deg_r A = 4`, `deg_r F = 8` | it has neither the prescribed source `-kappa(r+w)` nor r-collapse, so no step here touches it. Any step that used only "`J != 0`" would wrongly exclude it; none does — every weight-excess comparison is explicitly against `wt(r+w) = max(a_w,b_w)`. |
| (32,48) near-Keller pair | fails the used equation `J_11 = 0` (`J_11 = 486 r^4`) | it never satisfies the input hypothesis `J(F,G) = -kappa(r+w)`; no spurious exclusion |
| `m=2` moment control | `Res_s(F^(-1/2)(q_1 s + q_0)) = q_0` | note 1's own caveat is real: at `m=2` the equivalence (3) fails for an `s`-linear source and the `H_0` row must be retained. For `m>=3` the `j=2` moment detects it. |
| tied-pole systems | `(bc, 9c^2-2b^3)` and `(b^2c, 9c^2-b^3)` have only the zero solution | the tied case really is empty, not saturated away |
| no-gap lemma on a true power | `f = z^d` has all `d-1` tail coefficients zero | the lemma does not exclude the case it is supposed to characterise |
| degeneration control for sections 2 and 3b (`oracle_part8_endtoend.py`, `oracle_part9_n5_endtoend.py`) | on `e = 1` the real `J(F,G)` carries the predicted weight-25 (n=4) resp. weight-34 (n=5) obstruction; on `e = 0` (triple root, `disc = 0`) that weight **disappears** in both | the lemma is not vacuously excluding everything — squarefreeness of the face is exactly what creates the obstruction, so the branch-and-continue structure of section 3 is necessary and correctly used |

---

## 10. Comparison with the controller's msolve results

`s-coordinate-reduction.md` section 6 reports that under r-collapse at `m=3`
the collapsed (3,4) system (68 equations, 18 unknowns, `eta kappa = 1`) is
EMPTY over `F_32003` and over `Q`, and that the (3,5) run is prepared/running.

* **Consistent.** Section 4 of note 2 excludes every `n >= 5` coprime to 3 under
  r-collapse, and section 5 excludes `n = 4`. My own from-scratch Groebner
  computation of the (3,4) collapsed endgame returns the unit ideal, which is
  a third independent confirmation of the same fact.
* **Section 4 does cover `n = 5`.** `n+1 = 6 > 5` and `n+2 = 7 > 6`, so the two
  leading local tail coefficients of the highest mode must vanish and the
  no-gap lemma applies. Only `n = 4` is an equality case.
* **Note 2 strictly improves the controller's uniform cascade.** The
  controller's version needed `g_(n+1), g_(n+2) != 0`, verified numerically for
  `n < 400` and explicitly flagged as unproved for all `n`. The no-gap lemma
  needs only that they are not **both** zero, and proves that for every `n`
  coprime to 3. The controller's `rho = ord_v F_2 <= 4` regime is exactly
  note 2's `k = 6 - rho >= 2` case, with the identical pole orders
  `(n+l)(6-rho) = k(n+l)`.

---

## 11. First invalid step

**None found.** The following are *unstated but true* load-bearing steps, and
one misstatement. All repairs are small.

* **(R1)** *Unstated*: `wt(G) = nD` with `deg Gamma = 3n` and leading
  coefficient `(-1)^n`. Used in section 3, in 3b, and in the edge argument.
  *Repair*: add the m=2 Lemma-S paragraph adapted to `m=3`: `F^(n/3) =`
  `M^n (1 + eps)^(n/3)` with `eps = (M B_* + C_*)/M^3 = O(v^(-4))`, so the
  weight-`nD` part of `[F^(n/3)]_+` is `M^n + (degree <= 3n-4)`; the lower modes
  have weight `<= (n-1) D`.
* **(R2)** *Unstated*: the weighted-leading / negative-`w`-projection
  interchange. It holds because `b_w > 0` makes `w`-degree and `v`-degree agree
  inside each weight, and because `2D-L > 0`, `3D-K > 0` leave finitely many
  binomial indices above any weight. *Repair*: one sentence citing Lemma T of
  `uniform-two-n-emptiness-author-proof.md` section 3.
* **(R3)** *Scope of the section-2 lemma*: it assumes `B` nonconstant (`L > 0`).
  `B = 0` and `B` a nonzero constant are not covered. *Repair*: say that at
  `n = 4` this case is excluded by `W(0) != 0` (which gives
  `L >= a_w + 2 b_w`), and that section 3b covers it for `n = 5`.
* **(R4)** *Unstated*: the section-3 cut list needs the weight excess
  `7D - a_w - b_w > max(a_w,b_w)` (it holds at all 21 weights and at all 9
  edge-dual weights) and `wt(A) = D` with `face(A) = M` at each weight — in
  particular `e r^3` has weight `> D` at `(2,1)` and `b r^2 w` has weight `> D`
  at `(3,1)`, so the **order** of the cuts is load-bearing. *Repair*: state the
  excess inequality once and note the ordering constraint.
* **(R5)** *Unstated and genuinely essential*: `deg_r F <= 5` after the table.
  If `deg_r F` could be 6 the first-exposed-edge argument fails, because
  `3 | 6`. *Repair*: say explicitly that the table forces
  `deg(W,Y,U,Z,X,V) <= (2,2,3,4,4,5)` and hence `deg_r F <= 5`.
* **(R6)** *Unstated, and the stated shortcut should be replaced*: in the edge
  argument the note concludes from "its face is a cube" that "its vertices have
  both coordinates divisible by three". That inference needs the edge face to be
  a cube **in `C[r,w]`**, which does not follow directly from `Phi(v)` being a
  cube in `C[v]` (the weight-`3D` monomials of `F` sit in an arithmetic
  progression of step `a_w` in the `w`-exponent, and a cube root in `v` need not
  respect it). *Repair*: use the cube-face lemma at the dual weight instead, which
  is both simpler and complete: there `wt(A) = D` with `face(A) = -v^3`, so
  `face(F) = M^3 + M B_* + C_*` with `deg B_*, deg C_* <= 2`, so the lemma gives
  `M B_* + C_* = 0`, i.e. `face(F) = -v^9` is the single monomial `r^3 w^9` —
  contradicting the presence of `(i*,j*)` on the same face. Also state: the dual
  weight `((9-j*)/g, (i*-3)/g)` is a pair of positive integers; `(3,9)` is the
  unique support point of `w`-degree 9 (because `[w^9]F = -r^3`); and the far
  endpoint of the first exposed edge necessarily has `r`-degree `>= 4`.
* **(R7)** *Misstatement, section 1 (F2 above)*: "`E = 0` ... with all letters
  evaluated at `r=0`". `N_1 = r^2 t_1` and `N_1(0) = 0` identically; the correct
  statement is `[r^2] N_1 = t_1(0) = -(2/81) E`. *Repair*: replace "evaluated at
  `r=0`" by "the lowest nonvanishing `r`-coefficient of `N_1`, namely
  `t_1(0) = -(2/81) E`".
* **(R8)** *Presentational, section 4*: the `tau_2` pole bound is written once
  as `k+5` and then used as `5` (T regular) and `6` (T with a simple pole).
  *Repair*: state it as `ord_pole(tau_2) <= max(6, k+6) - 1`.
* **(R9)** *Presentational, section 2*: the key inequality chain for the
  `(2,1)`-type omitted term needs the two-case split `K <= 2L-D` /
  `K > 2L-D`. "the strict inequalities follow from `L<2D`, `K<3D`" is true but
  the split should be shown, since it is the only one of the four that is not
  a one-liner.
* **(R10)** *Presentational, section 4*: "each normalized F-row has r-degree at
  most zero" should name the normalisation: divide `F` by its fixed top
  `w`-term `-r^3 w^9`, so the rows become `-[w^j]F / r^3` of `r`-degree `<= 0`
  by `deg_r F = 3`; then `F^(1/3) = -r w^3 (1 + O(1/w))` has every `w`-coefficient
  of `r`-degree `<= 1`.

### What I did **not** independently verify

The following were taken as given (they are cited by the notes and carry their
own upstream status); a defect in any of them would propagate into the (3,4)
and (3,5) conclusions:

* the descent derivation that produces the exhaustive 57-coefficient form
  `F = A^3 + AB + C` with `deg(W,Y,U,Z,X,V) <= (4,5,7,8,9,11)` (D1) — I retyped
  the form and used it, but did not re-derive descent;
* the high-row normal form `G = P_n + sum lambda_j P_j`, i.e. that *every*
  solution of the high rows has that shape, and that the residual rows are
  exactly `s^0..s^(m-2)` (D2) — note 1's equivalence (3) *assumes* the
  `s`-degree bound `deg_s J(F,G) <= m-2`;
* the P4/P5/P11 numerator system `N_1 = N_2 = 0`, `N_3 = -r nu_1`,
  `N_4 = A_2 nu_1`, ..., `N_7 = nu_1 W/3 + kappa/3` (D4) — I verified the
  scalar identity built from `N_1, N_4, N_7` but not that these are the correct
  residual-row equations;
* the normalisation `c = lambda_0 = 1`, the shear `w_old = w + r`, the fixed
  top forms `H^m, H^n` and the total-degree bounds `4m, 4n`.

---

## 12. Exactly what is proved, at what scope

| statement | status after this review |
|---|---|
| all-`m` integrability of the collapsed rows in moment coordinates (note 1 sections 1-2) | **proved**, elementary, for every `m >= 3`; the `m=2` exception is correctly excluded |
| all-`m` triple-root necessity under r-collapse (note 1 section 3) | **proved**, for every `m >= 2`, without the high-row normal form |
| the m=3 two-digit principal-pole lemma (note 2 section 2) | **proved** as stated, i.e. for `L > 0`, `L < 2D`, `K < 3D`, `q_0 > 0`, `M` squarefree, `a_w,b_w > 0` |
| the n=5 pole lemma (note 2 section 3b) | **proved**, including the `B` or `C` constant strata |
| the section-3 weighted cuts, `A = rM+N`, and `deg_r F = 3` for (3,4) | **proved** — conditional on the upstream `W(0) != 0` input of `chart-system-m3-reduction.md` P11 (whose scalar identity I re-derived independently) and on the audited high-row normal form |
| the same for (3,5) | **proved**, with **no** `W(0)` input |
| uniform collapsed endgame for every `n > 3` coprime to 3 | **proved CONDITIONAL on r-collapse**; covers `n >= 5` outright, `n = 4` by section 5 |
| **(3,4) chart-system exclusion** | **complete author proof**, modulo dependencies D1-D4 below. Independently cross-checked: my own Groebner computation of the collapsed endgame returns the unit ideal, matching the controller's msolve `[-1]` |
| **(3,5) chart-system exclusion** | **complete author proof**, modulo D1-D3 only (no `W(0)` input) |
| r-collapse for `n >= 7` at `m=3` | **OPEN** (the section-3 cuts are `n`-independent, but section 2/3b are written for `n = 4, 5`; the `F^(n/3)` weight bookkeeping has to be redone per `n`) |
| r-collapse for `m >= 4` | **OPEN** |
| H2, H3, H5, B>20, JC2 | **OPEN**; nothing here closes them |

Inherited dependencies, none of which I re-proved (all are at their own
recorded status upstream and all are cited by the notes):

* **D1** the exhaustive descended two-digit parametrization `F = A^3 + AB + C`
  with 57 retained coefficients and the digit degree budgets
  `(4,5,7,8,9,11)` (`chart-system-m3-reduction.md`, "Complete system and
  normalization" + "Polynomiality and descent of every projection used").
* **D2** the audited high-row normal form `G = P_n + sum_(j<n) lambda_j P_j`
  with every constant retained, and the exact residual-row count
  (`uniform-chart-reduction-and-n5-witness.md`; for n=5 also P14 of
  `chart-system-m3-reduction.md`, whose 24 determinant rows were verified).
* **D3** the consequences of r-collapse `F_m = M^m`, `deg_r G = n`,
  `[r^n] G = c M^n` and the Tschirnhausen reduction
  (`s-coordinate-reduction.md` section 1, PROVED HERE there; I re-derived the
  multiplicity argument and found it correct).
* **D4** (n=4 only) the P11 numerator system `N_1 = N_2 = 0`,
  `N_4 = A_2 nu_1`, `N_7 = nu_1 W/3 + kappa/3`
  (`chart-system-m3-reduction.md` P4/P5/P11). I re-derived the *scalar
  identity* that turns these into `W(0) != 0`, but not the numerator system
  itself.

A caution the notes already state and which I endorse: an exclusion of the
(3,4) and (3,5) chart systems is a statement about those two fixed degree
pairs. It is not a degree-pair-independent theorem and must not be promoted to
one.

---

## 13. Promotion recommendation

I do **not** promote anything; this is a review.

Recommendation to the controller:

1. **Note 1** (`finite-moment-coordinates-all-m.md`): I found **no defect** in
   it. I would support **PROVED HERE (elementary)** at exactly its stated
   scope, which is conditional on (D2) for the equivalence (3) — the note does
   say "Suppose G has passed the high rows" and "These are all the residual
   rows" — and, for the "collapsed rows" reading of the headline, on r-collapse.
   Its section 3 (the triple root) is unconditional given `deg_r F = m` and
   `J = a r + b`, and is the strongest statement in either note. The oracle here
   (`oracle_part4_fast.py`, 1524 checks, nothing imported from the lane) can
   serve as the independent-oracle artifact required by `AGENTS.md`; the
   frozen-candidate SHA256 and the review recording remain the controller's
   procedural step, which I do not perform.
2. **Note 2** should stay **AUTHOR PROOF** until repairs **R1-R7** are written
   in. R1, R3, R5 and R7 are substantive omissions of hypotheses (though each is
   true); R2, R4, R6, R8, R9 are presentational. After those repairs I would
   support **PROVED HERE** for:
   * the section-2 lemma and the section-3b lemma (self-contained local algebra);
   * the section-3 collapse chain **as a conditional statement**: "given the
     P11 scalar input and the audited high-row normal form, `deg_r F = 3` for
     (3,4)";
   * section 3b's unconditional (3,5) collapse;
   * section 4's uniform endgame **conditional on r-collapse**;
   * section 5's (3,4) endgame.
3. The two derived claims in the abstract of note 2 ("complete author-proof
   (3,4) AND (3,5) exclusions") should carry their dependencies in the same
   sentence: (3,4) depends on P11; (3,5) does not.
4. Worth doing before promotion: extend the supplied checker
   `check_m3n4_weighted_certificate.py` so that the four things it currently
   asserts (cube-face implication, `wt(G) = 4D`, `L >= a_w+2b_w`, `deg_r F <= 5`
   and the edge argument) are actually computed. My `oracle_part2_faces.py` and
   `oracle_part3_fast.py` do exactly that and can be adapted.
5. (`PLAN.md` at `f62668f` already lists a "uniform-n cube-face table" under
   max's packages; that is the right target.) The `n >= 7` gap is now the sharp one: sections 2 and 3b are `n`-specific
   because the nonpolynomial expansion of `F^(n/3)` changes. Since section 4
   already handles the endgame for every `n`, a single `n`-uniform version of
   the principal-pole lemma would close `m = 3` entirely. That is the highest-value
   next step suggested by this review.

---

## 14. Reviewer artifacts

```
/home/ert/data/jc2-scratch/opus-review-m3/
  review.md                      this file
  review_oracle.py               driver; runs every part, prints the total
  laurent.py                     small exact truncated-Laurent helper
  oracle_part1_expansions.py     F^(4/3), F^(5/3), weight lattice
  oracle_part2_faces.py          section-3 table from the full 57-parameter form
  oracle_part3_fast.py           cube-face lemma, wt(G)=nD, Newton edge
  oracle_part4_fast.py           note 1 all-m, triple root, section 4
  oracle_part5_n4endgame.py      tied-pole identities and section 5 identities
  oracle_part5b_n4_system.py     (3,4) collapsed system by Groebner (unit ideal)
  oracle_part6_controls.py       hostile controls
  oracle_part7_fast.py           the P11 scalar identity from the full form
  oracle_part7b_E.py             t_1(0) = -(2/81) E
  oracle_part8_endtoend.py       concrete (A,B,C) at (3,2): the real J(F,G)
                                 carries the predicted weight-25 obstruction,
                                 and loses it on the triple-root degeneration
  oracle_part9_n5_endtoend.py    the same for the n=5 lemma (weight 34)
  diag_w0.py                     scratch diagnostic
  logs/                          all run logs, incl. the three supplied checkers
```
