# Family C — commutative algebra of A = C[P,Q] inside B = C[x,y]: 7 inventor proposals

Opus inventor packet, 20 September 2026. Repository read-only. Notation as in `00-framework.md`. Status tags: PROVED-HERE / EXACT-COMPUTATION
/ CONJECTURE / REJECTED. JC2 is open; nothing here closes it. Seeds excluded by the brief: x-resultant discriminant, B0 Bezout identity.

## Standing objects (status of each, used by several ideas)

`A = C[P,Q] ⊆ Cbar ⊆ B`, `Y = Spec Cbar`, `pi: Y -> T` finite of degree `mu`, `Spec B -> Y` an open immersion, `Y \ Spec B = E_1 ∪ ... ∪ E_s`.

* **(S1) PROVED-HERE.** `Cbar = { f ∈ B : v_{E_j}(f) >= 0 ∀j }` (Krull, `Cbar` normal with boundary the `E_j`).
* **(S2) PROVED-HERE.** Each `v_{E_j}` is a divisorial valuation *at infinity*: if `v_j >= 0` on `B` its centre would lie in `A^2 ⊆ Y`, but
  its centre on `Y` is the generic point of `E_j ⊄ A^2`. So `v_j(f) < 0` for some polynomial `f` and the centre of `v_j` on `P^2` lies on
  `L_inf`.
* **(S3) ALREADY IN THE REPOSITORY — reused, not reclaimed.** `Cbar` is `A`-free of rank `mu`, `pi` is finite flat, `Cl(Y) = ⊕_j Z[E_j]`,
  `O(Y)^* = C^*`, codim-1 ramification sits on `∪E_j` (`R30_Y2_ZM_BOUNDARY_CLASS_GROUP`; A0 CM/Auslander–Buchsbaum/miracle-flatness repair,
  route-ledger 4159/4169).
* **(S4) ALREADY IN THE REPOSITORY.** (N1)–(N6) of `research/.../169-target-pullback-norm-matrix.md`: `div_Y(g) = [bar C] + Σ_j v_j(g)E_j`,
  `[bar C] = -Σ_j v_j(g)[E_j]`, `Σ_j a_j m_{ij} = e_i`, `ord_{D'}N(ρ) = Σ f(q/D')ord_q(ρ)`, `div(ω/f) = R_g - div(f)`.

Ledger sweep actually run on `docs/route-ledger.md` and on the `blocked_inferences` block of `docs/proof-graph.yaml`; greps: trace, different,
discrimin, fitting, resultant, integral closure, conductor, kahler, module, valuation, bezout, B0, equilibr, discrepanc, class group,
Auslander, free module, finite flat, flatness, generating function, degree semigroup, log canonical, Zariski-Nagata, purity, volume.divisor,
canonical divisor, K_Y, ramification divisor, Riemann.Hurwitz, Q dP, x dy, Euler potential, Legendre. Per-idea findings below.

---

## INV-C-algebra-1 — Discrepancy identity at every missing divisor

**Claim (PROVED-HERE + EXACT-COMPUTATION).** For a Keller pair and every missing divisor `E_j`: `v_{E_j}(dx∧dy) = e_j - 1`, hence `a(v_{E_j})
>= 0`. General form at any codim-1 point `Z` of `Y`: `v_Z(J) + v_Z(dx∧dy) = e_Z - 1`.

*Proof.* `O_{Y,E_j}/O_{T,h_j}` is a tamely ramified DVR extension of index `e_j`, so the different exponent is `e_j - 1`; ramification is
supported on `∪E_j` (S3), so `div_Y(pi^*(dP∧dQ)) = Σ_j (e_j-1)E_j`. Keller gives `pi^*(dP∧dQ) = J dx∧dy = dx∧dy`, and `dx∧dy` is regular
nonvanishing on `A^2 ⊆ Y`, so `div_Y(dx∧dy)` is supported on `∪E_j`. Compare. ∎

**Keller input, where.** `J ≡ 1` is used exactly once, to identify `pi^*(dP∧dQ)` with `dx∧dy`.

**Not a detector.** By (S2) each `v_{E_j}` is a node of the blow-up tree over `L_inf`, where `a` obeys `a_{E'} = 1 + Σ_{D ∋ p} a_D` with
`a_{L_inf} = -3`. So `a(v_j) >= 0` **excludes** `L_inf` itself, every divisor reached in one or two blow-ups, and satellite-heavy chains; and
it makes `e_j = a(v_j)+1` *not free passport data* — it is read off the tree position. With (E2) (`Σ_j e_j f_j <= mu-1`) the admissible region
is `0 <= a(v_j) <= mu-2`.

