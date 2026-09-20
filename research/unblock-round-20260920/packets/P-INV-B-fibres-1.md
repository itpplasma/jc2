# P-INV-B-fibres-1 — A^1-component rigidity in the fibres of a Keller pair

**Author route.** Executor (Opus 5, Claude Code), 20 September 2026, for idea
`INV-B-fibres-1` as screened in `screen-INV-B-fibres.md` section 1. Repository
`/home/ert/proj/jc2` used read-only.

**Status.**

| Result | Status |
|---|---|
| Theorem A (`d_C = 1`, one puncture, that puncture is a pole, `E_C = 0`) | **PROVED-HERE**, modulo the imported classical Abhyankar–Moh–Suzuki embedding theorem, whose hypothesis is verified here |
| Theorem A' (symmetric `Q`-statement) | **PROVED-HERE** (same, by symmetry of the Keller condition) |
| Theorem B(i),(ii) (`Q|` is a trivial `n`-sheeted cover of `A^1`; `E(c) = 0`) | **PROVED-HERE** |
| Theorem B(iii) (dichotomy `mu = n` or `{u=c}` a component of `S_F` with `mu >= n+1`) | **PROVED-HERE** |
| Theorem B(iv) (`mu = n`) and Corollary C (no fibre of a counterexample is a disjoint union of `A^1`s) | **PROVED-HERE modulo CHAU04-T1** (QUOTED-CHECKED in the repository registry; frame caveat carried explicitly) |
| Corollary D (`lambda_P >= 1`, `chi(F_gen) <= 0`) | **PROVED-HERE modulo CHAU04-T1 + KAL93-T1 + Suzuki/Ha–Le**, and **strictly weaker than known prior art** (Friedland 1999) |
| (ESC)-conditional corollary (`E(c) >= sum_i m_i`, `chi(F_gen) <= 0` via the escape identity) | **CONJECTURE** — conditional on seed S02; **not** claimed here |

**What is new.** A *component-level* statement: it applies to an arbitrary,
possibly reducible fibre of an arbitrary Keller pair, with no irreducibility
reduction and no compactification. It places a hard passport constraint: **all
escape of every fibre sits on components with `chi(C) <= 0`**. The route to
Corollary C is new in this repository in the sense that it avoids the
unreviewed escape identity (ESC) entirely; the *conclusion* of Corollary D is
weaker than published results (section 6).

**What it does NOT claim.** It does not prove JC2, does not exclude any
counterexample family on its own, and is not a detector. It says nothing about
components with `chi(C) <= 0`, which is where every hypothetical counterexample
lives. Corollary D is prior art in strictly stronger form. `mu` here is
`[L:K]`, the generic fibre cardinality, never a polynomial degree.

## 0. Notation

`B = C[x,y]`; `P,Q in B` with `J(P,Q) = P_x Q_y - P_y Q_x = kappa`, a nonzero
constant. After replacing `Q` by `Q/kappa` (which changes no degree and no
fibre) assume `kappa = 1`. `F = (P,Q): X = A^2 -> T = A^2`; `A = C[P,Q]`,
`K = Frac A`, `L = Frac B`, `mu = [L:K]`. `Cbar` = integral closure of `A` in
`L`, `Y = Spec Cbar`; `j: X -> Y` is an open immersion and `pi: Y -> T` is
finite of degree `mu` (Zariski). `S_F = pi(Y \ X)` is the non-properness set,
`Sigma = F^{-1}(S_F)`. For a component `C` of a fibre, `d_C = deg(Q|_C)`,
`chi(C)` the topological Euler characteristic, and `E_C = sum_{p : Q(p)
finite} e_p` the escape multiplicity summed over the punctures of `C` at which
`Q|_C` stays finite. `{u = c}` denotes the line in the **target** `T` whose
first coordinate is `c`; `F^{-1}({u=c}) = {P = c}`.

## 1. Standing structural facts (all proved here or cited)

**(S1) `dP` is nowhere zero on `A^2`.** If `P_x(p) = P_y(p) = 0` then
`J(P,Q)(p) = 0 != 1`. Symmetrically for `dQ`. *(Keller input #1: nonvanishing
of `J`.)* This is KAL93-NOMULT's first clause, reproved in one line.

**(S2) Every fibre `{P = c}` is a smooth reduced affine curve; its irreducible
components are smooth, pairwise disjoint, and `P - c` is square-free.** The
scheme `V(P-c) subset A^2` has `d(P-c) = dP` nowhere zero on it, so by the
Jacobian criterion it is smooth of pure dimension 1; a smooth scheme is
reduced and its irreducible components are its connected components, hence
pairwise disjoint and themselves smooth. *(= KAL93-NOMULT, second clause.)*

