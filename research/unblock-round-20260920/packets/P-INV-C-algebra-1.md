# P-INV-C-algebra-1 — the affine-boundary discrepancy row and the decorated missing-divisor record

**Task** T-C1 (executor for idea INV-C-algebra-1, merged with idea INV-C-algebra-3 and the surviving decoration
part of idea INV-C-algebra-5, per `screen-INV-C-algebra.md` §2).
**Author route** Opus executor, 20 September 2026. Repository `/home/ert/proj/jc2` read only; nothing written there.
**Status** **PROVED-HERE** (Theorem 1, Corollaries A–D, Theorem 2, Lemma 2.1) **+ EXACT-COMPUTATION** (five control
families, four scripts, output pasted verbatim below). Part (4) is a *schema with proved constraints* plus filled
rows for the controls: for a hypothetical Keller counterexample no numerical row can be produced, and none is.

**What is new.** Exactly one thing: the **affine-boundary row** of the R25 discrepancy computation, i.e. the value
of `k_Z - 3a_Z` for divisors over an *affine* target curve, which blocked inference
`inequality_z_e_z_1_applies_divisors` (proof-graph line 8929) explicitly leaves open, together with the observation
— also proved here — that the R25 route (parity + `k>=a`) **cannot** be run on that row, so the block is a genuine
asymmetry and not an oversight. Plus the merged centre-localization lemma and the decorated row schema that
`R25_PAIR_ONLY_SOURCE_TREE_INSUFFICIENT` demands.

**What this does NOT claim.**
* No new mechanism. The underlying mathematics is the classical different/ramification formula
  `K_Y = pi^* K_T + Ram` in codimension one; Theorem 1 is that formula with the hypotheses spelled out and the
  Keller step isolated. Novelty is "affine-boundary row of R25", nothing more.
* **No new source-degree bound.** Corollary C shows the affine row gives *no* lower bound on `a_j` and therefore
  does **not** strengthen `R25_GENERIC_SOURCE_DEGREE_BUDGET`. This is stated as a limitation, not hidden.
* No bounded blow-up-tree enumeration is attempted (killed in the screen, and I agree with the kill).
* No detector, no progress towards `mu = 1`, no exclusion of any degree sector. JC2 is open.
* Nothing here is asserted for wild ramification or positive characteristic.

**Standing imports used, with their repository status.**
| import | used for | status |
|---|---|---|
| Zariski / (S1)–(S3) of `ideas-INV-C-algebra.md`, `R30_Y2_ZM_BOUNDARY_CLASS_GROUP` | `Y` normal affine, `Spec B -> Y` open, boundary `= ∪E_j` | repository, reused |
| Jelonek 1993 `[JEL93-T15]` | `S_F` is a curve **in the affine target** | classical, verify at theorem level |
| Chau `[CHAU04-T1]` | `deg_P h_i = m'_i r >= 1` (only in §5, for the decoration `v_j(P)`) | classical, verify at theorem level |
| (E2) `R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY` | `Σ e_j f_j <= mu-1`, only in Corollary D | INDEPENDENT-PASS **with scope** |
| `R25_SOURCE_INFINITY_DISCREPANCY` (graph 2290) eq. (2.5)/(2.6) | comparison row and `k>=a` | AUTHOR-PROOF, **review pending** |

## 1. Setting and conventions

`P,Q in B = C[x,y]`, `J = J(P,Q)`. `A = C[P,Q]`, `K = Frac A`, `L = Frac B`, `mu = [L:K]` (**a field degree, not a
polynomial degree**). `Cbar` = integral closure of `A` in `L`, `Y = Spec Cbar` normal affine, `pi: Y -> T = A^2`
finite of degree `mu`, `Spec B -> Y` an open immersion, `Y \ Spec B = E_1 ∪ … ∪ E_s` the **missing divisors**,
`h_j = pi(E_j) ⊆ S_F ⊂ A^2_T` (Jelonek: the nonproper set is a curve in the *affine* target), `e_j` the
ramification index of `E_j` over `h_j`, `f_j = [C(E_j) : C(h_j)]` the residue degree.

Orders of 2-forms. For a codimension-1 point `Z` of a normal variety over `C` with local ring `B' = O_{Y,Z}` (a DVR,
essentially of finite type over `C`), `Λ^2 Ω_{B'/C}` is free of rank 1 (Lemma 1.1 below), and for a nonzero
`ω ∈ Ω^2_{L/C}` we put `v_Z(ω) := ` the unique `n` with `ω ∈ τ^n·Λ^2Ω_{B'/C} \ τ^{n+1}·Λ^2Ω_{B'/C}`, `τ` a
uniformizer. This is independent of all choices (two generators differ by a unit).

Sign conventions for `(a,k)` are taken **verbatim** from `research/r25-terminal-algebraization/21-source-infinity-degree-discrepancy.md`
(1.1): `W` a smooth projective surface with `pi: W -> P^2_source` and `q: W -> P^2_target` (`W` dominating the
normalization of `P^2_target` in `L`), and for a prime divisor `Z` on `W`
`a_Z = ord_Z(pi^* L_s)`, `k_Z = coeff_Z(K_W - pi^* K_{P^2_source})`, `e_Z, f_Z` the ramification/residue data over
the target divisor that `Z` dominates.

## 2. Theorem 1 (part (1) of the task): the affine ramification row on `Y`

**Lemma 1.1 (PROVED-HERE, standard).** Let `R` be a regular local `C`-algebra of dimension 1, essentially of finite
type over `C`, with residue field `κ` (so `trdeg_C κ = 1` in our situation). Let `τ` be a uniformizer and `u ∈ R`
an element whose residue `ū` is a separating transcendence basis of `κ/C`. Then `dτ, du` is an `R`-basis of
`Ω_{R/C}`, and `Λ^2Ω_{R/C} = R·(dτ ∧ du)`.

*Proof.* `C` is perfect and `char C = 0`, so `κ/C` is separably generated and the conormal sequence
`m/m^2 -> Ω_{R/C} ⊗ κ -> Ω_{κ/C} -> 0` is exact also on the left. `dτ` maps to a basis of `m/m^2 = κ·τ̄` and `du`
maps to a basis of the 1-dimensional `Ω_{κ/C} = κ·dū`. Hence `dτ, du` generate `Ω_{R/C} ⊗ κ`, so by Nakayama they
generate `Ω_{R/C}`, which is free of rank `dim R + trdeg_C κ = 2` because `R` is regular and `C` is perfect.
A generating set of size 2 of a free module of rank 2 is a basis. ∎

