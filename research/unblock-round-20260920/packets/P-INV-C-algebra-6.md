# P-INV-C-algebra-6 — The norm ledger on target lines: `mu = Σ_C deg(Q|_C)` and `mu = chi(F_c) + E(c)` for EVERY c

**Author route.** Executor (Opus, this session) for idea `INV-C-algebra-6`, task T-C6.
Source: `00-framework.md` (coordinator, 20 Sep 2026), `screen-INV-C-algebra.md` §INV-C-algebra-6 (EXECUTE),
`ideas-INV-C-algebra.md` §INV-C-algebra-6. Repository `/home/ert/proj/jc2` used READ-ONLY.

**Status.** **PROVED-HERE** for T1, T3, T4, T5, T6, T7, M (the master identity); **EXACT-COMPUTATION** for all
controls of §6; **IMPORTED-AT-THEOREM-LEVEL** for the two literature inputs (Chau `CHAU04-T1`, Kaliman
`KAL93-T1`/`KAL93-NOMULT`); **CITED-NOT-RECLAIMED** for the norm–valuation formula itself ((N4)/(N5) of
`research/r30-general-polar-rules/frontier-survivor-gluing-20260919/169-target-pullback-norm-matrix.md`,
`R30_Y2_TARGET_PULLBACK_NORM_MATRIX`, INDEPENDENT-PASS-WITH-SCOPE); **CONJECTURE/unproven-usefulness** for the
appendix construction (iii).

**What is new (and how little it is).** Nothing here is deep. T1 and T7 are the *fundamental identity*
`Σ_q e_q f_q = [L:K]` of a finite separable extension of Dedekind rings, applied to the target height-one prime
`D_c = {P=c}` resp. `h_i`. The content is entirely in the identification of the three terms —
`e = 1` from `dP != 0`, `f = deg(Q|_C)` from non-contraction, *no boundary term* from Chau — and in the fact
that `Σ e f = mu` holds at **every** height-one prime, not merely at a generic one. Consequences actually gained:

1. `mu = Σ_{C ⊆ {P=c}} deg(Q|_C)` for **every** `c ∈ C` for any Keller counterexample (T1+T2 ⇒ T3).
2. `(FIB)`, an unreviewed `(F)` item of the framework, is **proved** here, in the sharper form
   `d_C = chi(C) + E_C + A_C` with `A_C` the affine ramification of `Q|_C`, and `A_C = 0` is *exactly* where
   `J ≡ 1` enters (T4).
3. `mu = chi(F_c) + E(c)` for **every** `c`, with **no correction term of any kind** (T5). This removes the
   genericity in `c` and the "singular-point correction to the identity" that `(ESC)` of the framework left open.
4. `E(c) >= mu - 1` for **every** `c` in Kaliman form, unconditionally in `c` (T6). This is the rigorous input
   handed to seeds **S02-escape-identity** and **S05-kaliman-escape-bound**; see §7.
5. A hostile correction to the originating packet: it claimed `mu = 1` for `(x, y^3+xy)`; the true value is
   `mu = 3` (§6, EXACT-COMPUTATION). The packet's own control row was wrong.

**What this does NOT claim.**

* It is **not** a detector and **not** an obstruction: every statement is an identity satisfied by
  automorphisms (`mu = 1`) as well as by hypothetical counterexamples. No contradiction is derived.
* It does **not** prove the framework's *local evaluation* `E(c) = Σ_i m_i ν_i(c)`. That evaluation is
  established (in the framework, still as an `(F)` item) only at a smooth point of exactly one `h_i`; at
  `Sing(S_F)` and at intersections of components it is untouched here. See §4.3 for the exact split of `corr`.
* It does **not** claim priority. The mechanism is classical (`Σ e f = n`); the statements are plausibly known
  to specialists. Priority is **unverified**; treat novelty as OPEN (§7.3).
* It does **not** upgrade `E(c)` to individual puncture data: `aggregate_residue_replaces_individual_punctures`
  is REFUTED in `docs/proof-graph.yaml` and nothing here contradicts or evades that.
* It does **not** combine the Kaliman reduction with RNS normalization or degree minimality; the blocked
  inference `kaliman_irreducibility_is_free_inside_rns` is respected (§4.4).

**Admissibility (framework §4).** (a) The conclusions are identities and an inequality valid for `mu = 1` too,
hence not equivalent to JC2. (b) The Keller hypothesis is used in four *named* places: `dP != 0` (multiplicity
one, T1/Lemma D), non-contraction `g | J` (finiteness of the residue degree, T1/Lemma E),
`dP ∧ dQ != 0` (`A_C = 0`, T4), `P_x = P_y = 0` insoluble (disjointness of fibre components, T5).
(c) Every statement has a finite decisive test; eight control pairs were run (§6). (d) Ledger check in §7.2:
no `BLOCKED-INFERENCE` or `REFUTED` entry covers this route.

---

## 1. Notation and standing hypotheses

`B = C[x,y]`, `P,Q ∈ B`, `J(P,Q) = P_x Q_y - P_y Q_x = 1` (Keller; over `C` a nowhere-vanishing Jacobian is a
nonzero constant, rescaled to 1). `F = (P,Q) : X = A^2 -> T = A^2`. `A = C[P,Q] ⊂ B`; `P,Q` are algebraically
independent (`J != 0`), so `A` is a polynomial ring in two variables and `T = Spec A`.
`K = Frac A`, `L = Frac B`, `mu = [L:K]` — a **field degree**, not a polynomial degree.
`Cbar` = integral closure of `A` in `L`, `Y = Spec Cbar`, `pi : Y -> T` finite of degree `mu`.

Boundary data as in `00-framework.md` §1: `E_1,...,E_s` the components of `Y \ X`, `h_j = pi(E_j)`,
`e_j` the ramification index of `pi` along `E_j`, `f_j = [k(E_j):k(h_j)]` the residue degree,
`S_F = ∪_i h_i` the nonproper set, `m_i = Σ_{j : h_j = h_i} e_j f_j`, `d_i = mu - m_i`, `Σ = F^{-1}(S_F)`.

Two different objects are both written `{P = c}` in the sources; this packet keeps them apart:

* `D_c := V(P - c) ⊂ T` — the **target line**. `P - c` is a prime element of the UFD `A`, so `D_c` is an
  *irreducible* curve, `A/(P-c) ≅ C[Q]`, `k(D_c) = C(Qbar)`.
* `F_c := V(P - c) ⊂ X = A^2` — the **source fibre**, possibly reducible. Its irreducible components are
  written `C`.

For an irreducible curve `C ⊂ A^2` on which `Q` is not constant,

    deg(Q|_C) := [ C(C) : C(Q|_C) ]  — the FIELD degree of Q|_C : C -> A^1,

equal (char 0, hence separable) to the number of distinct preimages of a generic point of `A^1`. It is **not**
`deg_y Q`, not `deg Q`, and not the degree of any projective closure. For `C` smooth: `Cbar_C` is its smooth
projective model, `g = g(Cbar_C)`, the punctures are the `n >= 1` points of `Cbar_C \ C`, `chi(C) = 2 - 2g - n`,
and for a puncture `p`, `e_p` is the ramification index at `p` of the extended map `Q : Cbar_C -> P^1`.

    E_C := Σ_{p puncture of C with Q(p) != ∞} e_p         (the "escape multiplicity" of C)
    A_C := Σ_{t ∈ C} (e_t - 1)                            (the AFFINE ramification of Q|_C)
    E(c) := Σ_{C ⊆ F_c} E_C,   A(c) := Σ_{C ⊆ F_c} A_C

Classical inputs used, with the repository registry id and the status at which they are imported:

