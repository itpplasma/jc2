# P-S01-E1-identity: the hypothesis-free Euler identity (E1) and its ramified generalization

- **Idea:** S01-E1-identity (executor packet).
- **Author route:** Opus 5 executor, bounded unblocking round, 20 September 2026.
- **Framework read:** `00-framework.md` (coordinator, 20 Sep 2026), in full.
- **Repository:** `/home/ert/proj/jc2` read-only; nothing written there.
- **Status:** **PROVED-HERE** for (E1) and for the general ramified version
  (M), (E1-gen); **EXACT-COMPUTATION** for eight controls including the
  Kulikov degree-3 etale control; **CONJECTURE** for nothing in this packet.

## 0. Summary: what is new and what is NOT claimed

**New (small, exact).**

1. (E1) as displayed in the framework is now **proved**, with every input
   named, and the proof shows it is *not* special to Keller maps: the Keller
   hypothesis enters in exactly three places (local analytic isomorphism,
   no contracted curve, `chi(h_i^nu)=1` through Jelonek).
2. The **general ramified version** (E1-gen) is proved for an arbitrary
   dominant polynomial `F: X -> A^2` from any smooth complex algebraic
   surface `X`, with `chi(X)` in place of `1`, with `d_i` = number of
   *distinct* preimages over a generic point of the component, `n_p`
   replaced by `chi(F^{-1}(p))`, and `chi_i = chi(h_i^nu)` in place of `1`.
   The contracted-curve case is covered, not excluded: it is exactly the
   case where `chi(F^{-1}(p)) != n_p`.
3. A **hypothesis-free budget corollary** (Section 3, Corollary B):
   for every Keller pair,
   `sum_i m_i (1 - beta_i) <= mu - 1`, with **equality** as soon as the
   set `Sp` is empty (`S_F` smooth, components pairwise disjoint, fibre
   count constant along each component). This is the conclusion of (E2)
   / `R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY` but **without** that
   node's standing hypotheses (disjoint smooth affine-line missing
   divisors, finite-flat normalizer, note02/note04 boundary
   classification), and with the correction term `beta_i` that (E2) does
   not carry. In the singular case the inequality is genuinely different
   from `sum_i m_i <= mu - 1`, which may then FAIL to be what the topology
   gives.
4. The identity survives the **Kulikov control**: for the explicit
   degree-3 etale non-finite map `Phi: X_K -> A^2` reconstructed from
   `R30_SOURCE_COHOMOLOGY_GLOBAL_CONTROL`, the identity holds with
   `chi(X_K) = 4` and fails (by 3) if `chi(X)` is set to 1. So the
   identity *does* see the difference between the Kulikov source and the
   plane. This is a non-trivial exact test, not a tautology.

**NOT claimed.**

- (E1) is a **bookkeeping identity, not a mechanism**. It vanishes
  identically for an automorphism and is satisfied by every control tested,
  including maps that are as far from Keller as `(xy, x)`. It constrains
  the passport; it does not exclude anything on its own. It is emphatically
  not a "detector".
- No progress on JC2 is claimed. No new exclusion of any degree, family or
  passport is claimed.
- Novelty is **UNRESOLVED**. The master form (M) is the standard
  "multiplicativity of `chi_c` over the etale part plus additivity"
  argument and is very likely known (Jelonek-style non-properness topology,
  Le-Weber, Suzuki). The contribution here is the exact stratified
  bookkeeping in this repository's passport variables and the hypothesis
  audit, not a new theorem of the literature. See Section 8.

## 1. Notation (as in `00-framework.md` section 1)

`F = (P,Q): X -> T = A^2` a dominant morphism of smooth complex algebraic
surfaces; `mu = [C(X) : F^* C(T)]` the field degree (NOT a polynomial
degree); `S_F` Jelonek's non-proper set; `Disc_F` the branch locus (the
image of the critical set `{J = 0}`). For a Keller pair `X = A^2`, `J = 1`,
`Disc_F` empty, `S_F` is the only obstruction. `Sigma = F^{-1}(S')`.
`chi` is the ordinary topological Euler characteristic in the classical
topology; for complex algebraic varieties it coincides with `chi_c`, hence
it is additive over finite locally closed decompositions and multiplicative
in locally trivial fibrations.

Passport data (framework section 2): `h_i` the components of `S'`,
`h_i^nu` their normalizations, `chi_i = chi(h_i^nu)`, `d_i` the number of
**distinct** preimages in `X` over a generic point of `h_i`,
`m_i = mu - d_i` the **defect**, `Sp` a finite subset of `S'`,
`beta_i = #( nu^{-1}(Sp) cap h_i^nu )` the number of branches of `h_i` at
points of `Sp`, `n_p = #F^{-1}(p)`, `c_p = chi(F^{-1}(p))` (so `c_p = n_p`
when the fibre is finite).

For a Keller pair `d_i = mu - m_i` with `m_i = sum_{j : h_j = h_i} e_j f_j`
the missing weight of the framework: see Lemma 2 below, which is where the
two definitions of `m_i` are reconciled.

## 2. Statements

### Theorem M (master identity). PROVED-HERE.