**Theorem 1 (PROVED-HERE).** Let `pi: Y -> T = A^2 = Spec C[P,Q]` be as in §1 (`Y` normal, `pi` finite dominant,
`char = 0`), let `h ⊂ T` be an irreducible **affine** curve with reduced equation `τ_h`, and let `Z` be a
codimension-1 point of `Y` with `pi(Z) = ` the generic point of `h`. Let `e_Z = v_Z(τ_h)` be the ramification index
and `f_Z = [C(Z):C(h)]` the residue degree. Then

    (T1a)   v_Z(pi^*(dP ∧ dQ)) = e_Z - 1                        [the different exponent, tame case]
    (T1b)   v_Z(J) + v_Z(dx ∧ dy) = e_Z - 1                     whenever F = (P,Q) is a polynomial map of A^2
    (T1c)   if in addition J is a nonzero constant (Keller):  v_Z(dx ∧ dy) = e_Z - 1.

In particular, for every missing divisor `E_j` of a Keller pair, `v_{E_j}(dx ∧ dy) = e_j - 1 >= 0`.

*Proof.* Write `R = O_{T,η_h}` (a DVR with uniformizer `s := τ_h`, residue field `κ = C(h)`, `trdeg_C κ = 1`) and
`B' = O_{Y,Z}` (a DVR because `Y` is normal, with uniformizer `t`, residue field `κ' = C(Z)`). `B'` dominates `R`,
`Frac B' = L` is finite over `Frac R = K`, and `κ'/κ` is finite.

*(i) Separability and tameness are automatic and are used exactly twice.* `char C = 0`, so (α) `κ'/κ` is separable
and `κ/C`, `κ'/C` are separably generated; (β) `e_Z` is invertible in `C` (tameness). Choose `u ∈ R` whose residue
`ū ∈ κ` is a separating transcendence basis of `κ/C`; since `κ'/κ` is finite separable, `κ'/C(ū)` is finite
separable too, so the *same* `u` is a separating transcendence basis for `κ'/C`. This is where (α) is used.

*(ii) Compute.* By Lemma 1.1, `ds ∧ du` generates `Λ^2Ω_{R/C}` and `dt ∧ du` generates `Λ^2Ω_{B'/C}`; both are
bases of the 1-dimensional `L`-vector space `Ω^2_{L/C}` (note `Ω_{L/K} = 0` because `L/K` is finite separable, so
`Ω^2_{K/C} ⊗_K L ≅ Ω^2_{L/C}` and orders may be compared). Write `s = w t^{e}` with `e = e_Z` and `w ∈ (B')^×`.
Then `ds = e w t^{e-1} dt + t^e dw`, and by Lemma 1.1 `dw = w_t dt + w_u du` with `w_t, w_u ∈ B'`. Hence

    ds ∧ du = (e·w·t^{e-1} + t^e·w_t) · (dt ∧ du).

Because `w` is a unit and `e ≠ 0` in `C` (this is where tameness (β) is used), the coefficient has `t`-order exactly
`e-1`. Therefore for any nonzero `ω ∈ Ω^2_{K/C}`, writing `ω = g·(ds ∧ du)` with `g ∈ K`,

    (★)   v_Z(ω) = e_Z·ord_h(ω) + (e_Z - 1),      ord_h(ω) := ord_h(g).

*(iii) Specialize.* `dP ∧ dQ` generates `Λ^2Ω_{C[P,Q]/C}`, which is free of rank 1 over `C[P,Q]`; hence
`ord_h(dP ∧ dQ) = 0` for **every** affine curve `h ⊂ T`. This is the only place where "the target divisor is
affine" enters, and it is exactly what fails over `L_t` (§4). So (★) gives (T1a).
Finally `F^*(dP ∧ dQ) = J·dx ∧ dy` as 2-forms on `A^2_{x,y}`, hence as elements of `Ω^2_{L/C}`, giving (T1b);
`J ∈ C^×` gives (T1c). For a missing divisor `E_j`, `h_j` is affine by Jelonek, so the hypothesis applies. ∎

**Remark 1.2 (internal consistency, PROVED-HERE).** For `Z` a codimension-1 point lying in the open part
`Spec B ⊂ Y` (an affine curve of the source) with `pi|_{A^2}` étale, one has `e_Z = 1`, `v_Z(J) = 0` and
`v_Z(dx∧dy) = 0`: (T1b) reads `0 = 0`. Conversely (T1b) says that for a **non**-Keller polynomial map the affine
ramification is measured by `v_Z(J)` alone (control C1/C2 of §6). Keller is used in (T1c) and nowhere else.

**Remark 1.3 (why the Keller step needs its own control).** In the `F_m` control the tested divisor has
`v_E(J) = 0`, so `F_m` never distinguishes (T1b) from (T1c). The mandatory mutation of §6 (family `G_N`, with
`v_E(J) = N > 0` at a divisor at source infinity over an affine target curve) supplies the missing exercise.

## 3. Part (2): translation into the repository's `(a,k)` coordinates, and the blocked row 7845

**Lemma 2.1 (PROVED-HERE).** For every missing divisor `E_j` of a Keller pair with `mu >= 2`:
(i) `v_{E_j} >= 0` on `Cbar ⊇ A`, in particular `v_j(P) >= 0` and `v_j(Q) >= 0`;
(ii) the centre `p_j` of `v_{E_j}` on `P^2_source` is a **closed point of `L_s`** (not the generic point);
(iii) `min(v_j(x), v_j(y)) = -a_j` and `a_j >= 1`;
(iv) `v_{E_j}` is realized by a unique prime divisor `Z_j` on any smooth `W` as in §1.