**Decisive test (already run here).** `check_discrepancy_Fm.py`, `check_discrepancy_Fm2.py`. Control `F_m = (x, xy^m+y)`, `J = 1+mxy^{m-1}`,
`mu = m`, `S_F = {P=0}`. Chart `x = s^{m-1}X`, `y = 1/s` gives `P = Xs^{m-1}`, `Q = (X+1)/s`, `J = mX+1`, `dx∧dy = s^{m-3} ds∧dX`; the missing
divisor is the blow-up of `X = -1` on `{s=0}` (forced by `v(Q)=0`), reached by `s = t`, `X+1 = tT`. Verbatim output:

    sympy 1.14.0
     m | e=v_E(P) | v_E(J) | v_E(dx^dy) | e-1 | v_E(J)+v_E(dx^dy) | v_E(Q)
     2 |    1     |   0    |     0      |  0  |        0          |   0
     3 |    2     |   0    |     1      |  1  |        1          |   0
     9 |    8     |   0    |     7      |  7  |        7          |   0

(rows m=4,5,6 likewise). Here `f = 1`, `m_i = e = mu-1`, saturating (E2). Next: `(x,y^2)` for the affine- ramification form (`1+0 = 1` along
`y=0`), and deliberate mutations with `J` non-constant.

**Ledger check.** `discrepanc` occurs only numerically (`R25_SOURCE_INFINITY_DISCREPANCY` = a source/infinity *degree* discrepancy); no
birational-discrepancy or blow-up-tree language anywhere. `K_Y`, `canonical divisor`, `Riemann.Hurwitz` return fibre-curve Hurwitz notes and
(N6), which keeps `r_i = ord_{E_i}R_g` as an unevaluated symbol and never reads it as a discrepancy at infinity. Blocked inference
`inequality_z_e_z_1_applies_divisors` restricts `a_Z >= e_Z+1` to divisors dominating the *target* line at infinity and explicitly excludes
affine dicritical boundary divisors; my statement is an equality about exactly those boundary divisors with a different normalisation, so it
neither uses nor contradicts that step — the packet must say this explicitly.

**Cost.** low.

---

## INV-C-algebra-2 — Escape filtration and a new f-weighted invariant

**Claim (PROVED-HERE).** With `E = Σ_j E_j` reduced and `B_n := {f ∈ B : v_{E_j}(f) >= -n ∀j} = H^0(Y, O_Y(nE))`: `B_0 = Cbar`, `∪_n B_n = B`;
each `B_n` is `A`-free of rank `mu` (reflexive rank-1 `Cbar`-module ⇒ S2 ⇒ `depth_A = 2` ⇒ free); `Y` affine makes `0 -> B_{n-1} -> B_n ->
H^0(E, O_Y(nE)|_E) -> 0` exact, so the `mu x mu` transition matrix `N_n` over `C[P,Q]` satisfies, for every `n >= 1`,

    div(det N_n) = Σ_i F_i [h_i],   F_i := Σ_{j over h_i} f_j   (independent of n).

Hence `Δ_f := Π_i H_i^{F_i} ∈ C[P,Q]` and, against the e-weighted trace-dual discriminant `div Δ_e = Σ_i (Σ_{j/i} f_j(e_j-1))[h_i]`,

    m_i = F_i + ord_{h_i}(Δ_e),     1 <= k_i <= F_i <= m_i.

**Keller input.** Through (S1)–(S3); `J ≡ 1` enters when INV-C-algebra-1 replaces `e_j - 1` by `a(v_j)`.

**Not a detector.** `F_i = Σ f_j` is a *new passport coordinate*: the passport records `m_i = Σ e_j f_j` but never the `f`-weight alone. The
relation `m_i - F_i = ord_{h_i}Δ_e` is a linear passport constraint, and `F_i = m_i` iff every `E_j` over `h_i` is unramified, i.e. (by idea
1) `a(v_j) = 0` — a tree condition.

**Decisive test.** For `F_m`, `Cbar = C[x, u, xy, ..., xy^{m-1}]` with `u = xy^m+y` (integrality from `(xy)^m = x^{m-1}u - x^{m-2}(xy)`);
build `B_1` and compute `det N_1` by linear algebra over `C[x,u]`. Prediction `det N_1 = c·x` (`F = f = 1`). Mutation controls: `(x,y^2)`
(`s=0`, `det N_n` a unit); a pair with `f_j = 2` must give exponent 2.

