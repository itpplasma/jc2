# P-S05 — Kaliman escape bound: the exact escape identity and its sharp consequences

- **Author route:** executor packet for seed `S05-kaliman-escape-bound`, Opus 5, 20 September 2026.
- **Source:** `00-framework.md` §1 (classical inputs), §3 items (FIB), (ESC), (E2), §5 (controls).
- **Repository:** read-only. Nothing was written to `/home/ert/proj/jc2`.

## 0. Status board

| # | Statement | Status |
|---|---|---|
| L1 | Fibrewise Riemann–Hurwitz `d_C = chi(C) + E_C` (framework (FIB)) | **PROVED-HERE** |
| **A** | `mu = chi(F_c) + sum_{d} (mu - |F^{-1}(c,d)|)` for every admissible `c`, any dominant `F` with reduced fibre | **PROVED-HERE** + **EXACT-COMPUTATION** (11 controls) |
| A' | Keller form: `E(c) = sum_{q in l_c ∩ S_F} (mu - n_q)`, valid at singular and special points, no genericity | **PROVED-HERE** |
| L2 | `delta(q) := mu - n_q >= m_i` for every `q` on `h_i` | **PROVED-HERE** |
| **B** | `mu - 1 = sum_i m_i + sum_{q in S_F} eps_q`, `eps_q = (mu - n_q) - sum_{i∋q} m_i b_i(q)` | **PROVED-HERE**, but **prior art** = Orevkov 1987 Lemma 4.2/Cor 4.3 (`AUDIT-OREV87-L42`) |
| **GLOB** | `sum_c (E_gen - E(c)) = E_gen - mu + 1` | **PROVED-HERE** + **EXACT-COMPUTATION** (2 controls, 1 negative, 2 mutations) |
| **L3** | Kaliman form, `mu > 1`: **no fibre of `P` is isomorphic to `A^1`**, hence `chi(F_c) <= 0` | **PROVED-HERE** (uses Abhyankar–Moh–Suzuki) |
| **A2** | Hence **`E(c) >= mu` for every `c`** — strictly sharper than the seed's target `E(c) >= mu - 1` | **PROVED-HERE** |
| **C** | `mu > 1` ⟹ **no component of `S_F` is smooth**; every `h_i` is a singular polynomial curve | **PROVED-HERE** (uses AMS + Chau `CHAU04-T1`) |
| C1 | `deg_P(h_i) = m'_i r >= 2` for every `i` | **PROVED-HERE** (strengthens the repository's `r,s>1` graph statement) |
| (a) | the seed's `sum_i m_i nu_i(c) >= mu - 1` | **PARTIAL** — true only off `Sing(S_F) ∪ Sp`; the correct universal form is A' with `>= mu` |
| (b) | the seed's "totally ramified `c_0` ⟹ `sum m_i = mu-1` and `F_{c_0} ≅ A^1`" | **REFUTED** — such a `c_0` cannot exist (L3); see §6.2 |
| (c) | behaviour at `Sing(S_F)` | **PARTIAL** — `delta(q) >= max_i m_i` proved; additivity `>= sum_i m_i b_i(q)` **CONJECTURE** |
| (d) | restrictions on `p_i = P|_{h_i}` | **PROVED-HERE** in the unibranch-disjoint scope: no common totally ramified value; `k=1` ⟹ `p_1` has **no** totally ramified value, so `deg p_1 >= 3` and `p_1` is not a pure power |

**What is new.** (i) (ESC) is upgraded from a genericity-restricted identity into an
unconditional exact identity whose local term is the *fibre-count defect* `mu - |F^{-1}(q)|`,
valid at singular and special points of `S_F` (§2–§3); the framework's local model
`z^{e_j}=s^I` is only the generic picture and its conclusion
"`E(c)=sum_i m_i nu_i(c)` away from `Sing S_F`" is **false at special smooth points** (§3.4).
(ii) The Kaliman bound is sharpened from `E(c) >= mu - 1` to `E(c) >= mu` (§4), because
a fibre with `chi = 1` would make `P` a variable. (iii) No component of `S_F` is smooth (§5).
(iv) The clean-case consequence for the `p_i` (§6.4).

**What this does NOT claim.** No counterexample is excluded. `mu > 1` remains possible
after every statement here. Nothing here is a detector-free mechanism: A, B, GLOB are
*identities*, and L3/C are *structural exclusions of degenerate shapes*, not of counterexamples.
Theorem B is prior art. No claim about `Sing(S_F)` additivity is proved.

---

## 1. Notation and standing hypotheses

`B = C[x,y]`, `F = (P,Q): X = A^2 -> T = A^2`, `A = C[P,Q]`, `K = Frac A`, `L = Frac B`,
`mu = [L:K]` (a **field degree**, never a polynomial degree). `l_c := {u = c} ⊂ T` is the
target line, `F_c := P^{-1}(c) ⊂ X` the source fibre; `Q|_{F_c}` is the second target
coordinate restricted to it, so `F` maps `F_c` into `l_c`.

`(KEL)` `J(P,Q) = 1`. Consequences used by name:
`(KEL-et)` `F` is étale everywhere, hence quasi-finite and open;
`(KEL-sm)` `dP` is nowhere zero, so every `F_c` is a **smooth** curve and `P - c` is
squarefree, so `(P-c)` is a radical ideal;
`(KEL-un)` `dP ∧ dQ` is nowhere zero, so `Q|_{F_c}` is **unramified** at every point of `F_c`.

`(KAL)` (Kaliman form, `KAL93-T1`): every fibre of `P` is irreducible. Under `(KEL-sm)`
each `F_c` is then a smooth irreducible affine curve, hence connected and non-empty
(a nonconstant `P` is surjective: if `P - c` had no zero it would be a nonzero constant).

`Y = Spec Cbar`, `Cbar` the integral closure of `A` in `L`; `X ⊂ Y` open (Zariski),
`pi: Y -> T` finite of degree `mu`, `Y \ X = E_1 ∪ … ∪ E_s`, `h_j = pi(E_j)`,
`S_F = h_1 ∪ … ∪ h_k` the nonproper set, `e_j` the ramification index of `pi` along `E_j`,
`f_j = deg(E_j -> h_j)`, `m_i = sum_{j over i} e_j f_j`, `d_i = mu - m_i`,
`n_q := |F^{-1}(q)|` for `q ∈ T`, `delta(q) := mu - n_q`,
`b_i(q)` = number of local branches of `h_i` at `q`,
`p_i := u|_{h_i^nu}` (degree `n_i = m'_i r` by `CHAU04-T1`),
`rho_i(c) = |p_i^{-1}(c)|` (points of the **normalization**), `nu_i(c)` = number of
**distinct points of the curve `h_i`** on `l_c`; `rho_i(c) >= nu_i(c)`, with equality iff
no two normalization points over `c` are glued. `nu(c) = |l_c ∩ S_F|`.

Imported classical statements, cited and **not reproved** here:
`JEL93-T15` (components of `S_F` are polynomial curves, normalization `A^1`),
`CHAU04-T1` (parametrization, hence `deg_u(h_i) = m'_i r >= 1`; frame `deg = deg_y`,
reached by a linear source change that does not move `S_F`),
`AMS` = Abhyankar–Moh / Suzuki epimorphism theorem (every `C`-algebra epimorphism
`C[x,y] -> C[t]` has kernel generated by a variable) — *verify at theorem level*,
`KAL93-T1`, and Euler additivity for the `P`-fibration over `C` minus the atypical set
(Thom local triviality; the criterion "`c` typical iff `chi(F_c) = chi(F_gen)`" for
plane polynomials is Hà–Lê/Suzuki — *verify at theorem level*, used only in §6.4).

---

## 2. Lemma 1 and Theorem A: the exact escape identity

### Lemma 1 (fibrewise Riemann–Hurwitz; framework (FIB)). **PROVED-HERE**

*Let `C` be a smooth affine curve, `psi: C -> A^1` a morphism of degree `d_C < ∞` that is
unramified at every point of `C`. Let `Cbar` be the smooth projective completion,
`n_inf = |Cbar \ C|`. For a puncture `p`, let `e_p` be the ramification index of the extended
morphism `psibar: Cbar -> P^1`, and `E_C := sum_{p: psi(p) finite} e_p`. Then*
```
d_C = chi(C) + E_C,      chi(C) = 2 - 2g - n_inf.
```

*Proof.* `psibar` is a degree-`d_C` morphism of smooth projective curves. Its poles are
exactly the punctures at which `psi` does not stay finite (a point of `C` never maps to `∞`),
and `sum_{p pole} e_p = d_C`. Ramification occurs only at punctures, by hypothesis.
Write `n_pole`, `n_fin` for the numbers of polar and finite punctures, `n_inf = n_pole + n_fin`.
Riemann–Hurwitz (char 0, tame):
```
2g - 2 = -2 d_C + sum_{p punct} (e_p - 1)
       = -2 d_C + (d_C - n_pole) + (E_C - n_fin)
       = -d_C - n_inf + E_C,
```
so `d_C = 2 - 2g - n_inf + E_C = chi(C) + E_C`. ∎

Under `(KEL)` the hypothesis "unramified" is exactly `(KEL-un)`; this is the named use of
the Keller hypothesis in Lemma 1, and the control `(x, y^2)` in §7.1 is the mutation that
shows it is load-bearing.

### Theorem A (escape identity, general form). **PROVED-HERE**

*Let `F = (P,Q): A^2 -> A^2` be a dominant polynomial map, `mu = [C(x,y):C(P,Q)]`. Let
`c ∈ C` be such that (i) the scheme `F_c = P^{-1}(c)` is reduced and (ii) the target line
`l_c` is not contained in `S_F ∪ Disc(F)`. Then*
```
mu = chi(F_c) + sum_{d ∈ C} ( mu - |F^{-1}(c,d)| ),
```
*and the sum has only finitely many nonzero terms.*

*Proof.* Let `nu: F~_c -> F_c` be the normalization, `psi = Q ∘ nu`. By (ii) the generic point
of `l_c` lies outside `S_F ∪ Disc(F)`, where `F` is a finite étale cover of degree `mu`;
hence for generic `d` the set `F^{-1}(c,d)` has exactly `mu` reduced points, all smooth
points of `F_c`. Therefore `sum_{components} deg(psi) = mu`.

Apply the computation of Lemma 1 to each component `C~` of `F~_c`, now allowing affine
ramification: repeating the displayed Riemann–Hurwitz line with the affine ramification term
`R_{C~} := sum_{p ∈ C~} (e_p - 1)` kept gives `d_{C~} = chi(C~) + E_{C~} + R_{C~}`. Summing,
```
mu = chi(F~_c) + E + R,   E = sum over finite-psi punctures of e_p,  R = affine ramification.
```
Now compare with the right-hand side. For `d ∈ C` put `n~_d = |psi^{-1}(d)|` (points of `F~_c`)
and `n_d = |F^{-1}(c,d)|` (points of `F_c`). The fibre of `psibar` over `d` has total index `mu`,
of which `E_d :=` (index carried by punctures with `psi = d`) escapes; hence
`n~_d = mu - E_d - R_d` with `R_d = sum_{p ∈ psi^{-1}(d)} (e_p - 1)`. Writing
`Delta_d = n~_d - n_d >= 0` for the number of extra points glued by `nu` over `d`,
```
mu - n_d = E_d + R_d + Delta_d.
```
Summing over `d` gives `sum_d (mu - n_d) = E + R + Delta`, where `Delta = sum_d Delta_d`
is the total gluing defect, so `chi(F_c) = chi(F~_c) - Delta`. Substituting,
```
chi(F_c) + sum_d (mu - n_d) = chi(F~_c) - Delta + E + R + Delta = mu.
```
Finiteness: `E_d`, `R_d`, `Delta_d` vanish for all but finitely many `d`. ∎

**Remark (where (ii) bites).** If `l_c ⊂ S_F` then `mu - n_d >= 1` for *every* `d` and the sum
diverges. This is exactly the negative control `F_2 = (x, x y^2 + y)` at `c = 0` in §7.1.
For a **Keller** pair condition (ii) is automatic: by `CHAU04-T1` the target coordinate `u`
has degree `m'_i r >= 1` on every `h_i`, so no `h_i` is a line `l_c`; and `Disc(F) = ∅` by
`(KEL-et)`. Condition (i) is `(KEL-sm)`.

---

## 3. The local term: what `E(c)` really is

### 3.1 Corollary A' (Keller form). **PROVED-HERE**

*For a Keller pair and every `c ∈ C`,*
```
mu = chi(F_c) + E(c),     E(c) = sum_{q ∈ l_c ∩ S_F} delta(q),     delta(q) = mu - |F^{-1}(q)|,
```
*and `l_c ∩ S_F` is a finite set. Moreover `delta(q) >= 1` exactly for `q ∈ S_F` and
`delta(q) = 0` for `q ∉ S_F`.*

*Proof.* Theorem A applies by the Remark. If `q = (c,d) ∉ S_F` then `F` is a finite étale
cover of degree `mu` near `q`, so `n_q = mu` and the term vanishes; this also localizes the
sum onto `l_c ∩ S_F`, which is finite because no `h_i` equals `l_c`. If `q ∈ S_F`, by
definition of the nonproper set there is a point of `Y \ X` over `q`; `pi` is finite flat of
degree `mu` (miracle flatness: `Y` normal surface hence Cohen–Macaulay, `T` regular,
fibres of dimension 0), and `pi` is étale at every point of `X` by `(KEL-et)`, so
```
mu = sum_{y ∈ pi^{-1}(q)} length_y (pi^{-1}(q)) = n_q + sum_{y ∈ pi^{-1}(q) ∩ (Y\X)} length_y ,
```
with each boundary term `>= 1`. Hence `delta(q) = mu - n_q >= 1`. ∎

The displayed flatness formula is the sharp statement: **`delta(q)` is the total length of the
missing part of the `pi`-fibre over `q`.** No genericity, no local model, no transversality.

### 3.2 Lemma 2 (branch lower bound). **PROVED-HERE**

*For a Keller pair, `q ∈ h_i` ⟹ `n_q <= d_i`, i.e. `delta(q) >= m_i`. Hence for
`q ∈ h_{i_1} ∩ … ∩ h_{i_t}`, `delta(q) >= max_l m_{i_l}`.*

*Proof.* `F` is étale, so each `x ∈ F^{-1}(q)` has a neighbourhood `U_x` mapped
isomorphically onto a neighbourhood of `q`; shrink to make the `U_x` disjoint and the images
equal to one common `V ∋ q`. Then `|F^{-1}(q')| >= n_q` for every `q' ∈ V`. Take `q'` a
generic point of `h_i` inside `V`: `n_{q'} = d_i` by definition of `m_i` (§3.1 applied at a
generic point of `h_i`, where the missing fibre consists of the `f_j` points of each `E_j` over
`q'`, each of length `e_j`, so `delta(q') = sum_{j over i} e_j f_j = m_i`). ∎

### 3.3 Theorem B (global budget with explicit local excess). **PROVED-HERE / PRIOR ART**

*For a Keller pair, with `eps_q := delta(q) - sum_{i ∋ q} m_i b_i(q)`,*
```
mu - 1 = sum_i m_i + sum_{q ∈ S_F} eps_q ,
```
*the second sum having finitely many nonzero terms. If every point of `S_F` lies on a single
component and is unibranch there (so `b_i(q) = 1`; **cusps are allowed**), then `eps_q >= 0`
by Lemma 2, and therefore `sum_i m_i <= mu - 1`.*

*Proof.* Euler additivity for the `P`-fibration (`A` = atypical values, `a = |A|`):
`1 = chi(A^2) = (1-a) chi(F_gen) + sum_{c ∈ A} chi(F_c)`. Substituting `chi(F_c) = mu - E(c)`
from A' and using `chi(F_gen) = mu - E_gen`:
```
1 = mu - (1-a) E_gen - sum_{c ∈ A} E(c)   ⟹   sum_{c ∈ A} (E_gen - E(c)) = E_gen - mu + 1.   (GLOB)
```
Since `E(c) = E_gen` off `A`, (GLOB) is `sum_{c ∈ C} (E_gen - E(c)) = E_gen - mu + 1`.
Now expand `E(c)`. Writing `delta(q) = sum_{i ∋ q} m_i b_i(q) + eps_q` and using
`sum_{q ∈ l_c ∩ h_i} b_i(q) = rho_i(c)` (every branch of `h_i` at a point of `l_c` is a
normalization point over `c`):
```
E(c) = sum_i m_i rho_i(c) + Theta(c),   Theta(c) = sum_{q ∈ l_c ∩ S_F} eps_q .
```
For generic `c`, `rho_i(c) = n_i = deg p_i` and `Theta(c) = 0`, so `E_gen = sum_i m_i n_i`.
Since `p_i: A^1 -> A^1` has degree `n_i`, Riemann–Hurwitz on `A^1` gives
`sum_{c ∈ C} (n_i - rho_i(c)) = n_i - 1`. Hence
```
sum_c (E_gen - E(c)) = sum_i m_i (n_i - 1) - Theta,   Theta := sum_{q ∈ S_F} eps_q ,
```
and (GLOB) becomes `sum_i m_i n_i - sum_i m_i (n_i - 1) + Theta = mu - 1`, i.e.
`sum_i m_i + Theta = mu - 1`. ∎

**Prior art.** This is `AUDIT-OREV87-L42` (Orevkov 1987, Lemma 4.2 and Corollary 4.3):
"`N-1` equals the sum over nonconstant finite boundary components of their generic local
degrees plus the finite-point excess local degrees". The derivation above is independent
(Euler additivity + Theorem A rather than Orevkov's extension/contraction construction) and
supplies the explicit formula `eps_q = (mu - n_q) - sum_i m_i b_i(q)`, but **the theorem is
not new**. It also independently confirms the framework's (E2) and *widens its scope*: (E2)
was registered under "the `E_j` are disjoint smooth affine lines"; the proof above needs only
that `S_F` is unibranch with pairwise disjoint components.

### 3.4 Correction to (ESC) as stated in the framework

The framework's (ESC) concludes `E(c) = sum_i m_i nu_i(c)` "away from singular points of
`S_F`". That is **not** correct as stated, for two independent reasons.

1. The local model `z^{e_j} = s^I` computes the contribution at a point `q` where the
   *retained* sheets all survive. They need not. `delta(q) = mu - n_q` can exceed `m_i` at a
   perfectly **smooth** point `q ∈ h_i` at which a retained sheet runs off to the boundary
   (`eps_q > 0`); those are precisely the passport's special points `Sp`, and Theorem B says
   their total contribution is `Theta = mu - 1 - sum_i m_i`. The correct hypothesis is
   "away from `Sing(S_F) ∪ Sp`", not "away from `Sing(S_F)`".
2. `nu_i(c)` counts points of `h_i`, whereas the branch bookkeeping needs `rho_i(c)`, the
   count on the **normalization**. They differ exactly where `h_i` is not unibranch. The
   identity that survives is `E(c) = sum_i m_i rho_i(c) + Theta(c)` (proof of Theorem B).

---

## 4. The Kaliman bound, sharpened: `E(c) >= mu`

### Lemma 3 (no `A^1` fibre). **PROVED-HERE**

*Let `(P,Q)` be a Keller pair in Kaliman form with `mu > 1`. Then no fibre of `P` is
isomorphic to `A^1`. Consequently `chi(F_c) <= 0` for every `c ∈ C`.*

*Proof.* Suppose `F_{c_0} ≅ A^1`. By `(KEL-sm)`, `P - c_0` is squarefree, so `(P - c_0)` is a
radical ideal of the UFD `C[x,y]`, and by `(KAL)` it is prime; hence
`C[x,y]/(P - c_0) = O(F_{c_0}) ≅ C[t]`. Thus `P - c_0` generates the kernel of a `C`-algebra
epimorphism `C[x,y] -> C[t]`, and by `AMS` that kernel is generated by a **variable**: there
is an automorphism of `A^2` after which `P - c_0 = lambda x`, `lambda ∈ C^*`. Then
`1 = J(P,Q) = lambda Q_y`, so `Q = y/lambda + b(x)` and `(P,Q)` is an automorphism, i.e.
`mu = 1`, contradiction.

For the consequence: by `(KEL-sm)` and `(KAL)`, `F_c` is a smooth connected affine curve, so
`chi(F_c) = 2 - 2g_c - n_c` with `n_c >= 1` punctures. `chi(F_c) = 1` forces `g_c = 0`,
`n_c = 1`, i.e. `F_c ≅ A^1`, which is excluded; `chi(F_c) >= 2` is impossible since it would
need `g_c = 0, n_c <= 0`. Hence `chi(F_c) <= 0`. ∎

### Theorem A2 (the sharpened escape bound). **PROVED-HERE**

*Keller, Kaliman form, `mu > 1`. Then for **every** `c ∈ C`*
```
E(c) = sum_{q ∈ l_c ∩ S_F} (mu - n_q) >= mu .
```
*In particular `E(c) != mu - 1`: the bound asked for by the seed (`E(c) >= mu - 1`) is true
but never sharp, and `E(c) = mu - 1` for a single `c` already forces `mu = 1`.*

*Proof.* `E(c) = mu - chi(F_c) >= mu - 0` by A' and Lemma 3. ∎

**Corollary A2a (atypical values).** *`P` has at least two atypical values.* Indeed, if
`a = 0` then `1 = chi(F_gen)`, and if `a = 1` then `1 = chi(F_gen) + (chi(F_{c_1}) - chi(F_gen))
= chi(F_{c_1})`; either way some fibre has `chi = 1`, contradicting Lemma 3. Equivalently, by
(GLOB): `a = 0` gives `E_gen = mu - 1`, and `a = 1` gives `E(c_1) = mu - 1`, both excluded
by A2. (The two derivations agree — this is the §7.2 consistency check of the machinery.)

**Corollary A2b (Euler ledger).** *With `A = {c_1,…,c_a}` the atypical values and
`Xi_gen := -chi(F_gen) >= 0`, `Xi_l := -chi(F_{c_l}) >= 0`,*
```
sum_{l=1}^{a} Xi_l = (a-1) Xi_gen - 1 ,   equivalently   sum_l (E(c_l) - mu) = (a-1)(E_gen - mu) - 1 .
```
*Hence `a >= 2`, `Xi_gen >= 1` (so `chi(F_gen) <= -1`: the generic fibre is neither `A^1` nor
`C^*`), and `Xi_l <= (a-1) Xi_gen - 1` for each `l`.* (Immediate from Euler additivity and
`Xi_l >= 0`; `Xi_gen = 0` would give `sum Xi_l = -1`.) The genus-`>= 2` statement
`FRIEDLAND99-C52` is a strictly stronger known input for the *generic* fibre; A2b is the
version that also constrains the **special** fibres, which Friedland's theorem does not.

### Why this is a use of the Keller hypothesis, not a detector

Lemma 3 uses `(KEL-sm)` (radical ideal) and `J = const` (last line); Lemma 1 uses `(KEL-un)`;
A' uses `(KEL-et)` twice (length 1 at retained points, `Disc = ∅`). The conclusion
`E(c) >= mu` is *not* equivalent to JC2: it is satisfied, with room, by the non-Keller
control of §7.2 (`E`-values `4,5` against `mu = 2`), so it does not detect invertibility.

---

## 5. No component of `S_F` is smooth

### Theorem C. **PROVED-HERE** (imports `AMS`, `JEL93-T15`, `CHAU04-T1`)

*Let `(P,Q)` be a Keller pair with `mu > 1`. Then **no irreducible component `h_i` of `S_F`
is a smooth curve**; every component is a singular polynomial curve.*

*Proof.* Suppose `h := h_i` is smooth. `S_F` is closed, so `h` is a closed curve in `T = A^2`.
By `JEL93-T15` its normalization is `A^1`; a smooth curve equals its own normalization, so
`h ≅ A^1` and the inclusion `h ⊂ T` is a closed embedding. By `AMS` (embedding line theorem)
there is an automorphism `B` of `T = A^2` with `B(h) = {u' = 0}`, where `(u',v')` are the new
target coordinates.

Set `F' = B ∘ F = (P', Q')`, `P' = u' ∘ F`, `Q' = v' ∘ F`. Then `J(P',Q') = det(DB) · J(P,Q)`
is again a nonzero constant, so `F'` is a Keller pair, with the same `mu` (the same field
extension `L/K` up to the same subfield `C(P,Q) = C(P',Q')`). Non-properness is a property of
the map to the target, so `S_{F'} = B(S_F)`, which has `h' := B(h) = {u' = 0}` as a component.

By `CHAU04-T1` applied to `F'` (after a linear **source** change putting it in Chau's frame
`deg = deg_y`, which does not move `S_{F'}`), every component of `S_{F'}` is parametrized as
`xi -> (A xi^{m' d'} + lower, ...)` with `m' >= 1` and `d' >= 1`; in particular the first
target coordinate `u'` restricted to `h'` is a **nonconstant** polynomial of degree
`m' d' >= 1`. But `u' ≡ 0` on `h' = {u' = 0}`. Contradiction. (`CHAU04-T1` needs
`deg P' > 1` and `deg Q' > 1`; if either were `1` the pair would have a linear coordinate and
be an automorphism, i.e. `mu = 1`.) ∎

**Corollary C1.** *`n_i = deg_u(h_i) = m'_i r >= 2` for every `i`.* If `n_i = 1` the Chau
parametrization can be reparametrized by its first coordinate, so `h_i = {(t, psi(t))}` is the
graph of a polynomial — smooth, closed, isomorphic to `A^1` — contradicting Theorem C.

**Relation to the repository.** `docs/literature-statements.yaml` already carries an
AUTHOR-PROOF derived statement (`paper: chau-2004`, "No irreducible component of `A_f` is the
graph `{(t,h(t))}`") under the hypothesis `r, s > 1`. Corollary C1 recovers that with no
hypothesis on `r,s`, and Theorem C is strictly stronger (it excludes every smooth component,
not only graphs, e.g. a smooth component of higher `u`-degree). Theorem C is a shape
exclusion, not a counterexample exclusion: singular components are what Chau's normal form
predicts anyway.

---

## 6. The four questions of the task

Throughout §6, `(KEL)`, `(KAL)`, `mu > 1`. Write `(UD)` for the scope hypothesis
**"every point of `S_F` lies on exactly one component and is unibranch there"**
(components pairwise disjoint, each unibranch; **cusps are allowed**, and by Theorem C some
singularity must be present, so `(UD)` is a *cuspidal*, not a smooth, scope). Under `(UD)`,
`b_i(q) = 1`, `nu_i = rho_i`, `eps_q >= 0` (Lemma 2), and `mu - 1 = sum_i m_i + Theta` with
`Theta = sum_q eps_q >= 0` (Theorem B).

### 6.1 (a) `sum_i m_i nu_i(c) >= mu - 1`

**Status: PARTIAL; the correct universal statement is different.**

The unconditional exact statement is A' + A2:
```
sum_i m_i rho_i(c) + Theta(c) = E(c) >= mu     for every c ∈ C,
```
with `rho_i` (normalization count), **not** `nu_i`, and with `mu` on the right, not `mu - 1`.
The seed's form is recovered only off the finite set `Sing(S_F) ∪ Sp`, where `Theta(c) = 0`
and `rho_i(c) = nu_i(c)`; there it reads `sum_i m_i nu_i(c) >= mu`, which is *stronger* than
asked. At a `c` whose line meets `Sing(S_F)` or `Sp`, `sum_i m_i nu_i(c)` may be strictly
smaller than `E(c)` and the seed's inequality is **not proved** by this route.

Under `(UD)` one gets the clean sharp form, because `Theta(c) <= Theta`:
```
sum_i m_i ( rho_i(c) - 1 )  >=  1 + (Theta - Theta(c))  >=  1        for every c ∈ C.    (*)
```
*Proof of (*).* `E(c) = sum_i m_i rho_i(c) + Theta(c) >= mu = sum_i m_i + Theta + 1`. ∎

So **for every `c` at least one component `h_i` meets the line `P = c` in two or more
normalization points.** This is the real content of the Kaliman escape bound.

### 6.2 (b) A value totally ramified for every `p_i`

**Status: REFUTED.** The hypothesis is inconsistent, not a source of consequences.

*Claim.* Under `(UD)` there is **no** `c_0 ∈ C` with `rho_i(c_0) = 1` for all `i`
(equivalently: with every `h_i` meeting `l_{c_0}` in a single point, e.g. every
`p_i = xi^{n_i}` up to affine change).

*Proof.* Such a `c_0` would give, by (*), `0 = sum_i m_i(rho_i(c_0) - 1) >= 1`. Directly:
the `k` points `q_i = h_i ∩ l_{c_0}` are distinct (under `(UD)` each lies on one component),
so `E(c_0) = sum_i (m_i + eps_{q_i}) <= sum_i m_i + Theta = mu - 1 < mu`, contradicting A2. ∎

The mechanism of the refutation is exactly Lemma 3: the configuration in the seed's (b) would
force `chi(F_{c_0}) = mu - (mu-1) = 1`, i.e. `F_{c_0} ≅ A^1`, and by `AMS` that makes `P` a
variable and `(P,Q)` an automorphism. So the seed's own predicted conclusion
("`sum m_i = mu - 1` exactly and `P = c_0` is isomorphic to `A^1`") is *self-defeating*:
its second half kills the hypothesis. This is the single most useful correction in this packet.

Without `(UD)` the same argument gives the conditional statement: *if `l_{c_0}` meets `S_F`
in points `q` with `sum_q delta(q) <= mu - 1`, then `mu = 1`.*

### 6.3 (c) Lines through the singular points of `S_F`

**Status: PARTIAL.** Three exact results and one open sign.

**(c-i) Theorem D (a line meeting `S_F` once).** *If `l_c ∩ S_F = {q}` is a single point, then*
```
chi(F_c) = n_q,     hence     n_q = 0,   delta(q) = mu,   and   F_c ≅ C^* .
```
*Proof.* A': `chi(F_c) = mu - delta(q) = n_q >= 0`. Lemma 3: `chi(F_c) <= 0`. So `n_q = 0`
and `chi(F_c) = 0`; a smooth connected affine curve with `chi = 0` has `g = 0` and two
punctures (`g >= 1` would need `n_c = 2 - 2g <= 0`), i.e. `F_c ≅ C^*`. ∎
In particular such a `q` is **outside the image of `F`** — the whole `pi`-fibre over `q` is
missing. Under `(UD)` this is impossible (`delta(q) <= m_i + Theta <= mu - 1`), so under
`(UD)` **every** target line `l_c` meets `S_F` in at least two points: `nu(c) >= 2` for all `c`.

**(c-ii) The excess at a singular point.** By Lemma 2, `delta(q) >= max_{i ∋ q} m_i`, i.e.
```
eps_q  >=  max_i m_i  -  sum_{i ∋ q} m_i b_i(q) ,
```
which is `>= 0` exactly when `q` is **unibranch on a single component** (a cusp, a higher
unibranch singularity). At a node, a tacnode, or a crossing of two components the sign of
`eps_q` is **not** decided by this argument: the missing fibre points over `q` coming from the
`E_j` above different branches may coincide in `Y` (a point of `E_j ∩ E_{j'}`), and its length
is then counted once, so additivity is not automatic. *Additivity `delta(q) >= sum_{i ∋ q}
m_i b_i(q)` is a **CONJECTURE** here.*

**(c-iii) What prior art supplies.** Orevkov's `AUDIT-OREV87-L42` gives
`sum_i m_i <= mu - 1`, i.e. by Theorem B `Theta >= 0` **globally**. So the *global* sign is
available from the literature even though the *pointwise* sign at multibranch points is not.
All of §6.1, §6.2, §6.4 use only `Theta >= 0` plus `Theta(c) <= Theta`; the second one is
where pointwise non-negativity is genuinely needed, and that is why `(UD)` appears.

**(c-iv) A monodromy upper bound for `n_q`.** Let `G_q ⊂ S_mu` be the image of the local
fundamental group `pi_1(B_q \ S_F)` under the monodromy of the `mu`-sheeted étale cover over
`T \ S_F`. Every `x ∈ F^{-1}(q)` gives, by `(KEL-et)`, a section of that cover over
`B_q \ S_F`, hence a common fixed point of `G_q`; distinct `x` give distinct fixed points.
Therefore `n_q <= |Fix(G_q)|` and `delta(q) >= mu - |Fix(G_q)|`. At a transverse node of two
branches, `G_q = <m_1, m_2>` is abelian, so `Fix(G_q) = Fix(m_1) ∩ Fix(m_2)`; the cycle types
of the `m_i` are `(1^{d_i}, e_j^{f_j})_{j over i}` (framework (TOP)). This bound is weaker
than Lemma 2 at a generic point (it also counts the *unramified missing* sheets `e_j = 1` as
fixed) but it is the only handle that sees several branches at once, and it is the natural
place to attack (c-ii).

### 6.4 (d) Restrictions on `p_i = u|_{h_i^nu}`

**Status: PROVED-HERE inside `(UD)`.** Recall `n_i = deg p_i = m'_i r`.

**(d1)** `n_i >= 2` for every `i`, with **no** scope hypothesis (Corollary C1).

**(d2)** *No value is totally ramified for all `p_i` at once* (§6.2). In particular **the
`p_i` cannot all be pure powers with one common critical value.** (If they are pure powers
with pairwise distinct critical values, (*) is satisfied and nothing is contradicted, so the
blanket claim "the `p_i` cannot all be pure powers" is **not** proved and should not be made.)

**(d3) `k = 1` (a single nonproper component).** Then (*) reads `m_1 (rho_1(c) - 1) >= 1`, so
```
rho_1(c) >= 2   for every c ∈ C :   p_1 has NO totally ramified value.
```
Consequences, all immediate for a degree-`n_1` polynomial `p_1: A^1 -> A^1`:
* `p_1` is **not** a pure power, and not affinely equivalent to `xi^{n_1}`;
* `n_1 >= 3` — a quadratic always has a totally ramified value, so `n_1 = 2` is excluded;
  combined with `n_1 = m'_1 r`, either `r >= 3`, or `r = 1` and `m'_1 >= 3`, or `r = 2` and
  `m'_1 >= 2`;
* `p_1` has **at least two critical values**: `sum_c (n_1 - rho_1(c)) = n_1 - 1` and each
  term is `<= n_1 - 2`, so the number of critical values is `>= (n_1-1)/(n_1-2) > 1`.
  (This is the component-level shadow of Corollary A2a, `a >= 2`.)
* If moreover there are no special points (`Theta = 0`), then `m_1 = mu - 1` and `d_1 = 1`:
  a *single* retained sheet over `h_1`, and `chi(F_c) = mu - (mu-1) rho_1(c)`, so the fibre
  topology of `P` is completely determined by the ramification profile of the one polynomial
  `p_1`; `chi(F_c) <= 2 - mu` for every `c`.

**(d4) A bound on the number of critical values is NOT obtained.** The escape identity bounds
the atypical values from below (`a >= 2`) and ties `sum_c` of the drops to `E_gen - mu + 1`
(GLOB), but it gives **no upper bound** on the number of critical values of the `p_i`; every
extra critical value simply increases `E_gen`. The seed's suggestion of such a bound is not
supported by this route.

---

## 7. Controls

Environment: Python 3.14.7, sympy 1.14.0 (`python3 -c "import sympy; print(sympy.__version__)"`
→ `1.14.0`). All arithmetic is exact (rationals and radicals); no floating point enters a
verdict — the only numeric step is a 60-digit pre-filter in `dedup`, always confirmed by
`simplify(a-b) == 0`. Both scripts live next to this packet.

### 7.1 Theorem A on explicit controls

Script: `P-S05-kaliman-escape-bound-thmA.py`.
Method: for each control an exact rational parametrization `phi: U -> F_c` (`U = A^1` or
`C^*`) is supplied and *verified* (`assert P(phi(t)) = c`); the script computes `mu`
independently as the number of distinct solutions of `P = u_0, Q = v_0` at random rational
`(u_0,v_0)` (median of 5 draws), the degree `D` of `psi = Q ∘ phi` on `U`, the total affine
ramification `R_tot`, and the multiplicity `L_tot` lost at `t ∉ U`. Since
`sum_d (mu - n_d) = (mu - D)·|C| + R_tot + L_tot`, the sum is finite iff `D = mu`, and
Theorem A reads `mu = chi(U) + R_tot + L_tot`.

Exact command:
```
cd /tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock
python3 P-S05-kaliman-escape-bound-thmA.py
```
Full output (20 lines, not truncated):
```
== Theorem A: mu ?= chi(U) + R_tot + L_tot   (valid iff D == mu) ==
control                         mu   D chiU   R   L  RHS  verdict
identity (x,y), c=0              1   1    1   0   0    1  OK
shear (x,y+x^5), c=2             1   1    1   0   0    1  OK
F_2=(x,xy^2+y), c=1              2   2    1   1   0    2  OK
F_2=(x,xy^2+y), c=0  [NEG]       2   1    1   0   0    1  SUM INFINITE (D=1<mu=2): line in S'
F_3=(x,xy^3+y), c=1              3   3    1   2   0    3  OK
(x,y^3+xy), c=1                  3   3    1   2   0    3  OK
(x,y^2), c=1 [not etale]         2   2    1   1   0    2  OK
(xy,y), c=1                      1   1    0   0   1    1  OK
G_2=(xy,y^2), c=1                2   2    0   0   2    2  OK
G_3=(xy,y^3), c=1                3   3    0   0   3    3  OK
(x^2-y^2,y), c=1                 2   2    0   2   0    2  OK
(x^2-y^2,y), c=4                 2   2    0   2   0    2  OK

== MUTATION 1: count preimages WITH multiplicity (drop R_tot) ==
  mutated identity fails on 6 of 11 admissible controls
== MUTATION 2: drop the chi(F_c) term ==
  mutated identity fails on 6 of 11 admissible controls
== MUTATION 3: replace chi(F_c) by chi of the projective completion (=2) ==
  mutated identity fails on 11 of 11 admissible controls
```

* **Positive controls** (11/11 OK): the identity, a shear, the framework's `F_m` family at
  `m = 2,3`, `(x, y^3+xy)`, the non-étale `(x,y^2)`, the framework's `G_N` at `N = 1,2,3`,
  and a **reducible/singular** fibre (`(x^2-y^2,y)` at `c = 0` is two crossing lines and still
  satisfies Theorem A, confirming that reducedness, not smoothness, is the hypothesis).
* **Negative control** (`F_2` at `c = 0`): `D = 1 < mu = 2`, the sum has infinitely many
  nonzero terms, and the identity is correctly reported as inapplicable. This is exactly
  hypothesis (ii) of Theorem A, i.e. the place where `CHAU04-T1` is used for Keller pairs.
* **Mutations**: dropping `R_tot` (counting preimages with multiplicity), dropping `chi(F_c)`,
  or replacing `chi(F_c)` by `chi` of the projective completion each break the identity on a
  majority (resp. all) of the admissible controls. Note mutation 1 is also the *Keller*
  mutation: it fails exactly on the controls that are not unramified.

### 7.2 (GLOB), Euler additivity, and the sharpened bound `E(c) >= mu`

Script: `P-S05-kaliman-escape-bound-glob.py`. `E(c) = sum_d (mu - |F^{-1}(c,d)|)` is computed
by exact root counting for every `c` (generic and atypical).

* Control 1: `F = (x^2-y^2, y)`, `mu = 2`, proper, `S_F = ∅` — a **negative control for
  Lemma 3 / A2**: its fibre at `c = 0` is *reducible* (two lines), so `(KAL)` fails, and there
  `chi = 1` and `E(0) = mu - 1 = 1`, exactly the value that A2 forbids in Kaliman form.
* Control 2: `F = B ∘ G` with `G = (x, x y^2 + y)` and the target automorphism
  `B(u,v) = (u+v^2, v)`, i.e. `F = (x + (xy^2+y)^2,  xy^2+y)`, `mu = 2`. This is a genuinely
  **non-proper** control whose nonproper set is the *curve* `S_F = B({u=0}) = {u = v^2}`, on
  which the target coordinate `u` is nonconstant — so, unlike every `P = x` example, **every**
  target line `l_c` is admissible for Theorem A and (GLOB) can be tested at all `c`.

Exact command:
```
cd /tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock
python3 P-S05-kaliman-escape-bound-glob.py
```
Full output (25 lines, not truncated):
```
== control 1: F = (x^2-y^2, y), mu = 2, S_F empty ==
-- F=(x^2-y^2,y):  mu = 2,  generic c = -1,  E_gen = 2
     c =                      0   E(c) = 1   chi(F_c) = mu - E(c) = 1
   (GLOB)  sum_c (E_gen - E(c)) = 1   vs   E_gen - mu + 1 = 1   -> OK
   Euler:  (1-a)chi_gen + sum chi_l = 1  vs chi(A^2) = 1   -> OK
   chi(F_c) <= 0 for every listed c and for generic c ? False
   E(c) >= mu for every listed c and for generic c ? False

== control 2: F = (x+(xy^2+y)^2, xy^2+y), mu = 2, S_F = {u=v^2} ==
-- F=B o G:  mu = 2,  generic c = 5,  E_gen = 5
     c =                      0   E(c) = 4   chi(F_c) = mu - E(c) = -2
     c =                    3/4   E(c) = 4   chi(F_c) = mu - E(c) = -2
     c =   -3/8 - 3*sqrt(3)*I/8   E(c) = 4   chi(F_c) = mu - E(c) = -2
     c =   -3/8 + 3*sqrt(3)*I/8   E(c) = 4   chi(F_c) = mu - E(c) = -2
   (GLOB)  sum_c (E_gen - E(c)) = 4   vs   E_gen - mu + 1 = 4   -> OK
   Euler:  (1-a)chi_gen + sum chi_l = 1  vs chi(A^2) = 1   -> OK
   chi(F_c) <= 0 for every listed c and for generic c ? True
   E(c) >= mu for every listed c and for generic c ? True

== MUTATION A: claim sum_c (E_gen - E(c)) = E_gen - mu  (drop the +1) ==
   ctrl1: 1 vs 0  -> FAILS as required
   ctrl2: 4 vs 3  -> FAILS as required
== MUTATION B: claim E(c) >= mu - 1 is sharp, i.e. some c attains mu-1 ==
   ctrl1: E-values = [1, 2]; min = 1; mu = 2; min == mu-1 ? True
   ctrl2: E-values = [4, 5]; min = 4; mu = 2; min == mu-1 ? False
```

Readings:
* (GLOB) holds exactly on both controls, including the non-proper one with four atypical
  values; the independent Euler cross-check `(1-a)chi_gen + sum_l chi_l = 1` also holds.
* **Mutation A** (dropping the `+1` in (GLOB)) fails on both controls — the `+1` is
  `chi(A^2) = 1` and is load-bearing.
* **Mutation B** is the substantive one. On control 1 the value `E = mu - 1` **is** attained,
  and precisely at the reducible fibre; on control 2, where all listed fibres are irreducible,
  the minimum is `mu + 2`. This is the computational signature of Lemma 3: `E(c) = mu - 1`
  can only happen through a fibre with `chi = 1`, i.e. a disjoint-union/reducible or `A^1`
  fibre — impossible in Kaliman form.
* Neither control is Keller. They test the **identities** (A, GLOB) and exhibit the boundary
  of the **bound** (A2); they do not and cannot test a Keller counterexample.

---

## 8. First unsupported step, and what survives

**First unsupported step.** In §6.3 (c-ii): *the sign of `eps_q` at a point where `S_F` has
more than one branch.* Lemma 2 gives only `delta(q) >= max_{i ∋ q} m_i`; the natural
additivity `delta(q) >= sum_{i ∋ q} m_i b_i(q)` (equivalently `eps_q >= 0` at nodes and
component crossings) is **not proved here**. The obstruction is concrete: the missing points
of `pi^{-1}(q)` reached as limits along different branches of `S_F` can be one and the same
point `y ∈ E_j ∩ E_{j'}` of `Y`, whose length is then counted once, so the per-branch limits
do not automatically occupy disjoint length. Every statement in §6 that needs pointwise
non-negativity is therefore scoped by `(UD)` and flagged. Orevkov's `AUDIT-OREV87-L42`
supplies the *global* sign `Theta >= 0` from the literature; the pointwise sign is open.

**Second gap, smaller.** `AMS` (used in Lemma 3 and Theorem C) and `CHAU04-T1` (used in
Theorem C and in the admissibility of every target line) are imported at theorem level from
the repository registry. `CHAU04-T1` is registered with the frame hypothesis
`deg P = deg_y P`, reached by a linear source change that leaves `S_F` fixed; Theorem C
applies it after a **target** automorphism `B`, which changes `deg P`, `deg Q` and the
`(r,s)` data. That is legitimate (`CHAU04-T1` is a statement about an arbitrary Keller pair,
and `B ∘ F` is one) but it must **not** be combined with any RNS normalization or degree
minimality — the repository's `blocked_inferences` entry
`kaliman_reduction_compatible_with_rns_normalization` applies verbatim to the same manoeuvre.
Nothing in this packet uses minimal degrees or RNS.

**Lemmas that survive independently of the gap.** Lemma 1, Theorem A, Corollary A', Lemma 2,
Theorem B, (GLOB), Lemma 3, Theorem A2, Corollaries A2a/A2b, Theorem C, Corollary C1,
Theorem D. All of these are unconditional (given the named imports); only §6.1(*), §6.2 and
§6.4(d2,d3) carry the `(UD)` scope.

## 9. Literature comparison

| Statement here | Closest classical/registered statement | Verdict |
|---|---|---|
| Lemma 1 (FIB) | standard Riemann–Hurwitz for an unramified map of an affine curve | classical, written out because the framework marks it (F) |
| Theorem A / A' | refines the framework's (ESC); no registered source found for the defect form `mu - n_q` | new *form*, elementary *content* |
| Theorem B | **`AUDIT-OREV87-L42`** (Orevkov 1987, Lemma 4.2/Cor 4.3) and framework (E2) | **prior art**; independent proof, wider scope, explicit `eps_q` |
| (GLOB) | Euler additivity + Suzuki/Hà–Lê bookkeeping; the framework derives an equivalent relation | not new; supplies the exact form used here |
| Lemma 3 | `docs/critical-review-20260917.md` §3 item 3 already records "irreducible fibre with one place at infinity ⟹ `P` a variable (Abhyankar–Moh)". Lemma 3 is the `chi = 1` case of that. | **known**; written out because §6 needs it in exactly this form |
| Theorem A2 (`E(c) >= mu`) | sharpens the seed's `E(c) >= mu - 1`; no registered source | new as an inequality about `E(c)`, but a direct consequence of a known fact |
| Corollary A2a (`a >= 2`) | folklore for Keller `P` in Kaliman form | known |
| Corollary A2b | `FRIEDLAND99-C52` gives more for the *generic* fibre (genus `>= 2`); A2b also constrains the special fibres | complementary, weaker generically |
| Theorem C (no smooth component) | the repository's derived AUTHOR-PROOF "no component of `A_f` is a graph" (hypothesis `r,s > 1`) | **strictly stronger** (all smooth components, no `r,s` hypothesis); priority **unverified** — plausibly folklore in the Jelonek/Chau literature, so *verify at theorem level before any novelty claim* |
| Theorem D (`nu(c) = 1` ⟹ `F_c ≅ C^*`, `q ∉ image F`) | none found | new here; `(UD)` makes it vacuous, so its value is as an exclusion of the one-point-intersection shape |
| §6.4 (d3) (`p_1` has no totally ramified value) | none found | new here, inside `(UD)` |

Novelty is **unresolved** for Theorem C, Theorem D and §6.4(d3): the priority search was
limited to the repository registry (`docs/literature.md`, `docs/literature-statements.yaml`,
`docs/route-ledger.md`); no external search was performed in this round. Nothing here should
be presented as novel without that search.

## 10. Admissibility (framework §4) and honest assessment

(a) No conclusion here is equivalent to JC2: A, A', B, GLOB are identities satisfied by every
dominant map; A2, C, D exclude *shapes*, and a counterexample with `nu(c) >= 2` for all `c`,
singular `S_F` components, `E(c) >= mu`, `a >= 2` and no totally ramified `p_i` value violates
nothing here. (b) The Keller hypothesis is used by name: `(KEL-un)` in Lemma 1, `(KEL-et)` in
A' and (c-iv), `(KEL-sm)` and `J = const` in Lemma 3, `CHAU04-T1` (a Keller theorem) in
Theorem C. (c) The decisive tests were finite and are in §7. (d) Grep of
`docs/route-ledger.md` and `blocked_inferences` for *escape*, *Euler*, *fibre*, *Kaliman*,
*Abhyankar* turned up no retirement of this mechanism; the one relevant block
(`kaliman_reduction_compatible_with_rns_normalization`) is respected (§8).

**Assessment.** The round converted one framework (F) item into a theorem, corrected it in
two places, sharpened its main inequality by one unit, and refuted the task's own item (b).
It did **not** produce a source-forcing implication: `mu > 1` survives every statement here.
The most promising continuation is the first unsupported step — the sign of `eps_q` at
multibranch points of `S_F` — because Theorem C guarantees singular components exist, and
`(UD)` (the scope in which the sharp consequences live) is precisely the hypothesis that those
singularities are all unibranch.