*Proof.* (i) `E_j` is a prime divisor on the affine normal `Y = Spec Cbar`, so its valuation is `>= 0` on `Cbar`.
(ii) If `v_j >= 0` on all of `B = C[x,y]` its centre on `A^2` would be a point of `A^2 ⊂ Y`, contradicting that the
centre on `Y` is the generic point of `E_j ⊄ Spec B` (this is (S2)); so `v_j(g) < 0` for some `g ∈ B` and the centre
on `P^2_source` lies on `L_s`. It is not the generic point of `L_s`: otherwise `v_j = ord_{L_s}` and
`v_j(P) = -deg P < 0`, contradicting (i) (here `deg P >= 1`).
(iii) Let `ℓ` be a linear form with `ℓ(p_j) ≠ 0`. Then `a_j = v_j(Z/ℓ)` where `Z` is the equation of `L_s`, and
`x = (X/ℓ)(ℓ/Z)`, `y = (Y/ℓ)(ℓ/Z)`. Since `p_j ∈ L_s` has homogeneous coordinates `[x_0:y_0:0]` with
`(x_0,y_0) ≠ (0,0)`, at least one of `X/ℓ, Y/ℓ` is a unit at `p_j`, so `min(v_j(X/ℓ), v_j(Y/ℓ)) = 0` and
`min(v_j(x),v_j(y)) = -v_j(Z/ℓ) = -a_j`. `a_j >= 1` because `p_j ∈ L_s`.
(iv) `W` dominates the normalization `Ybar` of `P^2_target` in `L`, `Y` is an open subscheme of `Ybar`, and for a
proper birational `g: W -> Ybar` with `Ybar` normal the centre `w` of the divisorial valuation `v_j` on `W`
satisfies `O_{W,w} ⊆ O_{v_j} = O_{Ybar, η_{E_j}}` with domination and equal fraction fields, hence
`O_{W,w} = O_{v_j}` and `w` is a codimension-1 point. ∎

**Corollary A (PROVED-HERE) — the affine-boundary row.** With `a_j := a_{Z_j}`, `k_j := k_{Z_j}` for the divisor
`Z_j` of Lemma 2.1(iv), for every missing divisor of a Keller pair

    (A)   k_j - 3 a_j = e_j - 1,        equivalently   k_j = 3a_j + e_j - 1 .

*Proof.* `div_{P^2_source}(dx∧dy) = -3L_s`, and for a birational morphism `pi: W -> P^2_source`,
`ord_Z(pi^*ω) = a_Z·ord_{L_s}(ω) + k_Z` for a rational 2-form `ω`, by the definition of `k_Z` as the coefficient of
`K_W - pi^*K_{P^2}`. With `ω = dx∧dy` this is `ord_{Z_j}(dx∧dy) = k_j - 3a_j`, and Theorem 1 (T1c) gives `e_j-1`. ∎

**Corollary B (PROVED-HERE) — one unified row for both boundary types.** Let `Z` be any prime divisor on `W`
dominating a prime divisor `h` of `P^2_target`. Then

    (B)   k_Z - 3a_Z + v_Z(J) = e_Z·ord_h(dP∧dQ) + (e_Z - 1),
          ord_h(dP∧dQ) = 0   if h ⊂ A^2_T   (affine)      ->   k_Z - 3a_Z + v_Z(J) =  e_Z - 1
          ord_h(dP∧dQ) = -3  if h = L_t     (infinity)    ->   k_Z - 3a_Z + v_Z(J) = -2e_Z - 1

and for a Keller pair `v_Z(J) = 0`, recovering **exactly** equation (2.5) of
`research/r25-terminal-algebraization/21-source-infinity-degree-discrepancy.md` in the infinity case and Corollary A
in the affine case. *Proof.* (★) of Theorem 1 with `ω = dP∧dQ`, plus `ord_{L_t}(dP∧dQ) = -3` (immediate from
`P = r/s, Q = 1/s`, `dP∧dQ = -s^{-3}dr∧ds`, the display (2.2) of note 21), plus `F^*(dP∧dQ) = J dx∧dy`. ∎

This answers, for the affine row, the question the blocked inference leaves open, and it *is the same computation*
as R25's: the only input that changes is the order of the target volume form along the target divisor. Verified
numerically on both sides in control C3 and C5 of §6 (and with `v_Z(J) ≠ 0` in C3 and in the mutation `G_N`).

**Relation to blocked inference `inequality_z_e_z_1_applies_divisors` (graph 7845).** That record says verbatim:
*"The inequality `a_Z>=e_Z+1` applies to divisors dominating the generic target line at infinity. It is not
asserted for affine dicritical boundary divisors."* Corollary A supplies the affine row of the identity; the next
statement shows the R25 *inequality* route genuinely dies there, so 7845 is an asymmetry, not a gap to be filled.

**Corollary C (PROVED-HERE) — the R25 route does not transfer, and there is NO new degree bound.**
R25 derives `a_Z >= e_Z + 1` over `L_t` from (2.5) `k-3a = -2e-1` plus the point-blowup induction `k >= a`
(AUTHOR-PROOF, review pending) plus a parity step (`2e = 3a-k-1 <= 2a-1` and `2e` even). On the affine row:
* combining (A) with `k_j >= a_j` gives `e_j - 1 = k_j - 3a_j >= -2a_j`, i.e. `2a_j >= 1 - e_j`, which is **vacuous**
  (`a_j >= 1`, `e_j >= 1`);
* the parity step is unavailable: (A) reads `3a_j - k_j = 1 - e_j`, and `1-e_j` has no fixed parity.
Consequently **no lower bound on `a_j` of the form `a_j >= e_j + c` follows**, and the source-degree cost
`a_j f_j·deg h_j` of affine boundary divisors in `R25_GENERIC_SOURCE_DEGREE_BUDGET` is **not** improved by this
packet. What (A) does give is an *upper* bound direction: `a_j = (k_j + 1 - e_j)/3`, so for fixed `k_j` a larger
ramification index forces a smaller source-line multiplicity.

**Corollary D (PROVED-HERE, modest) — the log-discrepancy value of a missing divisor.** Put
`A_j := k_j + 1 - a_j` (the log discrepancy of `Z_j` for the pair `(P^2_source, L_s)`). Then

    (D1)   A_j = 2 a_j + e_j >= 3,     hence  k_j >= a_j + 2;
    (D2)   k_j ≡ e_j - 1 (mod 3)   (also true for the infinity row, since -2e-1 ≡ e-1 mod 3);
    (D3)   with (E2):  Σ_j (A_j - 2a_j) f_j = Σ_j e_j f_j <= mu - 1.

(D1) is **strictly stronger** than the generic `A >= 1` (`k >= a`) that the point-blowup induction gives: no missing
divisor of a Keller pair is a "toroidal" node of the blow-up tree over `L_s` (those have `A = 1`), nor a node with
`A = 2`. Since `A` increases by 1 at a free blow-up on a single exceptional component and adds at intersections,
`A_j >= 3` means at least two free blow-ups beyond the first one occurred in the chain extracting `Z_j`.
I deliberately do **not** turn this into a tree enumeration (see the kill in the screen, which I endorse).