* **(ZMT)** `A ⊆ Cbar ⊆ B`, and `Spec B -> Y` is an **open immersion**; `Y \ X` is pure of codimension 1.
  (`Cbar ⊆ B` because `B` is a UFD, hence integrally closed in `L`. The open immersion is Zariski's Main
  Theorem for the quasi-finite — indeed étale — separated map `F`; framework §1, note 168 of R30.)
* **(JEL)** `JEL93-T15`: `S_F` is empty or a curve all of whose components are polynomial curves.
* **(CHAU)** `CHAU04-T1` (registry status QUOTED-CHECKED, read: primary-text): every component of the nonproper
  set `A_F` is parametrized `ξ -> (a ξ^{m' r} + lower, b ξ^{m' s} + lower)`, `m' >= 1`, `a != 0`.
  **Imported at theorem level; not re-verified here.** Frame caveat handled in Lemma F.
* **(KAL-NM)** `KAL93-NOMULT`: under the Jacobian hypothesis `P_x = P_y = 0` has no solution, so the fibres of
  `P` are smooth and distinct components of one fibre are disjoint. **Imported at theorem level.**
* **(KAL-IRR)** `KAL93-T1`: JC2 follows from JC2 restricted to pairs all of whose `P`-fibres are irreducible.
  **Imported at theorem level, with the registry caveat** (the reduction composes with a target automorphism
  and changes degrees).
* **(N4)/(N5)** `R30_Y2_TARGET_PULLBACK_NORM_MATRIX` (note 169, INDEPENDENT-PASS-WITH-SCOPE):
  `ord_{D'} N_{L/K}(ρ) = Σ_{q | D'} f(q/D') ord_q(ρ)` and `Π_j N(ρ_j) = h^N`.
  **Cited, not reclaimed.** Equivalently `div_T N_{L/K}(ρ) = pi_*(div_Y ρ)`.

---

## 2. Statements (with quantifiers)

**Theorem M (master identity). PROVED-HERE.**
Let `F = (P,Q)` be Keller. Let `D ⊂ T` be **any** irreducible curve, `H ∈ A` its (irreducible) defining
polynomial. Then

    mu  =  Σ_{C ⊆ F^{-1}(D), C a curve} ord_C(H(P,Q)) · deg(C -> D)  +  Σ_{j : h_j = D} e_j f_j .        (M)

Both sums are finite; the first runs over the irreducible components of the curve `V(H(P,Q)) ⊂ A^2`.

**Theorem T1 (the norm identity on a target line). PROVED-HERE.**
Let `F` be Keller and let `c ∈ C` be such that **no** `h_j` equals the target line `D_c`. Then

    mu  =  Σ_{C ⊆ F_c} deg(Q|_C)  ,                                                                      (T1)

the sum over the irreducible components of the source fibre `F_c = {P = c} ⊂ A^2`, each counted once.

**Theorem T2 (the side condition is automatic). IMPORTED-AT-THEOREM-LEVEL (Chau) + PROVED-HERE.**
Let `F` be Keller with `mu > 1` (a counterexample). Then for every `j` and every `c ∈ C`, `h_j != D_c`.
Equivalently: `P` is non-constant on every component of `S_F`; indeed `deg_P(h_i) = m'_i r >= 1`.