**Ledger check.** `fitting` returns only A0 determinant/Fitting-order matrix factorisations (ledger 4142/4153, graph 7053/7076/8708), all in
the trace/codifferent lane and all e-weighted. `free module` returns only graph 8689 (trace-dual determinant, generic valuation `Σ
f_P(e_P-1)`) whose recorded boundary is precisely "missing branches need not be ramified: `e=1` contributes to `m` but not to `v(delta_F)`" —
the gap `m_i - F_i` that this second determinant fills. No blocked inference mentions `O(nE)` or an f-weighted determinant.

**Cost.** medium.

---

## INV-C-algebra-3 — Missing divisors sit over the zeros of the common top form

**Claim (PROVED-HERE).** With `deg P = Kr`, `deg Q = Ks`, `P_top = αG^r`, `Q_top = βG^s` (`G` of degree `K`, forced by `J(P_top,Q_top) = 0`):
for every missing divisor `E_j` the centre of `v_{E_j}` on `P^2` is a zero of `G` on `L_inf`. *Proof.* `v_j(P) >= 0` by (S1); the centre `p`
lies on `{Z=0}` by (S2), so `v_j(Z) > 0`; if `G(p) ≠ 0` then `P_h(p) ≠ 0` and `v_j(P) = -Kr·v_j(Z) < 0`. ∎

**Consequence (CONJECTURE, decidable case by case).** All `s` missing divisors live in blow-up trees over at most `K` points of `L_inf` (`K >=
16`, Heitmann), so the multiset `{e_j} = {a(v_j)+1}` must be realizable as nodes of `<= K` rooted trees with root value `-3` under `a_{E'} = 1
+ Σ_{D∋p}a_D`. Deep nodes with `a >= 0` in one tree share long initial chains, which forces relations among the `e_j`.

**Keller input.** `J(P_top,Q_top) = 0` (top part of `J ≡ 1`, valid once `Kr+Ks > 2`) and (S1).

**Not a detector.** It deletes a continuum of a-priori admissible valuations and turns `(e_j)` into tree data; no "vanishes iff automorphism"
object appears.

**Decisive test.** (a) `F_m`: `K = 1`, `G = y`, computed centre `[0:1:0]` — the zero of `y` on `L_inf`; matches. (b) shear `(x,y+x^N)`: `K =
1`, no missing divisor (positive control). (c) bounded enumeration: list all blow-up trees of depth `<= 8` over one point, keep nodes with `0
<= a <= 6`, intersect with the (E2) budget for small `mu`.

**Ledger check.** `purity`, `class group`, `Zariski-Nagata` return the boundary class-group lemma and the purity/affine-line classification
(graph 5293, 6337); none localizes the missing divisors relative to `G`. Blocked inferences `local_toric_common_prefix_recentering_*` and
`formal_toric_recentering_not_automatically_legal_original` forbid treating a formal/toric recentering as a legal source automorphism — this
idea performs no source coordinate change, it only reads centres of valuations. `heitmann_corner_families_are_a_constraint` is respected: only
`K >= 16` is imported, never the unproved corner list.

**Cost.** low (proof), medium (enumeration).

---

## INV-C-algebra-4 — The degree group of C[P,Q] bounds mu from below

**Claim (PROVED-HERE).** Let `v_inf = -deg` on `L` and `w := v_inf|_K`, a divisorial valuation of `K = C(P,Q)` with value group `Γ_w = <deg
G(P,Q)> = K'Z`, `K' | K` (since `Kr, Ks ∈ Γ_w`). Then `e(v_inf/w) = K'` and the defectless identity `Σ_{v|w} e(v|w)f(v|w) = mu` gives

    mu >= K' · f_inf,  f_inf = [residue field of v_inf : residue field of w].

**Dichotomy (the passport constraint).** Either `C[P,Q]` contains an element whose `(x,y)`-degree is not a multiple of `K` (a *degree drop*,
`K' < K`), or `mu >= K >= 16`.

**Keller input.** Through `K = gcd(deg P, deg Q)` and the common-top-form structure (`J ≡ 1`), plus Heitmann's imported bound.

**Not a detector.** An inequality between two passport numbers with an explicit alternative; its conclusion is never `mu = 1`.