## 4. Part (3): the merged centre-localization lemma (idea INV-C-algebra-3)

**Lemma 3.1 (PROVED-HERE, classical).** Let `f, g ∈ C[x,y]` be nonconstant homogeneous forms with `J(f,g) = 0`.
Put `d_f = deg f`, `d_g = deg g`, `K = gcd(d_f,d_g)`, `r = d_f/K`, `s = d_g/K`. Then there are `α, β ∈ C^×` and a
form `G` of degree `K` with `f = α G^r`, `g = β G^s`.

*Proof.* `J(f,g)=0` means `df ∧ dg = 0`, so `dg = λ df` for some `λ ∈ C(x,y)` (`df ≠ 0` since `char = 0` and `f` is
nonconstant). Euler: `x f_x + y f_y = d_f f` and `x g_x + y g_y = d_g g`, so `d_g g = λ d_f f`, i.e.
`λ = d_g g/(d_f f)`. Substituting into `dg = λ df` gives `d_f·dg/g = d_g·df/f`, i.e. `d log(g^{d_f}) =
d log(f^{d_g})`, so `f^{d_g} = c·g^{d_f}` for some `c ∈ C^×`. Thus `f^{Ks} = c g^{Kr}`, hence `f^s = c' g^r`. Both
forms split into linear factors; if a linear form `ℓ` occurs with multiplicity `m` in `f` and `n` in `g` then
`sm = rn`, and `gcd(r,s)=1` forces `r | m`. Write `f = α ∏ ℓ_i^{r μ_i}` and set `G = ∏ ℓ_i^{μ_i}`; then
`f = αG^r`, `deg G = d_f/r = K`, and `g^r = c''(G^r)^s` gives `g = βG^s`. ∎

For a Keller pair with `deg P + deg Q > 2`, the top-degree part of `J(P,Q) = 1` is `J(P_top, Q_top)`, which must
vanish, so Lemma 3.1 applies with `f = P_top`, `g = Q_top`: `P_top = αG^r`, `Q_top = βG^s`, `deg G = K`,
`deg P = Kr`, `deg Q = Ks`, `gcd(r,s) = 1` — the framework's normalisation, now proved rather than assumed.

**Theorem 2 (PROVED-HERE) — centre localization.** For a Keller counterexample (`mu >= 2`, `deg P + deg Q > 2`) and
every missing divisor `E_j`, the centre `p_j` of `v_{E_j}` on `P^2_source` is a point of `L_s` with `G(p_j) = 0`.
Quantitatively, with `ℓ` a linear form nonvanishing at `p_j` and `P_h, Q_h` the homogenizations,

    (C1)   v_j(P_h/ℓ^{Kr}) = v_j(P) + Kr·a_j >= Kr·a_j,        v_j(Q_h/ℓ^{Ks}) >= Ks·a_j .

*Proof.* `p_j` is a closed point of `L_s` by Lemma 2.1(ii). Suppose `G(p_j) ≠ 0`. Since `P_h|_{L_s} = P_top = αG^r`
and `α ≠ 0`, the regular function `P_h/ℓ^{Kr}` has value `αG(p_j)^r/ℓ(p_j)^{Kr} ≠ 0` at `p_j`, so
`v_j(P_h/ℓ^{Kr}) = 0`. From `P = (P_h/ℓ^{Kr})·(ℓ/Z)^{Kr}` and `v_j(ℓ/Z) = -a_j` we get
`v_j(P) = -Kr·a_j <= -Kr < 0`, contradicting `v_j(P) >= 0` (Lemma 2.1(i)). The displayed inequalities are the same
identity `v_j(P) = v_j(P_h/ℓ^{Kr}) - Kr a_j` combined with `v_j(P) >= 0`, and likewise for `Q`. ∎

**Reading.** Theorem 2 says the missing divisors live in the blow-up trees over the (at most `K`) zeros of `G` on
`L_s`, and (C1) says more: the valuation has contact of order at least `Kr·a_j` with the projective curve
`{P_h = 0}` and at least `Ks·a_j` with `{Q_h = 0}`. (C1) is a restatement of `v_j(P), v_j(Q) >= 0` in projective
terms, not an independent fact — stated because it is the form that feeds a decorated tree argument.

**Honest scope of the control for Theorem 2.** Every *Keller* pair in 2 variables that is actually known is an
automorphism, which has **no** missing divisor; so Theorem 2 has no nonvacuous Keller control, and I do not pretend
otherwise. What is controlled exactly (script `...-centre.py`, §6 control C6) is the discriminating inequality that
drives the proof, on a non-Keller pair with dependent top forms (`G = y(y-x)`, `P = G+x`, `Q = G^2+y`): at every
tested centre with `G ≠ 0` one has `v(P) = -(deg P)·a` **exactly**, and at every centre with `G = 0` one has
`v(P) > -(deg P)·a` **strictly**. This is the content of the proof; the Keller hypothesis enters only through
`P_top = αG^r` (Lemma 3.1) and `v_j >= 0 on A` (Lemma 2.1(i)).

## 5. Part (4): the decorated missing-divisor record

`R25_PAIR_ONLY_SOURCE_TREE_INSUFFICIENT` (graph 2360) requires "at least valuations `nu_E(P)`, `nu_E(Q)`, residue
degree and center/incidence data". The row schema, one row per missing divisor `E_j` of a hypothetical Keller
counterexample, is

    ROW_j = ( p_j ; a_j ; k_j ; e_j ; f_j ; v_j(x) ; v_j(y) ; v_j(P) ; v_j(Q) )

with the following entries **proved** (PROVED-HERE unless marked) to satisfy:

| # | relation | source |
|---|---|---|
| R1 | `k_j - 3a_j = e_j - 1` | Corollary A |
| R2 | `a_j >= 1`, `e_j >= 1`, `f_j >= 1`, `k_j = 3a_j+e_j-1 >= e_j+2` | Cor. A + Lemma 2.1(iii) |
| R3 | `A_j := k_j+1-a_j = 2a_j+e_j >= 3` and `k_j ≡ e_j-1 (mod 3)` | Corollary D |
| R4 | `p_j ∈ L_s`, closed point, `G(p_j) = 0` (so at most `K` distinct centres) | Theorem 2 |
| R5 | `min(v_j(x), v_j(y)) = -a_j` | Lemma 2.1(iii) |
| R6 | `v_j(x) = v_j(y) = -a_j` iff `p_j ∉ {[1:0:0],[0:1:0]}`; `v_j(x) > -a_j` iff `p_j = [0:1:0]`; `v_j(y) > -a_j` iff `p_j = [1:0:0]` | proof of Lemma 2.1(iii) |
| R7 | `v_j(P) >= 0`, `v_j(Q) >= 0`; and `v_j(P) = e_j·ord_{h_j}(P)`, `v_j(Q) = e_j·ord_{h_j}(Q)` (orders of vanishing of the coordinate functions along the target curve `h_j`); in particular both are `0` unless `h_j` is a component of `{P=0}` resp. `{Q=0}` | Lemma 2.1(i) + `v_j = e_j·ord_{h_j}` on `K` |
| R8 | `v_j(P_h/ℓ^{Kr}) >= Kr a_j`, `v_j(Q_h/ℓ^{Ks}) >= Ks a_j` | Theorem 2 (C1) |
| R9 | `Σ_{j over h_i} e_j f_j = m_i` and `Σ_i m_i <= mu - 1` | (E2), **imported with scope** |
| R10 | `h_j` is a polynomial curve, `deg_P(h_i) = m'_i r >= 1` | Jelonek + Chau, **imported, verify at theorem level** |

Note that R1 makes `k_j` a *dependent* coordinate: the record `(p_j, a_j, e_j, f_j, v_j(x), v_j(y), v_j(P), v_j(Q))`
determines `k_j`. That is the precise sense in which this packet removes one degree of freedom from the decorated
source tree, and it is all it removes.

## 6. Part (5): controls

All scripts live next to this packet; all use exact rational arithmetic (`sympy` 1.14.0, no series truncation, no
floating point). Orders are read off exact rational functions of the chart parameter. Shared helper:
`P-INV-C-algebra-1-lib.py` (the `chart_row` routine returns every decoration of a divisorial valuation given by an
explicit chart, plus both candidate right-hand sides). Caveat recorded in the code and reproduced here: the
`f`-column is the residue degree **only** when the supplied `resgen` really generates `C(h)`; control C2 below
prints the wrong value first on purpose to show the trap (`h` a cuspidal cubic, `C(h) = C(Q/P) ≠ C(P)`).

### C0 — `F_m`, `m = 2..6, 9` (rerun of the idea packet's control, extended)

Command:

    cd <scratchpad>/unblock && python3 P-INV-C-algebra-1-fm.py

Verbatim output:

```
sympy 1.14.0
  m | centre   |  a |  k |  e |  f | v(x)| v(y)| v(P)| v(Q)| v(J)| v(dx^dy)| v(J)+v(dx^dy) | e-1 | k-3a+v(J) | k_tree
---------------------------------------------------------------------------------------------------------------------
  2 | [0:1:0]  |  1 |  3 |  1 |  1 |   1 |  -1 |   1 |   0 |   0 |       0 |             0 |   0 |         0 |      3
  3 | [0:1:0]  |  1 |  4 |  2 |  1 |   2 |  -1 |   2 |   0 |   0 |       1 |             1 |   1 |         1 |      4
  4 | [0:1:0]  |  1 |  5 |  3 |  1 |   3 |  -1 |   3 |   0 |   0 |       2 |             2 |   2 |         2 |      5
  5 | [0:1:0]  |  1 |  6 |  4 |  1 |   4 |  -1 |   4 |   0 |   0 |       3 |             3 |   3 |         3 |      6
  6 | [0:1:0]  |  1 |  7 |  5 |  1 |   5 |  -1 |   5 |   0 |   0 |       4 |             4 |   4 |         4 |      7
  9 | [0:1:0]  |  1 | 10 |  8 |  1 |   8 |  -1 |   8 |   0 |   0 |       7 |             7 |   7 |         7 |     10

residue of Q along E (generator of C(E) over C(h)): T
ALL CHECKS PASS: True
```

`F_m = (x, xy^m+y)` is **not** Keller (`J = 1+mxy^{m-1}`) but is quasi-finite with `mu = m`, `S_F = {P=0}`, one
missing divisor, `e = m-1`, `f = 1`, `m_i = e f = mu-1` (saturating (E2)). The divisor is the free blow-up of
`X = -1` on the exceptional divisor of the monomial valuation `v(x)=m-1, v(y)=-1`; `k` is computed twice and
independently — once as `v(dx∧dy)+3a` from the chart Jacobian, once as the tree value `k = α+β-1+1` for the
monomial weights `(α,β) = (m,1)` in the chart `(u,w) = (x/y, 1/y)` at the centre `[0:1:0]` followed by one free
blow-up (column `k_tree`). The two agree in every row. Rows `m = 3, 9` reproduce the idea packet's numbers
(`e=2, v_E(dx∧dy)=1` and `e=8, v_E(dx∧dy)=7`). `v_E(J) = 0` throughout — hence C1' below.

### C1' — MANDATORY mutation: a boundary divisor with `v_E(J) > 0`

`G_N = (xy, y^N)` (a standing control of the framework), `mu = N`, `S_F = {Q=0}` affine; missing divisor = the
monomial valuation `v(x) = -1, v(y) = +1`, which lies at **source infinity** (`v(x)<0`) and over an **affine**
target curve, and has `v_E(J) = N > 0`. (T1b) then predicts `v_E(dx∧dy) = e-1-v_E(J) = -1`, i.e. the source volume
form must have a *pole* along the missing divisor — a regime the `F_m` control cannot reach.

Command:

    cd <scratchpad>/unblock && python3 P-INV-C-algebra-1-mutation.py

Verbatim output:

```
sympy 1.14.0
  N |  a |  k |  e |  f | v(x)| v(y)| v(P)| v(Q)| v(J)| v(dx^dy)| v(J)+v(dx^dy) | e-1 | -2e-1 | affine row | infinity row
-------------------------------------------------------------------------------------------------------------------------
  2 |  1 |  2 |  2 |  1 |  -1 |   1 |   0 |   2 |   2 |      -1 |             1 |   1 |    -5 |      HOLDS |        FAILS
  3 |  1 |  2 |  3 |  1 |  -1 |   1 |   0 |   3 |   3 |      -1 |             2 |   2 |    -7 |      HOLDS |        FAILS
  4 |  1 |  2 |  4 |  1 |  -1 |   1 |   0 |   4 |   4 |      -1 |             3 |   3 |    -9 |      HOLDS |        FAILS
  5 |  1 |  2 |  5 |  1 |  -1 |   1 |   0 |   5 |   5 |      -1 |             4 |   4 |   -11 |      HOLDS |        FAILS
  6 |  1 |  2 |  6 |  1 |  -1 |   1 |   0 |   6 |   6 |      -1 |             5 |   5 |   -13 |      HOLDS |        FAILS

v_E(J) > 0 at every tested divisor      : True
affine row  v(J)+v(dx^dy) = e-1  holds  : True
infinity row -2e-1 (wrong here) fails   : True
e*f summed over the one divisor over h  : [(2, 2), (3, 3), (4, 4), (5, 5), (6, 6)]  = mu = N  (so no divisor missed)
```

