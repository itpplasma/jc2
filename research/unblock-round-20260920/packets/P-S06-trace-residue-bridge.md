# P-S06 — Trace-residue bridge (K1): proof, escape-value dictionary, verdict

- **Title.** The trace-residue bridge identity K1, the identification of the
  escape values with `S_F ∩ {P=c}`, and the exact position of K1 relative to
  `R17_LIOUVILLE_RESIDUE_INVARIANT` and `R17_RESIDUE_METHOD_BOUNDARY`.
- **Author route.** Executor agent (Opus), bounded unblocking round of
  20 September 2026, idea S06 / repository node `R27_TRACE_RESIDUE_BRIDGE`,
  `docs/unorthodox-ideas.md` entry K1 (lines 229–266).
- **Status.** `PARTIAL`.
  - Theorem 1 (the K1 identity): **PROVED-HERE**, complete proof, for every
    dominant polynomial map, not only Keller.
  - Theorem 2 (escape-value / missing-divisor dictionary): **PROVED-HERE**
    conditional on the classical inputs listed in its hypotheses (Zariski
    open immersion, Jelonek, and the framework's `(E2)` smoothness scope).
  - Theorem 3 (polar-order dictionary) and Corollary 3.3 (degree
    dictionary): **PROVED-HERE** under Theorem 2's hypotheses. Theorem 3
    **independently rederives an already reviewed repository bound**
    (`R30_A3_A1_M1_POLE_BOUND`, `rho_j(z) <= floor(j*max_q(a_q(z)/e_q))`);
    it is a cross-check by a different method, not new mathematics.
  - All control computations: **EXACT-COMPUTATION** (36 identity checks,
    20 principal-part order checks, 36 degree checks, 9 `(ESC)` checks,
    84 Gelfand–Leray residue checks, 6/6 mutations detected; commands and full outputs pasted in §6).
  - Verdict on the repository kill condition: §8. Short form — K1 is **not**
    a formal restatement of `R17_RESIDUE_METHOD_BOUNDARY` (the family of
    functionals is strictly larger and reaches strictly deeper into the
    branch expansion), but every *per-branch vanishing* use of K1 lands in
    exactly that boundary. The only part of K1 outside it is the
    target-side assembly, which is not a residue statement.
- **What is new here.** (i) A self-contained proof of the identity that does
  not assume the Keller condition and states its genericity hypotheses
  explicitly; (ii) the dictionary `escaping puncture ↔ point of
  `pi^{-1}({P=c})` on a missing divisor `E_j``, with `m_gamma = e_j` and
  `A_gamma = ` pole order of `f` along `E_j`, which is what ties K1 to the
  framework passport and to `(ESC)`; (iii) an independent second
  implementation of the checker whose oracle is the *algebra trace* of the
  multiplication operator on `QQ(c,d)[x,y]/(P-c,Q-d)` — it never sees a
  curve, a branch or a parametrization; (iv) the exact statement of how
  `R17_LIOUVILLE_RESIDUE_INVARIANT` sits inside K1: it is the single
  instance `f = x P_x = J(P,R)` of a *Keller-independent* family.
- **What this does NOT claim.** No progress on JC2. No new vanishing
  theorem. No constraint on a hypothetical counterexample that was not
  already available. No computation on the RNS survivor (step 2 of the
  repository's `R27_TRACE_RESIDUE_BRIDGE` strategy is *not* executed here).
  No claim that the identity is new — the repository already carries it at
  `AUTHOR-PROOF` in `research/r27-trace-residue/00-identity-and-crux.md`;
  this packet is an independent proof and an independent checker, and it
  agrees with that packet everywhere the two overlap.

## 1. Notation

`F = (P,Q): A^2 -> A^2` dominant polynomial over `C`; `B = C[x,y]`,
`A = C[P,Q]`, `K = Frac A`, `L = Frac B`, `mu = [L:K]`. For `c in C` write
`F_c = {P = c} subset A^2` for the fibre (a curve), `F_c^nu` for its
normalization and `Fbar_c` for the smooth projective model, i.e. the
disjoint union over the irreducible components `C` of `F_c` of the smooth
projective curve with function field `C(C)`. Places of `Fbar_c` lying over
points of `F_c` are **affine places**; the others are **punctures**. `Q`
restricts to a rational function on each component.

A puncture `gamma` is a **pole branch** if `Q -> inf` there, with
`e_gamma := -ord_gamma(Q) >= 1`; it is an **escaping branch** if
`Q -> b_gamma in C`, with `m_gamma := ord_gamma(Q - b_gamma) >= 1`. For
`f in B` put `A_gamma := -ord_gamma(f)` (positive iff `f` has a pole there).

`Tr(f)(c,d) := sum_{p in F^{-1}(c,d)} f(p)` for `(c,d)` with `mu` distinct
preimages. This is the field trace `Tr_{L/K}(f)` evaluated at `(c,d)`, hence
a rational function of `(c,d)`.

## 2. Theorem 1 (the K1 identity)

> **Theorem 1.** Let `F = (P,Q)` be a dominant polynomial map `A^2 -> A^2`
> and `f in C[x,y]`. There is a finite set `Z subset C` such that for every
> `c notin Z` there is a finite set `Z_c subset C` with: for every
> `d notin Z_c`,
>
> ```text
> Tr(f)(c,d) = - sum_{gamma: Q -> inf}    Res_gamma( f dQ/(Q-d) )
>              - sum_{gamma: Q -> b_gamma} Res_gamma( f dQ/(Q-d) ) ,
> ```
>
> both sums over the punctures of `Fbar_c`. The first sum is a polynomial in
> `d` of degree `<= max_gamma floor(A_gamma/e_gamma)`; the second is a sum of
> principal parts at the points `d = b_gamma`, the one at `b` having order
> `<= max{ floor(A_gamma/m_gamma) : b_gamma = b }`, with
>
> ```text
> - Res_gamma( f dQ/(Q-d) ) = sum_{j>=0} Res_gamma( f (Q-b)^j dQ ) / (d-b)^{j+1}.
> ```

**Proof.**

*Step 0 (genericity).* Let `Z` be the union of: the values `c` for which
`P - c` is not squarefree; the values `c` for which some component of `F_c`
is contracted by `F`; and the finitely many `c` for which `F_c` is not a
curve. Each set is finite. For the first: if `P_y = 0` then `P in C[x]` and
`P - c` is squarefree for all but finitely many `c`; otherwise `P - c` fails
to be squarefree only if `gcd(P-c, P_y) != 1`, and each of the finitely many
irreducible factors of the fixed polynomial `P_y` divides `P - c` for at most
one value of `c`. For the second: a component `C` of `F_c` is contracted iff
`Q|_C` is constant, i.e. `C` is a common component of `P - c` and `Q - d`
for some `d`; the resultant `Res_y(P-c, Q-d)` vanishes identically in `x` for
only finitely many pairs, and each such pair contributes one `c`. Fix
`c notin Z`. Then `Q` is a nonconstant rational function on every component
of `Fbar_c`; let `Z_c` be the (finite) set of its critical values together
with the values `Q(p)` at the finitely many singular points of `F_c` and the
images of the finitely many points where `F_c^nu -> F_c` is not injective.
Fix `d notin Z_c`.

*Step 1 (the affine residues are the fibre values).* Put
`omega := f dQ/(Q-d)`, a meromorphic 1-form on the compact curve `Fbar_c`.
At an affine place `p` with `Q(p) != d`, `omega` is regular: `f` and `dQ`
are regular at `p` (pullbacks of regular objects under `F_c^nu -> A^2`) and
`Q - d` is a unit. At an affine place `p` with `Q(p) = d`, `d notin Z_c`
gives `ord_p(Q - d) = 1`, so `u := Q - d` is a uniformizer and
`omega = f du/u` with `f` regular; hence `Res_p(omega) = f(p)`.
Because `d notin Z_c`, the affine places with `Q = d` are in bijection with
the points of `F^{-1}(c,d)` and each such point is a smooth point of `F_c`
with one preimage in `F_c^nu`. Therefore

```text
sum_{affine places} Res(omega) = sum_{p in F^{-1}(c,d)} f(p) = Tr(f)(c,d).
```

*Step 2 (residue theorem).* On each compact component of `Fbar_c` the sum of
the residues of a meromorphic 1-form is `0`. Summing over components and
using Step 1 gives the displayed identity, the remaining places being
exactly the punctures.

*Step 3 (shape at a pole branch).* Let `t` be a uniformizer at a pole branch
`gamma`, `e = e_gamma`. For `|d|` in the region of formal convergence,
`1/(Q-d) = sum_{k>=0} d^k Q^{-k-1}`, a `t`-adically convergent series since
`ord_t(Q^{-k-1} dQ) = (k+1)e - e - 1 = ke - 1 -> inf`. Hence

```text
dQ/(Q-d) = dlog Q - sum_{k>=1} (d^k/k) d(Q^{-k}),
Res_gamma(f dQ/(Q-d)) = Res_gamma(f dlog Q) - sum_{k>=1}(d^k/k) Res_gamma(f d(Q^{-k})).
```

The `k`-th term vanishes as soon as `ord_t(f d(Q^{-k})) >= 0`, i.e.
`-A_gamma + ke - 1 >= 0`, so only `k <= A_gamma/e` contribute: a polynomial
in `d` of degree `<= floor(A_gamma/e_gamma)`. Both sides are rational in `d`,
so the identity of formal expansions is an identity of rational functions.

*Step 4 (shape at an escaping branch).* With `b = b_gamma`, `m = m_gamma`
and `d != b`,
`1/(Q-d) = -sum_{j>=0}(Q-b)^j/(d-b)^{j+1}`, convergent `t`-adically since
`ord_t((Q-b)^j dQ) = jm + m - 1 -> inf`. Hence

```text
-Res_gamma(f dQ/(Q-d)) = sum_{j>=0} Res_gamma(f (Q-b)^j dQ)/(d-b)^{j+1},
```

and the `j`-th term vanishes once `-A_gamma + jm + m - 1 >= 0`, i.e. once
`j > A_gamma/m - 1`; so the principal part has order
`<= floor(A_gamma/m_gamma)`. **QED**

**Remark 2.1 (no Keller input).** Nothing in the proof used `J(P,Q) = 1`.
The identity holds for `(xy, x)` and `(xy, y^N)` exactly as for a Keller
pair; §6 verifies this. A closer built on Theorem 1 alone therefore cannot
work, and this is the same warning as in
`research/r27-trace-residue/00-identity-and-crux.md` §3.

**Remark 2.2 (what the common-power control does).** `P = H^3, Q = H^5` has
`J = 0`, so `F` is not dominant, `mu` is undefined and `F^{-1}(c,d)` is
empty for generic `(c,d)`: it is **not** a control for this identity. The
task list inherited this control from K1's text; it is retired here for the
same reason packet 00 retired it. The Kummer *rational* pair
`P = C^r, Q = C^s + Z/(rC^{r-1})` is likewise not a control for Theorem 1 as
stated, because `f in C[x,y]` and `Q` regular on `A^2` are both used in
Step 1 (`Q` with finite poles adds affine places where `omega` has poles the
identity does not list).

## 3. Theorem 2 — escape values are `S_F` on the line, punctures are `E_j`-points

Recall the framework's objects: `Cbar` = integral closure of `A` in `L`,
`Y = Spec Cbar`, `pi: Y -> T = A^2` finite of degree `mu`; for a Keller pair
Zariski's theorem makes `Spec B = A^2 -> Y` an **open immersion** with
complement the missing divisors `E_1,...,E_s`, `h_j := pi(E_j)`,
`S_F = union_i h_i`, ramification `e_j` and residue degree `f_j` along `E_j`.

> **Theorem 2.** Let `F` be Keller and not an automorphism, so `S_F != empty`.
> Fix `c` generic (outside the finite set `Z` of Theorem 1, outside the
> finitely many `c` for which `{P=c}` is a component of `S_F`, and outside
> the finitely many `c` for which the line `{P=c}` passes through a singular
> point of `S_F` or is tangent to some `h_i`). Put
> `tilde F_c := pi^{-1}({P=c}) subset Y`. Then
>
> 1. `tilde F_c` is a curve, finite over the line `{P=c} ~ A^1_d`, and
>    `tilde F_c ∩ Spec B = F_c`;
> 2. the places of `Fbar_c` are: the points of `F_c` (affine places), the
>    points of `tilde F_c ∩ (union_j E_j)` (**escaping branches**), and the
>    places over `d = inf` (**pole branches**);
> 3. for an escaping branch `gamma` sitting at a point `y in E_j`, the escape
>    value is `b_gamma = Q(pi(y))`, and `pi(y) in h_j ∩ {P=c}`. Conversely
>    every point of `S_F ∩ {P=c}` arises this way. Hence
>
>    ```text
>    { b_gamma : gamma escaping } = { d : (c,d) in S_F } ,
>    ```
>
>    a finite set of cardinality `sum_i nu_i(c)`, `nu_i(c) = #(h_i ∩ {P=c})`,
>    which for generic `c` equals `sum_i deg_P(h_i) = r sum_i m'_i` by Chau.
> 4. Assume in addition (the framework's `(E2)` scope) that `Y` is smooth
>    along `E_j` and `E_j` is smooth. Then at each of the `f_j` points
>    `y in E_j` over a generic `q in h_i ∩ {P=c}`, `tilde F_c` is smooth and
>    transversal to `E_j`, so there is exactly one place `gamma` there and
>
>    ```text
>    m_gamma = e_j ,      A_gamma = a_j(f) := - ord_{E_j}(f) .
>    ```
>
>    Consequently `sum_{gamma over q} m_gamma = sum_{j: h_j = h_i} e_j f_j = m_i`,
>    which is exactly the framework's local `(ESC)` computation, and
>    `E(c) = sum_i m_i nu_i(c)`.

**Proof.**

(1) `pi` is finite, so `pi^{-1}` of the affine line `{P=c}` is a curve, finite
over it; `tilde F_c ∩ Spec B = pi^{-1}({P=c}) ∩ Spec B = F_c` because
`Spec B -> Y -> T` is `F`.

(2) A place of `Fbar_c` is a valuation of the function field of `tilde F_c`
(the normalization of `tilde F_c` and of `F_c` agree since they agree on a
dense open, `F_c` being dense in `tilde F_c`). Since `tilde F_c -> {P=c}` is
finite, a place either lies over an affine point of `{P=c}` — then `Q` is
finite and the place lies on the *affine* curve `tilde F_c`, so it is a point
of `tilde F_c`, either in `F_c` or in the complement `union_j E_j` — or lies
over `d = inf`, i.e. `Q -> inf`. (`tilde F_c` is affine and finite over a
smooth affine curve, hence its normalization has no other places over the
affine part.)

(3) `Q in A subset Cbar` is a regular function on `Y`, so at `y in E_j` the
value of `Q` on the fibre branch is `Q(pi(y))`, finite; and
`pi(y) in pi(E_j) = h_j` and `P(pi(y)) = c`, so `pi(y) in h_j ∩ {P=c}`.
Conversely, `pi|_{E_j}: E_j -> h_j` is a finite surjection (`E_j` is closed
in `Y`, `pi` is finite, `pi(E_j) = h_j` by definition), so each
`q in h_j ∩ {P=c}` has a preimage `y in E_j`, and `y in pi^{-1}({P=c})
 = tilde F_c`; that `y` is an escaping branch with `b = Q(q)`. Since `Q` is
injective on the line `{P=c}` (it is the coordinate `d`), the set of escape
values is the set of `d` with `(c,d) in S_F`. The count is Chau's
`deg_P(h_i) = m'_i r` for generic `c`, quoted from `[CHAU04-T1]` at the
framework's statement level.

(4) Local coordinates `(u,v)` on `T` at a generic `q in h_i`, `u = P - c`,
`v` a local equation of `h_i`; the line is `{u=0}` and, `c` being generic, is
transversal to `h_i` at `q`. Let `z` be a local equation of `E_j` at
`y in E_j ∩ pi^{-1}(q)`, `w` a coordinate along `E_j` (available by the
smoothness hypothesis). By definition of the ramification index,
`pi^*v = z^{e_j} · (unit)`. The function `pi^*u` does not vanish identically
on `E_j` (else `h_i subset {P=c}`, excluded), and for generic `q` the finite
map `pi|_{E_j}: E_j -> h_i` is unramified over `q` while `u|_{h_i}` is a
uniformizer at `q`; hence `pi^*u = w·(unit) + (terms in z)` vanishes to order
`1` at `y` transversally to `E_j`. So `tilde F_c = {pi^*u = 0}` is smooth at
`y` and meets `E_j` transversally, and `z` restricts to a uniformizer of
`tilde F_c` at `y`. Writing `Q - b = alpha u + beta v + ...` on `T` near `q`,
with `beta != 0` because `Q|_{h_i}` is nonconstant (Chau: `deg_Q h_i = m'_i s
 > 0`) and `q` is not a critical point of `Q|_{h_i}`, restriction to
`tilde F_c` kills the `u` term and gives
`ord_gamma(Q-b) = ord_gamma(pi^*v) = e_j`. For `f in B`, `f` is regular on
`Y ∖ union E_j`, so near a generic point of `E_j` it is
`z^{-a_j(f)}·(unit)`; restricting to the transversal curve gives
`ord_gamma(f) = -a_j(f)`. Summation over the `f_j` points of `E_j` over `q`
and over `j` with `h_j = h_i` gives `m_i`. **QED**

**Remark 3.1 (which hypotheses are load-bearing).** Parts (1)–(3) use only
that `Spec B -> Y` is an open immersion with divisorial complement, i.e. the
Keller hypothesis through Zariski. Part (4) uses the framework's `(E2)`
smoothness scope; without it, one gets `g = gcd(e_j, I)` places over `q` with
`m_gamma = e_j/g` each, total `e_j`, exactly the framework's `(ESC)` local
model `z^{e_j} = s^I`. The *sum* `sum_{gamma over q} m_gamma = m_i` survives
in that generality; the statement `m_gamma = e_j` does not.

**Remark 3.2 (non-Keller controls).** For the non-Keller controls of §6 the
`Y`-picture is different (`Spec B -> Y` need not be an open immersion), but
the conclusion `{b_gamma} = S_F ∩ {P=c}` is verified directly: for
`(xy,x)`, `(xy,y^2)`, `(xy,y^3)`, `(xy^2,y)` one has `S_F = {d=0}` and the
computed escape value is `b=0`; for `(xy, x+(xy)^2)` (the previous map
composed with the target automorphism `(u,v) -> (u, v+u^2)`) one has
`S_F = {d = c^2}` and the computed escape value is `b = c^2`, a *nonconstant*
algebraic function of `c` tracing out the component. See the pasted output
in §6.1, rows `PARA`.

**Remark 3.3 (a vertical component of `S_F` is invisible).** For
`(x, xy^2+y)` the non-properness set is the line `{P=0}`, a level curve of
`P`; a generic line `{P=c}` misses it, and indeed no escaping branch appears
in any generic fibre. Theorem 2's genericity hypothesis "`{P=c}` is not a
component of `S_F`" is therefore not cosmetic. For a Keller pair Chau
excludes this case (`deg_P h_i = m'_i r >= 1`), but no general dominant map
does.

## 4. Theorem 3 — the polar dictionary, and the degree dictionary

Combining Theorems 1 and 2:

> **Theorem 3 (polar order along `h_i`).** Under the hypotheses of
> Theorem 2(4), for `f in B` and generic `c`, the rational function
> `d |-> Tr(f)(c,d)` has, at each `b = Q(q)` with `q in h_i ∩ {P=c}`, a pole
> of order at most
>
> ```text
> rho_i(f) := max{ floor( a_j(f) / e_j ) : j with h_j = h_i } ,
> a_j(f) = -ord_{E_j}(f) ,
> ```
>
> with principal part
>
> ```text
> sum_{y in E_j ∩ pi^{-1}(q), j over i} sum_{k>=0}
>       Res_y( f (Q-b)^k dQ ) / (d-b)^{k+1} ,
> ```
> each residue being a finite `C`-linear functional of the Laurent expansion
> of `f` at `y` in the uniformizer `z` of `tilde F_c`, of depth
> `a_j(f) + (k+1)e_j`. Equivalently `ord_{h_i}(Tr f) >= -rho_i(f)`.

> **Corollary 3.1 (`Tr(Cbar) subset A`, with a rate).** If `a_j(f) <= 0` for
> every `j`, i.e. `f in Cbar`, then `rho_i(f) <= 0` and `Tr(f)` has no pole
> on `S_F`; since `Tr(f)` is regular off `S_F` and `T = A^2` is normal,
> `Tr(f) in C[P,Q]`. This recovers the classical `Tr(Cbar) subset A`.

> **Corollary 3.2 (denominator degree).** In lowest terms,
> `Tr(f) = N/ prod_i H_i^{rho_i'}` with `H_i` the defining polynomial of
> `h_i`, `rho_i' <= rho_i(f)`. Since `deg_d H_i = deg_P(h_i) = m'_i r`
> (Chau), the `d`-degree of the denominator is
> `sum_i rho_i' m'_i r <= r sum_i m'_i rho_i(f)`.

> **Corollary 3.3 (degree dictionary for the polynomial part).** The
> polynomial part of `Tr(f)(c,·)` has `d`-degree at most
> `max{ floor(A_gamma/e_gamma) : gamma a pole branch }`. For a Keller pair,
> `sum_{pole branches} e_gamma = mu - E(c) = chi(F_c)` by `(FIB)`/`(ESC)`.

**Proof.** Theorem 1 gives the orders; Theorem 2(4) evaluates
`m_gamma = e_j`, `A_gamma = a_j(f)` and lists the punctures over `q`. The
depth statement is read off Step 4 of Theorem 1: the `k`-th term needs the
coefficients of `f` down to `t`-order `-a_j + (k+1)e_j - 1`. Corollary 3.1 is
the case `rho_i <= 0` plus normality of `C[P,Q]`. Corollary 3.2 is the
standard fact that a generic line meets `h_i` in `deg_P(h_i)` points counted
with multiplicity. Corollary 3.3 is Step 3. **QED**

**Priority note (important).** Theorem 3's bound is, in the repository's
notation with `f = z^j`, `rho_j(z) <= floor( j · max_q ( a_q(z)/e_q ) )`,
which is precisely the reviewed statement of
`R30_A3_A1_M1_POLE_BOUND` (status `INDEPENDENT-PASS-WITH-SCOPE`,
`docs/proof-graph.yaml`). **Theorem 3 is therefore an independent
rederivation of an existing reviewed bound by a different route** (residue
calculus on the fibre rather than codifferent/valuative algebra at a target
DVR). The agreement of the two derivations is a genuine cross-check; the
statement is not new, and this packet does not claim it as new. What the
residue route adds is the explicit principal-part *formula* (not only the
order) and the explicit Laurent depth `a_j + (k+1)e_j`.

## 5. Lemma 4 — where the Keller hypothesis enters, and the exact `R17` link

Let `eta_P := dy/P_x = -dx/P_y` be the Gelfand–Leray form on `{P=c}` (the
ledger's `eta_P`, `docs/route-ledger.md` line 981): the unique 1-form with
`dP ∧ eta_P = dx ∧ dy`.

> **Lemma 4.** Let `P in C[x,y]` be arbitrary and `c` generic.
> (a) For every `g in C[x,y]`, the restriction of `dg` to `{P=c}` equals
> `J(P,g)·eta_P`. Consequently `Res_gamma( J(P,g) eta_P ) = 0` at **every**
> place `gamma` of `Fbar_c`, for every `g`. No Keller hypothesis.
> (b) `dQ` restricted to `{P=c}` equals `J(P,Q)·eta_P`. Hence for a Keller
> pair, and only then in general, `dQ|_{P=c} = eta_P`.
> (c) For a Keller pair, `Q dP + x dy` is closed (`d(Q dP + x dy) =
> (1 - J(P,Q)) dx ∧ dy = 0`), so `Q dP + x dy = dR` with `R in C[x,y]`, and
> `J(P,R) = P_x(Q P_y + x) - P_y·Q P_x = x P_x`. Combining with (a),(b):
>
> ```text
> Res_gamma( x dy ) = Res_gamma( x P_x dQ ) = Res_gamma( J(P,R) eta_P ) = 0 ,
> ```
>
> which is `R17_LIOUVILLE_RESIDUE_INVARIANT`. So **`R17` is the single
> instance `g = R` of the Keller-independent family (a), read through (b).**

**Proof.** On `{P=c}`, `P_x dx + P_y dy = 0`; substituting into
`dg = g_x dx + g_y dy` gives `dg| = (g_y P_x - g_x P_y) dy/P_x =
J(P,g)·eta_P` (and `= -J(P,g) dx/P_y` where `P_y != 0`). A restricted exact
form has zero residue at every place. (b) is (a) with `g = Q`. (c) is the
displayed computation; `R` exists as a polynomial because a closed
polynomial 1-form on `A^2` is exact with polynomial potential. **QED**

**Corollary 5.1 (the content of the residue functional).** For each place
`gamma`, `h |-> Res_gamma(h·eta_P)` is a `C`-linear functional on the
regular functions of the fibre which **annihilates the image of the
derivation `X_P = J(P,·)`**. Its nonvanishing on a given `h` therefore
certifies `h notin X_P(C[x,y])`. §6.3, block M6b, exhibits this: for
`P = xy` (control `G2`) one has `x P_x = xy|_{fibre} = c != 0` and
`Res_0(x P_x eta_P) = c != 0`, so `x P_x notin J(P, C[x,y])` there. For a
Keller pair `x P_x = J(P,R)` **is** in the image — this is the entire
Keller content of `R17`.

**Corollary 5.2 (K1's coefficients are `eta_P`-residues).** For a Keller
pair, the principal-part coefficients of Theorem 3 are
`Res_gamma( f (Q-b)^k eta_P )`. They vanish for the *reason* of Lemma 4(a)
exactly when `f (Q-b)^k` lies in `X_P(O(F_c))`. Since `b = b_gamma(c)` is
not a polynomial in `(x,y)`, the relevant module is `O(F_c)`, not `C[x,y]`;
`f (Q-b)^k` is a `C[c]`-combination of `f Q^l`, `l <= k`, so the coefficients
are `C`-combinations of `Res_gamma( f Q^l eta_P )` with polynomial arguments.
**The whole K1 principal-part system is thus carried by the single family of
scalars `R_gamma(f,l) := Res_gamma( f Q^l eta_P )`, `f in C[x,y]`, `l >= 0`,
which contains `R17` as `R_gamma(x P_x, 0)`.**

## 6. Exact computations

Environment: `python3 --version` -> `Python 3.14.7`;
`python3 -c "import sympy; print(sympy.__version__)"` -> `1.14.0`.
Working directory for all commands below:
`/tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock`.

Files:

| file | role |
|---|---|
| `P-S06-trace-residue-bridge-lib.py` | the two oracles |
| `P-S06-trace-residue-bridge-check.py` | identity + principal-part order |
| `P-S06-trace-residue-bridge-r17.py` | Lemma 4, `(K)`, `R17`, `R17`-link |
| `P-S06-trace-residue-bridge-mutations.py` | mutation / negative controls |
| `P-S06-trace-residue-bridge-degrees.py` | degree dictionary + `(ESC)` |

**The two oracles are independent.** *Oracle A* computes `Tr(f)` as the trace
of the multiplication operator by `f` on the finite `QQ(c,d)`-algebra
`QQ(c,d)[x,y]/(P-c, Q-d)`, from a lex Groebner basis and the standard
monomial basis. It never constructs a curve, a puncture, a branch or a
parametrization, and it is exactly the algebraic definition of
`Tr_{L/K}` specialized at `(c,d)` (étale for generic `(c,d)`, so the algebra
trace equals the sum over the `mu` points). *Oracle B* is the right-hand side
of Theorem 1, computed from a supplied birational parametrization of each
fibre component, by Laurent expansion at each puncture. Oracle B asserts
`P(X(t),Y(t)) = c` identically before using a parametrization; a wrong
parametrization aborts (mutation M3).

Controls (name, `P`, `Q`, fibre parametrization of `{P=c}`, Keller):
`ID (x, y)`; `SHEAR3 (x, y+x^3)`; `AUT2 (x+(y+x^3)^2, y+x^3)` (a genuine
degree-9 automorphism, fibre parametrized by `x = c-t^2,
y = t-(c-t^2)^3`) — these three Keller; `N1 (xy, x)`;
`PARA (xy, x+(xy)^2)`; `F2 (x, xy^2+y)`; `G2 (xy, y^2)`; `G3 (xy, y^3)`;
`XY2 (xy^2, y)` — these six non-Keller.

### 6.1 Identity and principal-part order

```text
$ python3 P-S06-trace-residue-bridge-check.py
```

Output is 132 lines; **truncated** here to the 9 control headers, the four
escaping-branch controls in full, and the final tally. The full run is
reproducible with the command above.

```text
==================================================================
ID :  P = x ,  Q = y ,  Keller = True
  f = 1      mu = 1  Tr_A = 1                      Tr_B = 1                      OK
      puncture t=oo   pole branch  e=1  A=0  res=-1
  f = x      mu = 1  Tr_A = c                      Tr_B = c                      OK
      puncture t=oo   pole branch  e=1  A=0  res=-c
  f = y      mu = 1  Tr_A = d                      Tr_B = d                      OK
      puncture t=oo   pole branch  e=1  A=1  res=-d
  f = x*y    mu = 1  Tr_A = c*d                    Tr_B = c*d                    OK
      puncture t=oo   pole branch  e=1  A=1  res=-c*d
   [... SHEAR3 and AUT2 blocks (lines 11-30): 4 f each, all OK, no escaping branch ...]
==================================================================
N1 :  P = x*y ,  Q = x ,  Keller = False
  f = 1      mu = 1  Tr_A = 1                      Tr_B = 1                      OK
      puncture t=0    ESCAPE b=0  m=1  A=0  res=0
      puncture t=oo   pole branch  e=1  A=0  res=-1
      pole of Tr(f) at d=0 : actual 0 <= predicted 0  OK
  f = y      mu = 1  Tr_A = c/d                    Tr_B = c/d                    OK
      puncture t=0    ESCAPE b=0  m=1  A=1  res=-c/d
      puncture t=oo   pole branch  e=1  A=-1  res=0
      pole of Tr(f) at d=0 : actual 1 <= predicted 1  OK
  f = x      mu = 1  Tr_A = d                      Tr_B = d                      OK
      puncture t=0    ESCAPE b=0  m=1  A=-1  res=0
      puncture t=oo   pole branch  e=1  A=1  res=-d
      pole of Tr(f) at d=0 : actual 0 <= predicted 0  OK
  f = x*y    mu = 1  Tr_A = c                      Tr_B = c                      OK
      puncture t=0    ESCAPE b=0  m=1  A=0  res=0
      puncture t=oo   pole branch  e=1  A=0  res=-c
      pole of Tr(f) at d=0 : actual 0 <= predicted 0  OK
  f = y**2   mu = 1  Tr_A = c**2/d**2              Tr_B = c**2/d**2              OK
      puncture t=0    ESCAPE b=0  m=1  A=2  res=-c**2/d**2
      puncture t=oo   pole branch  e=1  A=-2  res=0
      pole of Tr(f) at d=0 : actual 2 <= predicted 2  OK
==================================================================
PARA :  P = x*y ,  Q = x**2*y**2 + x ,  Keller = False
  f = 1      mu = 1  Tr_A = 1                      Tr_B = 1                      OK
      puncture t=0    ESCAPE b=c**2  m=1  A=0  res=0
      puncture t=oo   pole branch  e=1  A=0  res=-1
      pole of Tr(f) at d=c**2 : actual 0 <= predicted 0  OK
  f = y      mu = 1  Tr_A = -c/(c**2 - d)          Tr_B = -c/(c**2 - d)          OK
      puncture t=0    ESCAPE b=c**2  m=1  A=1  res=c/(c**2 - d)
      puncture t=oo   pole branch  e=1  A=-1  res=0
      pole of Tr(f) at d=c**2 : actual 1 <= predicted 1  OK
  f = x*y    mu = 1  Tr_A = c                      Tr_B = c                      OK
      puncture t=0    ESCAPE b=c**2  m=1  A=0  res=0
      puncture t=oo   pole branch  e=1  A=0  res=-c
      pole of Tr(f) at d=c**2 : actual 0 <= predicted 0  OK
  f = y**2   mu = 1  Tr_A = c**2/(c**4 - 2*c**2*d + d**2) Tr_B = c**2/(c**4 - 2*c**2*d + d**2) OK
      puncture t=0    ESCAPE b=c**2  m=1  A=2  res=-c**2/(c**2 - d)**2
      puncture t=oo   pole branch  e=1  A=-2  res=0
      pole of Tr(f) at d=c**2 : actual 2 <= predicted 2  OK
   [... F2 block (lines 71-81): 4 f, all OK, no escaping branch ...]
==================================================================
G2 :  P = x*y ,  Q = y**2 ,  Keller = False
  f = 1      mu = 2  Tr_A = 2                      Tr_B = 2                      OK
      puncture t=0    ESCAPE b=0  m=2  A=0  res=0
      puncture t=oo   pole branch  e=2  A=0  res=-2
      pole of Tr(f) at d=0 : actual 0 <= predicted 0  OK
  f = x**2   mu = 2  Tr_A = 2*c**2/d               Tr_B = 2*c**2/d               OK
      puncture t=0    ESCAPE b=0  m=2  A=2  res=-2*c**2/d
      puncture t=oo   pole branch  e=2  A=-2  res=0
      pole of Tr(f) at d=0 : actual 1 <= predicted 1  OK
  f = x**3   mu = 2  Tr_A = 0                      Tr_B = 0                      OK
      puncture t=0    ESCAPE b=0  m=2  A=3  res=0
      puncture t=oo   pole branch  e=2  A=-3  res=0
      pole of Tr(f) at d=0 : actual 0 <= predicted 1  OK
  f = x**4   mu = 2  Tr_A = 2*c**4/d**2            Tr_B = 2*c**4/d**2            OK
      puncture t=0    ESCAPE b=0  m=2  A=4  res=-2*c**4/d**2
      puncture t=oo   pole branch  e=2  A=-4  res=0
      pole of Tr(f) at d=0 : actual 2 <= predicted 2  OK
   [... G3 and XY2 blocks (lines 99-130): 3+4 f, all OK, all bounds OK ...]
==================================================================
TOTAL FAILURES: 0
```

**Reading of 6.1.** 36 identity checks (9 maps, 3–5 polynomials `f` each),
**0 failures**; 20 principal-part order checks (one per `f` per escape
value, on the five controls that have an escaping branch), **0 bound
violations**. The
`PARA` rows are the direct verification of Theorem 2(3) with a *nonconstant*
escape value: `b_gamma(c) = c^2`, and `Tr(y) = -c/(c^2-d)` has its pole
exactly on `S_F = {d = c^2}`. The `G2`/`G3`/`XY2` rows exercise
`m_gamma > 1` and principal parts of order 2 and 4.

### 6.2 Lemma 4, `(K)` and the `R17` link

```text
$ python3 P-S06-trace-residue-bridge-r17.py
```

```text
### (L4) Res_gamma(J(P,g)*omega_GL) = 0, every P, every g, every puncture
  ID      6 residues, 0 nonzero  OK
  SHEAR3  6 residues, 0 nonzero  OK
  AUT2    6 residues, 0 nonzero  OK
  N1      12 residues, 0 nonzero  OK
  PARA    12 residues, 0 nonzero  OK
  F2      6 residues, 0 nonzero  OK
  G2      12 residues, 0 nonzero  OK
  G3      12 residues, 0 nonzero  OK
  XY2     12 residues, 0 nonzero  OK

### (K) Keller: dQ|fibre == omega_GL ;  non-Keller: dQ|fibre == J*omega_GL
  ID      J(P,Q) = 1            dQ==J*omega_GL: True   dQ==omega_GL: True
  SHEAR3  J(P,Q) = 1            dQ==J*omega_GL: True   dQ==omega_GL: True
  AUT2    J(P,Q) = 1            dQ==J*omega_GL: True   dQ==omega_GL: True
  N1      J(P,Q) = -x           dQ==J*omega_GL: True   dQ==omega_GL: False
  PARA    J(P,Q) = -x           dQ==J*omega_GL: True   dQ==omega_GL: False
  F2      J(P,Q) = 2*x*y + 1    dQ==J*omega_GL: True   dQ==omega_GL: False
  G2      J(P,Q) = 2*y**2       dQ==J*omega_GL: True   dQ==omega_GL: False
  G3      J(P,Q) = 3*y**3       dQ==J*omega_GL: True   dQ==omega_GL: False
  XY2     J(P,Q) = y**2         dQ==J*omega_GL: True   dQ==omega_GL: False

### (R17) Res_gamma(x dy) at every puncture; Keller => 0 (negative control below)
  ID      Keller=True  residues [('oo', 0)] -> OK (Keller, all zero)
  SHEAR3  Keller=True  residues [('oo', 0)] -> OK (Keller, all zero)
  AUT2    Keller=True  residues [('oo', 0)] -> OK (Keller, all zero)
  N1      Keller=False residues [('0', -c), ('oo', c)] -> negative control: nonzero
  PARA    Keller=False residues [('0', -c), ('oo', c)] -> negative control: nonzero
  F2      Keller=False residues [('oo', 0)] -> non-Keller but happens to vanish
  G2      Keller=False residues [('0', c), ('oo', -c)] -> negative control: nonzero
  G3      Keller=False residues [('0', c), ('oo', -c)] -> negative control: nonzero
  XY2     Keller=False residues [('0', 0), ('oo', 0)] -> non-Keller but happens to vanish

### (R17 link) R with dR = Q dP + x dy, and J(P,R) == x*P_x  (Keller only)
  ID      closed=True  R=x*y  J(P,R)-x*P_x=0  OK
  SHEAR3  closed=True  R=x*(x**3/4 + y)  J(P,R)-x*P_x=0  OK
  AUT2    closed=True  R=2*x**9/3 + 2*x**6*y + x**4/4 + 2*x**3*y**2 + x*y + 2*y**3/3  J(P,R)-x*P_x=0  OK

TOTAL FAILURES: 0
```

**Reading of 6.2.** (i) 84 residues of `J(P,g)·eta_P` over 9 maps and 6
polynomials `g`, all zero, and the identity `d(g|_{fibre}) = J(P,g)·eta_P`
verified symbolically in each case: Lemma 4(a) confirmed, including on the
non-Keller maps. (ii) `dQ| = J(P,Q)·eta_P` holds in all 9 cases and
`dQ| = eta_P` holds exactly in the three Keller cases: Lemma 4(b) confirmed,
with the non-Keller rows as the negative control. (iii) `Res(x dy) = 0` on
the three Keller controls and **nonzero** (`±c`) on `N1`, `PARA`, `G2`,
`G3`: the negative control shows the Keller hypothesis is doing work in
`R17`. `F2` and `XY2` vanish accidentally (their fibre forms are exact for
unrelated reasons); that is recorded, not hidden. (iv) `R = xy`,
`x(x^3/4+y)`, and the degree-9 potential for `AUT2`, each satisfying
`J(P,R) - x P_x = 0`: Lemma 4(c) confirmed.

### 6.3 Mutation and negative controls

```text
$ python3 P-S06-trace-residue-bridge-mutations.py
```

```text
baseline G2 f=x^4 : Tr_A = 2*c**4/d**2  Tr_B = 2*c**4/d**2  agree = True
M1 drop escaping puncture      : Tr_B' = 0  -> mismatch: True
M2 f -> f+x^2 on residue side  : Tr_B' = (2*c**4 + 2*c**2*d)/d**2  -> mismatch: True
M3 wrong parametrisation       : AssertionError(parametrization not on the fibre) -> detected
M4 principal-part order        : A=4 m_true=2 floor=2 actual=2 ; fake m=3 floor=1 -> bound violated: True
M5 form f dQ/(Q-d)^2           : -sum Res = -4*c**4/d**3  -> mismatch: True
M6a AUT2 (Keller, fibre = A^1 with polynomial param): Res_oo(g dy)
      g = x     Res = 0   (vacuous: polynomial form on A^1)
      g = x**2  Res = 0   (vacuous: polynomial form on A^1)
      g = x**3  Res = 0   (vacuous: polynomial form on A^1)
      g = y     Res = 0   (vacuous: polynomial form on A^1)
      g = x*y   Res = 0   (vacuous: polynomial form on A^1)
M6b G2 (non-Keller): f = x*P_x = c, omega_GL = 1/t dt, Res_0 = c
      => x*P_x is NOT in J(P, C[x,y]) for P = xy; for a Keller pair it IS
         (g = R, dR = Q dP + x dy).  So (L4)+(K) is a real constraint.

MUTATIONS DETECTED: 6 of 6
```

**Reading of 6.3.** All six mutations are detected. Two are worth recording
explicitly. *M2 first version failed*: replacing `f = x^4` by `f + x` did
**not** change the trace, because `Tr(x) = 0` on `G2` (the two fibre points
`y = ±sqrt(d)` give `c/y` with opposite signs). That is a true fact about the
control, not a checker defect; the mutation was re-specified as `f + x^2`
(`Tr(x^2) = 2c^2/d != 0`) and is then detected. *M6a* records that on all
three Keller controls the fibre is `A^1` with a **polynomial**
parametrization, so every residue of every polynomial form vanishes for
trivial reasons and the `R17` test is vacuous there. This is a hard
limitation of the available Keller controls: a Keller pair with an escaping
branch would be a counterexample to JC2, so **no positive test of K1's
escaping-branch half on a Keller pair exists or can exist**. M6b supplies
the substitute: on the non-Keller `G2` the same functional
`h |-> Res(h eta_P)` is nonzero on `h = x P_x`, so Lemma 4/Corollary 5.1 is
a non-vacuous constraint.

### 6.4 Degree dictionary and the `(ESC)` identity

```text
$ python3 P-S06-trace-residue-bridge-degrees.py
```

```text
  ID      f=1      Tr=1                            deg_d(poly part)=0  <= max floor(A/e)=0  OK
  ID      f=x      Tr=c                            deg_d(poly part)=0  <= max floor(A/e)=0  OK
  ID      f=y      Tr=d                            deg_d(poly part)=1  <= max floor(A/e)=1  OK
  ID      f=x*y    Tr=c*d                          deg_d(poly part)=1  <= max floor(A/e)=1  OK
  ID      (ESC): mu=1  chi(fibre)=1  E(c)=0  mu-chi-E=0  holds
  SHEAR3  f=1      Tr=1                            deg_d(poly part)=0  <= max floor(A/e)=0  OK
  SHEAR3  f=x      Tr=c                            deg_d(poly part)=0  <= max floor(A/e)=0  OK
  SHEAR3  f=y      Tr=-c**3 + d                    deg_d(poly part)=1  <= max floor(A/e)=1  OK
  SHEAR3  f=x*y    Tr=-c**4 + c*d                  deg_d(poly part)=1  <= max floor(A/e)=1  OK
  SHEAR3  (ESC): mu=1  chi(fibre)=1  E(c)=0  mu-chi-E=0  holds
  AUT2    f=1      Tr=1                            deg_d(poly part)=0  <= max floor(A/e)=0  OK
  AUT2    f=x      Tr=c - d**2                     deg_d(poly part)=2  <= max floor(A/e)=2  OK
  AUT2    f=y      Tr=-c**3 + 3*c**2*d**2 - 3*c*d**4 + d**6 + d deg_d(poly part)=6  <= max floor(A/e)=6  OK
  AUT2    f=x*y    Tr=-c**4 + 4*c**3*d**2 - 6*c**2*d**4 + 4*c*d**6 + c*d - d**8 - d**3 deg_d(poly part)=8  <= max floor(A/e)=8  OK
  AUT2    (ESC): mu=1  chi(fibre)=1  E(c)=0  mu-chi-E=0  holds
  N1      f=1      Tr=1                            deg_d(poly part)=0  <= max floor(A/e)=0  OK
  N1      f=y      Tr=c/d                          deg_d(poly part)=0  <= max floor(A/e)=0  OK
  N1      f=x      Tr=d                            deg_d(poly part)=1  <= max floor(A/e)=1  OK
  N1      f=x*y    Tr=c                            deg_d(poly part)=0  <= max floor(A/e)=0  OK
  N1      f=y**2   Tr=c**2/d**2                    deg_d(poly part)=0  <= max floor(A/e)=0  OK
  N1      (ESC): mu=1  chi(fibre)=0  E(c)=1  mu-chi-E=0  holds
  PARA    f=1      Tr=1                            deg_d(poly part)=0  <= max floor(A/e)=0  OK
  PARA    f=y      Tr=-c/(c**2 - d)                deg_d(poly part)=0  <= max floor(A/e)=0  OK
  PARA    f=x*y    Tr=c                            deg_d(poly part)=0  <= max floor(A/e)=0  OK
  PARA    f=y**2   Tr=c**2/(c**4 - 2*c**2*d + d**2) deg_d(poly part)=0  <= max floor(A/e)=0  OK
  PARA    (ESC): mu=1  chi(fibre)=0  E(c)=1  mu-chi-E=0  holds
  F2      f=1      Tr=2                            deg_d(poly part)=0  <= max floor(A/e)=0  OK
  F2      f=y      Tr=-1/c                         deg_d(poly part)=0  <= max floor(A/e)=0  OK
  F2      f=y**2   Tr=(2*c*d + 1)/c**2             deg_d(poly part)=1  <= max floor(A/e)=1  OK
  F2      f=x*y    Tr=-1                           deg_d(poly part)=0  <= max floor(A/e)=0  OK
  F2      (ESC): mu=2  chi(fibre)=1  E(c)=0  mu-chi-E=1  FAILS (see packet section 7)
  G2      f=1      Tr=2                            deg_d(poly part)=0  <= max floor(A/e)=0  OK
  G2      f=x**2   Tr=2*c**2/d                     deg_d(poly part)=0  <= max floor(A/e)=0  OK
  G2      f=x**3   Tr=0                            deg_d(poly part)=0  <= max floor(A/e)=0  OK
  G2      f=x**4   Tr=2*c**4/d**2                  deg_d(poly part)=0  <= max floor(A/e)=0  OK
  G2      (ESC): mu=2  chi(fibre)=0  E(c)=2  mu-chi-E=0  holds
  G3      f=1      Tr=3                            deg_d(poly part)=0  <= max floor(A/e)=0  OK
  G3      f=x**3   Tr=3*c**3/d                     deg_d(poly part)=0  <= max floor(A/e)=0  OK
  G3      f=x**6   Tr=3*c**6/d**2                  deg_d(poly part)=0  <= max floor(A/e)=0  OK
  G3      (ESC): mu=3  chi(fibre)=0  E(c)=3  mu-chi-E=0  holds
  XY2     f=1      Tr=1                            deg_d(poly part)=0  <= max floor(A/e)=0  OK
  XY2     f=x      Tr=c/d**2                       deg_d(poly part)=0  <= max floor(A/e)=0  OK
  XY2     f=x**2   Tr=c**2/d**4                    deg_d(poly part)=0  <= max floor(A/e)=0  OK
  XY2     f=x*y    Tr=c/d                          deg_d(poly part)=0  <= max floor(A/e)=0  OK
  XY2     (ESC): mu=1  chi(fibre)=0  E(c)=1  mu-chi-E=0  holds
TOTAL DEGREE-BOUND FAILURES: 0
```

**Reading of 6.4.** 36 degree checks, **0 failures**; Corollary 3.3's bound
is attained (not merely satisfied) on `ID`, `SHEAR3`, `AUT2` and `F2`
(`f = y^2`: `A=2`, `e=2`, bound `1`, actual `1`). The `(ESC)` column is a
by-product: the framework identity `mu = chi(F_c) + E(c)` holds on 8 of the
9 controls and **fails on `F2` by exactly 1**. This is expected and is a
scope statement, not a refutation: for `F2 = (x, xy^2+y)` the restriction
`Q|_{F_c}` is ramified at the *affine* point `y = -1/(2c)`, which is
possible only because `dP ∧ dQ = (2xy+1)dx ∧ dy` vanishes there. `(ESC)` and
`(FIB)` consume the Keller hypothesis precisely through "`Q|_C` unramified
on the affine fibre"; `G2`, `G3`, `N1`, `PARA`, `XY2` are non-Keller but
have no affine `Q`-ramification, and `(ESC)` holds for them. A future
`(ESC)` packet should state that hypothesis, not "Keller".

## 7. Controls run — summary table

| kind | control | result |
|---|---|---|
| positive | 36 identity checks, oracle A vs oracle B, 9 maps | 0 failures |
| positive | 20 principal-part order checks `<= floor(A/m)` | 0 violations |
| positive | 36 polynomial-part degree checks `<= floor(A/e)` | 0 violations |
| positive | 84 `Res(J(P,g) eta_P) = 0` checks | 0 nonzero |
| positive | `dQ` restricted `= J*eta_P` (9 maps), `= eta_P` iff Keller | as predicted |
| positive | `J(P,R) = x P_x` for the 3 Keller controls | exact |
| positive | escape value `= S_F ∩ {P=c}`: `b=0` on `N1,G2,G3,XY2`, `b=c^2` on `PARA` | as predicted |
| negative | `Res(x dy) != 0` on `N1, PARA, G2, G3` (non-Keller) | `±c`, nonzero |
| negative | `(ESC)` fails on `F2` (affine `Q`-ramification) | defect `1`, explained |
| negative | common-power `P=H^3, Q=H^5` is not a control (`J=0`, `F` non-dominant) | retired, §2 Rem. 2.2 |
| negative | vertical `S_F` component (`F2`) invisible to generic `{P=c}` | §3 Rem. 3.3 |
| mutation | M1 drop escaping puncture | detected |
| mutation | M2 wrong `f` on the residue side | detected (after re-spec) |
| mutation | M3 parametrization not on the fibre | detected (assertion) |
| mutation | M4 falsified `m_gamma` breaks the order bound | detected |
| mutation | M5 wrong form `f dQ/(Q-d)^2` | detected |
| mutation | M6 residue functional non-vacuous on `G2` | detected |

## 8. Verdict: what K1 adds, and the kill condition

### 8.1 What K1 adds beyond `R17_LIOUVILLE_RESIDUE_INVARIANT`

`R17_LIOUVILLE` is the single scalar statement `Res_gamma(x dy) = 0` at every
puncture of every fibre branch, plus its invariance under source
automorphisms. Corollary 5.2 locates it exactly: writing
`R_gamma(f,l) := Res_gamma( f Q^l eta_P )`, one has

```text
R17_LIOUVILLE  =  " R_gamma(x P_x, 0) = 0 for every gamma ",
```

and the reason is Lemma 4: `x P_x = J(P,R)` lies in the image of the
derivation `X_P = J(P,·)`, whose residues vanish **for every `P`, Keller or
not**. The Keller hypothesis enters `R17` only through the existence of the
polynomial `R` with `dR = Q dP + x dy` and through `dQ| = eta_P`.

K1 adds three things and only three:

1. **A larger family.** The K1 principal parts at an escaping branch are
   the scalars `R_gamma(f,l)` for all `f in C[x,y]` and all `l >= 0`.
   `R17` is one member. Nothing in K1 forces any other member to vanish.
2. **A target-side assembly.** The `R_gamma(f,l)` are not free scalars: for
   each `f` they must assemble, as `c` varies, into the polar part of one
   rational function `Tr(f) in C(P,Q)` whose polar divisor is contained in
   `S_F`, a Jelonek polynomial curve with Chau parametrization
   `(m'_i r, m'_i s)` and one point at infinity. `R17` sees one `c` and one
   scalar; it cannot see this constraint.
3. **A quantitative order dictionary** (Theorem 3 / Corollaries 3.2, 3.3)
   tying the pole orders of `Tr(f)` to `(a_j(f), e_j, f_j, m'_i, r)` — i.e.
   to the passport. As noted in §4 this reproduces the already reviewed
   `R30_A3_A1_M1_POLE_BOUND`; it is a cross-check, not an addition.

### 8.2 Is K1 a restatement of `R17_RESIDUE_METHOD_BOUNDARY`?

The repository's own kill condition for `R27_TRACE_RESIDUE_BRIDGE` reads:
*"The principal parts are determined by the same face data as the R17
residues."* The answer has two halves and neither is a clean yes.

**(a) As literally stated the kill condition is FALSE.** `R17_RMB` concerns
one scalar `Res(x dy) = -B [tau^{B-A}] X(tau)` extracted from one form at a
`Q -> inf` branch, at Laurent depth `B-A`. The K1 coefficient
`R_gamma(f,l)` at an escaping branch with `m_gamma = e_j` and
`A_gamma = a_j(f)` needs the branch expansion to depth
`a_j(f) + (l+1) e_j` (Theorem 3), which is unbounded in `l` and in
`deg f`. The K1 system is therefore determined by **strictly more** branch
data than `R17`'s scalar, not by the same face data. A refutation of K1 by
literal appeal to `R17_RMB` is not available.

**(b) The intent of the kill condition nevertheless applies to every
admissible fixed-`f` use.** Two observations, both proved above:

- *The "for every `f`" form is a detector, not a mechanism.* By
  Corollary 3.1 the principal-part map kills `Cbar`, and `B = Cbar` iff `F`
  is proper iff (for Keller) JC2 holds. So "the second sum is empty for
  every `f`" is *equivalent to JC2 for the pair* — this is K1's own text —
  and is therefore inadmissible under the framework's filter (a). It
  detects; it does not force.
- *Every fixed-`f` form reduces to a membership question with no available
  theorem.* By Corollary 5.2, forcing `R_gamma(f,l) = 0` for a Keller pair
  means proving `f Q^l in X_P(O(F_c))` (or, weakly, that its fibre class has
  zero residue). The **only** such membership the Keller hypothesis
  currently supplies is the single element `x P_x = J(P,R)` — that is
  `R17` — plus its trivial `C[P,Q]`-multiples, because `dR = Q dP + x dy`
  is the only exact form the Keller identity produces. For any other
  `(f,l)` the needed coefficient is a later Laurent coefficient of the same
  branch, undetermined by the first signed face: **exactly the `R17_RMB`
  wall, one level up.**

**Verdict.** K1 is **not** a restatement of `R17_RESIDUE_METHOD_BOUNDARY`,
but it is **blocked by the same missing theorem**. Recommended status for
`R27_TRACE_RESIDUE_BRIDGE`: keep `OPEN`, with the identity promoted to
`PROVED` (two independent proofs and two independent checkers now exist),
and with the *residue half* of the lane retired into the `R17_RMB` boundary.

### 8.3 The one sublane this packet does not kill

Packet 00 §3(a)'s **two-sided consistency** survives and is not reducible to
`R17_RMB` by anything proved here. The twin identity on the fibres `{Q=d}`
uses the *other* Gelfand–Leray form `eta_Q = dx/Q_y = -dy/Q_x` and produces
the scalars `R'_delta(f,l) = Res_delta( f P^l eta_Q )` over the branches
`delta` of `{Q=d}`. Lemma 4 applies to each family separately (`X_P` for one,
`X_Q` for the other), and there is **no identity between the two families**:
`eta_P` and `eta_Q` are the Gelfand–Leray forms of two different pencils and
the two residue functionals are supported on two different sets of branches.
Both families compute the polar behaviour of the *same* rational function
`Tr(f)` along the *same* curve `S_F`. That is a genuine, non-automatic
constraint. It is the only part of K1 that this packet leaves live, and it
is the part packet 00 already named. Note that it is a *comparison*, so it
needs the `Q`-fibre branch system of the survivor, which per packet 00 has
never been written down.

## 9. First unsupported step

No step of Theorems 1, 2, 3, Lemma 4 or the corollaries is unsupported at
the stated scope. The unsupported items are:

1. **Imported, not verified here.** Chau's parametrization
   `[CHAU04-T1]` (`deg_P h_i = m'_i r`, `deg_Q h_i = m'_i s`, one point at
   infinity) is used in Theorem 2(3)(4) — for the count `nu_i(c)` and for
   `beta != 0` — and in Corollary 3.2. It is taken at the framework's
   statement level. **Verify at theorem level before any downstream use.**
   Jelonek `[JEL93-T15]` and Zariski's open-immersion theorem are used the
   same way.
2. **Scope hypothesis.** Theorem 2(4)'s `m_gamma = e_j` needs the
   framework's `(E2)` scope (`Y` smooth along `E_j`, `E_j` smooth) and a
   generic `q`. Without it only the aggregate
   `sum_{gamma over q} m_gamma = m_i` is available (Remark 3.1). Any use of
   the per-branch equality `m_gamma = e_j` outside that scope is
   unsupported.
3. **Not executed.** Step 2 of the repository strategy for
   `R27_TRACE_RESIDUE_BRIDGE` — computing the second sum for the RNS
   survivor's escaping branches from the R17/R20 data and comparing its
   `c`-dependence with Chau — is **not** attempted in this packet. §8.2
   argues it will hit the `R17_RMB` wall for any fixed `(f,l)`; that
   argument is a structural claim, not a computation on the survivor.
4. **Untested by construction.** The escaping-branch half of the identity
   has been tested only on non-Keller maps. No Keller test is possible: a
   Keller pair with an escaping branch is a counterexample to JC2 (§6.3,
   M6a). Every positive Keller control available is an automorphism with
   `A^1` fibres, on which the whole residue calculus is vacuous.

## 10. Literature comparison and novelty

All statements in this section are **memory-based and must be verified at
theorem level** before any priority claim; none of the cited works was read
in this round.

- **Theorem 1 is classical in content.** It is the residue theorem on a
  complete curve applied to `f dQ/(Q-d)`, i.e. the standard computation of
  a field trace as a sum of residues (Serre, *Groupes algébriques et corps
  de classes*, ch. II, residue theorem; Tate's residue formalism; in the
  modern language, the trace of the Grothendieck residue pairing for the
  finite map `Q: Fbar_c -> P^1`). The only work in the proof is the
  bookkeeping of genericity (Step 0) and the puncture classification. The
  repository already carries the identity at `AUTHOR-PROOF`
  (`research/r27-trace-residue/00-identity-and-crux.md`). **Nothing here is
  claimed as new mathematics.**
- **The trace criterion for properness** (`Tr(f)` polynomial for all `f`
  iff `F` proper) is standard and is the standard tool in Jelonek's
  non-properness papers. Corollary 3.1 (`Tr(Cbar) subset A`) is the
  textbook fact that the trace of the integral closure lands in a normal
  ring; the repository states it as `docs/proof.md` Theorem 3.
- **Theorem 2** is the geometric content of the framework's `(ESC)` local
  computation, assembled into a statement. Its ingredients (Zariski,
  Jelonek, Chau) are all imported. The dictionary
  `escaping puncture = point of pi^{-1}({P=c}) on E_j`, `m_gamma = e_j`,
  `A_gamma = -ord_{E_j}(f)` is, to the best of this round's knowledge, not
  written down in one place in the repository; but it is implicit in the
  `R30_Y1/Y2` missing-divisor lanes. Treat as **not new**.
- **Theorem 3 collides with `R30_A3_A1_M1_POLE_BOUND`** (reviewed,
  `INDEPENDENT-PASS-WITH-SCOPE`): same bound `floor(a/e)`, different proof.
  Recorded as a cross-check in §4.
- **Lemma 4 is very probably prior art.** `docs/literature-statements.yaml`
  (line 666–668) records that GGV 2016 prove the slope-one statement "via
  an exact-differential / formal-residue argument in the Laurent–Puiseux
  ring (Lemma 1.1: an exact form `g dx + f dy` with `g in Im(Dx)` admits a
  Laurent primitive)", attributing the bare statement to Cassou-Noguès 2011
  and Makar-Limanov 2014, and the repository's own verdict there is
  **COLLIDES** for the `R17` headline. Lemma 4(a) — residues of
  `J(P,g) eta_P` vanish — is the same mechanism in fibre language. The
  ledger already has `eta_P = -dx/P_y = dy/P_x` and the statement
  "`eta_P` is rationally exact iff a rational Hamiltonian time exists"
  (`docs/route-ledger.md` line 981), and `RNS_HAMILTONIAN_IMAGE_SIEVE`
  already uses the polynomial Hamiltonian image `J(H, C[x,y])`. **Claim no
  novelty for Lemma 4.** What §5 contributes is the identification
  `R17 = ` the `g = R` instance, which makes the Keller content of `R17` a
  single membership `x P_x in X_P(C[x,y])`.
- **Novelty of this packet: none at the theorem level.** Its value is (i) an
  independent proof and an independent checker for the K1 identity, with an
  oracle that shares no code path with the branch side; (ii) the explicit
  reduction of the whole K1 principal-part system to the scalar family
  `R_gamma(f,l) = Res_gamma(f Q^l eta_P)`; (iii) the verdict of §8.

## 11. Pointers

- Repository (read-only in this round): `/home/ert/proj/jc2`. Relevant
  nodes: `R27_TRACE_RESIDUE_BRIDGE`, `R17_LIOUVILLE_RESIDUE_INVARIANT`,
  `R17_RESIDUE_METHOD_BOUNDARY`, `R20_RESIDUE_AB_RELATION`,
  `R30_A3_A1_M1_POLE_BOUND`, `RNS_HAMILTONIAN_IMAGE_SIEVE`
  (`docs/proof-graph.yaml`); `docs/route-ledger.md` lines 975–1000
  (`eta_P`), 3919–3935 (Hamiltonian image sieve);
  `docs/literature-statements.yaml` lines 666–668 (GGV collision).
  Prior packets: `research/r27-trace-residue/00-…` through `09-…`.
- This packet and its scripts:
  `/tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock/`
  — `P-S06-trace-residue-bridge.md`, `-lib.py`, `-check.py`, `-r17.py`,
  `-mutations.py`, `-degrees.py`.
- Nothing in `/home/ert/proj/jc2` was modified.