**Corollary T3. PROVED-HERE (given T2's import).**
For **every** Keller pair and **every** `c ∈ C`: `mu = Σ_{C ⊆ F_c} deg(Q|_C)`. (For `mu = 1`, `S_F = ∅` and the
hypothesis of T1 is vacuous.)

**Theorem T4 (fibrewise Riemann–Hurwitz; the framework's `(FIB)`, now proved, in sharpened form).
PROVED-HERE.**
Let `C ⊂ A^2` be a smooth irreducible affine curve, `Q ∈ B` non-constant on `C`, `d_C = deg(Q|_C)`. Then

    d_C = chi(C) + E_C + A_C .                                                                           (T4)

If moreover `C` is a component of a fibre of `P` and `dP ∧ dQ` is nowhere zero on `C` (Keller), then `A_C = 0`
and `d_C = chi(C) + E_C`, which is `(FIB)`. In general `A_C = Σ_{p ∈ C} ord_p(J(P,Q)|_C)`.

**Theorem T5 (the escape identity for every `c`, no correction). PROVED-HERE.**
Let `F` be Keller. Then for **every** `c ∈ C`:

    mu = chi(F_c) + E(c) .                                                                               (T5)

No genericity in `c`, no restriction to `c` whose line avoids `Sing(S_F)`, no singular-point correction, no
term of any other kind. (`chi` = topological Euler characteristic of the affine curve `F_c`.)

**Theorem T6 (Kaliman form). PROVED-HERE.**
(a) Unconditionally, for every Keller `F` and every `c`, with `kappa(c)` = number of irreducible components of
`F_c`:  `E(c) >= mu - kappa(c)`.
(b) If in addition every fibre of `P` is irreducible (legitimate for a *minimal-in-the-Kaliman-sense*
counterexample by `KAL93-T1`), then for **every** `c ∈ C`

    E(c) >= mu - 1 ,                                                                                     (T6)

with equality at `c` iff `F_c ≅ A^1`.
(c) With `FRIEDLAND99-C52` in addition (genus `>= 2` for a *regular* fibre under the same hypothesis), for
every regular value `c`: `E(c) >= mu + 3`. (Literature-dependent; regular values only.)

**Theorem T7 (= part (ii) of the idea). COROLLARY OF (N4)/(N5), CITED NOT RECLAIMED.**
For every component `h_i` of `S_F`:  `d_i = mu - m_i = Σ_{C ⊆ Σ_i} deg(C -> h_i)`, where `Σ_i` is the union of
the curves of `A^2` mapped onto `h_i`. This is `(M)` for `D = h_i`; the underlying valuation-of-norm formula is
exactly (N4), and the multiplicativity is (N5), of note 169.

**Appendix statement (iii). PROVED-HERE as a divisor identity; usefulness CONJECTURAL.** See §5.2.

---

## 3. Proof of (M), T1, T2, T3

### 3.1 Lemmas

**Lemma A (the finite cover).** `A` is a polynomial ring in two variables; `L/K` is finite separable of degree
`mu` (char 0); `Cbar` is a finite `A`-module (`A` is a finitely generated `C`-algebra, hence Nagata/Japanese),
normal, with `Frac Cbar = L`. Hence `pi : Y -> T` is finite surjective of degree `mu`, and `Y` is a normal
affine surface. By (ZMT), `A ⊆ Cbar ⊆ B` and `Spec B -> Y` is an open immersion with complement
`E_1 ∪ ... ∪ E_s` pure of codimension 1. *(Standard; framework §1.)*

**Lemma B (norm and valuations; this is (N4)).** Let `D'` be a height-one prime of `A` and `ord_{D'}` the
associated discrete valuation (`A` regular ⇒ `A_{D'}` is a DVR). Let `S` be the integral closure of `A_{D'}` in
`L`; then `S = Cbar ⊗_A A_{D'}` is a semilocal Dedekind domain, finite over `A_{D'}`, whose maximal ideals
correspond bijectively to the height-one primes `q` of `Cbar` with `q ∩ A = D'`. For every `ρ ∈ L^*`:

    ord_{D'} N_{L/K}(ρ) = Σ_{q | D'} f(q/D') · ord_q(ρ) ,   f(q/D') = [k(q) : k(D')] .

*Status:* **cited**, = (N4) of note 169 (`R30_Y2_TARGET_PULLBACK_NORM_MATRIX`). Classically it is
Serre, *Corps Locaux* / Bourbaki *Comm. Alg.* VI §8: both sides are homomorphisms `L^* -> Z`; after completing,
`L ⊗_K K_{D'} = Π_q L_q`, `N_{L/K}(ρ) = Π_q N_{L_q/K_{D'}}(ρ)`, and for a complete discretely valued extension
`ord(N(ρ)) = f · ord_q(ρ)`. Equivalently, as Weil divisors on the normal `T`:
`div_T N_{L/K}(ρ) = pi_*(div_Y ρ)`. Taking `ρ` a uniformizer of `A_{D'}` recovers the fundamental identity
`Σ_{q|D'} e(q/D') f(q/D') = mu`, which is the form used below.

**Lemma C (what the height-one primes over `D'` are).** By (ZMT) the height-one primes of `Cbar` are of exactly
two kinds: (a) those whose generic point lies in the open subset `X`, which correspond bijectively to the
height-one primes of `B`, i.e. to the irreducible curves `C ⊂ A^2`, with `Cbar_q = B_{q B}` (an open immersion
induces isomorphisms of local rings), so `ord_q` is the usual order of vanishing along `C` in `A^2`;
and (b) the `s` boundary components `E_1,...,E_s`. A height-one prime `q` of `Cbar` lies over `D'` iff
`H ∈ q` for `H` a generator of `D'`, because `Cbar` is integral over `A`, so `dim Cbar/q = dim A/(q ∩ A) = 1`
forces `q ∩ A` to be of height one, and `q ∩ A = D'` iff `H ∈ q`.

**Lemma D (multiplicity one along the source fibre; uses `dP != 0`).** For every `c ∈ C`, `P - c` is squarefree
in `B`, so `div_X(P-c) = Σ_{C ⊆ F_c} 1 · C`. *Proof.* `J(P,Q) = 1` forces `(P_x,P_y) != (0,0)` at every point
of `A^2`, i.e. `dP` is nowhere zero. If `P - c = f^2 g` with `f` non-constant, then `V(f) != ∅`
(Nullstellensatz) and `dP = 2 f g df + f^2 dg` vanishes on `V(f)` — contradiction. ∎
*(Only `dP != 0` is used; this is a strictly weaker consequence of Keller than étaleness.)*

**Lemma E (residue degree along the source fibre = `deg(Q|_C)`; uses non-contraction).** Let `C` be a component
of `F_c`, `q` the corresponding height-one prime of `Cbar`. Then `Q|_C` is non-constant and
`f(q/D_c) = [C(C) : C(Q|_C)] = deg(Q|_C) < ∞`.
*Proof.* `A/(P-c) = C[P,Q]/(P-c) ≅ C[Q]`, so `k(D_c) = C(Qbar)` with `Qbar` the class of `Q`. `k(q) = C(C)` and
the inclusion `k(D_c) ⊆ k(q)` sends `Qbar` to `Q|_C`; hence `f(q/D_c) = [C(C):C(Q|_C)]`, finite iff `Q|_C` is
non-constant. Suppose `Q|_C ≡ d` and let `g` be the irreducible equation of `C`. Then `g | (P-c)` and
`g | (Q-d)`, say `P - c = g u`, `Q - d = g v`; expanding,
`J(P,Q) = J(P-c, Q-d) = g·[g_x u v_y + u_x g_y v - g_y u v_x - u_y g_x v] + g^2 (u_x v_y - u_y v_x)`,
so `g | J = 1`, contradiction. ∎
*(This is the framework's "no curve is contracted", spelled out; it is where `J` constant is used.)*

**Lemma F (Chau's frame; transport of `CHAU04-T1`).** `CHAU04-T1` is stated in a frame where
`deg P = deg_y P` and `deg Q = deg_y Q`. Such a frame is reached by a **source** automorphism `σ` of `A^2`
(a generic linear change of `x,y`). Two observations make the transport verbatim: (1) the nonproper set is
unchanged, `A_{F∘σ} = A_F`, because an automorphism of `A^2` is a proper map, so a sequence tends to infinity
iff its `σ`-image does; (2) the *target* coordinates are untouched — `P` and `Q` are the same two functions on
`T` before and after — so a statement about `deg_P` of a component of `A_F` transports unchanged. ∎

### 3.2 Proof of Theorem M

Let `D ⊂ T` be irreducible with defining prime `H ∈ A`. `H` is a uniformizer of the DVR `A_D`. Apply Lemma B
to `ρ = H`: `N_{L/K}(H) = H^{mu}` because `H ∈ K` and `[L:K] = mu`; and `ord_D(H^{mu}) = mu`. On the right,
by Lemma C the primes `q | D` are the curves `C ⊂ A^2` with `H(P,Q) ∈ I_C` — i.e. the components of
`V(H(P,Q)) = F^{-1}(D)` — contributing `ord_C(H(P,Q)) · deg(C -> D)`, together with those `E_j` with
`H ∈ E_j`, i.e. with `h_j = pi(E_j) ⊆ D`, i.e. `h_j = D`; each such contributes
`ord_{E_j}(pi^* H) · f_j = e_j f_j` by the definition of the ramification index. Note `f(C/D) = [k(C):k(D)]`
is the field degree of the induced dominant map `C -> D` of curves, finite because no curve is contracted
(Lemma E, same proof with `(P-c, Q-d)` replaced by the two components of `F`, or directly: a contracted `C`
would have `g | J`). Summing gives (M). ∎

### 3.3 Proof of Theorem T1

Apply (M) with `D = D_c`, `H = P - c`. Then `H(P,Q) = P - c` and `F^{-1}(D_c) = F_c`, whose components are the
`C ⊆ F_c`. By **Lemma D**, `ord_C(P-c) = 1` for each of them. By **Lemma E**, `deg(C -> D_c) = deg(Q|_C)`
(the map `C -> D_c ≅ A^1` *is* `Q|_C`, since `D_c` carries the single coordinate `Q`). The boundary sum is
empty: `h_j = D_c` is excluded by hypothesis. Hence `mu = Σ_{C ⊆ F_c} deg(Q|_C)`. ∎

**The two hypotheses are separately load-bearing, and both are sharp.** The proof used
`ord_C(P-c) = 1` (multiplicity one, from `dP != 0`) and `ord_{E_j}(P-c) = 0` (no boundary term, from
`h_j != D_c`) as two *independent* inputs:

* If `dP` vanishes somewhere on `F_c`, the coefficients `ord_C(P-c)` can exceed 1 and (T1) fails while the
  *general* identity (M) still holds. Control `(x^2, y)` at `c = 0`: `Σ_C deg(Q|_C) = 1 != mu = 2`, while
  (M) reads `2 = ord_C(x^2)·deg(Q|_C) = 2·1`. (§6, row 8.)
* If some `h_j` equals `D_c`, the boundary term `Σ_{j/i} e_j f_j = m_i` reappears and (T1) fails by exactly
  `m_i`. Control `F_3 = (x, xy^3+y)` at `c = 0`, where `S_F = {P = 0} = D_0`:
  `Σ_C deg(Q|_C) = 1 != mu = 3`, the defect being `m = 2`. (§6, row 5.)

Neither failure is a failure of (M). This is the "sharp mutation control" the screen asked for, and the two
mutations isolate the two hypotheses separately.

### 3.4 Proof of Theorem T2, and Corollary T3

Let `F` be a Keller counterexample. By (JEL) `S_F` is a curve and equals the nonproper set `A_F`; the `h_i`
are its irreducible components. By `CHAU04-T1` (via Lemma F) each `h_i` is the image of a polynomial map
`ξ -> (a ξ^{m'_i r} + lower, b ξ^{m'_i s} + lower)` with `m'_i >= 1`, `a != 0`. Composing with the first
target coordinate, `P|_{h_i}` pulled back to the normalization `h_i^ν = A^1` is a polynomial in `ξ` of degree
`m'_i r >= 1` (`r >= 1` always), hence **non-constant**. Therefore `h_i` is not contained in any target line
`D_c`; as `D_c` is an irreducible curve, `h_i != D_c` for every `c`. ∎

*Independent route inside the same paper:* `CHAU04-C2` says `A_F` has one point at infinity, its branches
being `u = c v^{d/e} + lower` with `d/e = r/s`; on such a branch the first target coordinate `u = P` is
unbounded, so again `P|_{h_i}` is non-constant. *(Same import, not an independent source.)*

*Import discipline.* `CHAU04-T1` is imported **at theorem level** with the registry's own status
(QUOTED-CHECKED, read: primary-text) and its caveat (frame `deg = deg_y`, handled in Lemma F). It is **not**
re-proved here, and the packet's conclusions that depend on it are conditional on it. The only such conclusion
is the *universal quantifier over `c`* in T3/T5/T6; T1 itself is unconditional given its side hypothesis.

Corollary T3 is T1 + T2 for `mu > 1`; for `mu = 1` the map is an automorphism, `S_F = ∅`, `F_c ≅ A^1`
and `deg(Q|_{F_c}) = 1`. ∎

---

## 4. Proof of T4, T5, T6; and exactly which part of `corr` disappears

### 4.1 Proof of Theorem T4 (`(FIB)`, proved and sharpened)

Let `C` be a smooth irreducible affine curve in `A^2` with `Q|_C` non-constant, `d_C = deg(Q|_C)`,
`Cbar_C` the smooth projective model, `g` its genus, `p_1,...,p_n` the punctures (`n >= 1`, because an affine
curve is not projective). `Q|_C` extends to a finite morphism `q : Cbar_C -> P^1` of degree `d_C`.
Riemann–Hurwitz in char 0 (tame):

    2g - 2 = -2 d_C + Σ_{P ∈ Cbar_C} (e_P - 1).

Split the ramification into the affine part and the punctures. `Q` is a regular function on `C`, so it has no
poles there: `q^{-1}(∞) ⊆ {p_1,...,p_n}` and `Σ_{q(p) = ∞} e_p = d_C` (degree of the fibre over `∞`).
Writing `A_C = Σ_{t ∈ C}(e_t - 1)` and `E_C = Σ_{p_i : q(p_i) != ∞} e_{p_i}`,

    Σ_{P}(e_P - 1) = A_C + ( Σ_{q(p)=∞} e_p + Σ_{q(p)!=∞} e_p ) - n = A_C + d_C + E_C - n,

hence `2g - 2 = -2 d_C + A_C + d_C + E_C - n`, i.e. `d_C = (2 - 2g - n) + E_C + A_C = chi(C) + E_C + A_C`. ∎

**Where the Keller hypothesis enters, and only there.** `A_C = 0` iff `Q|_C` is unramified on the affine part.
For `C` a component of a fibre of `P`: at `p ∈ C` pick a local coordinate `t` along `C` with
`dP ∧ dt = dx ∧ dy` (possible since `dP != 0`); then `dP ∧ dQ = (∂Q/∂t) dP ∧ dt = (∂Q/∂t) dx ∧ dy`, so
`J(P,Q) = ∂Q/∂t` up to a unit and `e_p - 1 = ord_p(J|_C)`. Therefore

    A_C = Σ_{p ∈ C} ord_p( J(P,Q)|_C ),   and  J ≡ 1  ⇒  A_C = 0,

which is `(FIB)`. (When `dP` is nowhere zero on the whole of `F_c`, summing gives the closed formula
`A(c) = dim_C B/(P-c, J)`; this formula is **false** when `dP` vanishes on the fibre — control `(xy, x+y)` at
`c=0` has `A(0) = 0` per component but `dim_C B/(xy, y-x) = 2`. Stated here only as a computational remark.)

`(FIB)` was an `(F)` item of `00-framework.md` §3. It is now **PROVED-HERE**, together with the exact
correction term `A_C` that turns it into an identity valid without the Keller hypothesis. The correction term
is what makes the non-Keller controls of §6 usable as positive controls rather than mere failures.

### 4.2 Proof of Theorem T5

Let `c ∈ C` be arbitrary and let `C_1,...,C_kappa` be the components of `F_c` (`kappa >= 1`: `P - c` is
non-constant, so `F_c != ∅` by the Nullstellensatz). By (KAL-NM) `dP != 0` on `A^2`, so `F_c` is a smooth
affine curve and its components are **pairwise disjoint** (a common point would be a singular point of the
fibre, forcing `dP = 0` there). Hence `chi(F_c) = Σ_a chi(C_a)`. By T3, `mu = Σ_a d_{C_a}`; by T4 with
`A_{C_a} = 0`, `d_{C_a} = chi(C_a) + E_{C_a}`. Summing: `mu = chi(F_c) + E(c)`. ∎

**Sharpness of the disjointness step.** Control `(xy, x+y)` at `c = 0`: the fibre is two lines meeting at the
origin, `Σ_a chi(C_a) = 2` but `chi(F_0) = 1`. That pair is not Keller (`J = y - x`), and `dP = d(xy)` does
vanish at the origin — exactly as (KAL-NM) requires. The control shows the step is not free.

### 4.3 Exactly which part of the framework's `corr` this removes — and which it does not

`00-framework.md` §3 `(ESC)` contains two logically separate assertions, and only one of them is settled here.

**(a) REMOVED — the identity itself.** `(ESC)` derived `mu = chi(F_c) + E(c)` by summing `(FIB)` over the
components of `P = c` and invoking `|F^{-1}(c,d)| = mu` for **generic** `d` and implicitly generic `c`; the
framework then carried an unresolved correction at the singular points of `S_F` (`corr`, `Σ_q ε_q`) through
every consequence. T5 proves the identity for **every** `c ∈ C`, with **no** correction term: not at atypical
values of `P`, not when `D_c` passes through `Sing(S_F)`, not when `D_c` meets several components `h_i` at
once, not when `D_c` is tangent to some `h_i` to high order. The reason is structural: `Σ_q e_q f_q = mu`
holds at *every* height-one prime of `A`, generic or not, and the only way a target line can behave specially
is by carrying a boundary component (`h_j = D_c`), which Chau excludes once and for all.

**(b) NOT REMOVED — the local, target-side evaluation of `E(c)`.** The framework also asserts (still as an
`(F)` item, and only "away from singular points of `S_F`")

    E(c) = Σ_i m_i ν_i(c),    ν_i(c) = # distinct points of h_i on the line D_c,

by a local computation at a point `q` that is a smooth point of exactly **one** `h_i`, using the local model
`z^{e_j} = s^I` on `Y`. **Nothing in this packet proves, reviews, or repairs that computation**, and nothing
here computes the contribution to `E(c)` of

* a singular point of `S_F` (node, cusp, higher);
* a point lying on two or more components `h_i`;
* a point of `h_i` over which the local structure of `Y -> T` is not the assumed cyclic model.

Consequently every downstream statement of the framework that needs the *evaluation* still carries `corr`:
`mu = chi(F_gen) + rW`, `s(mu - chi(F_gen)) = r(mu - chi(F'_gen))`, `mu ≡ chi(F_gen) mod r`,
`lambda_P = Σ_i m_i(m'_i r - 1) + corr`, `corr = -Σ_q ε_q <= 0`, and the comparison with (E2). In the notation
`corr = corr_identity + corr_local`, this packet proves `corr_identity = 0` and leaves `corr_local` open.
What *is* now unconditional is every statement that uses `E(c)` **as defined** (a sum of source-side puncture
ramification indices) rather than as a passport expression — in particular T6.

**A caution.** `E(c)` is an *aggregate*. `aggregate_residue_replaces_individual_punctures` is REFUTED in
`docs/proof-graph.yaml` (P1/P2 retain distinct missing places). Nothing here claims `E(c)` determines the
individual punctures, their target values, or their branch labels.

### 4.4 Proof of Theorem T6, and the Kaliman discipline

(a) For a smooth affine curve `C`, `chi(C) = 2 - 2g - n <= 1` since `n >= 1` and `g >= 0`, with equality iff
`g = 0, n = 1`, i.e. `C ≅ A^1`. So `chi(F_c) = Σ_a chi(C_a) <= kappa(c)` and T5 gives
`E(c) = mu - chi(F_c) >= mu - kappa(c)`.
(b) Under the Kaliman reduction `kappa(c) = 1` for every `c`, so `E(c) >= mu - 1` for **every** `c ∈ C`,
with equality iff `F_c ≅ A^1`. ∎
(c) Under the same hypothesis, `FRIEDLAND99-C52` gives genus `>= 2` for a regular fibre, so for regular `c`,
`chi(F_c) = 2 - 2g - n <= -3` and `E(c) >= mu + 3`. *(Literature-dependent, regular values only; imported at
theorem level from the registry, status QUOTED-CHECKED.)*

**Kaliman discipline (required).** `KAL93-T1` is used **only** in the form "JC2 may be attacked on pairs all of
whose `P`-fibres are irreducible". The registry caveat and the BLOCKED-INFERENCE
`kaliman_irreducibility_is_free_inside_rns` say the reduction composes with a target automorphism and changes
degrees, so irreducible fibres may **not** be assumed simultaneously with the RNS normalization or with degree
minimality. T6(b) therefore holds for the Kaliman-reduced pair only and must not be combined with any
degree-minimality hypothesis without a proved bridge. T1–T5 are unaffected: they hold for **every** Keller
pair, hence also for the Kaliman-reduced one (Chau applies to it as well, since it is again a Keller
counterexample). T6(a) is free of Kaliman altogether.

---

## 5. Part (ii) restated as a corollary of (N4)/(N5); appendix (iii)

### 5.1 Theorem T7 — CITED, NOT RECLAIMED

**Statement.** For each component `h_i` of `S_F`, with `Σ_i` the union of the curves of `A^2` mapped onto
`h_i`:  `mu = m_i + Σ_{C ⊆ Σ_i} deg(C -> h_i)`, i.e. `d_i = Σ_{C ⊆ Σ_i} deg(C -> h_i)`.

**Derivation.** This is Theorem M for `D = h_i`, `H = H_i` the irreducible defining polynomial of `h_i` in
`A`, once one knows `ord_C(H_i(P,Q)) = 1` for every component `C` of `F^{-1}(h_i)`. The latter holds because
`F` is étale: `ord_C` may be computed at a generic point `p ∈ C`, whose image is a smooth point of `h_i` where
`H_i` has order 1; `F` is a local isomorphism at `p`, so `ord_p(F^* H_i) = 1`. The boundary term is
`Σ_{j : h_j = h_i} e_j f_j = m_i` by definition of `m_i`.

**Attribution.** The two ingredients are precisely (N4) and (N5) of
`research/r30-general-polar-rules/frontier-survivor-gluing-20260919/169-target-pullback-norm-matrix.md`
(`R30_Y2_TARGET_PULLBACK_NORM_MATRIX`, INDEPENDENT-PASS-WITH-SCOPE): (N4) is the valuation formula
`ord_{D'} N(ρ_j) = Σ_q f(q/D') ord_q(ρ_j)` and (N5) is `Π_j N(ρ_j) = h^N`. T7 is therefore a **consequence**
of that node and is recorded as such; **it is not reclaimed as new here**, exactly as the screen and the
originating idea require. The only wording added is the geometric reading: `d_i = mu - m_i`, which the
framework introduces as a *definition*, is the total covering degree of `Σ_i -> h_i`, and hence equals the
generic number of distinct points of `Σ` over a generic point of `h_i` (char 0, generic separability), which
is the `d_i` used in `(E1)`.

*Scope kept from note 169:* individual norms need not be polynomials (missing-boundary poles), and (N1)–(N6)
are necessary conditions only; note 169's own FIRST UNSUPPORTED IMPLICATION (that class support plus (N1)–(N6)
excludes every compatible matrix) is untouched here.

### 5.2 Appendix — part (iii), the "machine" (one paragraph, as instructed)

Since `Y` is normal and `Y \ X` is pure of codimension one, `Cbar = { f ∈ B : v_j(f) >= 0 for all j }` where
`v_j = ord_{E_j}`. For such an `f`, `N_{L/K}(f)` is integral over `A` and lies in `K`, hence in `A` (`A`
normal); and Lemma B applied to `ρ = f` gives the **exact divisor identity** (not merely a divisibility)

    div_T N_{L/K}(f) = pi_*(div_Y f) = Σ_{D ⊂ T} [ Σ_{C ⊆ F^{-1}(D)} ord_C(f)·deg(C -> D)
                                                  + Σ_{j : h_j = D} f_j v_j(f) ] · D ,

so in particular `Π_i H_i^{a_i}` divides `N(f)` in `A` with
`a_i = Σ_{j : h_j = h_i} f_j v_j(f) + Σ_{C ⊆ Σ_i} ord_C(f)·deg(C -> h_i)`, which contains the idea's claimed
exponent `Σ_{j/i} f_j v_j(f)` as the boundary part. **PROVED-HERE** as an identity; **usefulness
CONJECTURAL**: to run the machine one must know the `v_j(f)`, and the `v_j` are precisely the unknown boundary
data of the passport, so as it stands it produces target polynomials with prescribed vanishing on `S_F` only
from information one does not have. It is recorded and not developed further.

---

## 6. Controls (EXACT-COMPUTATION)

Two scripts, both next to this packet. `python3` 3.x with **sympy 1.14.0** (printed by both scripts).

* `P-INV-C-algebra-6-norm.py` — tests **T1** with an oracle that is *independent of the proof*: for fixed `c`
  and random rational `d`, it counts the **distinct** complex solutions of `{P=c, Q=d}` by exact resultant
  elimination in both variables, numerical root finding of the squarefree parts, and back-substitution with
  tolerance `1e-7`. For generic `d` this count is `Σ_{C ⊆ F_c} #(Q|_C)^{-1}(d) = Σ_C deg(Q|_C)`; with `c` also
  random it is `mu`. Three independent random `d` per row; the script asserts the three agree.
  It does **not** use `deg_y`, resultant leading coefficients, or any step of §3.
* `P-INV-C-algebra-6-fib.py` — tests **T4/T5/T6** componentwise. Each fibre component is given by an explicit
  rational parametrization `phi : P^1 ⊇ U -> C` (all control fibres are rational and smooth); the script
  computes `d_C` (degree of the rational function `Q∘phi`), `chi = 2 - #punctures`, every puncture's
  ramification index and `P^1`-value, `E_C`, and the affine ramification `A_C`, then checks
  `d_C = chi + E_C + A_C`, `mu = Σchi + E + A`, and the Kaliman bound with its exact deficit decomposition.

**Command and full output of script 1** (45 lines, pasted verbatim, not truncated):

```
$ cd /tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock
$ python3 P-INV-C-algebra-6-norm.py
sympy 1.14.0

pair                                        c     mu    sum verdict
------------------------------------------------------------------------------
(x, y^2)            NON-KELLER J=2y         0      2      2 OK  (i) holds
(x, y^2)            NON-KELLER J=2y         1      2      2 OK  (i) holds
(x, y^2)            NON-KELLER J=2y        -3      2      2 OK  (i) holds
------------------------------------------------------------------------------
(x, y+x^3)          KELLER, automorphism      0      1      1 OK  (i) holds
(x, y+x^3)          KELLER, automorphism      1      1      1 OK  (i) holds
(x, y+x^3)          KELLER, automorphism     -3      1      1 OK  (i) holds
------------------------------------------------------------------------------
(x, y^3+x*y)        NON-KELLER J=3y^2+x      0      3      3 OK  (i) holds
(x, y^3+x*y)        NON-KELLER J=3y^2+x      1      3      3 OK  (i) holds
(x, y^3+x*y)        NON-KELLER J=3y^2+x     -3      3      3 OK  (i) holds
------------------------------------------------------------------------------
F_2=(x, x*y^2+y)    NON-KELLER quasi-finite      0      2      1 FAILS (i): 1 != mu=2
F_2=(x, x*y^2+y)    NON-KELLER quasi-finite      1      2      2 OK  (i) holds
F_2=(x, x*y^2+y)    NON-KELLER quasi-finite     -3      2      2 OK  (i) holds
------------------------------------------------------------------------------
F_3=(x, x*y^3+y)    NON-KELLER quasi-finite      0      3      1 FAILS (i): 1 != mu=3
F_3=(x, x*y^3+y)    NON-KELLER quasi-finite      1      3      3 OK  (i) holds
F_3=(x, x*y^3+y)    NON-KELLER quasi-finite     -3      3      3 OK  (i) holds
------------------------------------------------------------------------------
(x*y, x+y)          NON-KELLER finite deg 2      0      2      2 OK  (i) holds
(x*y, x+y)          NON-KELLER finite deg 2      1      2      2 OK  (i) holds
(x*y, x+y)          NON-KELLER finite deg 2     -3      2      2 OK  (i) holds
------------------------------------------------------------------------------
(x*y, x)            NON-KELLER birational      1      1      1 OK  (i) holds
(x*y, x)            NON-KELLER birational     -3      1      1 OK  (i) holds
------------------------------------------------------------------------------
(x^2, y)            NON-KELLER, dP=0 on x=0      0      2      1 FAILS (i): 1 != mu=2
(x^2, y)            NON-KELLER, dP=0 on x=0      1      2      2 OK  (i) holds
(x^2, y)            NON-KELLER, dP=0 on x=0      4      2      2 OK  (i) holds
------------------------------------------------------------------------------

MUTATION M1 (oracle needs generic d; identity (i) is unaffected):
   (x, y^2)       c=1 d=0 -> 1 distinct points   (y^2=0 is a double root)
   (x, y^3+x*y)   c=1 d=0 -> 3 distinct points   (t^3+t=0 has 3 simple roots)
   (x, y^3+x*y)   c=-3 d=-2 -> 2 distinct points   (t^3-3t=-2 has a double root t=1)

MUTATION M2 (field degree replaced by component count):
   (x, y^2)       c=1  #components=1  mu=2  -> breaks
   (x, y^3+x*y)   c=1  #components=1  mu=3  -> breaks
   (x*y, x+y)     c=1  #components=1  mu=2  -> breaks
```

**Reading of script 1.**

| row | pair | Keller? | verdict | isolates |
|---|---|---|---|---|
| 1–3 | `(x, y^2)`, `mu=2` | no (`J=2y`) | (i) holds at `c = 0,1,-3` | POSITIVE |
| 4–6 | `(x, y+x^3)`, `mu=1` | **yes** (automorphism) | (i) holds | POSITIVE, Keller |
| 7–9 | `(x, y^3+xy)`, **`mu=3`** | no (`J=3y^2+x`) | (i) holds | POSITIVE + **packet correction** |
| 10–12 | `F_2=(x, xy^2+y)`, `mu=2` | no | holds at `c=1,-3`; **fails at `c=0`** (`1 != 2`) | MUTATION: `h = D_0` |
| 13–15 | `F_3=(x, xy^3+y)`, `mu=3` | no | holds at `c=1,-3`; **fails at `c=0`** (`1 != 3`) | MUTATION: `h = D_0` |
| 16–18 | `(xy, x+y)`, `mu=2` | no (`J=y-x`) | holds, incl. `c=0` where `F_0` is **two** lines | POSITIVE, reducible fibre |
| 19–20 | `(xy, x)`, `mu=1` | no (`J=-x`) | holds | POSITIVE, `E_C != 0` case |
| 21–23 | `(x^2, y)`, `mu=2` | no (`J=2x`) | holds at `c=1,4`; **fails at `c=0`** (`1 != 2`) | MUTATION: `dP = 0`, `ord_C = 2` |

* **The originating packet's control row is corrected.** `ideas-INV-C-algebra.md` states
  "`(x, y+x^N)` and `(x, y^3+xy)`: `mu=1`, `deg(Q|_C)=1`". For `(x, y^3+xy)` the truth is `mu = 3`: with
  `P = x`, `K = C(x)(Q)` and `L = C(x)(y)`, and for a polynomial `f(y)` of degree `n` over a field `k` one has
  `[k(y):k(f)] = n`; here `n = deg_y(y^3+xy) = 3`. The oracle above returns 3 independently. The identity (i)
  is *not* damaged — `deg(Q|_C) = 3` as well — but the row as printed in the packet was wrong.
* **Two mutation controls, two different hypotheses.** `F_m` at `c = 0` kills the *side condition*
  (`S_F = D_0`, boundary term `m - 1`); `(x^2, y)` at `c = 0` kills *multiplicity one*
  (`ord_C(x^2 - 0) = 2`, so (M) reads `2 = 2·1` while (T1) as stated would read `1`). Both failures are
  predicted exactly by §3.3.
* **Oracle mutations.** `M1` shows the oracle needs a generic `d` (at `c=1, d=0` for `(x,y^2)` the count drops
  to 1 because `y^2 = 0` is a double root; at `c=-3, d=-2` for `(x, y^3+xy)` it drops to 2). This is a
  limitation of the *oracle*, not of T1, and it is why three independent random `d` are used and asserted
  equal. `M2` shows that replacing the field degree `deg(Q|_C) = [C(C):C(Q|_C)]` by the number of components
  of `F_c` breaks (i) immediately in three of the controls — the distinction `mu` vs. component count vs.
  polynomial degree is real and is respected throughout.

**Command and output of script 2.** The full output is **101 lines**; per the output rule it is **truncated**
here to 56 lines (blocks 1–3 and 6–12); the complete file is `P-INV-C-algebra-6-fib.out` next to this packet.

```
$ cd /tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock
$ python3 P-INV-C-algebra-6-fib.py
sympy 1.14.0

=== (x, y^2)   mu=2   c=0
   {x=0}          q(t)=t**2             d=2 chi=1 E=0 A=1  punct(e,Q)=[('oo', 2, 'oo')]
       d = chi + E + A : 2 = 1 + 0 + 1  -> OK
   totals: sum d_C=2  sum chi=1  E(c)=0  A(c)=1
   mu = sum chi + E + A ?  2 vs 2  -> OK
   Kaliman bound E(c) >= mu-1 ?  0 >= 1  -> FAILS
       exact deficit (mu-1)-E = (sum chi - 1) + A + [mu - sum d_C]: 1 = 0 + 1 + 0

=== (x, y^2)   mu=2   c=1
   {x=1}          q(t)=t**2             d=2 chi=1 E=0 A=1  punct(e,Q)=[('oo', 2, 'oo')]
       d = chi + E + A : 2 = 1 + 0 + 1  -> OK
   totals: sum d_C=2  sum chi=1  E(c)=0  A(c)=1
   mu = sum chi + E + A ?  2 vs 2  -> OK
   Kaliman bound E(c) >= mu-1 ?  0 >= 1  -> FAILS
       exact deficit (mu-1)-E = (sum chi - 1) + A + [mu - sum d_C]: 1 = 0 + 1 + 0

=== (x, y+x^3)   mu=1   c=1
   {x=1}          q(t)=t + 1            d=1 chi=1 E=0 A=0  punct(e,Q)=[('oo', 1, 'oo')]
       d = chi + E + A : 1 = 1 + 0 + 0  -> OK
   totals: sum d_C=1  sum chi=1  E(c)=0  A(c)=0
      [... 21 lines omitted: blocks 4 and 5, (x, y^3+x*y) c=1 and F_3 c=1, both "d = chi + E + A : 3 = 1 + 0 + 2 -> OK" ...]
   {x=0}          q(t)=t                d=1 chi=1 E=0 A=0  punct(e,Q)=[('oo', 1, 'oo')]
       d = chi + E + A : 1 = 1 + 0 + 0  -> OK
   totals: sum d_C=1  sum chi=1  E(c)=0  A(c)=0
   mu = sum chi + E + A ?  3 vs 1  -> FAIL (i) or A-term
   Kaliman bound E(c) >= mu-1 ?  0 >= 2  -> FAILS
       exact deficit (mu-1)-E = (sum chi - 1) + A + [mu - sum d_C]: 2 = 0 + 0 + 2

=== (x*y, x+y)   mu=2   c=1
   {xy=1}         q(t)=(t**2 + 1)/t     d=2 chi=0 E=0 A=2  punct(e,Q)=[('0', 1, 'oo'), ('oo', 1, 'oo')]
       d = chi + E + A : 2 = 0 + 0 + 2  -> OK
   totals: sum d_C=2  sum chi=0  E(c)=0  A(c)=2
   mu = sum chi + E + A ?  2 vs 2  -> OK
   Kaliman bound E(c) >= mu-1 ?  0 >= 1  -> FAILS
       exact deficit (mu-1)-E = (sum chi - 1) + A + [mu - sum d_C]: 1 = -1 + 2 + 0

=== (x*y, x+y)   mu=2   c=0
   {x=0}          q(t)=t                d=1 chi=1 E=0 A=0  punct(e,Q)=[('oo', 1, 'oo')]
       d = chi + E + A : 1 = 1 + 0 + 0  -> OK
   {y=0}          q(t)=t                d=1 chi=1 E=0 A=0  punct(e,Q)=[('oo', 1, 'oo')]
       d = chi + E + A : 1 = 1 + 0 + 0  -> OK
   totals: sum d_C=2  sum chi=2  E(c)=0  A(c)=0
   mu = sum chi + E + A ?  2 vs 2  -> OK
   Kaliman bound E(c) >= mu-1 ?  0 >= 1  -> FAILS
       exact deficit (mu-1)-E = (sum chi - 1) + A + [mu - sum d_C]: 1 = 1 + 0 + 0

=== (x*y, x)   mu=1   c=1
   {xy=1}         q(t)=t                d=1 chi=0 E=1 A=0  punct(e,Q)=[('0', 1, '0'), ('oo', 1, 'oo')]
       d = chi + E + A : 1 = 0 + 1 + 0  -> OK
   totals: sum d_C=1  sum chi=0  E(c)=1  A(c)=0
   mu = sum chi + E + A ?  1 vs 1  -> OK
   Kaliman bound E(c) >= mu-1 ?  1 >= 0  -> OK
       exact deficit (mu-1)-E = (sum chi - 1) + A + [mu - sum d_C]: -1 = -1 + 0 + 0

=== (x*y, y^2)   mu=2   c=1
   {xy=1}         q(t)=t**(-2)          d=2 chi=0 E=2 A=0  punct(e,Q)=[('0', 2, 'oo'), ('oo', 2, '0')]
       d = chi + E + A : 2 = 0 + 2 + 0  -> OK
   totals: sum d_C=2  sum chi=0  E(c)=2  A(c)=0
   mu = sum chi + E + A ?  2 vs 2  -> OK
   Kaliman bound E(c) >= mu-1 ?  2 >= 1  -> OK
       exact deficit (mu-1)-E = (sum chi - 1) + A + [mu - sum d_C]: -1 = -1 + 0 + 0

=== (x^2, y)   mu=2   c=4
   {x=2}          q(t)=t                d=1 chi=1 E=0 A=0  punct(e,Q)=[('oo', 1, 'oo')]
       d = chi + E + A : 1 = 1 + 0 + 0  -> OK
   {x=-2}         q(t)=t                d=1 chi=1 E=0 A=0  punct(e,Q)=[('oo', 1, 'oo')]
       d = chi + E + A : 1 = 1 + 0 + 0  -> OK
   totals: sum d_C=2  sum chi=2  E(c)=0  A(c)=0
   mu = sum chi + E + A ?  2 vs 2  -> OK
   Kaliman bound E(c) >= mu-1 ?  0 >= 1  -> FAILS
       exact deficit (mu-1)-E = (sum chi - 1) + A + [mu - sum d_C]: 1 = 1 + 0 + 0

=== (x^2, y)   mu=2   c=0
   {x=0} (mult 2) q(t)=t                d=1 chi=1 E=0 A=0  punct(e,Q)=[('oo', 1, 'oo')]
       d = chi + E + A : 1 = 1 + 0 + 0  -> OK
   totals: sum d_C=1  sum chi=1  E(c)=0  A(c)=0
   mu = sum chi + E + A ?  2 vs 1  -> FAIL (i) or A-term
   Kaliman bound E(c) >= mu-1 ?  0 >= 1  -> FAILS
       exact deficit (mu-1)-E = (sum chi - 1) + A + [mu - sum d_C]: 1 = 0 + 0 + 1
```

**Reading of script 2.**

* **T4 is confirmed on every component of every control**: all **14** component rows print
  `d = chi + E + A -> OK`. Cases with `A > 0` (`(x,y^2)`: `A=1`; `(x,y^3+xy)` and `F_3` at `c=1`: `A=2`;
  `(xy,x+y)` at `c=1`: `A=2`) are exactly the non-Keller ones; the two Keller-compatible rows
  (`(x, y+x^3)`, and every row with `J` non-vanishing on the component) have `A = 0`.
* **`E_C != 0` is actually exercised**, which matters because `E` is the quantity handed to S02/S05:
  `(xy, x)` at `c=1` has one puncture with finite `Q`-value (`e=1, Q=0`), `E_C = 1`, and
  `1 = 0 + 1 + 0`; `(xy, y^2)` at `c=1` has `E_C = 2` and `2 = 0 + 2 + 0`. Without such rows the `E`
  column would be untested (all `E = 0`).
* **The Kaliman bound `E(c) >= mu-1` fails on 9 of 12 control rows, and the failure is fully explained.**
  The script prints the exact decomposition
  `(mu-1) - E(c) = (Σ_C chi(C) - 1) + A(c) + [mu - Σ_C d_C]`, verified to be an identity on all
  **12** rows. The three terms are precisely the three hypotheses of T6(b): `Σ chi - 1 > 0` = reducible fibre
  (Kaliman fails), `A(c) > 0` = not Keller (`dP ∧ dQ` vanishes), `mu - Σ d_C > 0` = the side condition of T1
  fails. No control violates T6(b) with all three hypotheses satisfied — and none can, since the only
  available Keller controls are automorphisms.
* **Stated limitation (important, not hidden).** The only Keller pairs available as controls are
  automorphisms (`mu = 1`), where T6 reads `E(c) >= 0` and is vacuous. A hypothetical counterexample cannot be
  run. Therefore the controls verify the *bookkeeping* (T4 componentwise, the `A`-term, the exact deficit
  decomposition, and the two failure modes of T1) but they cannot and do not confirm T6 in a non-trivial case.
  This is a limitation of the control set, not a gap in the proof of T6, which is a two-line deduction from
  T5 and `chi <= 1`.
* Positive/negative/mutation coverage: **positive** = rows where all hypotheses hold and the identity holds
  (script 1 rows 1–9, 11–12, 14–15, 16–20, 22–23; script 2's 14 component rows); **negative** = the two rows
  where a hypothesis is violated and the identity correctly fails (`F_m` at `c=0`, `(x^2,y)` at `c=0`);
  **mutation** = `M1` (oracle genericity), `M2` (field degree replaced by component count), and the deliberate
  deletion of each of the three deficit terms in script 2's decomposition.

---

## 7. First unsupported step, ledger check, literature, handoff

### 7.1 First unsupported step

No step of T1–T7 is left unsupported; the first unsupported step is the one *immediately downstream*, and it
is the one the framework already flagged:

> **FIRST UNSUPPORTED STEP.** The target-side evaluation `E(c) = Σ_i m_i ν_i(c)` at a point `q ∈ D_c ∩ S_F`
> that is **not** a smooth point of exactly one `h_i`. Concretely: the contribution to `E(c)` of a node, a
> cusp, or a higher singularity of `S_F`, and of a point where two components `h_i, h_{i'}` meet. The
> framework's local model `z^{e_j} = s^I` on `Y` is asserted only at smooth points, and is itself an
> unreviewed `(F)` item. Until this is settled, `mu = chi(F_gen) + rW`, `lambda_P = Σ_i m_i(m'_i r - 1) + corr`
> and the `(E2)` comparison keep their `corr`.

Second-order gaps, recorded honestly: (1) `CHAU04-T1` is imported, not verified — the universal quantifier
over `c` in T3/T5/T6 is conditional on it (the frame transport is proved here as Lemma F, but the theorem is
not); (2) `KAL93-T1` is imported, and T6(b) inherits the registry caveat; (3) `FRIEDLAND99-C52` is imported
and T6(c) is literature-dependent; (4) the appendix construction (iii) is an identity whose usefulness is
conjectural.

### 7.2 Ledger / blocked-inference check (`docs/route-ledger.md`, `docs/proof-graph.yaml`)

Grepped mechanism words: `norm`, `pushforward`, `residue degree`, `kaliman`, `escape`, `fiber length`,
`aggregate residue`. Findings and disposition:

* `kaliman_irreducibility_is_free_inside_rns` — BLOCKED-INFERENCE. **Respected**: §4.4; T6(b) is not combined
  with RNS or degree minimality.
* `aggregate_residue_replaces_individual_punctures` — REFUTED. **Respected**: §4.3 caution; `E(c)` is used
  only as an aggregate and is never claimed to determine individual punctures.
* `local_finite_flat_fiber_length_plus_companion` — BLOCKED-INFERENCE ("local fiber length plus companion
  intersection is not a contradiction"). **Not invoked**: nothing here derives a contradiction from a length
  or degree count; T1/T5/T6 are identities and one inequality, all satisfied by automorphisms.
* `polynomial_primitive_implies_unramified_projection` — BLOCKED-INFERENCE. **Not applicable** (no primitive,
  no unramified-projection claim), as the originating idea already noted.
* `finite_target_limits_source_index_one_chau` — BLOCKED-INFERENCE ("finite target limits, source index one
  and Chau divisibility do not exclude target monodromy"). **Not invoked**: Chau is used here only for the
  single statement `deg_P(h_i) >= 1`, not for any exclusion.
* `R30_Y2_TARGET_SLICE_INTERSECTION_DEFECT` / note 169 — the norm–valuation machinery itself: **cited, not
  reclaimed** (§5.1).
* No ledger entry retires or refutes "`Σ e f = mu` at a target line" as a mechanism.

### 7.3 Literature comparison — novelty UNRESOLVED, deliberately

* **What this is, classically.** T1, T7 and (M) are the fundamental identity `Σ_q e_q f_q = [L:K]` for the
  finite separable extension `Cbar/A` of normal domains, applied at one height-one prime of `A`. T4 is
  Riemann–Hurwitz for `Q : Cbar_C -> P^1` with the ramification split at the punctures. T5 is the
  combination. None of these mechanisms is new, and this packet does **not** claim they are.
* **Statement-level priority is unverified.** `mu = Σ_C deg(Q|_C)` and `mu = chi(F_c) + E(c)` look like
  statements a specialist (Razar, Heitmann, Le–Weber, Nowicki, Friedland, Jelonek, Chau) would recognize
  immediately, and some form of them is likely in print. **Mark "verify at theorem level"**: no source was
  read for these two statements in this round, and the repository's `docs/literature.md` was not searched
  exhaustively for them. Treat novelty as OPEN; the defensible claim is only the *scope upgrade* inside this
  programme (every `c`, no `corr_identity`) and the explicit identification of which Keller input each step
  consumes.
* **Refinement, not novelty, relative to the repository.** T7 refines nothing in note 169; it restates it.
  T1/T5 refine `00-framework.md` §3 `(ESC)` from "generic `c`, away from `Sing(S_F)`" to "every `c`", and
  promote `(FIB)` from `(F)` to proved.

### 7.4 Handoff (as requested by the task)

> **To seeds `S02-escape-identity` and `S05-kaliman-escape-bound`.** The rigorous input you may now use is:
>
> * **T5** `mu = chi(F_c) + E(c)` for **every** `c ∈ C`, for every Keller pair, with `E(c)` defined as the
>   source-side sum `Σ_{C ⊆ F_c} Σ_{p puncture of C, Q(p) != ∞} e_p`. No genericity, no `corr_identity`.
>   Conditional only on the theorem-level import `CHAU04-T1` (through T2).
> * **T6(a)** `E(c) >= mu - kappa(c)` unconditionally, `kappa(c)` = number of components of `F_c`.
> * **T6(b)** `E(c) >= mu - 1` for **every** `c`, in Kaliman form, with equality iff `F_c ≅ A^1`;
>   **do not** combine this with RNS normalization or degree minimality (blocked inference).
> * **T6(c)** `E(c) >= mu + 3` at regular values, if you are willing to import `FRIEDLAND99-C52`.
> * **What you may NOT use from here**: `E(c) = Σ_i m_i ν_i(c)`. That evaluation is untouched at
>   `Sing(S_F)` and at component intersections (§4.3). Any bound of the shape "`Σ_i m_i ν_i^min >= mu - 1`"
>   remains conditional on it, and hence so does every comparison with `(E2)`'s `Σ_i m_i <= mu - 1`.

### 7.5 Files

* packet: `/tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock/P-INV-C-algebra-6.md`
* script 1 + output: `.../P-INV-C-algebra-6-norm.py`, `.../P-INV-C-algebra-6-norm.out`
* script 2 + output: `.../P-INV-C-algebra-6-fib.py`, `.../P-INV-C-algebra-6-fib.out`
* superseded screen script (kept, its `mu` column is correct, its packet-quoted reading was not):
  `.../screen_invC_norm.py`

The repository `/home/ert/proj/jc2` was **not modified**: no file was written, no commit, no push.