This is simultaneously the negative control for the infinity row: `-2e-1` is wrong at every row.
Note `Σ e f = N = mu` over this single divisor, so no divisor over `h` was missed; and `m_i = mu` here violates
(E2) `m_i <= mu-1`, as it must, `G_N` being non-Keller — a useful independent check that (E2) is Keller-specific.

### C2..C5 — positive, negative, codimension mutation and vacuous controls

Command:

    cd <scratchpad>/unblock && python3 P-INV-C-algebra-1-controls.py

Verbatim output:

```
sympy 1.14.0

-- C1 POSITIVE: (x,y^n) at Z={y=0}, h={Q=0} affine, v_Z(J)=n-1>0
(x,y^2)                    a= 0 k=  0 e= 2 f= 1 v(x)=  0 v(y)=  1 v(J)=  1 v(dx^dy)=  0 | v(J)+v(dx^dy)=   1  target e-1=   1  -> HOLDS
(x,y^3)                    a= 0 k=  0 e= 3 f= 1 v(x)=  0 v(y)=  1 v(J)=  2 v(dx^dy)=  0 | v(J)+v(dx^dy)=   2  target e-1=   2  -> HOLDS
(x,y^4)                    a= 0 k=  0 e= 4 f= 1 v(x)=  0 v(y)=  1 v(J)=  3 v(dx^dy)=  0 | v(J)+v(dx^dy)=   3  target e-1=   3  -> HOLDS
(x,y^7)                    a= 0 k=  0 e= 7 f= 1 v(x)=  0 v(y)=  1 v(J)=  6 v(dx^dy)=  0 | v(J)+v(dx^dy)=   6  target e-1=   6  -> HOLDS

-- C2 POSITIVE: (x,y^3+xy) at the affine ramification curve x=-3y^2
   wrong residue generator resgen=P gives spurious f = 2
(x,y^3+xy) ram. curve      a= 0 k=  0 e= 2 f= 1 v(x)=  0 v(y)=  0 v(J)=  1 v(dx^dy)=  0 | v(J)+v(dx^dy)=   1  target e-1=   1  -> HOLDS
   (uniformizer of h used: 4P^3+27Q^2, the discriminant; e computed = 2 ; residue of Q/P along Z = 2*T/3 )

-- C3 NEGATIVE: (x,y^2) at v(x)=-2,v(y)=-1, which dominates L_t
(x,y^2) over L_t [affine]  a= 2 k=  2 e= 2 f= 1 v(x)= -2 v(y)= -1 v(J)= -1 v(dx^dy)= -4 | v(J)+v(dx^dy)=  -5  target e-1=   1  -> FAILS
(x,y^2) over L_t [R25]     a= 2 k=  2 e= 2 f= 1 v(x)= -2 v(y)= -1 v(J)= -1 v(dx^dy)= -4 | v(J)+v(dx^dy)=  -5  target -2e-1=  -5  -> HOLDS

-- C4 MUTATION: F_m at v(x)=v(y)=1, target centre is a POINT
F_3 at centre (0,0)        a=-1 k= -2 e= 1 f= 1 v(x)=  1 v(y)=  1 v(J)=  0 v(dx^dy)=  1 | v(J)+v(dx^dy)=   1  target naive e-1=   0  -> FAILS
   (a,k) printed here are meaningless: the centre is not on L_s)
F_5 at centre (0,0)        a=-1 k= -2 e= 1 f= 1 v(x)=  1 v(y)=  1 v(J)=  0 v(dx^dy)=  1 | v(J)+v(dx^dy)=   1  target naive e-1=   0  -> FAILS
   (a,k) printed here are meaningless: the centre is not on L_s)

-- C5 VACUOUS/KELLER: shear (x,y+x^N)
   mu = 1, S_F empty, no missing divisor: the affine row has EMPTY range
shear N=2 over L_t         a= 2 k=  3 e= 1 f= 1 v(x)= -1 v(y)= -2 v(J)=  0 v(dx^dy)= -3 | v(J)+v(dx^dy)=  -3  target -2e-1=  -3  -> HOLDS
   ... k-3a = -3, -2e-1 = -3, a = 2, v(J) = 0
shear N=3 over L_t         a= 3 k=  6 e= 1 f= 1 v(x)= -1 v(y)= -3 v(J)=  0 v(dx^dy)= -3 | v(J)+v(dx^dy)=  -3  target -2e-1=  -3  -> HOLDS
   ... k-3a = -3, -2e-1 = -3, a = 3, v(J) = 0
shear N=4 over L_t         a= 4 k=  9 e= 1 f= 1 v(x)= -1 v(y)= -4 v(J)=  0 v(dx^dy)= -3 | v(J)+v(dx^dy)=  -3  target -2e-1=  -3  -> HOLDS
   ... k-3a = -3, -2e-1 = -3, a = 4, v(J) = 0

SUMMARY  C1 positive HOLDS: True | C2 positive HOLDS: True | C3 affine FAILS as required: True and R25 row HOLDS: True | C4 mutation FAILS as required: True | C5 Keller infinity row HOLDS: True
```

Readings:
* **C1 positive** `(x,y^n)` at the affine ramification divisor `{y=0}`: `v_Z(J) = n-1 > 0`, `v_Z(dx∧dy) = 0`,
  `e = n`: (T1b) holds. This is the second family exercising `v_Z(J) > 0`, here with the divisor *inside* `A^2`.
* **C2 positive** `(x, y^3+xy)` at the affine ramification curve `x = -3y^2` over the discriminant
  `{4P^3+27Q^2 = 0}`: `e = 2`, `v_Z(J) = 1`, row holds. The deliberately wrong residue generator is printed first.