Let `X` be a smooth complex algebraic surface, `F: X -> T = A^2` a dominant
morphism, and let `S' subset T` be a closed algebraic subset containing
`S_F union Disc_F`. Put `Sigma = F^{-1}(S')`. Then

    chi(X) - chi(Sigma) = mu * ( 1 - chi(S') ).            (M)

Quantifiers: for **every** such `F` and **every** such `S'`. `S'` may be
larger than `S_F union Disc_F`; the identity is insensitive to enlarging it
(Lemma 4).

### Theorem E1-gen (stratified form). PROVED-HERE.

Same hypotheses. Let `h_1,...,h_k` be the irreducible components of `S'`
(assume `dim S' <= 1`; for `F: A^2 -> A^2` this is automatic by Jelonek and
by the fact that the branch locus of a generically finite map is a divisor).
Let `Sp subset S'` be **any** finite set containing

  (a) every singular point of `S'`, including every point where two
      components meet;
  (b) every point `p` at which `F^{-1}(p)` is infinite (image of a
      contracted curve);
  (c) every point `p` of a component `h_i` at which `n_p != d_i`.

Then, with `c_p = chi(F^{-1}(p))`,

    sum_{p in Sp} ( mu - c_p )
        = ( mu - chi(X) ) - sum_{i=1}^{k} m_i ( chi_i - beta_i ).   (E1-gen)

### Corollary E1 (the framework's hypothesis-free Euler identity). PROVED-HERE.

If `F = (P,Q)` is a **Keller pair** (`X = A^2`, `J(P,Q) = 1`), take
`S' = S_F` (the branch locus is empty). Then all fibres are finite, all
`chi_i = 1` (Jelonek), `chi(X) = 1`, and (E1-gen) becomes exactly the
framework's display:

    sum_{p in Sp} ( mu - n_p ) = ( mu - 1 ) + sum_i m_i ( beta_i - 1 ).  (E1)

### Remarks on sharpness of the hypotheses

- `S'` must contain the **branch locus** and not only the non-proper set.
  Control C1 below (`F = (x,y^2)`, which is proper, `S_F` empty) makes
  (M) read `1 = 2` if one takes `S' = S_F = empty`.
- `n_p` must be replaced by `chi(F^{-1}(p))` in the presence of contracted
  curves; controls C3 and C5 below both have a contracted line and both
  satisfy (E1-gen) with `c_p = chi(A^1) = 1`, and both FAIL it if the
  infinite fibre is counted as `0` isolated points (mutation M6).
- `chi_i = 1` is **not** available in general: control C4
  (`F = (x, x y^2 + y)`) has a branch component isomorphic to `C^*`, with
  `chi_i = 0`. Forcing `chi_i = 1` there breaks the identity (mutation M8
  is the mirror image of this on C6).

## 3. Proofs

Throughout: `chi` denotes `chi_c`, which for complex algebraic varieties
agrees with the ordinary singular Euler characteristic. Two standard facts
are used and are the only topological inputs:

- **(T1) Additivity.** If `Z` is a complex algebraic variety and
  `Z = U sqcup C` with `U` open and `C` closed, then
  `chi(Z) = chi(U) + chi(C)`.
- **(T2) Multiplicativity / generic triviality.** If `E -> B` is a
  locally trivial topological fibration with fibre `G` and `B` has finite
  type, `chi(E) = chi(B) chi(G)`. Moreover (Hardt's theorem; equivalently
  Verdier/Thom-Mather generic triviality for algebraic morphisms) every
  morphism of complex algebraic varieties admits a finite partition of the
  target into locally closed algebraic strata over which it restricts to a
  locally trivial topological fibration.

### Lemma 1 (the etale part is a covering). PROVED-HERE.

Let `F: X -> T` be dominant with `S' superset S_F union Disc_F`. Then

    F| : X \ Sigma  ->  T \ S'

is a finite topological covering of degree `mu`.

*Proof.* Over `T \ S_F` the map `F` is proper (definition of the
non-proper set `S_F`: `S_F` is the set of `t` such that `F` is not proper
over any neighbourhood of `t`; equivalently the set of `t = lim F(x_k)`
with `x_k -> infinity`). Over `T \ Disc_F` the map is unramified, since
`Disc_F` contains the image of the critical locus. Proper + quasi-finite +
unramified + flat-in-the-topological-sense = finite covering; concretely,
a proper local homeomorphism onto a locally connected, locally compact
Hausdorff base is a covering map, and its degree is the generic fibre
cardinality, which equals `mu` because `char = 0` makes `C(X)/F^*C(T)`
separable, so a generic fibre consists of exactly `mu` distinct reduced
points. []

Nothing here uses the Keller hypothesis. For a Keller pair `Disc_F` is
empty and `Lemma 1` reduces to "proper + etale".

### Lemma 2 (reconciliation of the two `m_i`, Keller case). PROVED-HERE.

For a Keller pair let `pi: Y = Spec Cbar -> T` be the finite degree-`mu`
normalization map of the framework, `Spec B = A^2 = X subset Y` open,
`Y \ X = union_j E_j`, `E_j -> h_j` finite of degree `f_j` with
ramification index `e_j`. Then for a generic point `q` of `h_i`,

    #( X cap pi^{-1}(q) ) = mu - sum_{j : h_j = h_i} e_j f_j = mu - m_i,

so the framework's `m_i` coincides with `mu - d_i`.

*Proof.* `pi` is finite of degree `mu`, so `sum_{y in pi^{-1}(q)}
length_y = mu`. For generic `q in h_i` the points of `pi^{-1}(q)` lying on
`Y \ X` are the `f_j` points of `E_j` over `q`, each with local length
`e_j` (definition of the ramification index along `E_j`, valid for generic
`q`). The remaining points lie in `X`, where `F = pi|_X` is etale, hence
each has local length 1. Subtracting gives the claim. []

This is the place where "etale" is used to convert a *length* count into a
*cardinality* count. In the general (non-Keller) theorem no such conversion
is available, and `d_i` is simply *defined* as the cardinality.

### Proof of Theorem M. PROVED-HERE.

`X \ Sigma` is open in `X` with closed complement `Sigma`, and `T \ S'` is
open in `T` with closed complement `S'`. By (T1),
`chi(X) = chi(X \ Sigma) + chi(Sigma)` and
`chi(T) = 1 = chi(T \ S') + chi(S')`. By Lemma 1 and (T2),
`chi(X \ Sigma) = mu * chi(T \ S')`. Substituting,

    chi(X) - chi(Sigma) = mu ( 1 - chi(S') ).                    []

### Lemma 3 (stratification of `Sigma` over `S'`). PROVED-HERE.

With `Sp` as in Theorem E1-gen, put `S'_0 = S' \ Sp`. Then

    chi(S')    = sum_i ( chi_i - beta_i ) + |Sp|,
    chi(Sigma) = sum_i d_i ( chi_i - beta_i ) + sum_{p in Sp} c_p.

*Proof.* (i) By (a), `S'_0` is smooth and no two components meet inside it,
so the normalization `nu: sqcup_i h_i^nu -> S'` restricts to a homeomorphism
`sqcup_i ( h_i^nu \ nu^{-1}(Sp) ) -> S'_0`. Hence
`chi(S'_0) = sum_i ( chi_i - beta_i )` (using (T1) on `h_i^nu` and the
definition of `beta_i` as the number of points of `h_i^nu` over `Sp`).
Adding the `|Sp|` points gives the first line.

(ii) Apply (T2): choose a finite algebraic stratification of `T` over which
`F` is a locally trivial fibration, refine it so that each stratum is
contained in `T \ S'`, in some `h_i \ Sp`, or is a point of `Sp` (possible:
enlarge `Sp` by the finitely many extra 0-dimensional strata; by Lemma 4
this does not change the identity). Over a 1-dimensional stratum contained
in `h_i \ Sp` the fibre is a finite set; it cannot be positive-dimensional,
because `F^{-1}(h_i)` is a curve (`F` dominant, `h_i` a proper closed
subset), so only finitely many points of `h_i` can carry a 1-dimensional
fibre, and those are in `Sp` by (b). Its cardinality is constant along the
stratum and equals `d_i` by (c). So (T2) gives
`chi( F^{-1}(h_i \ Sp) ) = d_i ( chi_i - beta_i )`, by (i) applied to
`h_i \ Sp`. Summing over `i` and adding the fibres over the points of `Sp`,
whose Euler characteristics are `c_p` by definition, gives the second line
by (T1). []

For a **Keller** pair one may avoid (T2) entirely: `F` is a local analytic
isomorphism, so `Sigma = F^{-1}(S_F)` is locally isomorphic to `S_F` at
each of its points and `Sigma -> S_F` is a local homeomorphism; a local
homeomorphism with finite fibres of **constant** cardinality over a locally
connected locally compact base is a covering (separate the `d_i` preimages
by disjoint open sets `U_1,...,U_{d_i}`, let `V` be the intersection of
their images; a point of `F^{-1}(V)` outside the `U_l` would give a fibre
of cardinality `d_i + 1`). Constancy of the cardinality over `h_i \ Sp` is
exactly (c). Finiteness of every fibre is the **no-contracted-curve** fact:
if `g` irreducible divides both `P - c` and `Q - c'` then `g | J`, so
`J = 1` forces `g` constant.

### Proof of Theorem E1-gen. PROVED-HERE.

Substitute Lemma 3 into Theorem M:

    chi(X) - [ sum_i d_i (chi_i - beta_i) + sum_p c_p ]
       = mu - mu [ sum_i (chi_i - beta_i) + |Sp| ].

Rearranging, using `mu - d_i = m_i` and `sum_p mu = mu |Sp|`:

    sum_{p in Sp} ( mu - c_p ) = ( mu - chi(X) ) - sum_i m_i ( chi_i - beta_i ).
                                                                    []

### Proof of Corollary E1 (Keller case). PROVED-HERE.

Take `X = A^2` (so `chi(X) = 1`), `S' = S_F` (Keller: `J = 1` nowhere
zero, so the critical set is empty and `Disc_F` is empty; this is where
`J` constant is used the second time). By **Jelonek [JEL93-T15]** `S_F` is
empty or a curve all of whose components are `C`-uniruled, i.e. images of
nonconstant polynomial maps `A^1 -> A^2`; hence `h_i^nu = A^1` and
`chi_i = 1`. By the no-contracted-curve fact every fibre is finite, so
`c_p = n_p`. Then

    sum_{p in Sp} ( mu - n_p ) = ( mu - 1 ) - sum_i m_i ( 1 - beta_i )
                               = ( mu - 1 ) + sum_i m_i ( beta_i - 1 ). []

**Exactly which facts were used, and where.**

| fact | used in |
|---|---|
| Jelonek's `S_F` = non-properness locus, closed | Lemma 1 (properness off `S_F`) |
| Jelonek [JEL93-T15]: components of `S_F` are polynomial curves | `chi_i = 1` in Corollary E1 |
| `J` a nonzero constant => `F` etale => local analytic isomorphism | Lemma 1, Lemma 3 (covering), Lemma 2 |
| `J` constant => `Disc_F` empty | choice `S' = S_F` in Corollary E1 |
| `J = 1` => no contracted curve (`g | J`) | finiteness of all fibres, `c_p = n_p` |
| Zariski/normalization picture `X subset Y`, `pi` finite of degree `mu` | Lemma 2 only (reconciling `m_i`) |
| `char 0`, separability | `mu` = generic fibre cardinality, Lemma 1 |
| Chau [CHAU04-T1, C1] | NOT used in the proof; used below only to *compute* `S_F` on controls |

The framework's Suzuki-Ha-Le import and the residue theorem are **not**
used anywhere in this packet.

### Lemma 4 (robustness of `Sp`). PROVED-HERE.

If `p` is a smooth point of `S'` lying on exactly one component `h_i`, with
`n_p = d_i` and finite fibre, then adjoining `p` to `Sp` changes neither
side of (E1-gen): the left side gains `mu - d_i = m_i` and the right side
gains `m_i` because `beta_i` gains 1. Hence (E1-gen) holds for **every**
finite `Sp` satisfying (a),(b),(c), not only the minimal one.

*Verified computationally as controls R1-R4 (Section 6).*

## 4. Corollaries for Keller pairs

All of 4.1-4.4 are PROVED-HERE from Corollary E1 and the facts already
named; 4.5 is conditional on the repository node (E2).

### 4.1 Corollary A (semicontinuity of the fibre count). PROVED-HERE.

For a Keller pair, if `p in h_i` then `n_p <= d_i`, hence
`mu - n_p >= m_i`.

*Proof.* `F` is a local analytic isomorphism, so each of the `n_p` points
of `F^{-1}(p)` has a neighbourhood mapped homeomorphically onto a
neighbourhood of `p`; shrink them to be pairwise disjoint. Points `q` of
`h_i \ Sp` near `p` (they exist: `h_i` is a curve and `Sp` finite) then
have at least `n_p` preimages, one in each neighbourhood, so
`d_i >= n_p`. []

### 4.2 Corollary B (hypothesis-free missing-sheet budget). PROVED-HERE.

For every Keller pair,

    sum_i m_i ( 1 - beta_i )  <=  mu - 1,

and if `Sp` may be taken empty (`S_F` smooth, components pairwise disjoint,
fibre count constant along each component) then

    sum_i m_i = mu - 1     exactly.

*Proof.* `n_p <= mu` for every `p` (the fibre in `X subset Y` injects into
the length-`mu` fibre of the finite map `pi`), so the left side of (E1) is
`>= 0`; that is Corollary B's inequality. If `Sp = empty` then
`beta_i = 0` and the left side of (E1) is `0`. []

**Comparison with (E2) = `R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY`.**
That node concludes `sum_i M_i <= N - 1` under the standing hypotheses
"actual finite-flat normalizer with disjoint smooth affine-line missing
divisors and finite `A^1` curve maps", plus the note02/note04 source
boundary classification. Corollary B needs **none** of these: only
`J = 1` (etale + no contracted curve) and Jelonek's theorem. In exchange,
Corollary B is *not* the same statement when `S_F` is singular: there the
correct inequality is the weighted one with `1 - beta_i`, and
`sum_i m_i <= mu - 1` can be strictly false as a consequence of the
topology alone (see 4.4).

### 4.3 Corollary C (special points are sheet-losing). PROVED-HERE.

Rewriting (E1),

    sum_i m_i beta_i  =  sum_{p in Sp} ( mu - n_p ) - ( mu - 1 ) + sum_i m_i.

Since `n_p >= 0`,

    sum_i m_i beta_i  <=  mu |Sp| - ( mu - 1 ) + sum_i m_i,       (B1)

with equality iff `n_p = 0` for every `p in Sp`. Combining with 4.1,

    sum_{p in Sp} max{ m_i : p in h_i }  <=  ( mu - 1 ) + sum_i m_i ( beta_i - 1 ).

### 4.4 Corollary D (a node in an irreducible `S_F` is very expensive). PROVED-HERE.

Let `S_F` be irreducible with exactly one special point `p`, and let `p` be
an ordinary node (`beta_1 = 2`). Then (E1) reads
`mu - n_p = (mu - 1) + m_1`, i.e. `n_p = 1 - m_1`. Since `m_1 >= 1` (a
counterexample has a nonempty non-proper set, so at least one sheet is
missing over each component) and `n_p >= 0`, necessarily

    m_1 = 1   and   n_p = 0 :

the node of `S_F` has **no** preimage in `A^2` at all, and exactly one
sheet is missing over `S_F`. In particular `sum_i m_i = 1 < mu - 1`
whenever `mu >= 3`, so the naive form `sum_i m_i = mu - 1` of Corollary B
is indeed **false** once `S_F` is singular; the `beta_i` correction is not
cosmetic.

The same computation with a cusp (`beta_1 = 1`, one branch) gives
`mu - n_p = (mu - 1) + m_1 (1 - 1) = mu - 1`, i.e. `n_p = 1`, with no
constraint at all on `m_1`; this is exactly the behaviour observed on C2,
where `S'` is a cuspidal cubic and the fibre over the cusp is a single
point. A cusp is topologically free, a node is not.

### 4.5 Corollary E (conditional on (E2)). CONDITIONAL.

If the hypotheses of `R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY` hold, so
that `mu - 1 = sum_j e_j f_j + sum_q epsilon_q = sum_i m_i + sum_q
epsilon_q` with `epsilon_q >= 0`, then substituting into (E1):

    sum_{p in Sp} ( mu - n_p )  =  sum_i m_i beta_i  +  sum_q epsilon_q,

an identity between two manifestly non-negative sums. In particular, if
`S_F` is smooth with pairwise disjoint components (`beta_i = 0`) and all
local excesses `epsilon_q` vanish, then `Sp = empty`: the fibre count
cannot jump anywhere along a smooth `S_F`. This is a testable prediction
for any candidate passport, not a proof of anything.

**Status note.** 4.5 inherits (E2)'s scope exactly. It is recorded as
conditional and is not used anywhere else in this packet.

## 5. Controls: setup and passports

Script: `P-S01-E1-identity-controls.py` (same directory).
Exact command:

```
cd /tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock
python3 P-S01-E1-identity-controls.py
```

sympy version check:
`python3 -c "import sympy; print(sympy.__version__)"` -> `1.14.0`.

Full output saved as `run-controls.out` (147 lines); pasted in full below,
split into two blocks, nothing truncated.

What the script computes exactly for each control: the Jacobian; the
**Chau C1** candidate for the non-proper set, namely the leading
coefficient in `X` of `Res_Y(P-u, Q-v)` **after a source shear
`x = X + A Y, y = Y`** (a source automorphism, so it does not move `S_F`;
the shear is necessary, since with `P = x` the resultant degenerates to
`(x-u)^{deg_y Q}` and the test says nothing -- this was a real failure of
the first run and is recorded as such); the elimination ideal of
`{J = 0, P = u, Q = v}`, i.e. the branch curve; the number of **distinct**
points in named fibres, by Groebner elimination plus `solve` with exact
dedup; and finally both sides of (E1-gen).

The Euler characteristics `chi_i` are **declared** per component together
with an explicit parametrization of that component, and the script verifies
that the parametrization identically satisfies the component equation. The
justification of each declared value:

| control | component | parametrization | normalization | `chi_i` |
|---|---|---|---|---|
| C1 | `{v=0}` | `t -> (t,0)` | `A^1` | 1 |
| C2 | `4u^3+27v^2=0` | `t -> (-3t^2,-2t^3)` | `A^1` (cuspidal cubic) | 1 |
| C3 | `{u+1=0}` | `t -> (-1,t)` | `A^1` | 1 |
| C4 | `{u=0}` | `t -> (0,t)` | `A^1` | 1 |
| C4 | `{4uv+1=0}` | `t -> (t,-1/(4t))`, `t in C^*` | `C^*` | **0** |
| C5 | `{v=0}` | `t -> (t,0)` | `A^1` | 1 |
| C6 | `{u=0}`, `{v=0}` | `t -> (0,t)`, `t -> (t,0)` | `A^1` | 1 |

### Control passports (all verified by the script)

- **C0** `(x,y)`, **C0b** `(x, y + x^3)`: Keller, `mu = 1`, `S' = empty`,
  both sides `0`. Positive controls (the identity must be vacuous on an
  automorphism).
- **C1** `(x, y^2)`: `mu = 2`. Finite, hence proper: `S_F = empty` (Chau
  leading coefficient `= 1`, constant). `Disc = {v=0}`, `d_1 = 1`,
  `m_1 = 1`, `chi_1 = 1`, `Sp = empty`. LHS `0`, RHS `1 - 1 = 0`.
- **C2** `(x, y^3 + xy)`: `mu = 3`. `Q - v` is monic in `y` over
  `C[x,v]`, so `F` is finite and `S_F = empty` (Chau leading coefficient
  `1`). `Disc = {4u^3 + 27v^2 = 0}`, a cuspidal cubic. Over a generic
  discriminant point the fibre is a double root plus a simple root, so
  `d_1 = 2`, `m_1 = 1`; over the cusp `(0,0)` the cubic `y^3 = 0` has the
  single root `y = 0`, so `n_p = 1`. `beta_1 = 1` (a cusp is unibranch).
  LHS `= 3 - 1 = 2`, RHS `= 2 - 1(1-1) = 2`.
- **C3** `F_1 = (x, xy + y)` (`m = 1` of the framework's family,
  `J = 1 + x`): `mu = 1`. The line `x = -1` is **contracted** to the point
  `(-1,0)`. Chau C1 gives leading coefficient `-(u+1)`, so
  `S_F = {u = -1}`; `d_1 = 0` (a generic point `(-1,v_0)`, `v_0 != 0`, has
  **no** preimage), `m_1 = 1`. `Sp = {(-1,0)}` with fibre the whole line
  `{x=-1}`, so `c_p = chi(A^1) = 1` (and `n_p = infinity`).
  LHS `= 1 - 1 = 0`, RHS `= (1-1) - 1(1-1) = 0`.
- **C4** `F_2 = (x, x y^2 + y)` (`J = 1 + 2xy`): `mu = 2`. Chau C1 gives
  leading coefficient `-u`, so `S_F = {u = 0}`; the second root of
  `u y^2 + y - v` escapes to infinity as `u -> 0`. `Disc = {4uv + 1 = 0}`,
  a hyperbola, i.e. a `C^*` with `chi_2 = 0`. `d_1 = d_2 = 1`,
  `m_1 = m_2 = 1`; the two components are **disjoint** and both smooth,
  fibre counts constant, so `Sp = empty`. LHS `= 0`,
  RHS `= 1 - (1*1 + 1*0) = 0`. This control is the one that kills
  `chi_i = 1` as a general hypothesis.
- **C5** `(xy, x)`: `mu = 1` (birational: `x = v`, `y = u/v`). The line
  `x = 0` is contracted to `(0,0)`. Chau C1 gives `-v`, so
  `S_F = {v = 0}`, `d_1 = 0`, `m_1 = 1`, `Sp = {(0,0)}` with `c_p = 1`.
  LHS `= 0`, RHS `= 0`. **Why the identity must be modified:** with a
  contracted curve, `Sigma -> S'` is no longer a local homeomorphism at
  the contracted fibre and `n_p` is infinite; the correct quantity is
  `chi(F^{-1}(p))`. Mutation M6 below replaces `c_p = 1` by `0` and the
  identity then fails, so this is not a free choice.
- **C6** `(x^2, y^2)`: `mu = 4`. Proper, `S_F = empty`,
  `Disc = {uv = 0}`, two lines crossing at the origin. `d_i = 2`,
  `m_i = 2`, `chi_i = 1`, `Sp = {(0,0)}` (a singular point of `S'`),
  `beta_1 = beta_2 = 1`, `n_{(0,0)} = 1`.
  LHS `= 4 - 1 = 3`, RHS `= 3 - (2*0 + 2*0) = 3`.

### 5.1 Verbatim output of `P-S01-E1-identity-controls.py`, lines 1-74

```text
======================================================================
C0 identity :  F = (x, y)
  Jacobian J = 1
  Chau C1, shear x=X+(1)Y: deg_X Res_Y = 1, lead coeff = -1
  Chau C1, shear x=X+(3/2)Y: deg_X Res_Y = 1, lead coeff = -1
  disc_y / elimination of critical set:
    image of {J=0} : [1]
  generic fibre over (2, 3) -> finite 1
  --- passport (declared, with parametrisation verified below) ---
    mu = 1, chi(X) = 1
    Sp = []
    LHS = 0   RHS = 0   ->  IDENTITY HOLDS
======================================================================
C0b shear :  F = (x, x**3 + y)
  Jacobian J = 1
  Chau C1, shear x=X+(1)Y: deg_X Res_Y = 1, lead coeff = 1
  Chau C1, shear x=X+(3/2)Y: deg_X Res_Y = 1, lead coeff = 9/4
  disc_y / elimination of critical set:
    image of {J=0} : [1]
  generic fibre over (2, 3) -> finite 1
  --- passport (declared, with parametrisation verified below) ---
    mu = 1, chi(X) = 1
    Sp = []
    LHS = 0   RHS = 0   ->  IDENTITY HOLDS
======================================================================
C1 (x,y^2) :  F = (x, y**2)
  Jacobian J = 2*y
  Chau C1, shear x=X+(1)Y: deg_X Res_Y = 2, lead coeff = 1
  Chau C1, shear x=X+(3/2)Y: deg_X Res_Y = 2, lead coeff = 1
  disc_y / elimination of critical set:
    image of {J=0} : [v]
  generic fibre over (2, 3) -> finite 2
  fibre over generic on Disc    (1, 0) -> 1 point(s): [(1, 0)]
  fibre over origin             (0, 0) -> 1 point(s): [(0, 0)]
  --- passport (declared, with parametrisation verified below) ---
    parametrisation check h1 = {v=0} param (t,0) eq(param) = 0
    mu = 2, chi(X) = 1
    component 1: m_i = 1, chi_i = 1, beta_i = 0
    Sp = []
    LHS = 0   RHS = 0   ->  IDENTITY HOLDS
======================================================================
C2 (x,y^3+xy) :  F = (x, x*y + y**3)
  Jacobian J = x + 3*y**2
  Chau C1, shear x=X+(1)Y: deg_X Res_Y = 3, lead coeff = 1
  Chau C1, shear x=X+(3/2)Y: deg_X Res_Y = 3, lead coeff = 1
  disc_y / elimination of critical set:
    image of {J=0} : [4*u**3 + 27*v**2]
  generic fibre over (2, 3) -> finite 3
  fibre over generic on Disc    (-3, -2) -> 2 point(s): [(-3, -2), (-3, 1)]
  fibre over cusp               (0, 0) -> 1 point(s): [(0, 0)]
  --- passport (declared, with parametrisation verified below) ---
    parametrisation check h1: 4u^3+27v^2, param (-3t^2,-2t^3) eq(param) = 0
    mu = 3, chi(X) = 1
    component 1: m_i = 1, chi_i = 1, beta_i = 1
    Sp = [('cusp (0,0)', 1)]
    LHS = 2   RHS = 2   ->  IDENTITY HOLDS
======================================================================
C3 F_1=(x,(x+1)y) :  F = (x, x*y + y)
  Jacobian J = x + 1
  Chau C1, shear x=X+(1)Y: deg_X Res_Y = 1, lead coeff = -u - 1
  Chau C1, shear x=X+(3/2)Y: deg_X Res_Y = 1, lead coeff = -3*(u + 1)/2
  disc_y / elimination of critical set:
    image of {J=0} : [u + 1, v]
  generic fibre over (2, 3) -> finite 1
  fibre over generic on S_F     (-1, 5) -> 0 point(s): []
  fibre over image of contracted line (-1, 0) -> POSITIVE DIMENSIONAL: {x: -1}
  --- passport (declared, with parametrisation verified below) ---
    parametrisation check h1 = {u+1=0} param (-1,t) eq(param) = 0
    mu = 1, chi(X) = 1
    component 1: m_i = 1, chi_i = 1, beta_i = 1
    Sp = [('(-1,0), fibre = line, chi = 1', 1)]
    LHS = 0   RHS = 0   ->  IDENTITY HOLDS
======================================================================
C4 F_2=(x,xy^2+y) :  F = (x, x*y**2 + y)
```

### 5.2 Verbatim output, lines 75-147 (mutation, negative and robustness controls)

```text
  Jacobian J = 2*x*y + 1
  Chau C1, shear x=X+(1)Y: deg_X Res_Y = 2, lead coeff = -u
  Chau C1, shear x=X+(3/2)Y: deg_X Res_Y = 2, lead coeff = -3*u/2
  disc_y / elimination of critical set:
    image of {J=0} : [4*u*v + 1]
  generic fibre over (2, 3) -> finite 2
  fibre over generic on S_F {u=0} (0, 5) -> 1 point(s): [(0, 5)]
  fibre over generic on Disc    (1, -1/4) -> 1 point(s): [(1, -1/2)]
  --- passport (declared, with parametrisation verified below) ---
    parametrisation check h1 = {u=0} param (0,t) eq(param) = 0
    parametrisation check h2 = {4uv+1=0} param (t,-1/(4t)) eq(param) = 0
    mu = 2, chi(X) = 1
    component 1: m_i = 1, chi_i = 1, beta_i = 0
    component 2: m_i = 1, chi_i = 0, beta_i = 0
    Sp = []
    LHS = 0   RHS = 0   ->  IDENTITY HOLDS
======================================================================
C5 (xy,x) contracted :  F = (x*y, x)
  Jacobian J = -x
  Chau C1, shear x=X+(1)Y: deg_X Res_Y = 1, lead coeff = -v
  Chau C1, shear x=X+(3/2)Y: deg_X Res_Y = 1, lead coeff = -3*v/2
  disc_y / elimination of critical set:
    image of {J=0} : [u, v]
  generic fibre over (6, 2) -> finite 1
  fibre over generic on S_F     (5, 0) -> 0 point(s): []
  fibre over image of contracted line (0, 0) -> POSITIVE DIMENSIONAL: {x: 0}
  --- passport (declared, with parametrisation verified below) ---
    parametrisation check h1 = {v=0} param (t,0) eq(param) = 0
    mu = 1, chi(X) = 1
    component 1: m_i = 1, chi_i = 1, beta_i = 1
    Sp = [('(0,0), fibre = line x=0, chi = 1', 1)]
    LHS = 0   RHS = 0   ->  IDENTITY HOLDS
======================================================================
C6 (x^2,y^2) :  F = (x**2, y**2)
  Jacobian J = 4*x*y
  Chau C1, shear x=X+(1)Y: deg_X Res_Y = 4, lead coeff = 1
  Chau C1, shear x=X+(3/2)Y: deg_X Res_Y = 4, lead coeff = 1
  disc_y / elimination of critical set:
    image of {J=0} : [u*v]
  generic fibre over (4, 9) -> finite 4
  fibre over generic on {u=0}   (0, 9) -> 2 point(s): [(0, -3), (0, 3)]
  fibre over generic on {v=0}   (4, 0) -> 2 point(s): [(-2, 0), (2, 0)]
  fibre over node               (0, 0) -> 1 point(s): [(0, 0)]
  --- passport (declared, with parametrisation verified below) ---
    parametrisation check h1 = {u=0} param (0,t) eq(param) = 0
    parametrisation check h2 = {v=0} param (t,0) eq(param) = 0
    mu = 4, chi(X) = 1
    component 1: m_i = 2, chi_i = 1, beta_i = 1
    component 2: m_i = 2, chi_i = 1, beta_i = 1
    Sp = [('node (0,0)', 1)]
    LHS = 3   RHS = 3   ->  IDENTITY HOLDS
======================================================================
MUTATION CONTROLS (each must FAIL)
  M1 C2 with the cusp dropped from Sp                  LHS=  0 RHS=  2  FAILS (mutation detected)
  M2 C2 with beta_1 = 0 (cusp branch not counted)      LHS=  2 RHS=  1  FAILS (mutation detected)
  M3 C4 with the non-proper line h1 omitted from S'    LHS=  0 RHS=  1  FAILS (mutation detected)
  M4 C4 with the discriminant C^* omitted from S'      LHS=  0 RHS=  0  holds (mutation NOT detected)
  M5 C6 with beta_i = 0 (crossing of the two lines missed) LHS=  3 RHS= -1  FAILS (mutation detected)
  M6 C5 contracted fibre counted as 0 isolated points  LHS=  1 RHS=  0  FAILS (mutation detected)
  M7 C1 with d_1 = mu (no sheet loss along the discriminant) LHS=  0 RHS=  1  FAILS (mutation detected)
  M8 C6 with chi_i = 0 (lines mistaken for C^*)        LHS=  3 RHS=  7  FAILS (mutation detected)
======================================================================
NEGATIVE CONTROL: master identity chi(X)-chi(Sigma) = mu(1-chi(S')) needs
  S' to contain the DISCRIMINANT, not only the non-proper set.
  C1 = (x,y^2): S_F = empty. Taking S' = S_F = empty would give
  chi(A^2) = mu*chi(A^2), i.e. 1 = 2  -> FALSE, as required.
  With S' = {v=0}: chi(Sigma)=chi({y=0})=1, so 1-1 = 2*(1-1) = 0  -> holds.
======================================================================
ROBUSTNESS CONTROLS (enlarging Sp by a non-special point must NOT break it)
  R1 C1 with Sp={(0,0)} adjoined (n_p=d_1=1, beta_1=1) LHS=  1 RHS=  1  holds (mutation NOT detected)
  R2 C1 with Sp={(0,0),(1,0)} adjoined (beta_1=2)      LHS=  2 RHS=  2  holds (mutation NOT detected)
  R3 C6 with the two smooth points (0,9),(4,0) adjoined LHS=  7 RHS=  7  holds (mutation NOT detected)
  R4 C4 with (0,5) on h1 and (1,-1/4) on h2 adjoined   LHS=  2 RHS=  2  holds (mutation NOT detected)
```

## 6. Reading of the mutation, negative and robustness controls

- **M1** (drop the cusp from `Sp` on C2): `0 != 2`. Detected.
- **M2** (`beta_1 = 0` at the cusp): `2 != 1`. Detected.
- **M3** (omit the non-proper line of C4 from `S'`): `0 != 1`. Detected.
- **M4** (omit the `C^*` branch component of C4 from `S'`): `0 = 0`,
  **NOT detected**. This is honest and instructive: omitting a component
  with `chi_i = beta_i` leaves both sides unchanged, because such a
  component contributes `m_i (chi_i - beta_i) = 0` to the right-hand side
  and nothing to the left. The identity is therefore **blind to
  `chi_i = beta_i` components**, e.g. to a smooth `C^*` component of the
  branch locus with no special point on it. This is a genuine limitation
  of (E1) as a diagnostic and is recorded as such. It does **not** make
  the theorem wrong: the theorem is stated for `S' superset S_F u Disc_F`,
  and the computation only shows that in this instance the *smaller* `S'`
  happens to satisfy the identity too. Checked by hand: the master form
  (M) is **also** satisfied by the smaller `S' = {u=0}` on C4, since
  `Sigma = {x=0}` has `chi = 1` and `1 - 1 = 2(1 - 1)`. So dropping a
  `chi_i = beta_i` component is invisible to (M) as well, and the branch
  locus can only be *detected* by (M) when it carries nonzero
  `chi_i - beta_i` -- which is exactly what the negative control on C1
  (`chi_1 = 1`, `beta_1 = 0`) exhibits.
- **M5** (forget that the two lines of C6 cross): `3 != -1`. Detected.
- **M6** (count the contracted fibre of C5 as `0` isolated points instead
  of `chi = 1`): `1 != 0`. Detected. This is the control that pins the
  contracted-curve modification.
- **M7** (`d_1 = mu` on C1, i.e. no sheet loss along the branch curve):
  `0 != 1`. Detected.
- **M8** (`chi_i = 0` on C6, lines mistaken for `C^*`): `3 != 7`.
  Detected.
- **Negative control**: on C1 the non-proper set is empty while the branch
  curve is not; taking `S' = S_F = empty` makes the master identity (M)
  read `chi(A^2) = mu chi(A^2)`, i.e. `1 = 2`. So the branch locus cannot
  be dropped from `S'` in the general version. (For a Keller pair the
  branch locus is empty, which is precisely why the Keller form is
  hypothesis-free in this respect.)
- **R1-R4**: enlarging `Sp` by ordinary smooth points with `n_p = d_i`
  leaves both sides equal (Lemma 4), on three different controls and with
  up to two adjoined points per component.

## 7. The Kulikov control: an etale degree-3 map with `chi(source) = 4`

Script: `P-S01-E1-identity-kulikov.py`. Exact command:

```
cd /tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock
python3 P-S01-E1-identity-kulikov.py
```

Output saved as `run-kulikov.out` (79 lines), pasted below with **one
truncation**, marked in place: the fibre over a point off `S'` consists of
three conjugate algebraic points whose radical expressions run to several
hundred characters; the script prints them as
"algebraic of degree > 1 (expression suppressed)" and prints the count.

### 7.1 What was recovered from the repository, and what was computed here

Searched: `grep -ril kulikov /home/ert/proj/jc2/research /home/ert/proj/jc2/docs`
(20 files), node `R30_SOURCE_COHOMOLOGY_GLOBAL_CONTROL` in
`docs/proof-graph.yaml:5735`, and
`research/r30-general-polar-rules/frontier-survivor-gluing-20260919/07-strong-global-control-and-second-cohomology.md`.

The repository **does** carry explicit equations, in section 4 of note 07:
the quadratic net `Q_i = 3 X_i^2 - X1X2 - X1X3 - X2X3` (`i = 1,2,3`), the
chosen conic `q = Q1 + 2 Q2 + 3 Q3`, the blow-up `Z = Bl_p(P^2)` at
`p = (1:1:1)`, the surface `X_K = Z \ (R~ u C~)` with `R` the Jacobian
cubic, and the target coordinates `U = Q1/q`, `V = Q2/q`. That is a
complete description of a degree-3 unramified map `Phi: X_K -> A^2`, so the
test requested by the task **is** possible. Everything below was
recomputed from scratch here; the repository's own checker
(`check_sc3_quadratic_net.py`) was **not** run and is not relied on.

Independently verified here (Section 1-2 of the script output):
`r` is an irreducible cubic; `p` is an ordinary node of `R` (gradient zero,
Hessian `[[4,-2],[-2,4]]`, determinant `12 != 0`); the branch tangents at
`p` satisfy `t^2 - t + 1 = 0`; `C = {q = 0}` is smooth, passes through `p`
with tangent `t = 0`, hence is transverse to **both** branches; the base
locus of the net is exactly `{p}` and `p` is a **simple** base point
(`grad Q1(p) = (4,-2)`, `grad Q2(p) = (-2,4)`, determinant `12 != 0`), so
`deg Phi = 2*2 - 1 = 3`.

### 7.2 Why `S' = D := Phi(R~)` and why the map is etale of degree 3

`Phi^*(target line at infinity) = 2H - E = [C~]` as a divisor (the total
transform of the conic `C` is `C~ + E`), so `Phi^{-1}(A^2) = Z \ C~`, which
is **proper** over `A^2` because `Z` is complete. The ramification divisor
of `Phi` on `Z` is `K_Z - Phi^* K_{P^2} = (-3H+E) + 3(2H-E) = 3H - 2E =
[R~]`; `E` is **not** in it. Hence `X_K = (Z \ C~) \ R~` maps to `A^2`
unramified, of degree 3, and fails to be proper exactly over
`D = Phi(R~) cap A^2`. So `S' = D`, a single irreducible component, and
`Disc = empty` on `X_K` (this is the sense in which the Kulikov surface is
an "etale non-finite" control).

### 7.3 The computed passport

Parametrizing `R` by the lines through its node (`a = 1+s`, `b = 1+sw`)
gives `R^nu = P^1_w` and

    U(w) = (w-1)^2 / g(w),   V(w) = w^2 (w-1)^2 / g(w),
    g(w) = 2w^4 - 4w^3 + 6w^2 - 2w + 1   (squarefree, degree 4).

`D` is the irreducible **quartic**
`U^4 + 8U^3V - 2U^3 + 24U^2V^2 - 6U^2V + U^2 + 8UV^3 - 2UV + 4V^4 - 4V^3 + V^2 = 0`.
Since `[R~].[Phi^* line] = (3H-2E).(2H-E) = 4 = deg D`, the map
`Phi|_{R~}` is **birational** onto `D`.

`Phi|_{R~}` is moreover **injective**: every point of `R~` is a
ramification point, so has local degree `>= 2`; two of them in one fibre
would need degree `>= 4 > 3`. Consequently `D` is **unibranch at every
point**, `D^nu = R~` minus the points over the target line at infinity,
and those are exactly the four simple roots of `g` (which are `R~ n C~`,
the four transverse intersections of note 07). Hence

    chi_1 = chi(D^nu cap A^2) = chi(P^1) - 4 = -2,

and `beta_1 = |Sp|` (one branch per special point).

The same degree argument gives `n_p in {0,1}` for every `p in D`, with
`n_p = 0` exactly at the totally ramified points. The script finds
`Sing(D) cap A^2 = {(0,0), (1,0), (0,1/2)}`, the images of the three
coordinate points `(0:0:1), (1:0:0), (0:1:0)` (the net is `S_3`-symmetric;
`q` is not, which is why the three images look unrelated), and at each the
whole residual fibre is a single point lying on `R~`, so `n_p = 0`. Over a
generic point of `D` the fibre is one double point on `R~` plus one simple
point in `X_K`, so `d_1 = 1`, `m_1 = 2`.

`chi(X_K) = chi(Z) - chi(R~ u C~) = 4 - (2 + 2 - 4) = 4`. Cross-check
against the repository: note 07 and node `R30_SOURCE_COHOMOLOGY_GLOBAL_CONTROL`
give `dim H^2_dR(X_K) = 3` with `X_K` simply connected and connected, so
`chi = 1 - 0 + 3 = 4`. The two routes agree; this is an independent
confirmation of that node's Betti number, obtained here without any de Rham
argument.

### 7.4 The test

    LHS = sum_{p in Sp} (mu - n_p) = 3*3 - 0 = 9
    RHS = (mu - chi(X_K)) - m_1 (chi_1 - beta_1) = (3 - 4) - 2(-2 - 3) = 9

**The identity holds.** Mutations: replacing `chi(X_K)` by `chi(A^2) = 1`
gives RHS `= 12 != 9`; replacing `chi_1 = -2` by `1` (pretending `D^nu` is
`A^1`, i.e. pretending Jelonek's polynomial-curve conclusion applies)
gives RHS `= 3 != 9`. So the test is **not** vacuous: it separates the
Kulikov source from `A^2` by exactly `chi(X_K) - 1 = 3`.

Unstratified cross-check: `chi(D) = chi_1 - beta_1 + |Sp| = -2`,
`chi(Sigma) = d_1(chi_1 - beta_1) + sum n_p = -5`, and
`chi(X_K) - chi(Sigma) = 4 - (-5) = 9 = mu(1 - chi(D)) = 3(1+2)`.

### 7.5 Verbatim output of `P-S01-E1-identity-kulikov.py`, lines 1-40

```text
1. NET AND RAMIFICATION CUBIC
   q  = 3*X1**2 - 6*X1*X2 - 6*X1*X3 + 6*X2**2 - 6*X2*X3 + 9*X3**2
   r  = X1**2*X2 + X1**2*X3 + X1*X2**2 - 6*X1*X2*X3 + X1*X3**2 + X2**2*X3 + X2*X3**2
   r irreducible : True
   r(p)=0, grad r(p)=[0, 0], Hess r(p)=[[4, -2], [-2, 4]], det Hess=12  -> ordinary node
   q(p)=0, grad q(p)=[-6, 0] ; C smooth (groebner of q,q_a,q_b): [1]
   base locus of the net : [X1**2 - X3**2, X1*X2 + X1*X3 + X2*X3 - 3*X3**2, X1*X3**2 - X3**3, X2**2 - X3**2, X2*X3**2 - X3**3]
   grad Q1(p)=[[4, -2]], grad Q2(p)=[[-2, 4]], det=12 -> p is a SIMPLE base point, deg Phi = 2*2 - 1 = 3

2. BRANCH TANGENTS AT p AND TRANSVERSALITY OF C
   branch tangent equation (direction tt = da/db) : 2*(tt**2 - tt + 1)  roots of -(tt**2 - tt + 1)/36
   tangent of C at p : da = 0  (grad q(p) = (-6,0)), tt = 0, not a root of tt^2-tt+1 -> C transverse to BOTH branches

3. PARAMETRISATION OF R BY LINES THROUGH THE NODE, AND D = Phi(R)
   s(w) = (-2*w**2 + 2*w - 2)/(w**2 + w)  a(w) = -(w - 2)*(w - 1)/(w*(w + 1))  b(w) = -(w - 1)*(2*w - 1)/(w + 1)
   r(a(w),b(w)) = 0
   U(w) = (w - 1)**2/(2*w**4 - 4*w**3 + 6*w**2 - 2*w + 1)    V(w) = w**2*(w - 1)**2/(2*w**4 - 4*w**3 + 6*w**2 - 2*w + 1)
   g(w) = denominator = 2*w**4 - 4*w**3 + 6*w**2 - 2*w + 1   squarefree: True  deg = 4
   q(a(w),b(w)) = 12*(w**2 - w + 1)*(2*w**4 - 4*w**3 + 6*w**2 - 2*w + 1)/(w**2*(w + 1)**2)
   -> on Z the strict transforms R~ and C~ meet exactly over the 4 simple
      roots of g (the factor w^2-w+1 is the pair R~ ^ E, where q-pullback
      as a section of Phi^*(line) = C~ does NOT vanish: U,V finite there).
   implicit equation of D (degree 4, irreducible: True):
      U**4 + 8*U**3*V - 2*U**3 + 24*U**2*V**2 - 6*U**2*V + U**2 + 8*U*V**3 - 2*U*V + 4*V**4 - 4*V**3 + V**2
   deg D = 4 = [R~].[Phi^*line] = (3H-2E).(2H-E)  ->  Phi|_R~ is BIRATIONAL

4. SINGULAR LOCUS OF D IN A^2
   groebner(D, D_U, D_V) = [U**2 + 4*U*V - U + 6*V**3 - 5*V**2 + V, 4*U*V**2 + 2*V**3 - V**2, 4*V**4 - 4*V**3 + V**2]
   Sing(D) ^ A^2 = [(0, 0), (0, 1/2), (1, 0)]

5. FIBRES OF Phi IN Z AND IN X_K
   D(1/21,4/21) = 0 (w = 2 on R~)
   fibre over GENERIC point of D           (U,V)=(1/21,4/21)
      1+2U+V = 9/7  ->  extra point on E: False
      affine (a,b)=(-1/2,1)              in X_K
      affine (a,b)=(0,-1)                on R~  -> DELETED from X_K
      affine (a,b)=(1,1)                 BASE POINT p (not in the residual fibre)
      distinct residual points in X_K : n_p = 1
   fibre over a point OFF D                (U,V)=(1/3,1/7)
      1+2U+V = 38/21  ->  extra point on E: False
```

### 7.6 Verbatim output, lines 41-79

```text
      affine (a,b)=(1,1)                 BASE POINT p (not in the residual fibre)
      affine point, algebraic of degree > 1 (expression suppressed) in X_K
      affine point, algebraic of degree > 1 (expression suppressed) in X_K
      affine point, algebraic of degree > 1 (expression suppressed) in X_K
      distinct residual points in X_K : n_p = 3
   fibre over SINGULAR point of D          (U,V)=(0,0)
      1+2U+V = 1  ->  extra point on E: False
      affine (a,b)=(0,0)                 on R~  -> DELETED from X_K
      affine (a,b)=(1,1)                 BASE POINT p (not in the residual fibre)
      distinct residual points in X_K : n_p = 0
   fibre over SINGULAR point of D          (U,V)=(1,0)
      1+2U+V = 3  ->  extra point on E: False
      affine (a,b)=(1,1)                 BASE POINT p (not in the residual fibre)
      infinity (1:0:0)                   on R~  -> DELETED from X_K
      distinct residual points in X_K : n_p = 0
   fibre over SINGULAR point of D          (U,V)=(0,1/2)
      1+2U+V = 3/2  ->  extra point on E: False
      affine (a,b)=(1,1)                 BASE POINT p (not in the residual fibre)
      infinity (0:1:0)                   on R~  -> DELETED from X_K
      distinct residual points in X_K : n_p = 0

6. EULER DATA AND THE IDENTITY
   chi(Z) = 4, chi(R~ u C~) = 2+2-4 = 0, chi(X_K) = 4
   S' = D (one component). Phi|_R~ birational and INJECTIVE (a fibre of a
   degree-3 map cannot contain two points of the ramification divisor),
   so D is unibranch everywhere and D^nu = R~ minus the 4 points of R~ ^ C~.
   chi_1 = chi(D^nu ^ A^2) = chi(P^1) - 4 = -2
   mu = 3, d_1 = 1, m_1 = 2, beta_1 = 3, |Sp| = 3
   Sp with n_p : [('(0, 0)', 0), ('(0, 1/2)', 0), ('(1, 0)', 0)]
   LHS = sum (mu - n_p)                    = 9
   RHS = (mu - chi(X_K)) - m_1(chi_1-beta_1) = 9
   -> IDENTITY HOLDS

   cross-check, unstratified master form  chi(X_K) - chi(Sigma) = mu (1 - chi(S')):
     chi(D) = -2, chi(Sigma) = -5, LHS = 9, RHS = 9 -> HOLDS

   MUTATION: if chi(X_K) were replaced by chi(A^2) = 1 (i.e. if the source
   were wrongly taken to be the plane), RHS = 12 != LHS = 9 -> detected.
   MUTATION: chi_1 = 1 (D^nu wrongly taken to be A^1): RHS = 3 -> detected.
```

## 8. First unsupported step, and what is only asserted

No step of the proofs of (M), (E1-gen), (E1) or Corollaries A-D is
unsupported; they are elementary consequences of (T1), (T2), Lemma 1 and
Jelonek. The items below are the places where this packet relies on
something it did not prove, in order of how load-bearing they are.

1. **Jelonek [JEL93-T15], imported.** The repository record
   (`docs/literature-statements.yaml`, `JEL93-T15`, read primary-text,
   QUOTED-CHECKED) states "`S` is empty or a **uniruled** hypersurface";
   the repository's `our_notation` line adds "every component rational".
   Corollary E1 needs the stronger "`h_i^nu = A^1`", i.e. every component
   is the image of a nonconstant polynomial map `A^1 -> A^2`. For a
   *curve*, `C`-uniruled in Jelonek's sense means exactly that, but this
   refinement was **not re-read in the primary text here**. Marked
   *verify at theorem level*. Nothing else in this packet depends on it:
   (M) and (E1-gen) are independent of Jelonek.
2. **(T2) Hardt/Verdier generic triviality** is used only in the general
   theorem. For the Keller case there is the elementary substitute given
   after Lemma 3 (local homeomorphism plus constant fibre cardinality
   implies covering), which is proved here in full.
3. **The Kulikov surface itself.** That `X_K` is affine, factorial,
   simply connected with only constant units is *imported* from
   `R30_SOURCE_COHOMOLOGY_GLOBAL_CONTROL` (which imports it from Adjamagbo
   / Kulikov 1993) and is **not** used in Section 7: the Euler test uses
   only the explicit equations, `chi(Z) = 4` and the intersection numbers,
   all recomputed here. What is imported and *not* re-derived is the
   assertion that this `X_K` is the surface Kulikov constructed. The
   arithmetic of Section 7 stands independently of that attribution.
4. **The framework's `m_i = sum e_j f_j`** is reconciled with `mu - d_i`
   in Lemma 2, which assumes the framework's Zariski normalization picture
   (`Spec B -> Y` an open immersion, `pi` finite of degree `mu`, boundary
   a union of divisors `E_j` with well-defined `e_j, f_j` over a generic
   point of `h_i`). That picture is taken from the framework as given.

## 9. Literature comparison

- **This is standard topology, applied exactly.** The master identity (M)
  is nothing but multiplicativity of `chi_c` on the etale part of a
  dominant map plus additivity. Statements of essentially this shape
  appear in the non-properness literature (Jelonek's series on the set of
  points at which a polynomial map is not proper; Le-Weber-type Euler
  characteristic arguments for polynomial maps). **Priority is not
  verified here**; novelty of (M) is recorded as UNRESOLVED and should be
  treated as "known unless shown otherwise".
- **Relation to CHAU99-THMC** (`Nguyen Van Chau, Ann. Polon. Math. 71
  (1999), Theorem C`, recorded read primary-text): that theorem is the
  *fibrewise* Euler statement `deg P (chi_Q - mu) = deg Q (chi_P - mu)`,
  i.e. the framework's (ESC) corollary. It is a different identity, over
  the generic fibres of `P` and `Q`; (E1) lives over the non-proper set.
  They are compatible and independent; this packet does not touch (ESC).
- **Relation to (E2)** (`R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY`,
  INDEPENDENT-PASS with scope): see 4.2. Corollary B reaches (E2)'s
  numerical conclusion `sum_i m_i <= mu - 1` under strictly weaker
  hypotheses in the smooth case and **corrects** it in the singular case.
  This is the single concrete place where the present packet could be
  consumed by the existing programme. No claim is made that (E2)'s
  *local excess* decomposition (`epsilon_q`) follows from (E1); it does
  not.
- **Route-ledger / blocked-inference check.** `docs/route-ledger.md` was
  grepped for `euler`, `chi(`, `jelonek`, `nonproper set`, `additivity`:
  every "Euler" hit in the ledger refers to the *Euler derivation / Euler
  polar / Euler resonance* mechanism of the R30 polar programme, not to
  the Euler characteristic, except the Y2 block at "Y2 central collisions
  and global Euler budget (review 165)", which is (E2). The single
  `blocked_inferences` block of `docs/proof-graph.yaml` was read; no entry
  concerns Euler characteristics, non-properness stratification, or
  topological sheet counting. So (E1) is not a retired route.

## 10. Honest assessment

(E1) is a correct, hypothesis-light, exactly testable bookkeeping
identity. It is **not** a mechanism: it holds for every dominant
polynomial map of surfaces, Keller or not, and vanishes identically on
automorphisms. Its use is to constrain the passport of a hypothetical
counterexample (Corollaries B, C, D) and to catch arithmetic errors in
passport proposals, which mutations M1-M3, M5-M8 show it does. Its blind
spot is components with `chi_i = beta_i` (mutation M4); the sharper test
there is the master form (M), which requires `chi(Sigma)` and not just the
passport integers.

JC2 remains open. Nothing in this packet excludes any degree, any `mu`,
any passport with singular `S_F`, or any family.

## 11. Files

- `P-S01-E1-identity.md` (this packet)
- `P-S01-E1-identity-controls.py`, output `run-controls.out` (147 lines)
- `P-S01-E1-identity-kulikov.py`, output `run-kulikov.out` (79 lines)

All under
`/tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock/`.
The repository `/home/ert/proj/jc2` was read only; nothing was written,
committed or pushed there.