**Decisive test.** `P = x+y^2, Q = y+(x+y^2)^2` (automorphism, `K = 2`, `mu = 1`): `Q - P^2 = y` has degree 1, so `K' = 1` — the bound is
vacuous exactly when a degree drop exists, which shows the dichotomy is sharp and not vacuous. Then a sympy routine computing `K'` by
searching `G` of bounded weighted degree, applied to the standing controls (`H^3, H^5` is a `J=0` control only).

**Ledger check.** `degree semigroup` — no hits in ledger or graph. The identity `Σ e_i f_i = mu` appears only over *affine* target divisors
(framework §1, N4), never over the degree valuation at infinity of the target. No blocked inference mentions restricting `-deg` to `C(P,Q)`.
Caution recorded: a degree drop inside `C[P,Q]` is **not** automatically a legal RNS descent (blocked:
`approximate_root_frame_is_an_rns_descent`).

**Cost.** low.

---

## INV-C-algebra-5 — Escape orders of the mixed potential (explicitly not its membership)

**Claim (PROVED-HERE, hypotheses stated).** Let `R ∈ C[x,y]` with `dR = Q dP + x dy` (exists iff `J ≡ 1`). For a missing divisor `E_j`:
`ord_{E_j}(dP) = ord_{E_j}(dQ) = 0` since `P|_{E_j}, Q|_{E_j}` are regular and nonconstant, so `ord_{E_j}(Q dP) = 0` when `v_j(Q) = 0`; and if
`v_j(x)+v_j(y) < 0` and `v_j(y) ≠ 0` then

    v_{E_j}(R) = v_{E_j}(x) + v_{E_j}(y) = v_{E_j}(xy).

The passport gains the integer vector `(v_j(x), v_j(y))_j`, and `R ∈ Cbar` iff `v_j(xy) >= 0 ∀j`.

**Not a detector — stated explicitly.** `R ∈ C[P,Q]` *is* a detector: B0's Euler potential satisfies `S = rPQ - (r+s)R` up to a constant, and
`R30_B0_EULER_POTENTIAL_MEMBERSHIP` (ledger 4008) proves membership equivalent to polynomial automorphy. I therefore **reject** every variant
concluding `R ∈ C[P,Q]`. What is proposed is strictly weaker: the *pole orders* of `R` along the `E_j`, which are passport coordinates.

**Keller input.** Exactness of `Q dP + x dy`.

**Decisive test.** `F_m`: integrate `dR = Q dP + x dy` with sympy, then evaluate `v_E(R)` in the chart `x = s^{m-1}X, y = 1/s, s = t, X+1 =
tT` and compare with `v_E(x)+v_E(y) = (m-1) - 1 = m-2`. Mutation control: perturb so `J` is not constant — no exact `R` exists and the
identity must fail.

**Ledger check.** `Q dP`, `x dy`, `Euler potential`, `Legendre` return only the B0 files, all in the RNS weighted frame `dS = rP dQ - sQ dP -
(r+s)x dy` and all about *membership*; no note computes `v_{E_j}(R)`. Blocked inferences on target membership
(`approximate_root_status_integrality_does_not_imply`, `H_+` membership) are respected: nothing here infers membership from integrality.

**Cost.** low.

---

## INV-C-algebra-6 — Norm ledger: unconditional fibre identities and a construction

**Claim (PROVED-HERE).** `N = N_{L/K}` maps `Cbar` into `A` with `div_T N(g) = pi_*(div_Y g)`. (i) `g = P-c`: `v_{E_j}(P-c) = 0` for all `j`
and `{P=c}` is reduced smooth (`dP ≠ 0`), so `mu = Σ_{C ⊆ {P=c}} deg(Q|_C)` for **every** `c` with `{P=c}` not a component of `S_F`-pullback —
no genericity, no singular-point correction. (ii) `g = H_i(P,Q)`: `N(g) = H_i^mu`, giving `m_i + Σ_{C ⊆ Σ_i} deg(C -> h_i) = mu`, i.e. `d_i =
Σ_{C ⊆ Σ_i} deg(C -> h_i)`. (iii) construction: for any `f ∈ C[x,y]` with `v_j(f) >= 0 ∀j`, `N(f) ∈ C[P,Q]` is divisible by `Π_i H_i^{Σ_{j/i}
f_j v_j(f)}` — a machine producing target polynomials with prescribed vanishing on `S_F`.