* **C3 negative** `(x,y^2)` at `v(x) = -2, v(y) = -1`, which dominates `L_t`: the **affine** row FAILS
  (`-5 ≠ 1`) and the **R25 infinity** row HOLDS (`-5 = -2e-1`). The affineness hypothesis of Theorem 1(iii) is
  therefore load-bearing, exactly as Corollary B predicts, and `v_Z(J) = -1 ≠ 0` here, so this also checks the
  general form (B) rather than only the Keller specialization.
* **C4 mutation** `F_m` at `v(x)=v(y)=1`: the target centre is a closed **point** of `A^2_T` (codimension 2), the
  codimension-1 hypothesis is dropped, and the row FAILS (`1 ≠ 0`). `(a,k)` printed there are meaningless because
  the centre is not on `L_s`. The hypothesis "`Z` lies over a codimension-1 point of `T`" is load-bearing.
* **C5 vacuous / Keller** shear `(x, y+x^N)`: `mu = 1`, `S_F = ∅`, **no missing divisor**, so Corollary A has empty
  range — the decorated table is empty, which is the honest content of this control. Its unique divisor over `L_t`
  (`v(x) = -1`, `v(y) = -N`, a non-monomial valuation, `a = N`, `k = 3N-3`, `e = f = 1`) satisfies
  `k-3a = -3 = -2e-1`: this is the only genuinely **Keller** verification of the R25 infinity row available, and
  it passes for `N = 2,3,4`.

### C6 — control for Theorem 2 (centre localization)

Command:

    cd <scratchpad>/unblock && python3 P-INV-C-algebra-1-centre.py

Verbatim output (42 lines, pasted in full):

```
sympy 1.14.0
deg P = 2  deg Q = 4  P_top = -x*y + y**2  Q_top = x**2*y**2 - 2*x*y**3 + y**4
J(P_top,Q_top) = 0  (must be 0)
K = gcd = 2  G = -y*(x - y)  zeros of G on L_inf: [1:0:0] (c=0) and [1:1:0] (c=1)

  centre        |  a  b |  a_v | v(P) | -(deg P)*a_v | v(Q) | G(centre)
-----------------------------------------------------------------------
  [1:0   :0]    |  1  1 |   1  |   -1 |           -2 |   -2 | 0
  [1:0   :0]    |  2  1 |   1  |   -1 |           -2 |    0 | 0
  [1:0   :0]    |  3  1 |   1  |   -1 |           -2 |    2 | 0
  [1:0   :0]    |  1  2 |   2  |   -3 |           -4 |   -6 | 0
  [1:0   :0]    |  3  2 |   2  |   -2 |           -4 |   -2 | 0
  [1:0   :0]    |  5  2 |   2  |   -2 |           -4 |    2 | 0
  [1:1   :0]    |  1  1 |   1  |   -1 |           -2 |   -2 | 0
  [1:1   :0]    |  2  1 |   1  |   -1 |           -2 |   -1 | 0
  [1:1   :0]    |  3  1 |   1  |   -1 |           -2 |   -1 | 0
  [1:1   :0]    |  1  2 |   2  |   -3 |           -4 |   -6 | 0
  [1:1   :0]    |  3  2 |   2  |   -2 |           -4 |   -2 | 0
  [1:1   :0]    |  5  2 |   2  |   -2 |           -4 |   -2 | 0
  [1:2   :0]    |  1  1 |   1  |   -2 |           -2 |   -4 | 2
  [1:2   :0]    |  2  1 |   1  |   -2 |           -2 |   -4 | 2
  [1:2   :0]    |  3  1 |   1  |   -2 |           -2 |   -4 | 2
  [1:2   :0]    |  1  2 |   2  |   -4 |           -4 |   -8 | 2
  [1:2   :0]    |  3  2 |   2  |   -4 |           -4 |   -8 | 2
  [1:2   :0]    |  5  2 |   2  |   -4 |           -4 |   -8 | 2
  [1:-1  :0]    |  1  1 |   1  |   -2 |           -2 |   -4 | 2
  [1:-1  :0]    |  2  1 |   1  |   -2 |           -2 |   -4 | 2
  [1:-1  :0]    |  3  1 |   1  |   -2 |           -2 |   -4 | 2
  [1:-1  :0]    |  1  2 |   2  |   -4 |           -4 |   -8 | 2
  [1:-1  :0]    |  3  2 |   2  |   -4 |           -4 |   -8 | 2
  [1:-1  :0]    |  5  2 |   2  |   -4 |           -4 |   -8 | 2
  [1:1/2 :0]    |  1  1 |   1  |   -2 |           -2 |   -4 | -1/4
  [1:1/2 :0]    |  2  1 |   1  |   -2 |           -2 |   -4 | -1/4
  [1:1/2 :0]    |  3  1 |   1  |   -2 |           -2 |   -4 | -1/4
  [1:1/2 :0]    |  1  2 |   2  |   -4 |           -4 |   -8 | -1/4
  [1:1/2 :0]    |  3  2 |   2  |   -4 |           -4 |   -8 | -1/4
  [1:1/2 :0]    |  5  2 |   2  |   -4 |           -4 |   -8 | -1/4
  [0:1:0]       |  1  1 |   1  |   -2 |           -2 |    - | 1
  [0:1:0]       |  2  1 |   1  |   -2 |           -2 |    - | 1
  [0:1:0]       |  3  2 |   2  |   -4 |           -4 |    - | 1

v(P) = -(deg P)*a exactly iff G(centre) != 0, and v(P) > -(deg P)*a iff G(centre) = 0 : True
consequence: v(P) < 0 at every centre with G != 0, so v >= 0 on C[P,Q] forces G(centre) = 0.  Lemma control PASSES.
```

Every centre with `G ≠ 0` gives `v(P) = -(deg P)·a` **exactly**; every centre with `G = 0` gives
`v(P) > -(deg P)·a` **strictly**. Since `-(deg P)·a < 0`, a valuation with `v >= 0` on `C[P,Q]` cannot be centred
where `G ≠ 0`. (In this non-Keller family `v(P) < 0` at *every* tested centre, consistent with there being no
missing divisor; the control verifies the inequality that drives the proof, not the conclusion — see the honest
scope note at the end of §4.)

### Filled decorated rows for the controls