**(S3) `|F^{-1}(t)| = mu` for `t not in S_F`, and `|F^{-1}(t)| <= mu - 1` for
`t in S_F`.** `Y` is a normal surface, hence `S2` and (being a surface) Cohen–
Macaulay; `T = A^2` is regular; `pi` is finite surjective with
equidimensional fibres, so `pi` is flat by miracle flatness, of degree `mu`.
Therefore `sum_{z in pi^{-1}(t)} length_z = mu` and `|pi^{-1}(t)| <= mu`.
If `t not in S_F` then `pi^{-1}(t) subset X`, and on `X` we have `pi|_X = F`
étale, so `pi` is unramified at every point of `pi^{-1}(t)`, giving
`|F^{-1}(t)| = |pi^{-1}(t)| = mu`. If `t in S_F` then `pi^{-1}(t)` contains a
point of `Y \ X`, so `|F^{-1}(t)| = |pi^{-1}(t) cap X| <= mu - 1`.
*(Keller input #2: étaleness of `F`.)*

**(S4)** For every `c`, `F^{-1}({u=c}) = {P=c}` as schemes, and the restriction
`Q|_{{P=c}} : {P=c} -> A^1` is étale (base change of the étale `F` along the
closed immersion `{u=c} -> T`). In particular `Q|_C` is unramified on every
component `C`.

## 2. Theorem A and its proof

> **Theorem A (PROVED-HERE).** Let `P,Q in C[x,y]` with `J(P,Q)` a nonzero
> constant. Let `c in C` and let `C` be an irreducible component of the fibre
> `{P = c} subset A^2` that is isomorphic, as an abstract variety, to `A^1`.
> Then:
> 1. `Q|_C : C -> A^1` is an **isomorphism**; in particular `d_C = deg(Q|_C) = 1`;
> 2. the smooth completion of `C` is `P^1` and `C` has exactly **one** puncture;
> 3. `Q|_C` has a **pole of order exactly 1** at that puncture;
> 4. consequently `E_C = 0`.
>
> Quantifiers: for all Keller pairs `(P,Q)`, for all `c in C`, for all
> components `C` of `{P=c}` with `C iso A^1`.

### Step 1 — `C` is a closed embedded affine line

`{P=c}` is closed in `A^2`; its irreducible components are closed. By (S2)
`{P=c}` is reduced and smooth, so `C` is a reduced closed subscheme of `A^2`,
i.e. `C -> A^2` is a closed immersion. By hypothesis `C iso A^1`, so
`O(C) iso C[t]` and the restriction map `C[x,y] -> O(C) iso C[t]` is a
**surjective** `C`-algebra homomorphism. Equivalently, writing the isomorphism
`A^1 -> C` as `t -> (f(t), g(t))` with `f = x|_C`, `g = y|_C`, we have
`C[f,g] = C[t]`.

This is exactly the hypothesis of the Abhyankar–Moh–Suzuki theorem; nothing
about `C` beyond "closed, reduced, abstractly `A^1`" is used, and all three
were verified, not assumed. In particular we did **not** assume `C` is a
*whole* fibre, and we did **not** assume the parametrisation is proper — the
isomorphism `A^1 -> C` gives properness for free.

### Step 2 — AMS rectification (imported, cited at theorem level)

> **AMS (Abhyankar–Moh 1975, Crelle 276, 148–166, "Embeddings of the line in
> the plane"; independently Suzuki 1974, J. Math. Soc. Japan 26, 241–257).**
> Let `k` be a field of characteristic `0` and `f,g in k[t]` with
> `k[f,g] = k[t]`. Then `deg f | deg g` or `deg g | deg f`. Equivalent
> "Epimorphism Theorem" form: every surjective `k`-algebra homomorphism
> `k[x,y] -> k[t]` has kernel generated by a *coordinate*; equivalently every
> closed embedding `A^1 -> A^2` over `k` is rectifiable: there exists
> `alpha in Aut(A^2_k)` with `alpha({x = 0}) = C`.
>
> **Reading status: VERIFY AT THEOREM LEVEL.** The repository holds only a
> bibliographic record for this paper (`docs/literature.md` line 39:
> "Abhyankar, Moh 1975 | Crelle 276, 148-166 | Embeddings of the line in the
> plane | Not a Keller statement"), and the same for Suzuki 1974
> (`docs/literature.md` line 220, "Read: bibliographic record only"). There is
> **no** `QUOTED-CHECKED` entry with an AMS statement id in
> `docs/literature-statements.yaml`. The formulation above is the standard one
> and characteristic `0` is essential (it fails in characteristic `p`), but it
> has not been read from primary text in this round. Everything below is
> conditional on it at that level.
>
> Hypothesis check, explicitly: `k = C` has characteristic `0` (yes);
> `C[f,g] = C[t]` (Step 1, from `C iso A^1` closed and reduced); the embedding
> is **closed** (Step 1) — this matters, since a non-closed injective image of
> `A^1` (e.g. a nodal or cuspidal curve minus a point) is *not* rectifiable.
> We never needed the divisibility form, only rectifiability.

Fix `alpha in Aut(A^2)` with `alpha({x=0}) = C`.

### Step 3 — the rectified pair is Keller, and `P - c` vanishes to order 1

Set `Ptil = P o alpha`, `Qtil = Q o alpha`. By the chain rule
`J(Ptil, Qtil) = (J(P,Q) o alpha) . jac(alpha) = jac(alpha)`, and `jac(alpha)`
is a nonzero constant because `alpha` is an automorphism of `A^2`. Rescale
`Qtil := Qtil / jac(alpha)`, so `J(Ptil,Qtil) = 1`; this rescaling changes
neither `deg(Qtil|_{x=0})` nor the pole orders of `Qtil` at punctures.
`alpha^{-1}(C) = {x=0}` is a component of `{Ptil = c}`.

`Ptil - c` vanishes on `{x=0}`, so `Ptil - c = x^k G` with `k >= 1` and
`x` not dividing `G`. If `k >= 2` then on `{x = 0}`

    Ptil_x = k x^{k-1} G + x^k G_x = 0,      Ptil_y = x^k G_y = 0,

so `dPtil` vanishes identically on `{x=0}`, contradicting (S1) applied to the
Keller pair `(Ptil, Qtil)`. Hence `k = 1`:

    Ptil - c = x G,   x does not divide G.

*(Keller input #3: submersivity, via (S1). Control 3 in section 5 confirms
that `k >= 2` forces `J|_{x=0} = 0` identically, so this step is load-bearing
and not cosmetic.)*

### Step 4 — constancy of the Jacobian forces degree 1

From `Ptil - c = x G`:

    Ptil_y = x G_y          =>  Ptil_y|_{x=0} = 0,
    Ptil_x = G + x G_x      =>  Ptil_x|_{x=0} = G(0,y).

Restrict the Keller identity to `{x=0}`:

    1 = (Ptil_x Qtil_y - Ptil_y Qtil_x)|_{x=0} = G(0,y) . Qtil_y(0,y).

Both factors are polynomials in the single variable `y` over the integral
domain `C[y]`, and their product is the unit `1`; hence both are nonzero
constants. Write `Qtil_y(0,y) = lambda != 0`. Since `Qtil_y(0,y)` is the
`y`-derivative of the one-variable polynomial `y -> Qtil(0,y)`, we get

    Qtil(0,y) = lambda y + c_0,   lambda != 0.

*(Keller input #4: `J` is **constant**, not merely nonvanishing. Control 2 in
section 5 exhibits `(x, x y^2 + y)`, `J = 2xy+1` nowhere zero on `{x=1}` but
non-constant, where the same fibre shape gives `d_C = 2`: nonvanishing alone
is not enough, constancy is.)*

### Step 5 — transport back and read off the conclusions

`alpha` restricts to an isomorphism `{x=0} -> C`, and under it `Q|_C`
corresponds to `jac(alpha) . Qtil|_{x=0} = jac(alpha)(lambda y + c_0)`, an
affine-linear isomorphism `A^1 -> A^1`. Hence:

1. `Q|_C : C -> A^1` is an isomorphism and `d_C = 1`;
2. `C iso A^1` has smooth completion `P^1` and exactly one point of `P^1 \ C`,
   i.e. exactly one puncture;
3. in the coordinate `y` on `{x=0} iso A^1` the function `lambda y + c_0` has
   a pole of order `1` at `y = infinity`, i.e. `Q|_C` has a pole of order
   exactly `1` at the unique puncture — the puncture is **not** a point where
   `Q|_C` stays finite;
4. therefore `E_C = sum_{p : Q(p) finite} e_p` is an empty sum: `E_C = 0`. []

**Remark (consistency with (FIB), not used).** (FIB) predicts
`d_C = chi(C) + E_C = 1 + 0 = 1`. Theorem A reproves this instance of (FIB)
independently, so the packet is free of the unreviewed identity (F)(FIB).

## 3. Theorem A' (symmetric statement) and Theorem B (fibres of lines)

> **Theorem A' (PROVED-HERE).** Under the same hypotheses, for every `c in C`
> and every component `D` of `{Q = c}` with `D iso A^1`: `deg(P|_D) = 1`, `D`
> has one puncture, and `P|_D` has a pole of order 1 there; `E_D = 0`.

*Proof.* `J(Q,P) = -J(P,Q)` is again a nonzero constant, so `(Q,P)` is a
Keller pair. Apply Theorem A to it. [] (Nothing in sections 1–2 distinguished
the two coordinates.)

> **Theorem B (PROVED-HERE, parts (i)–(iii); (iv) modulo CHAU04-T1).** Let
> `(P,Q)` be Keller and suppose the fibre `{P = c}` is a disjoint union of
> `n >= 1` components `C_1, ..., C_n`, each isomorphic to `A^1`. (Disjointness
> is automatic by (S2).) Then
>
> (i) `Q| : {P=c} -> A^1` is a **trivial `n`-sheeted covering**: each
>     `Q|_{C_i}` is an isomorphism, and `|F^{-1}(c,d)| = n` for **every**
>     `d in C` — not merely for generic `d`;
>
> (ii) `E(c) := sum_{i} E_{C_i} = 0` and `chi({P=c}) = n`;
>
> (iii) exactly one of the following holds:
>       (a) `{u = c} cap S_F = empty` and `mu = n`;
>       (b) `{u = c}` is an irreducible component of `S_F`; in that case
>           `mu = n + sum_j e_j f_j >= n + 1`, the sum running over the
>           missing divisors `E_j subset Y \ X` lying over `{u=c}`, with
>           `e_j = ord_{E_j}(P-c) >= 1` and `f_j = deg(E_j -> {u=c}) >= 1`;
>
> (iv) case (b) is impossible for a Keller pair, so `mu = n`.

*Proof of (i).* Each `C_i iso A^1`, so Theorem A gives `Q|_{C_i} : C_i -> A^1`
an isomorphism. The `C_i` are disjoint and their union is `{P=c}`, so
`Q| : {P=c} -> A^1` is a disjoint union of `n` isomorphisms, i.e. the trivial
`n`-sheeted covering. For every `d`, `F^{-1}(c,d) = (Q|)^{-1}(d)` has exactly
`n` points. []

*Proof of (ii).* `E_{C_i} = 0` by Theorem A. `chi(A^1) = 1` and the `C_i` are
disjoint, so `chi({P=c}) = n`. []

*Proof of (iii).* `S_F` is closed in `T`, and by JEL93-T15 it is empty or a
curve (pure codimension 1); so its intersection with the line `{u=c}` is
either finite or all of `{u=c}`, and in the latter case `{u=c}`, being
irreducible, is a component of `S_F`.

Case (a): if `{u=c} cap S_F` is finite, pick `d` with `(c,d) not in S_F`.
By (S3), `|F^{-1}(c,d)| = mu`; by (i) it equals `n`. So `mu = n`. Then for
*every* `d` we have `|F^{-1}(c,d)| = n = mu`, so by the contrapositive of the
second clause of (S3) no point of `{u=c}` lies in `S_F`: the intersection is
empty, not merely finite.

Case (b): suppose `{u=c} subset S_F`. Write `h = {u=c}`. On `Y`, the regular
function `pi^*(u - c) = P - c` has effective divisor
`div_Y(P-c) = sum_i m_i Cbar_i + sum_j a_j E_j`, where `Cbar_i` is the closure
of `C_i` in `Y`, `m_i >= 1`, the `E_j` are the missing divisors and
`a_j = ord_{E_j}(P-c) >= 0`. Two observations:

* `Cbar_i = C_i` and `m_i = 1`. Indeed `pi|_{Cbar_i} : Cbar_i -> h` is finite
  (as `pi` is finite) and restricts to the isomorphism `C_i -> h` of (i) on
  the dense open `C_i`, so it is finite and birational onto the normal curve
  `h iso A^1`; by Zariski's main theorem it is an isomorphism, forcing
  `Cbar_i = C_i`. Multiplicity `1` because `div_X(P-c) = {P=c}` is reduced by
  (S2).
* Since `pi^{-1}(h) = div_Y(P-c)` is finite flat of degree `mu` over `h`
  (flatness as in (S3)), taking degrees over `h`:
  `mu = sum_i 1.deg(C_i -> h) + sum_j a_j f_j = n + sum_j a_j f_j`,
  with `f_j = deg(E_j -> h)` (set `f_j`-terms to `0` when `a_j = 0`).

Because `h subset S_F = pi(Y\X)` and `pi^{-1}(h) cap (Y\X)` must be nonempty
over a dense subset of `h` (a finite set of points of `Y\X` could not cover
the curve `h`, and the `Cbar_i = C_i` lie inside `X`), at least one `E_j` with
`a_j >= 1` and `f_j >= 1` occurs. Hence `mu >= n + 1`, and the `a_j` are the
ramification indices `e_j` of the framework's notation. []

*Proof of (iv).* Case (b) asserts that a component of `S_F` is the line
`{u = c}`, on which the first target coordinate `u` is **constant**. Import:

> **CHAU04-T1** (`docs/literature-statements.yaml` line 38, `read:
> primary-text`, `status: QUOTED-CHECKED`; Nguyen Van Chau, Ann. Polon. Math.
> 84 (2004) 203–210, Theorem 1). Hypotheses: `J(P,Q) = const != 0`,
> `deg P = deg_y P = K d`, `deg Q = deg_y Q = K e`, `gcd(d,e) = 1`.
> Statement: if `A_f` (`= S_F`) is nonempty then every irreducible component of
> `A_f` is parametrised by `xi -> (A xi^{m d} + lower, B xi^{m e} + lower)` for
> some `m in N`.

The first coordinate of that parametrisation has degree `m d >= 1` (with
`m >= 1`, `d >= 1`), hence is **nonconstant** on every component of `S_F`.
A component equal to `{u=c}` would have first coordinate of degree `0`.
Contradiction; case (b) cannot occur, so (a) holds and `mu = n`. []

**Frame caveat carried explicitly.** CHAU04-T1 is stated in the normalised
frame `deg P = deg_y P`, `deg Q = deg_y Q`. That frame is reached by a
*source* automorphism (a generic linear change of `(x,y)`), which preserves
the Keller property and leaves `S_F` and `mu` unchanged, and Chau's own remark
(recorded in the registry `caveats` field) states that `A_f`, `d`, `e` are
invariant under right automorphisms. The conclusion used here — "the first
target coordinate is nonconstant on each component of `A_f`" — is a statement
about `S_F subset T` only, hence unaffected by source changes. It is *not*
invariant under target automorphisms, and none is applied. The repository's
derived statement `no component of A_f is a polynomial graph` (registry line
~303, `status: AUTHOR-PROOF`, hypothesis `r,s > 1`) is **not** used: it has a
narrower hypothesis and a different direction.

## 4. Corollaries, and the strict separation of the (ESC)-conditional part

### 4.1 Unconditional (modulo the two imported classical theorems)

> **Corollary C (PROVED-HERE modulo AMS + JEL93-T15 + CHAU04-T1).** Let
> `(P,Q)` be a Keller pair with `mu >= 2` (equivalently: `F` is not an
> automorphism, equivalently `S_F != empty`). Then **no** fibre of `P` is a
> disjoint union of affine lines. Symmetrically for `Q`. Equivalently: every
> fibre of `P` has at least one irreducible component `C` with
> `chi(C) <= 0` (i.e. `C` has `>= 2` punctures or positive genus).

*Proof.* Suppose `{P=c} = C_1 u ... u C_n` with every `C_i iso A^1`. By
Theorem B(iii)(a) and B(iv), `{u=c} cap S_F = empty`. But `S_F != empty`, so
fix a component `h_1`. By JEL93-T15 (registry line 19, `read: primary-text`,
`QUOTED-CHECKED`) every component of `S_F` is a polynomial curve, i.e. the
image of a nonconstant polynomial map `A^1 -> A^2`; so the normalisation
`h_1^nu iso A^1` and `u|_{h_1^nu}` is a polynomial in the parameter. By
CHAU04-T1 that polynomial has degree `m d >= 1`, hence is nonconstant, hence
**surjective** onto `C` (a nonconstant one-variable complex polynomial is
surjective). So `c` is attained: `h_1 cap {u=c} != empty`, contradicting
`{u=c} cap S_F = empty`. []

The last, equivalent form follows since a smooth connected affine curve `C`
has `chi(C) = 2 - 2g - n_inf <= 1`, with `chi(C) = 1` iff `g = 0` and
`n_inf = 1` iff `C iso A^1`.

> **Corollary D (PROVED-HERE modulo the above + KAL93-T1 + Suzuki/Ha–Le).**
> After Kaliman's irreducible-fibre reduction (KAL93-T1, registry line 141,
> `QUOTED-CHECKED`), a Keller counterexample has `chi(F_c) <= 0` for **every**
> `c`, in particular `chi(F_gen) <= 0`; and with Suzuki/Ha–Le
> (`chi(F_gen) = 1 - mu_tot - lambda_P`, `mu_tot = 0` by (S1)) one gets
> `lambda_P = 1 - chi(F_gen) >= 1`: `P` has at least one atypical value.

*Proof.* Under the reduction every fibre is irreducible; by Corollary C no
fibre is `A^1`, so `chi(F_c) <= 0` by the displayed dichotomy. []

**Do not oversell Corollary D.** See section 6: this conclusion is strictly
weaker than Friedland 1999 Corollary 5.2 (registry `FRIEDLAND99-C52`), which
under the same reduction gives genus `>= 2` for the *regular* fibre. Corollary
D is recorded only because its proof here is short, elementary, and does not
pass through monodromy or through the unreviewed (ESC).

**What is genuinely usable is Theorem A itself**, which is a statement about
*individual components of arbitrary, possibly reducible fibres* and is
therefore available **before** Kaliman's reduction (which changes the target
and is registry-flagged as incompatible with RNS normalisation and degree
minimality, `KAL93-T1 caveats`, and `blocked_inferences` entry
`kaliman_s_irreducible_fibre_reduction_changes_target`).

> **Corollary C' (PROVED-HERE, same inputs).** For a counterexample, for every
> `c`, writing `{P=c} = C_1 u ... u C_n` (disjoint, smooth), at least one `i`
> has `chi(C_i) <= 0`, hence `chi(F_c) <= n - 1`. All escape multiplicity of
> the fibre is carried by the components with `chi <= 0`, since `E_{C_i} = 0`
> whenever `C_i iso A^1` (Theorem A).

### 4.2 CONDITIONAL — not claimed, listed for the consumers S04/S08

The following are **CONJECTURE**, conditional on the unreviewed framework
identity (ESC) = seed **S02**. They are stated here only so that S04 and S08
can consume them once S02 lands, and they are **not** used anywhere above.

* **(C-ESC-1) CONJECTURE.** `E(c) = sum_i m_i nu_i(c)` with `nu_i(c)` the
  number of distinct points of `h_i` on `{u=c}`; since (by the surjectivity
  argument in Corollary C) `nu_i(c) >= 1` for every `c` and every `i`,
  `E(c) >= sum_i m_i > 0` for every `c`.
* **(C-ESC-2) CONJECTURE.** `mu = chi(F_c) + E(c)` for every `c`, hence
  `chi(F_gen) = mu - r W` with `W = sum_i m_i m'_i`.
* **(C-ESC-3) CONJECTURE.** `chi(F_gen) <= 0` and `lambda_P >= 1` *via the
  escape identity*.

**Consistency note (important, prevents a false "contradiction" downstream).**
Theorem A gives `E_C = 0` on `A^1` components and (C-ESC-1) gives
`E(c) > 0`. These do **not** conflict: by Corollary C' every fibre has a
component with `chi <= 0`, and that component carries the escape. Combining
Theorem A with (ESC) yields a *localisation* of escape, not a contradiction.
Any downstream argument that derives a contradiction from "`E_C = 0`
everywhere" must first prove that every component is `A^1`, which is exactly
what Corollary C forbids. Recorded so that S04/S08 do not mis-consume it.

**Also not claimed:** nothing here bounds `d_C` on components with
`chi(C) <= 0`; nothing here shows `n_inf >= 2` forces `d_C >= 2`; nothing here
constrains `mu`, `K`, `r`, `s`.

## 5. Controls run

Environment: `python3 -c "import sympy; print(sympy.__version__)"` -> `1.14.0`.
Working directory for all commands:
`/tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock`.
All arithmetic is exact over `QQ` (sympy `Rational`/`Poly`); no floating point,
no modular reduction, no finite-jet truncation is used in any claim above.
Scripts: `P-INV-B-fibres-1-controls.py`, `P-INV-B-fibres-1-mate.py`,
`P-INV-B-fibres-1-vertical.py`. Raw logs: the corresponding `.out` files.

### 5.1 Command

    python3 P-INV-B-fibres-1-controls.py

Full output (64 lines, **not truncated**):

```
sympy 1.14.0

CONTROL 1 (positive): F = (x, y + x^3)
  J(P,Q) = 1  constant: True
   c = 0  component {x=c} iso A^1, deg(Q|_C) = 1 PASS
   c = 1  component {x=c} iso A^1, deg(Q|_C) = 1 PASS
   c = -2  component {x=c} iso A^1, deg(Q|_C) = 1 PASS
   c = 3/7  component {x=c} iso A^1, deg(Q|_C) = 1 PASS

CONTROL 2 (mutation): F = (x, x*y^2 + y)  [NOT Keller]
  J(P,Q) = 2*x*y + 1  constant: False
   c = 0  component {x=c} iso A^1, deg(Q|_C) = 1 (d_C=1)
   c = 1  component {x=c} iso A^1, deg(Q|_C) = 2 (theorem's conclusion d_C=1 FAILS)
   c = -2  component {x=c} iso A^1, deg(Q|_C) = 2 (theorem's conclusion d_C=1 FAILS)
   c = 3/7  component {x=c} iso A^1, deg(Q|_C) = 2 (theorem's conclusion d_C=1 FAILS)
  where the proof breaks: with P-c = x-c, G = 1, the proof needs
  G(c,y)*Q_y(c,y) = J|_{x=c} to be a nonzero CONSTANT in y; here
     J|_{x=0} = 1
     J|_{x=1} = 2*y + 1

CONTROL 3 (mutation of step 3, order of vanishing):
  P = x**2  P-0 vanishes on {x=0} to order 2  -> J|_{x=0} = 0 (identically 0: no Keller mate; step 3 is load-bearing)
  P = x**2*(y + 1)  P-0 vanishes on {x=0} to order 2  -> J|_{x=0} = 0 (identically 0: no Keller mate; step 3 is load-bearing)
  P = x**3 + x**2  P-0 vanishes on {x=0} to order 2  -> J|_{x=0} = 0 (identically 0: no Keller mate; step 3 is load-bearing)

CONTROL 4 (reducible control): P = x*(1+x*y) = x + x^2*y, c = 0
  P_x = 2*x*y + 1  P_y = x**2
  Groebner basis of (P_x,P_y) = [1] -> critical set empty
  factor(P - 0) = x*(x*y + 1)
  component A = {x=0}: parametrise t -> (0,t); iso A^1
  component B = {1+xy=0}: parametrise t -> (t,-1/t), t in C^*; iso C^*
  A cap B: solve x=0, 1+xy=0 -> [] (empty: Kaliman NOMULT ok)
  Keller equation: (1+2xy)*Q_y - x^2*Q_x = lam
  restrict to x=0 : Derivative(Q(0, y), y) = lam
  => Q_y(0,y) = lam constant => Q(0,y) = lam*y + const => deg(Q|_A) = 1
  MATCHES the theorem (G(0,y) = (1+xy)|_{x=0} = 1).

CONTROL 5 (negative / mutation on the reducible control):
  Q = y  J = 2*x*y + 1  constant: False  deg(Q|_{x=0}) = 1
  Q = y**2  J = 4*x*y**2 + 2*y  constant: False  deg(Q|_{x=0}) = 2
  Q = x + y**3  J = -x**2 + 6*x*y**3 + 3*y**2  constant: False  deg(Q|_{x=0}) = 3
  Q = x*y  J = x**2*y + x  constant: False  deg(Q|_{x=0}) = -oo
  -> with non-constant J the A^1 component carries degree 2,3,...:
     d_C = 1 is a consequence of constancy of J, not of the fibre shape.

CONTROL 6: unramified restriction to the C^* component {xy=-1}
  Q|_B(t) = Q(t,-1/t) is a Laurent polynomial q(t); dP^dQ != 0 on B
  forces q'(t) != 0 for all t in C^*, i.e. t*q'(t) is a monomial,
  hence q(t) = a0 + am*t^m with m != 0, so deg(Q|_B) = |m| >= 1.
  sanity: check that a non-monomial derivative does vanish somewhere:
   q = t**2 + t  q' = 2*t + 1  zeros in C^*: [-1/2]
   q = t**3 - 3*t  q' = 3*t**2 - 3  zeros in C^*: [-1, 1]
   q = t + 1/t  q' = 1 - 1/t**2  zeros in C^*: [-1, 1]

CONTROL 7 (randomised identity check, step 4 algebra):
   trial 0  J|_{x=0} - G(0,y)Q_y(0,y) == 0 : True
   trial 1  J|_{x=0} - G(0,y)Q_y(0,y) == 0 : True
   trial 2  J|_{x=0} - G(0,y)Q_y(0,y) == 0 : True
   trial 3  J|_{x=0} - G(0,y)Q_y(0,y) == 0 : True
   trial 4  J|_{x=0} - G(0,y)Q_y(0,y) == 0 : True
   trial 5  J|_{x=0} - G(0,y)Q_y(0,y) == 0 : True
   trial 6  J|_{x=0} - G(0,y)Q_y(0,y) == 0 : True
   trial 7  J|_{x=0} - G(0,y)Q_y(0,y) == 0 : True
  ALL PASS
```

**Reading of 5.1.**
* *Control 1 (positive).* Genuine Keller pair `(x, y+x^3)`, `J = 1`. Every
  fibre is `A^1`; `deg(Q|_C) = 1` in all four sampled values. Theorem A holds.
* *Control 2 (mutation on Keller input #4).* `(x, x y^2 + y)`, `J = 2xy+1`,
  nowhere zero on `{x=1}` yet non-constant. Same fibre shape `A^1`, but
  `d_C = 2` for `c != 0`. The printed `J|_{x=1} = 2y+1` is exactly the
  quantity Step 4 needs to be constant. So **constancy** of `J`, not mere
  nonvanishing and not quasi-finiteness, is the load-bearing hypothesis.
* *Control 3 (mutation on Keller input #3).* For `P` vanishing to order `2`
  on `{x=0}`, `J|_{x=0} = 0` identically for **every** `Q`; so no Keller mate
  exists and the "order exactly 1" step cannot be dropped.
* *Control 4 (reducible control).* `P = x(1+xy)`: Groebner basis of
  `(P_x,P_y)` is `[1]`, so `P` is critical-point-free; `{P=0}` splits as
  `{x=0} iso A^1` and `{1+xy=0} iso C^*`, and the two are disjoint
  (Kaliman NOMULT, verified). Restricting the Keller equation to `x=0` gives
  `Q_y(0,y) = lam`, i.e. `deg(Q|_{A^1 part}) = 1` — the theorem's conclusion,
  obtained on a **reducible** fibre, for *every* hypothetical mate `Q`.
* *Control 5 (negative).* For the same `P` with non-constant-`J` mates
  `Q = y^2, x+y^3`, the `A^1` component carries degree `2, 3`. The conclusion
  is therefore not a consequence of the fibre shape alone.
* *Control 6.* Independent check on the `C^*` component: unramifiedness alone
  forces `Q|_{C^*}(t) = a_0 + a_m t^m`. Sanity samples confirm that a
  non-monomial `t q'(t)` does vanish in `C^*`.
* *Control 7 (specification-to-code check).* Eight pseudo-random
  `P = xG`, `Q` pairs: the identity `J|_{x=0} = G(0,y) Q_y(0,y)` used in
  Step 4 holds symbolically in all eight. This tests the algebra of Step 4,
  not the theorem.

### 5.2 Command

    python3 P-INV-B-fibres-1-mate.py

Full output (24 lines, **not truncated**):

```
sympy 1.14.0

=== POSITIVE CONTROL: P = x (mates exist) ===
  Dx=Dy=2: lam values in general solution: {lam} -> nonzero lam possible: True
  Dx=Dy=3: lam values in general solution: {lam} -> nonzero lam possible: True

=== TARGET: P = x + x^2*y ===
  Dx=Dy= 1: lam values forced to {0} -> nonzero constant Jacobian: IMPOSSIBLE
  Dx=Dy= 2: lam values forced to {0} -> nonzero constant Jacobian: IMPOSSIBLE
  Dx=Dy= 3: lam values forced to {0} -> nonzero constant Jacobian: IMPOSSIBLE
  Dx=Dy= 4: lam values forced to {0} -> nonzero constant Jacobian: IMPOSSIBLE
  Dx=Dy= 5: lam values forced to {0} -> nonzero constant Jacobian: IMPOSSIBLE
  Dx=Dy= 6: lam values forced to {0} -> nonzero constant Jacobian: IMPOSSIBLE
  Dx=Dy= 7: lam values forced to {0} -> nonzero constant Jacobian: IMPOSSIBLE
  Dx=Dy= 8: lam values forced to {0} -> nonzero constant Jacobian: IMPOSSIBLE

=== ASYMMETRIC BOX (higher y-degree) ===
  Dx=4,Dy=8: lam in {0} -> nonzero: IMPOSSIBLE
  Dx=6,Dy=12: lam in {0} -> nonzero: IMPOSSIBLE
  Dx=8,Dy=10: lam in {0} -> nonzero: IMPOSSIBLE

=== MUTATION CONTROL: same solver, solvable right-hand side ===
  J(P,Q) = lam*(1+2xy):  lam in {lam} -> solver does find nonzero lam: True
  witness Q = y  J = 2*x*y + 1
```

**Reading of 5.2 — the task's "check the `A^1` part against every `Q` with
`J(P,Q)` a nonzero constant, or record explicitly that no such `Q` exists".**

Both halves are recorded.

1. **Conditional check (done, unconditional in `Q`).** Control 4 of 5.1 shows
   that *if* any `Q` with `J(x+x^2y, Q) = lam != 0` existed, then restricting
   the Keller equation `(1+2xy)Q_y - x^2 Q_x = lam` to `x=0` gives
   `Q_y(0,y) = lam`, hence `Q(0,y) = lam y + const` and `deg(Q|_{x=0}) = 1`.
   This is Theorem A on a reducible fibre, verified directly without invoking
   AMS (here the component is *already* rectified, so Steps 1–2 are vacuous).

2. **No such `Q` exists.**
   * **EXACT-COMPUTATION (bounded).** The linear solve above shows
     `lam` is forced to `0` for every `Q` in each of the boxes
     `deg_x, deg_y <= D` for `D = 1..8` and in `(4,8)`, `(6,12)`, `(8,10)`.
     This is a *bounded* statement; it is not a proof for all degrees, and is
     labelled as such. Positive control: the identical solver on `P = x`
     returns `lam` free (mates exist, e.g. `Q = y`). Mutation control: the
     identical solver on the same `P` with right-hand side `lam(1+2xy)`
     returns a nonzero `lam` and the explicit witness `Q = y`,
     `J = 2xy+1` — so a "no solution" verdict is not an artefact of the
     solver.
   * **Unbounded argument (imported).** `deg P = 3`, so
     `K = gcd(deg P, deg Q) <= 3 < 16`, and by Heitmann's bound (framework
     section 1 classical list: `K >= 16` for a counterexample) the pair
     `(P,Q)` would have to be an automorphism. But `P = x(1+xy)` is not a
     coordinate: the fibre `{P=0}` is reducible, while every fibre of a
     coordinate is isomorphic to `A^1` and in particular irreducible. Hence
     no `Q` exists. **Status: PROVED-HERE modulo the Heitmann bound**, which
     is imported from the framework's classical list and is *not* verified at
     theorem level in this round.
   * Consequence: control 4 is a *vacuous-premise* control for the Keller
     case, which is why controls 5 and 6 (non-Keller mates, and the `C^*`
     component) were added. Note that this vacuity is structural, not
     accidental: a genuine Keller pair with `mu = 1` has `P` a coordinate, so
     **all** its fibres are irreducible `A^1`s, and no reducible-fibre
     positive control can exist inside the Keller world unless a counter-
     example does. Every reducible-fibre control is therefore necessarily
     non-Keller or hypothetical, and this packet says so rather than
     presenting a non-Keller example as a positive control.

### 5.3 Command

    python3 P-INV-B-fibres-1-vertical.py

Full output (38 lines, **not truncated**):

```
sympy 1.14.0
F = (P,Q) = (x, x*y**2 + y)   J = 2*x*y + 1   constant: False

-- generic fibre cardinality mu --
   F^-1(1,1) = [{x: 1, y: -1/2 + sqrt(5)/2}, {x: 1, y: -sqrt(5)/2 - 1/2}]   (#=2)
   F^-1(2,-3) = [{x: 2, y: -1/4 - sqrt(23)*I/4}, {x: 2, y: -1/4 + sqrt(23)*I/4}]   (#=2)
   F^-1(1/5,7) = [{x: 1/5, y: -5/2 + sqrt(165)/2}, {x: 1/5, y: -sqrt(165)/2 - 5/2}]   (#=2)
   F^-1(-4,2) = [{x: -4, y: 1/8 - sqrt(31)*I/8}, {x: -4, y: 1/8 + sqrt(31)*I/8}]   (#=2)
   => mu = 2

-- fibres over the line u = 0 --
   F^-1(0,0) = [{x: 0, y: 0}]   (#=1)
   F^-1(0,1) = [{x: 0, y: 1}]   (#=1)
   F^-1(0,-2) = [{x: 0, y: -2}]   (#=1)
   F^-1(0,5/3) = [{x: 0, y: 5/3}]   (#=1)
   => |F^-1(t)| = 1 = mu - 1 for every t on {u=0}: the whole line
      lies in the non-properness set S_F.

-- explicit escaping branch over (0,d): the second root of x*y^2+y=d --
   y(eps) = (-sqrt(4*d*eps + 1) - 1)/(2*eps)    -> limit eps->0 : -oo
   y(eps) = (sqrt(4*d*eps + 1) - 1)/(2*eps)    -> limit eps->0 : d
   one root stays finite (y -> d), the other escapes (y ~ -1/eps):
   so for every d there is a sequence going to infinity with
   P -> 0 and Q -> d.  Hence S_F = {u = 0}, a VERTICAL line, and
   P is CONSTANT on this component of S_F.

-- the fibre {P=0} itself --
   {P=0} = {x=0}, parametrised t -> (0,t): irreducible, iso A^1
   Q|_{x=0} = y   deg = 1
   so n = 1 component, all iso A^1, deg(Q|_C) = 1, E_C = 0,
   yet mu = 2 != n.  Theorem B(iii) alternative (2) is realised.

-- CONTRAST: same shape, constant Jacobian --
   F = (x, x**3 + y)  J = 1
   F^-1(0,0) = [{x: 0, y: 0}]   (#=1)
   F^-1(0,5) = [{x: 0, y: 5}]   (#=1)
   F^-1(3,-1) = [{x: 3, y: -28}]   (#=1)
   => mu = 1 = n everywhere, S_F empty.
```

**Reading of 5.3 — the sharpest control in this packet.** It is the *negative*
control for Theorem B(iii)/(iv): it exhibits a quasi-finite, dominant,
non-Keller map for which alternative **(b)** of the dichotomy is actually
realised. `F_2 = (x, xy^2+y)` has `mu = 2` (four sampled generic fibres each
have exactly 2 points), the full vertical line `{u = 0}` lies in `S_F` (every
fibre over it has exactly `1 = mu - 1` point, and the explicit second root
`y = (-sqrt(1+4d eps)-1)/(2 eps) -> -infinity` as `eps -> 0` is the escaping
branch for *every* `d`), and the fibre `{P=0} = {x=0}` is a single `A^1` with
`deg(Q|) = 1` and `E_C = 0`. So `n = 1 != 2 = mu`.

Consequences for the honesty of the packet:

* Theorem B(iii) alternative (b) is **not vacuous by topology**. It cannot be
  excluded by any argument that only looks at the fibre `{P=c}` and its
  Euler characteristic — `F_2` satisfies every such hypothesis.
* Therefore Theorem B(iv) and Corollary C genuinely need a Keller-specific
  input beyond Theorem A, and the one used is CHAU04-T1 ("`u` is nonconstant
  on every component of `S_F`"). On `F_2` that conclusion is **false**
  (`u = 0` on `S_F`), confirming that CHAU04-T1 is a Keller theorem and that
  the packet is not smuggling it in as a triviality.
* The contrast block at the end shows the Keller shear `(x, y+x^3)` with
  `mu = 1 = n` and `S_F` empty, i.e. alternative (a).

### 5.4 Ledger / blocked-inference check (read-only, repeated independently)

    grep -ni "abhyankar|rectif|\bAMS\b|affine-line|affine line" \
        /home/ert/proj/jc2/docs/route-ledger.md

returns lines 108, 212, 1429, 2796, 3892, 3906-3908, 4037, 4365. The only
rectification hits are 3906–3908, where AMS rectifies a whole **irreducible
fibre** under the standing hypothesis "all closed fibres irreducible" plus a
conditional generic lift (node `R30_E_SPECIAL_FINITE_MONODROMY_COORDINATE`).
That is a different statement: it needs the fibre to be the *entire* `A^1` and
a conditional monodromy input; Theorem A needs neither.

    grep -n "blocked_inferences" /home/ert/proj/jc2/docs/proof-graph.yaml   -> 7642
    sed -n '7642,$p' docs/proof-graph.yaml | grep -ni "abhyankar|affine.line|rectif"

returns only lines inside node *descriptions* (694, 723, 876, 1014), none of
them a blocked inference id. The full blocked-inference id list was scanned:
no entry concerns AMS rectification, `A^1` fibre components, or the degree of
`Q` on a fibre component. The nearest relevant entry,
`kaliman_s_irreducible_fibre_reduction_changes_target`, is *respected* here:
Theorem A, A', B and Corollaries C, C' do not use Kaliman; only Corollary D
does, and it is labelled accordingly.

## 6. First unsupported step, literature, novelty

### 6.1 First unsupported step

**In Theorem A: none.** Steps 1, 3, 4, 5 are complete. Step 2 is an import;
the *hypothesis* of the import is verified (closed, reduced, abstractly `A^1`,
characteristic 0), the *statement* of the import is quoted at theorem level
but has **not** been read from primary text in this round (see 6.2). If AMS
is granted, Theorem A is complete.

**In Theorem B: the first step that is not self-contained is (iv)**, i.e. the
exclusion of a vertical component of `S_F`. Parts (i)–(iii) are complete and
self-contained (given (S1)–(S3), which are proved here). Part (iv) rests
entirely on CHAU04-T1. I attempted and did **not** obtain an elementary
Keller-only proof of "`u` is nonconstant on every component of `S_F`". What
was established on the way, and survives as a lemma:

> **Lemma B3 (PROVED-HERE, survives independently of (iv)).** If `{P=c}` is a
> disjoint union of `n` copies of `A^1`, then the closures `Cbar_i` in `Y`
> equal `C_i` (Zariski's main theorem step), `pi^{-1}({u=c})` is finite flat
> of degree `mu` over `{u=c}`, and `mu = n + sum_j e_j f_j` with the sum over
> the missing divisors above `{u=c}`. Hence either `mu = n` and
> `{u=c} cap S_F = empty`, or `{u=c}` is a component of `S_F` carrying missing
> weight exactly `mu - n >= 1`.

A partial elementary attack on (iv) was carried to the point of failure and is
recorded so it is not retried blindly: on a completion `Z` of `A^2` with
boundary divisor `D`, a component `D_k` with `P|_{D_k} = c` (finite) and
`Q|_{D_k}` nonconstant would give, at a generic point of `D_k` with
`P - c = t^a u`, `ord_{D_k}(dP ^ dQ) = a - 1 >= 0`, whereas
`dP ^ dQ = dx ^ dy` forces `ord_{D_k}(dx ^ dy) = a - 1 >= 0`. **This is not a
contradiction**: an explicit blow-up chain (blow up `[0:1:0]`, then a free
point of the first exceptional curve, then a free point of the second) reaches
boundary divisors with `ord(dx ^ dy) = -2, -1, 0`, so `ord >= 0` at a boundary
divisor is possible. The attempt fails exactly there; no repair was found.
Closing that gap elementarily would make Theorem B(iv) and Corollary C
independent of Chau.

**In Corollary C**: the same import chain, plus JEL93-T15 for "components of
`S_F` are polynomial curves", which supplies `h_i^nu iso A^1` so that
"nonconstant `=>` surjective" applies.

### 6.2 Literature check at theorem level

| Source | Used for | Reading status in this round |
|---|---|---|
| Abhyankar–Moh 1975, Crelle **276**, 148–166 (= Suzuki 1974, J. Math. Soc. Japan **26**, 241–257) | Step 2, rectification of a closed embedded `A^1` | **NOT verified at theorem level.** `docs/literature.md` holds only bibliographic records (lines 39 and 220; the Suzuki row says explicitly "Read: bibliographic record only"). No `QUOTED-CHECKED` AMS statement id exists in `docs/literature-statements.yaml`. Flagged **verify at theorem level** before any promotion. |
| Jelonek 1993, Ann. Polon. Math. **58**, 259–266, Theorem 15 | `S_F` empty or a hypersurface; components are polynomial curves | Registry `JEL93-T15`, `read: primary-text`, `status: QUOTED-CHECKED`. I read the registry entry, not the paper, in this round. The clause actually used — "uniruled hypersurface", components rational with `h^nu iso A^1` — is the one recorded there. |
| Chau 2004, Ann. Polon. Math. **84**, 203–210, Theorem 1 | Theorem B(iv), Corollary C: `u` nonconstant on each component of `S_F` | Registry `CHAU04-T1`, `read: primary-text`, `QUOTED-CHECKED`, with an explicit `caveats` field about the `deg = deg_y` frame. Frame handled in section 3. Read from the registry, not the paper, in this round. |
| Kaliman 1993, PAMS **117**, 45–51 | (a) `KAL93-NOMULT`: no critical points, fibre components disjoint, no multiple fibre — reproved here as (S1)/(S2), so *not* an import; (b) `KAL93-T1`: irreducible-fibre reduction, used **only** in Corollary D | `QUOTED-CHECKED` in the registry, with the recorded caveat that the reduction composes with a target automorphism and changes degrees. Corollary D therefore inherits that caveat; Theorem A/A'/B and Corollaries C/C' do not. |
| Friedland 1999, Ann. Polon. Math. **72**, Corollary 5.2 | novelty comparison for Corollary D | `FRIEDLAND99-C52`, `QUOTED-CHECKED`, `novelty: CLASSICAL-IMPORTED`. |
| Chau 2012, Ann. Polon. Math. **105**, 13–19 | novelty comparison | `CHAU12-SAMEGENUS`, `read: publisher-primary-abstract`. |
| Suzuki 1974 / Ha–Le 1984 Euler formula | Corollary D only | `HALE84-FIB` is `status: SECONDARY` in the registry (not read in primary text). Corollary D is therefore doubly conditional. |
| Heitmann `K >= 16` | 5.2, nonexistence of a mate for `x(1+xy)` | Framework classical list; **not** verified at theorem level here. |

### 6.3 Novelty verdict

**"Short, possibly classical."** Explicitly:

* **Corollary D is NOT new.** Under Kaliman's reduction, Friedland 1999
  Cor. 5.2 gives genus `>= 2` for the regular fibre, which implies
  `chi(F_gen) <= 2 - 2.2 - 1 = -3 < 0`, strictly stronger than `chi <= 0`.
  Chau 2012 rules out constant fibre genus. Claiming `lambda_P >= 1` as new
  would be false. Its only value here is that the proof is three lines and
  passes through neither monodromy nor (ESC).
* **Theorem A** is a component-level rigidity statement for an arbitrary,
  possibly reducible fibre. I did **not** find it stated in the registry, and
  the ledger grep (5.4) shows the repository's only AMS use is for a whole
  irreducible fibre under extra hypotheses. But the proof is four elementary
  lines given AMS, and AMS-rectification of an `A^1` in a Jacobian fibre is a
  standard move in this literature (it is how "`P` a coordinate `=>` JC2 for
  the pair" is usually argued). **Novelty status: UNRESOLVED / presumed
  folklore.** It should be treated as a *usable free structural fact*, in the
  same category as KAL93-NOMULT, not as a new theorem. Priority is not
  verified; no novelty claim is made.
* **Theorem B(iii) + Lemma B3** (the exact flat-degree decomposition
  `mu = n + sum_j e_j f_j` over a line whose preimage is a union of `A^1`s)
  is the piece I consider genuinely useful downstream, and it is the piece for
  which I have no literature match either way.

### 6.4 Consumers

* **S04** — may consume Theorem A and Corollary C' as a passport constraint:
  *every escaping puncture of every fibre of a counterexample lies on a
  component with `chi <= 0`*, and every fibre has at least one such component.
  Unconditional (modulo AMS/JEL93/CHAU04). Must **not** consume (C-ESC-*).
* **S08** — may consume Lemma B3 (`mu = n + sum e_j f_j` over a line whose
  preimage splits into `A^1`s) and Theorem A' for the `Q`-side bookkeeping.
  Must carry the CHAU04-T1 frame caveat if it uses part (iv).
* **S02** owns (ESC); until it lands, section 4.2 stays CONJECTURE.

## 7. Files

* packet: `P-INV-B-fibres-1.md` (this file)
* scripts: `P-INV-B-fibres-1-controls.py`, `P-INV-B-fibres-1-mate.py`,
  `P-INV-B-fibres-1-vertical.py`
* logs: `P-INV-B-fibres-1-controls.out`, `P-INV-B-fibres-1-mate.out`,
  `P-INV-B-fibres-1-vertical.out`

No file in `/home/ert/proj/jc2` was created, modified, committed or pushed.