**Keller input.** Étaleness on `A^2` (multiplicity 1 along each `C`), `dP` nowhere zero, and (S1)/(S3).

**Not a detector.** (i) upgrades the framework's (ESC) sum `mu = Σ_C d_C` from "generic `c`, away from `Sing(S_F)`" to all admissible `c`, and
with (FIB) gives `mu = chi(F_c) + E(c)` there; (ii) is a new exact passport identity; (iii) is a construction.

**Decisive test.** `(x,y^2)`: `mu=2`, `{x=c}` irreducible, `deg(y^2|_C) = 2`. `(x, y+x^N)` and `(x, y^3+xy)`: `mu=1`, `deg(Q|_C)=1`. `F_m`:
`mu = m` and `deg(Q|_{x=c}) = m` for `c ≠ 0` but `= 1` for `c = 0` — the hypothesis `h_i ⊄ {P=c}` is exactly what fails there, which is the
sharp mutation control.

**Ledger check.** `resultant`/`integral closure`: the x-resultant and its leading coefficient are the taken seed; (N4)/(N5) of note 169 record
`ord_{D'}N(ρ) = Σ f(q/D')ord_q(ρ)` and `Π_j N(ρ_j) = h^N` for one target pullback, so (ii) overlaps that note and must be cited as a
consequence, not reclaimed. (i) and (iii) are not in the ledger. Blocked `polynomial_primitive_implies_unramified_projection` does not apply.

**Cost.** low for (i)/(ii), medium for (iii).

---

## INV-C-algebra-7 — Flat fibre length and the exact (ESC) correction

**Claim.** PROVED-HERE: `pi` is finite flat of degree `mu` (S3) and étale on `A^2`, so for every `t ∈ T`, `mu - n_t = Σ_{y ∈ (∪E_j) ∩
pi^{-1}(t)} length_C((Cbar ⊗_A k(t))_y)`, with `n_t = #F^{-1}(t)`. **CONJECTURE (C7):** at a smooth point `q` of exactly one component `h_i`
that boundary length equals `Σ_{j/i} e_j f_j = m_i`, hence `n_q = d_i`. If true, the special set of `00-framework.md` satisfies `Sp ⊆
Sing(S_F) ∪ (component intersections)` — the fibre count can drop only over singular points of `S_F` — and the unresolved "corr" term of
(ESC)/(E1) is a sum of Fitting-ideal lengths supported there.

**Keller input.** Étaleness on `A^2` (retained points have fibre length 1) and freeness of `Cbar` over `A`.

**Not a detector.** It excludes an entire class of passports (special point at a smooth point of `S_F`) and pins a term the framework leaves
open.

**Decisive test.** (a) `F_m`: with `Cbar = C[x,u,xy,...,xy^{m-1}]` compute `length(Cbar/(x, u-b))` by Groebner for several `b`; prediction
total `m`, retained 1, boundary `m-1 = ef`, constant in `b`. (b) the decisive case for C7 needs a quasi-finite non- Keller pair whose `S_F` is
nodal or cuspidal; one jump of the boundary length at a smooth point of `h_i` **refutes** C7 and is itself a reusable control.

**Ledger check.** `R30_Y2_TARGET_SLICE_INTERSECTION_DEFECT` (INDEPENDENT-PASS-WITH-SCOPE) already states "finite-flat normalization length
equals retained source intersection length plus a nonnegative missing-fiber defect `beta_h(d)`", with `beta = 0` on generic slices as the
unproved terminal implication. The proved part above is that node for point fibres and must be cited, not reclaimed; the new content is only
C7 (constancy of `beta` along the smooth locus of `h_i`) and its identification with the (ESC) correction. Blocked
`local_finite_flat_fiber_length_plus_companion` forbids deriving a contradiction from the length count alone; C7 is a constancy statement, not
a contradiction.

**Cost.** medium.

---

## Self-rejected (recorded so they are not re-proposed)

* `R ∈ C[P,Q]` (potential membership) — equivalent to JC2 for the pair (`R30_B0_EULER_POTENTIAL_MEMBERSHIP`). Detector. REJECTED.
* `Cbar = B` / "no missing divisor" / "`Δ_e` a unit" — all equivalent to `mu = 1`. Detectors. REJECTED.
* Freeness of `Cbar`, `Cl(Y) = Z^s`, and the pullback ledger (N1)–(N3) — already proved in the repository; reused as (S3)/(S4), not proposed.