| map | Keller? | centre `p` | `a` | `k` | `e` | `f` | `v(x)` | `v(y)` | `v(P)` | `v(Q)` | `v(J)` | `k-3a+v(J)` | `e-1` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `F_3` | no | `[0:1:0]` | 1 | 4 | 2 | 1 | 2 | -1 | 2 | 0 | 0 | 1 | 1 |
| `F_6` | no | `[0:1:0]` | 1 | 7 | 5 | 1 | 5 | -1 | 5 | 0 | 0 | 4 | 4 |
| `F_9` | no | `[0:1:0]` | 1 | 10 | 8 | 1 | 8 | -1 | 8 | 0 | 0 | 7 | 7 |
| `G_4` | no | `[1:0:0]` | 1 | 2 | 4 | 1 | -1 | 1 | 0 | 4 | 4 | 3 | 3 |
| `G_6` | no | `[1:0:0]` | 1 | 2 | 6 | 1 | -1 | 1 | 0 | 6 | 6 | 5 | 5 |
| `(x,y^7)` at `{y=0}` | no | affine (none) | 0 | 0 | 7 | 1 | 0 | 1 | 0 | 7 | 6 | 6 | 6 |
| `(x,y^3+xy)` at ram. curve | no | affine (none) | 0 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| shear `(x,y+x^N)` | **yes** | — | — | — | — | — | — | — | — | — | — | *no missing divisor* | |

The last row is the only Keller entry and it is empty by Lemma 2.1 — which is the whole difficulty of JC2: the
decorated table of a genuine counterexample is exactly the object nobody can produce, and this packet only
constrains its rows.

## 7. First unsupported step, limitations, ledger and literature

**First unsupported step (of the intended application, not of any proof above).** Every statement in §§2–5 is
proved here from the listed imports. The first step that is *not* supported is the one a terminal argument would
need next:

> from the decorated rows `(p_j, a_j, k_j, e_j, f_j, v_j(x), v_j(y), v_j(P), v_j(Q))` together with R1–R10, derive a
> **lower** bound on `a_j` (equivalently on `k_j`) for affine boundary divisors, of the kind
> `R25_GENERIC_SOURCE_DEGREE_BUDGET` consumes.

Corollary C shows the R25 mechanism (parity + `k >= a`) provably does **not** deliver this on the affine row, and I
have no substitute. Everything downstream of that step is unsupported. In particular nothing here excludes any
`(u,v,e)` sector, any `mu`, or any degree pair.

**Other limitations, explicitly.**
1. `(E2)` is used only in Corollary D (R9) and is imported *with its stated scope* (`E_j` disjoint smooth affine
   lines, `h_i` with normalization `A^1`); Corollary D inherits that scope, Corollaries A–C do not depend on it.
2. Chau and Jelonek are used at bibliographic depth (`h_j` affine; `deg_P h_i = m'_i r >= 1`) and are marked
   "verify at theorem level". Jelonek's statement — `S_F` is a curve *in the affine target* — is load-bearing for
   Theorem 1's applicability to the `E_j`; if some `h_j` were not affine the affine row would not apply to that `j`.
3. `k_j >= a_j` is quoted from `R25_SOURCE_INFINITY_DISCREPANCY` (AUTHOR-PROOF, **review pending**) and is used
   only inside Corollary C's *negative* statement and in the comparison in Corollary D; (D1) itself does not use it.
4. Theorem 2 has no nonvacuous Keller control (there are none to be had), and its control C6 checks the driving
   inequality, not the conclusion.
5. `mu = [L:K]` is a field degree throughout; `e_j, f_j` are ramification/residue data of `E_j -> h_j`; none of
   these is a polynomial degree, and `deg G = K = gcd(deg P, deg Q)` is a polynomial degree. `E_j` is a curve on
   the normal `Y`, and `C(E_j)` is its function field; no normalization of `h_j` is silently substituted for `h_j`
   (in `f_j = [C(E_j):C(h_j)]` the field `C(h_j)` is the function field of `h_j`, which equals that of its
   normalization — this is the one place where curve and normalization agree and it is used knowingly).

**Ledger / blocked-inference check (greps run by me in the read-only repository).**
`grep -n -A4 inequality_z_e_z_1_applies_divisors docs/proof-graph.yaml` → line 8929, quoted in §3.
`grep -rn R25_SOURCE_INFINITY_DISCREPANCY docs/proof-graph.yaml` → node at line 2290 (statement, proof and the
`k_Z-3a_Z=-2e_Z-1` display), file `research/r25-terminal-algebraization/21-source-infinity-degree-discrepancy.md`
read at §§1–2 (displays (1.1), (2.2)–(2.7)). `R25_PAIR_ONLY_SOURCE_TREE_INSUFFICIENT` read (its "result" field is
the requirement §5 answers).
`grep -ni 'different|Riemann.Hurwitz|ramification divisor|discrepanc' docs/literature.md docs/literature-statements.yaml`
→ no record of the different/discrepancy identity; the only `discrepanc` hits are numerical ("different quantities")
and the R25 node. So the identity is not recorded in the literature files, and I do not claim it is new mathematics.

**Literature comparison.** Theorem 1 is the classical *different* computation for a tamely ramified extension of
discrete valuation rings (Serre, *Corps locaux*, III §§3–6: tame ⟹ `d = e-1`), equivalently the codimension-1
Riemann–Hurwitz/ramification formula `K_Y = pi^*K_T + Σ (e_Z-1)Z` for a finite dominant map of normal varieties in
characteristic zero (Hartshorne IV.2.3 for curves; the surface statement is standard). Lemma 3.1 is the classical
"dependent top forms are powers of a common form" lemma used throughout the Jacobian-conjecture literature
(Abhyankar's expansion technique; also the standard first step of every Newton-polygon treatment). Lemma 2.1 and
Theorem 2 are elementary valuation-theoretic bookkeeping. **All four statements are memory-based attributions at
the level of "this is the standard theorem"; they should be verified at theorem level before any external claim.**
The genuinely repository-local content is Corollary A/B/C/D and §5: the affine row in `(a,k)` coordinates, the
unified row (B) containing R25's (2.5) as its infinity case, the proof that the R25 *inequality* route dies on the
affine row, and the constraint list R1–R10 on the decorated record.

**Verdict.** Status **PROVED-HERE + EXACT-COMPUTATION** for what is stated; **no progress on JC2**. The packet
removes one coordinate (`k_j`) from the decorated source-tree record of a hypothetical counterexample and closes
the affine-boundary row of R25's computation. It creates no new mechanism and no new exclusion.
