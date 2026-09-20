# P-INV-A-topology-1 — Integral homology of the etale cover as a passport filter

Author route: Opus 5 executor for idea `INV-A-topology-1`, 20 September 2026.
Repository `/home/ert/proj/jc2` was read only. All writes are under
`scratchpad/unblock/`.

**Status: EXACT-COMPUTATION**, resting on one **PROVED-HERE** lemma (L1) and one
**PROVED-HERE** corollary (L2). The enumeration is a *finite filter on
(D, rho)* for a list of *model* branch divisors; it is **not** a Keller
exclusion and **not** a proof or disproof of JC2.

**READ SECTION 10 FIRST.** After completing the computation I found that this
idea is largely **already in the repository** as
`UNBLOCK_20260920_MONODROMY_NECESSARY_CONDITIONS`
(`docs/proof-graph.yaml:8688`, AUTHOR-PROOF, `review: pending`) and
`docs/route-ledger.md:4640-4641`, committed in this same round after the
screener's greps were taken. The torsion condition and a trefoil-cover
computation of degree 2..6 with a GAP oracle are already recorded, and the
cuspidal nonproper set is already a "known-impossible calibration" excluded by
Chau. What remains of this packet is an **independent replication** of that
unreviewed node, an extension to `mu = 7, 8` and four further model divisors,
and one condition (L2) that is **not** the recorded one and appears sharper.

## 0. Verdict up front (the question the task demanded be answered explicitly)

> Was ANY admissible rho rejected?

**YES.** The idea is **NOT** `REFUTED-AS-USELESS`.

Over the five model divisors and `mu <= 8`, of **437** admissible monodromies
(up to `S_mu`-conjugacy) **326** are rejected by integral torsion in `H_1`
alone. A further test that fell out of the same data — the **rank** test (L2),
which I had to prove because the enumeration produced ranks that are
geometrically impossible — rejects **91** more, leaving **20** survivors, five
of which are the trivial `mu = 1` cases. Exact counts are in sections 4-5 with
the pasted script output.

For `D` = the cuspidal cubic, `G = B_3` (a classical plane-curve complement,
but see section 10: already excluded outright by Chau, so a calibration and
not a gain) the result is: of the 9 admissible `rho` with `mu <= 8`, **7**
are rejected (2 by torsion, 5 by rank); one of the two survivors is the
trivial `mu = 1` case, and the only surviving nontrivial passport is `mu = 8` with meridian cycle type
`(3,3,1^2)`, i.e. `d_1 = 2`, `m_1 = 6`, `rank H_1 = 2 = d_1` exactly saturated.
In particular `mu in {2,3,4,5,6,7}` is empty for that model.

## 1. What this packet does NOT claim

1. It does **not** exclude any polynomial Keller pair. Per
   `docs/proof-graph.yaml:7833` `target_curve_permutation_control_never_polynomial_keller`,
   a target-curve/permutation datum is never a polynomial Keller counterexample
   or exclusion. Everything below is a filter on passports.
2. It does **not** establish that any of the five model groups is realised as
   `pi_1(T - S_F)` for an actual Keller pair. The `CUSP` model is the only one
   whose divisor is certainly a plane-curve complement group in the classical
   literature *and* Chau-legal in shape (section 7); the other four are
   Zariski–van Kampen *model* presentations attached to braid-monodromy words
   with the named local types, and their realisability as an affine plane curve
   is an open side question I did not settle.
3. `H_1` torsion-freeness is **not** a detector: it does not vanish exactly for
   automorphisms. It is a `Z`-module invariant of `(D, rho)` computed without
   any reference to invertibility. (That was the admissibility requirement (a)
   in `00-framework.md` section 4, and it is met.)
4. No claim is made that `mu <= 8` is the relevant range for a counterexample.
   `mu = [L:K]` is a field degree, not a polynomial degree; Heitmann's
   `K = gcd(deg P, deg Q) >= 16` says nothing about `mu` and I did not find a
   repository record bounding `mu` from below. The range is what is computable
   today, no more.
5. `H_1(X - Sigma)` is the homology of the *complement in the source*. It is
   not the homology of `Sigma`, not the homology of any normalisation, and the
   rank is the number of irreducible components of `Sigma`, not of `S_F`.

## 2. Setting and the exact statement

Notation of `00-framework.md` section 1. `F = (P,Q): X = A^2 -> T = A^2` Keller,
`S_F` the nonproper set with components `h_1..h_k`, `Sigma = F^{-1}(S_F)`,
`mu = [L:K]`, `m_i` the missing weight over `h_i`, `d_i = mu - m_i`.

Classical inputs used, all already in the framework / ledger:

- (C1) `F: X - Sigma -> T - S_F` is finite etale of degree `mu`, hence a
  covering map. [framework section 1; `S_F` is by definition where `F` fails to
  be proper, and `F` is etale everywhere by Keller.]
- (C2) `Sigma -> S_F` is finite and unramified (`F` is a local analytic
  isomorphism), of degree `d_i` over `h_i`. [framework section 1.]
- (C3) Meridians normally generate `pi_1(C^2 - C)` for a reduced affine plane
  curve `C` (Zariski). Used only through its abelianised consequence.
  [`route-ledger.md:234`, `:2347`.]
- (C4) The meridian of `h_i` acts on the `mu` sheets with cycle type
  `(1^(d_i), e_j^(f_j))`, the fixed points including retained sheets and
  unramified missing sheets. [framework section 3 (TOP).]
- (E2) `sum_i m_i <= mu - 1`. [`R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY`,
  INDEPENDENT-PASS with scope; framework section 1.]

Write `G := pi_1(T - S_F)`, `rho: G -> S_mu` the sheet monodromy,
`H := rho^{-1}(Stab(1))` of index `mu`.

**Theorem (this packet, from L1 + L2 below).** For every Keller pair,
```
    H^ab  is free abelian,  and   k <= rank H^ab <= sum_i d_i <= sum_i fix(rho(m_i)).
```
Consequently any `(D, rho)` for which the Reidemeister–Schreier/Fox
abelianisation of the index-`mu` subgroup has a nontrivial elementary divisor,
or has rank outside `[k, sum_i fix(rho(m_i))]`, is an impossible passport.

## 3. The two lemmas

### L1 (PROVED-HERE). `H_1(C^2 - C; Z) = Z^n` for a reduced affine plane curve `C` with `n` components

Let `C = C_1 u ... u C_n` be reduced with defining polynomials `f_1,...,f_n`
(irreducible, pairwise non-associate), `U := C^2 - C`.

*Proof.* Each `f_i: U -> C^*` induces `w_i := (f_i)_*: H_1(U;Z) -> H_1(C^*;Z) = Z`
(winding number of `f_i` along a loop). Put `w = (w_1,...,w_n): H_1(U) -> Z^n`.

Let `mu_j in H_1(U)` be the class of a meridian of `C_j` (a small positively
oriented loop around a smooth point of `C_j`, in a transverse slice). All
meridians of `C_j` are conjugate in `pi_1(U)`, hence give one class `mu_j` in
`H_1(U)`. Locally at a smooth point of `C_j`, `f_j` is a coordinate and
`f_i (i != j)` is a nonvanishing unit, so `w(mu_j) = e_j`, the `j`-th standard
basis vector. Therefore `w` is surjective and the map `phi: Z^n -> H_1(U)`,
`e_j |-> mu_j`, satisfies `w . phi = id`, so `phi` is injective.

By (C3) the meridians normally generate `pi_1(U)`; a normally generating set
maps onto a generating set of the abelianisation, and all meridians of `C_j`
give the single class `mu_j`. Hence `phi` is surjective. So `phi` is an
isomorphism and `H_1(U;Z) = Z^n`, free of rank `n`. ∎

Keller input location: `X = A^2` is used here and nowhere else in the argument.
This is exactly the hypothesis the Kulikov control (`R30_SOURCE_COHOMOLOGY_GLOBAL_CONTROL`,
an unramified degree-3 map to `A^2` from a *different* factorial simply
connected rational affine surface) is allowed to violate, so L1 is not formally
empty.

### L2 (PROVED-HERE). The rank bound

`Sigma` is pure one-dimensional: `F` is quasi-finite (etale), so
`dim Sigma = dim S_F = 1`, and by (C2) `Sigma` is etale-locally isomorphic to
`S_F`, so it has no isolated or embedded points. `X - Sigma` is connected
(complement of a curve in `A^2`), and by (C1) it is the connected covering of
`T - S_F` with `pi_1 = H`. Hence by L1

```
    H^ab = H_1(X - Sigma; Z) = Z^(#comp Sigma),  in particular torsion free.
```

Every component of `Sigma` is one-dimensional and maps finitely onto some
`h_i`; by (C2) `Sigma_i := Sigma ∩ F^{-1}(h_i) -> h_i` is finite of degree
`d_i`, so `Sigma_i` has at most `d_i` components, and at least one because
`d_i >= 1` by (E2). Therefore `k <= #comp Sigma <= sum_i d_i`.

Finally by (C4) `mu - m_i = d_i` and the fixed points of `rho(m_i)` are the
`d_i` retained sheets *plus* the unramified missing sheets, so
`d_i <= fix(rho(m_i))`; using `fix` is the weakest, most permissive
`rho`-visible form. ∎

*Consistency check of L2 against the repository Y1 adapter:* for `(x^3,y)` with
target complement `(C^*)^2` and `H = <a^3, b>` of index 3, `Sigma = {xy = 0}`
has 2 components and the computation gives `H_1(H) = Z^2` — rank 2, torsion
free (control C2/V2 below).

### What is rho-visible, and why the filter is a *weakening*

`rho` sees `moved(rho(m_i))`, not `m_i`, because missing *unramified* sheets
(`e_j = 1`) are invisible fixed points. So I impose only

- (A1) `rho` transitive;
- (A2) `fix(rho(m_i)) >= 1` for every component  [implied by `d_i >= 1`];
- (A3) `sum_i moved(rho(m_i)) <= mu - 1`  [implied by (E2) `sum_i m_i <= mu-1`];

each of which is implied by, and weaker than, the true passport condition. A
rho rejected under these weaker hypotheses is genuinely impossible; the
admissible set is an over-estimate, which is the safe direction.

## 4. The five model divisors and their groups

Each `G` below is the Zariski–van Kampen presentation on the meridians of one
generic fibre of a proper projection, for a braid-monodromy word with the named
local types. `braid(u,v)` is the relator `u v u (v u v)^(-1)` (a cusp),
`comm(u,v)` the relator `[u,v]` (a node / unlinked pair).

| key | `D` | `G` | components (meridian classes) |
|---|---|---|---|
| `NODE` | two transverse smooth branches `xy = 0` | `<a,b | [a,b]> = Z^2` | `{a}`, `{b}` (`k=2`) |
| `CUSP` | cuspidal cubic `x^2 = y^3` | `<a,b | aba=bab> = B_3` | `{a,b}` (`k=1`) |
| `TWOCUSP` | irreducible, 3 strands, two cusps | `<a,b,c | aba=bab, bcb=cbc>` | `{a,b,c}` (`k=1`) |
| `CUSPTRANS` | cuspidal curve + unlinked transverse component | `<a,b,c | aba=bab, [a,c], [b,c]> = B_3 x Z` | `{a,b}`, `{c}` (`k=2`) |
| `CUSPNODE` | cuspidal curve + component meeting it in one node | `<a,b,c | aba=bab, [b,c]>` | `{a,b}`, `{c}` (`k=2`) |

Only `NODE` and `CUSP` are certainly complements of actual affine plane curves:
`pi_1(C^2 - {xy=0}) = pi_1((C^*)^2) = Z^2`, and `pi_1(C^2 - {x^2=y^3}) = B_3`
(Zariski; `C^2` minus the cusp is homotopy equivalent to the trefoil
complement, verified below through the Alexander polynomial `t^2 - t + 1`).
The other three are **models**; I did not verify that a plane curve realises
exactly those braid-monodromy words, and a rejection there is a rejection of
the model, not of a curve. This is stated again in the verdict.

Meridians of one component are conjugate in `G`, so they have equal cycle type;
the enumeration asserts this and would abort otherwise.

## 5. The computation

Three independent implementations were written and cross-checked.

- **Method 1** — Reidemeister–Schreier spanning tree in the coset graph, Fox
  tracing of `t r t^(-1)` for every coset `t` and relator `r`, columns for the
  tree edges deleted, then `sympy.matrices.normalforms.smith_normal_form` over
  `ZZ`. File `P-INV-A-topology-1-core.py`.
- **Method 2** — equivariant chain complex of the presentation 2-complex:
  `C_2 = Z^(|R| mu) -> C_1 = Z^(|X| mu) -> C_0 = Z^mu`. `d_1` is the incidence
  matrix of a connected graph, so `ker d_1` is a saturated summand of rank
  `|X| mu - (mu-1)`; hence torsion `H_1` = torsion of `coker d_2` with **no**
  tree deletion, and `rank H_1 = (|X| mu - rank d_2) - (mu - 1)`. No Schreier
  transversal appears. File `P-INV-A-topology-1-verify.py`.
- **Method 3** — sympy's own `sympy.combinatorics.fp_groups.reidemeister_presentation`
  on the subgroup generated by the Schreier words, abelianised by a plain
  exponent-sum matrix. Third-party code path. File
  `P-INV-A-topology-1-thirdparty.py`.

Enumeration: the first generator is pinned to one representative per cycle type
of `S_mu`; the remaining generators are enumerated through the defining
relation (`braid`, `commuting`, or a centraliser), then admissible tuples are
deduplicated by conjugation under the centraliser of the pinned generator. This
is exact deduplication up to `S_mu`-conjugacy, and `H_1(H)` is a conjugacy
invariant because conjugating `rho` replaces `H` by a conjugate subgroup.

## 6. Controls (positive, negative, mutation) — exact commands and output

### 6.1 Machinery controls

```
$ cd /tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock
$ python3 P-INV-A-topology-1-controls.py
```
```
sympy 1.14.0

=== C1  structural control: free group F_n, Nielsen-Schreier rank mu(n-1)+1 ===
PASS F_2 index 1: got (2, [])  expected (2, [])
PASS F_3 index 1: got (3, [])  expected (3, [])
PASS F_2 index 2: got (3, [])  expected (3, [])
PASS F_3 index 2: got (5, [])  expected (5, [])
PASS F_2 index 3: got (4, [])  expected (4, [])
PASS F_3 index 3: got (7, [])  expected (7, [])
PASS F_2 index 4: got (5, [])  expected (5, [])
PASS F_3 index 4: got (9, [])  expected (9, [])
PASS F_2 index 5: got (6, [])  expected (6, [])
PASS F_3 index 5: got (11, [])  expected (11, [])
PASS F_2 index 6: got (7, [])  expected (7, [])
PASS F_3 index 6: got (13, [])  expected (13, [])

=== C2  positive control: Y1 adapter (x^3,y); target complement (C^*)^2 ===
G = pi_1((C^*)^2) = Z^2 = <a,b|[a,b]>, rho(a)=(0 1 2), rho(b)=id, H = <a^3,b>.
transitive: True
PASS Y1 (x^3,y) cover H_1: got (2, [])  expected (2, [])

=== C3  positive control: every finite-index subgroup of Z^2 is Z^2 ===
  transitive rho: Z^2 -> S_mu checked for mu <= 7: 7398
PASS all give H_1 = Z^2 torsion free: got 0  expected 0

=== C4  literature control: n-fold cyclic covers of the trefoil group B_3 ===
G = B_3 = <a,b|aba=bab> = pi_1(C^2 - {x^2=y^3}) = pi_1(S^3 - trefoil).
rho(a) = rho(b) = n-cycle (the cyclic cover; d_1 = 0, INADMISSIBLE by (E2)).
Classical (trefoil is fibred, Alexander module Z[t^+-]/(Delta), Delta = t^2-t+1):
  H_1(X_n) = Z (+) Z[t]/(Delta, t^n - 1) = Z (+) coker(C^n - I) on Z^2,
  C = companion matrix of Delta.  Computed below by a SECOND, independent route
  (module theory + SNF) and compared with the Fox/Reidemeister-Schreier answer.
PASS n=2  cyclic cover: got (1, [3])  expected (1, [3])
PASS n=3  cyclic cover: got (1, [2, 2])  expected (1, [2, 2])
PASS n=4  cyclic cover: got (1, [3])  expected (1, [3])
PASS n=5  cyclic cover: got (1, [])  expected (1, [])
PASS n=6  cyclic cover: got (3, [])  expected (3, [])
PASS n=7  cyclic cover: got (1, [])  expected (1, [])
PASS n=8  cyclic cover: got (1, [3])  expected (1, [3])
  n=3 gives Z + (Z/2)^2: exactly the predicted mutation-control value.

=== C5  CODE MUTATION 1: do not kill the Schreier-tree generators ===
  mutant Y1 answer: (4, [])
PASS mutation 1 breaks the Y1 control: got True  expected True

=== C6  CODE MUTATION 2: ignore the sign of inverse letters ===
  mutant Y1 answer: (1, [2])
PASS mutation 2 breaks the Y1 control: got True  expected True

ALL CONTROLS PASS
```

Reading of the controls:

- **C1 (structural, positive)** free groups `F_2, F_3`: every index-`mu`
  subgroup must have `H_1 = Z^(mu(n-1)+1)` by Nielsen–Schreier. 12/12 PASS.
- **C2 (positive, the ledger Y1 adapter)** `(x^3,y)`, target complement
  `(C^*)^2`, `H = <a^3, b>`: `H_1 = Z^2`, torsion free, **as required by the
  task**. It also confirms L2's rank statement: `Sigma = {xy=0}` has 2
  components and the rank is 2.
- **C3 (positive, exhaustive)** all 7398 transitive `rho: Z^2 -> S_mu` with
  `mu <= 7`: `H_1 = Z^2` always, torsion free. Every finite-index subgroup of
  `Z^2` is `Z^2`, so a single torsion report here would have been a bug.
- **C4 (literature, sharp)** the `n`-fold cyclic covers of `B_3` for
  `n = 2..8`, compared against `Z (+) Z[t]/(Delta, t^n-1)` computed
  independently as `coker(C^n - I)` for the companion matrix of
  `Delta = t^2-t+1`. 7/7 PASS, including the degenerate `n = 6` where
  `Delta = Phi_6` divides `t^6-1` and the rank jumps to 3.
- **C4 contains the MUTATION CONTROL the task asked for**: dropping the
  `d_i >= 1` condition admits `rho(a) = rho(b) = (0 1 2)` on `mu = 3`, the
  3-fold cyclic cusp cover, whose meridian is a 3-cycle with **no** fixed
  point. It is rejected with exactly the predicted torsion
  `H_1 = Z (+) (Z/2)^2`. With `d_i >= 1` reinstated it is not admissible at
  all, which is why it never appears in section 7.
- **C5, C6 (code mutations, must break)** removing the Schreier-tree column
  deletion and dropping the sign of inverse letters both change the Y1 answer
  away from `Z^2`. PASS.

### 6.2 Independent verification (methods 2 and 3)

```
$ python3 P-INV-A-topology-1-verify.py
```
```
sympy 1.14.0

=== V1  cross-check method 1 (Schreier tree) vs method 2 (chain complex) ===
    over EVERY admissible rho of every model, mu <= 7
    admissible rho checked: 171   agree: 171   disagree: 0
    V1 PASS

=== V2  method 2 on the controls (must reproduce the classical answers) ===
      trefoil 2-fold cyclic cover: method2 -> Z^1 + [3]   expected (1, [3])   PASS
      trefoil 3-fold cyclic cover: method2 -> Z^1 + [2, 2]   expected (1, [2, 2])   PASS
      trefoil 4-fold cyclic cover: method2 -> Z^1 + [3]   expected (1, [3])   PASS
      trefoil 6-fold cyclic cover: method2 -> Z^3 + 0   expected (3, [])   PASS
      Y1 (x^3,y) adapter:          method2 -> Z^2 + 0   expected (2, [])   PASS

=== V3  CODE MUTATION: drop the sign of inverse letters in method 2 ===
      mutant Y1 -> Z^1 + [2] ; must differ from (2, []):  PASS
      wrong relator (braid instead of comm) on Y1 -> Z^1 + [] ; must differ:  PASS

=== V4  spot check of the smallest rejected admissible rho, TWOCUSP mu=3 ===
      relator closes: True
      relator closes: True
      transitive: True  fixed points of the three meridians: [1, 1, 1]
      method 1: (2, [3])
      method 2: (2, [3])
```

```
$ python3 P-INV-A-topology-1-thirdparty.py
```
```
sympy 1.14.0
Y1 (x^3,y) adapter, G=Z^2, mu=3            sympy-RS: Z^2 + [] | mine: Z^2 + [] | expected (2, []) | PASS
trefoil 3-fold cyclic cover, mu=3          sympy-RS: Z^1 + [2, 2] | mine: Z^1 + [2, 2] | expected (1, [2, 2]) | PASS
CUSP mu=6, cycle type (5,1)  [REJECTED]    sympy-RS: Z^2 + [2] | mine: Z^2 + [2] | expected (2, [2]) | PASS
CUSP mu=4, cycle type (3,1)  [kept]        sympy-RS: Z^2 + [] | mine: Z^2 + [] | expected (2, []) | PASS
```

Method 1 and method 2 agree on **all 171** admissible `rho` of all five models
with `mu <= 7` (the `mu = 8` layer was cross-checked only on the two `CUSP`
cases through method 3, for time). Method 3 (sympy's own Reidemeister–Schreier,
which additionally *simplifies* the presentation before I abelianise it) agrees
on the Y1 control, on the 3-fold cyclic cusp cover, on the load-bearing
`CUSP, mu=6, (5,1)` rejection and on the `CUSP, mu=4, (3,1)` non-rejection.

## 7. Main result: the torsion filter, `mu <= 8`

```
$ python3 P-INV-A-topology-1-enumerate.py 8
```
Full output: `P-INV-A-topology-1-enumerate-mu8.out` (182 lines). Pasted here:
the `CUSP` block in full (the only Chau-legal model) and the per-model totals;
the `TWOCUSP`, `CUSPTRANS`, `CUSPNODE` per-cycle-type listings are **truncated**
(they are in the file).

```
========================================================================
MODEL CUSP  D = cuspidal cubic x^2=y^3, G=B_3, k=1
  relators: [[(0, 1), (1, 1), (0, 1), (1, -1), (0, -1), (1, -1)]]  components: [[0, 1]]
  mu=1  raw tuples=1        admissible classes=1      rejected(torsion)=0     0.0s
      cycle types [(1,), (1,)] -> H_1 = Z^1 + 0   (1 classes)
  mu=2  raw tuples=1        admissible classes=0      rejected(torsion)=0     0.0s
  mu=3  raw tuples=4        admissible classes=1      rejected(torsion)=0     0.0s
      cycle types [(2, 1), (2, 1)] -> H_1 = Z^2 + 0   (1 classes)
  mu=4  raw tuples=10       admissible classes=1      rejected(torsion)=0     0.0s
      cycle types [(3, 1), (3, 1)] -> H_1 = Z^2 + 0   (1 classes)
  mu=5  raw tuples=25       admissible classes=0      rejected(torsion)=0     0.0s
  mu=6  raw tuples=63       admissible classes=2      rejected(torsion)=1     0.0s
      cycle types [(4, 1, 1), (4, 1, 1)] -> H_1 = Z^3 + 0   (1 classes)
      cycle types [(5, 1), (5, 1)] -> H_1 = Z^2 + [2]   (1 classes)
      *** REJECTED rho = ((0, 2, 3, 4, 5, 1), (1, 4, 2, 0, 5, 3))  H_1 = Z^2 + [2]
  mu=7  raw tuples=186      admissible classes=2      rejected(torsion)=0     0.1s
      cycle types [(6, 1), (6, 1)] -> H_1 = Z^2 + 0   (2 classes)
  mu=8  raw tuples=458      admissible classes=2      rejected(torsion)=1     1.6s
      cycle types [(3, 3, 1, 1), (3, 3, 1, 1)] -> H_1 = Z^2 + 0   (1 classes)
      cycle types [(7, 1), (7, 1)] -> H_1 = Z^2 + [3]   (1 classes)
      *** REJECTED rho = ((0, 2, 3, 4, 5, 6, 7, 1), (1, 5, 2, 0, 7, 4, 3, 6))  H_1 = Z^2 + [3]
  TOTAL over mu<=8: admissible=9  rejected=2

...
MODEL NODE  D = two transverse smooth branches (xy=0), k=2
  TOTAL over mu<=8: admissible=1  rejected=0
MODEL CUSP  D = cuspidal cubic x^2=y^3, G=B_3, k=1
  TOTAL over mu<=8: admissible=9  rejected=2
MODEL TWOCUSP  D irreducible, 3 strands, two cusps, k=1
  TOTAL over mu<=8: admissible=407  rejected=320
MODEL CUSPTRANS  D = cuspidal curve + unlinked transverse component, k=2
  TOTAL over mu<=8: admissible=9  rejected=2
MODEL CUSPNODE  D = cuspidal curve + component meeting it in one node, k=2
  TOTAL over mu<=8: admissible=11  rejected=2
GRAND TOTAL admissible rho (all models, mu <= 8): 437
GRAND TOTAL rejected by the torsion filter:        326
VERDICT: SOME admissible rho WAS rejected
```

**Counts, torsion filter only, `mu <= 8`, per model (admissible / rejected):**
`NODE` 1/0, `CUSP` 9/2, `TWOCUSP` 407/320, `CUSPTRANS` 9/2, `CUSPNODE` 11/2;
total **437 / 326**.

So the answer to the task's mandatory question is **YES, admissible `rho` are
rejected**, and the idea is not `REFUTED-AS-USELESS`. The `d_i >= 1` condition
does real work: it removes the cyclic covers (section 6.1, C4) which are the
obvious torsion source, and torsion still survives on genuinely non-cyclic
admissible `rho`.

The smallest rejected admissible `rho` is `TWOCUSP, mu = 3`, meridians
`(1 2), (1 2), (0 1)` (each with one fixed point, `m_1 = 2 <= mu-1 = 2`), with
`H_1 = Z^2 (+) Z/3` — verified by methods 1 and 2 in section 6.2 (V4).

The load-bearing rejection in the Chau-legal `CUSP` model is `mu = 6`, meridian
type `(5,1)`: one missing divisor with `e = 5, f = 1`, so `m_1 = 5 = mu - 1`
(the (E2) budget exactly saturated) and `d_1 = 1`. Then
`H_1 = Z^2 (+) Z/2` has torsion, so this passport is impossible. Verified by
all three methods.

## 8. The rank filter (a stronger test that emerged from the same data)

While reading the output I noticed ranks that L2 forbids: e.g. `CUSP, mu = 3`,
meridian type `(2,1)` gives `d_1 = 1`, so `Sigma -> h_1` is generically
bijective and `Sigma` is irreducible, forcing `rank H_1 = 1`; the computation
gives `rank H_1 = 2`. That is the rank half of L2, and it is strictly stronger
than torsion here.

```
$ python3 P-INV-A-topology-1-rankfilter.py 8
```
Full output: `P-INV-A-topology-1-rankfilter-mu8.out` (172 lines). `T` =
rejected by torsion, `R` = rejected by `rank > sum_i fix(rho(m_i))`, `L` =
rejected by `rank < k`, `S` = survives both. `CUSP` block in full, rest
truncated to totals.

```
==========================================================================
MODEL CUSP  D = cuspidal cubic x^2=y^3, G=B_3, k=1
  mu=1  admissible=1     T=0    R=0    L=0   SURVIVE=1     0.0s
      S  types [(1,), (1,)]  H_1 = Z^1 + 0   sum_i d_i <= 1   (1 classes)
            SURVIVOR rho = ((0,), (0,))
  mu=2  admissible=0     T=0    R=0    L=0   SURVIVE=0     0.0s
  mu=3  admissible=1     T=0    R=1    L=0   SURVIVE=0     0.0s
      R  types [(2, 1), (2, 1)]  H_1 = Z^2 + 0   sum_i d_i <= 1   (1 classes)
  mu=4  admissible=1     T=0    R=1    L=0   SURVIVE=0     0.0s
      R  types [(3, 1), (3, 1)]  H_1 = Z^2 + 0   sum_i d_i <= 1   (1 classes)
  mu=5  admissible=0     T=0    R=0    L=0   SURVIVE=0     0.0s
  mu=6  admissible=2     T=1    R=1    L=0   SURVIVE=0     0.0s
      R  types [(4, 1, 1), (4, 1, 1)]  H_1 = Z^3 + 0   sum_i d_i <= 2   (1 classes)
      T  types [(5, 1), (5, 1)]  H_1 = Z^2 + [2]   sum_i d_i <= 1   (1 classes)
  mu=7  admissible=2     T=0    R=2    L=0   SURVIVE=0     0.1s
      R  types [(6, 1), (6, 1)]  H_1 = Z^2 + 0   sum_i d_i <= 1   (2 classes)
  mu=8  admissible=2     T=1    R=0    L=0   SURVIVE=1     1.6s
      S  types [(3, 3, 1, 1), (3, 3, 1, 1)]  H_1 = Z^2 + 0   sum_i d_i <= 2   (1 classes)
            SURVIVOR rho = ((0, 1, 3, 4, 2, 6, 7, 5), (2, 5, 7, 3, 1, 4, 6, 0))
      T  types [(7, 1), (7, 1)]  H_1 = Z^2 + [3]   sum_i d_i <= 1   (1 classes)
  TOTAL mu<=8: admissible=9  T=2  R=5  L=0  SURVIVE=2

...
Columns: T = rejected by TORSION, R = rejected by RANK (rank > sum_i fix_i),
         L = rejected by rank < k, S = SURVIVES both filters.
MODEL NODE  D = two transverse smooth branches (xy=0), k=2
  TOTAL mu<=8: admissible=1  T=0  R=0  L=0  SURVIVE=1
MODEL CUSP  D = cuspidal cubic x^2=y^3, G=B_3, k=1
  TOTAL mu<=8: admissible=9  T=2  R=5  L=0  SURVIVE=2
MODEL TWOCUSP  D irreducible, 3 strands, two cusps, k=1
  TOTAL mu<=8: admissible=407  T=320  R=86  L=0  SURVIVE=1
MODEL CUSPTRANS  D = cuspidal curve + unlinked transverse component, k=2
  TOTAL mu<=8: admissible=9  T=2  R=0  L=0  SURVIVE=7
MODEL CUSPNODE  D = cuspidal curve + component meeting it in one node, k=2
  TOTAL mu<=8: admissible=11  T=2  R=0  L=0  SURVIVE=9
GRAND TOTAL admissible rho (mu <= 8): 437
  rejected by torsion      : 326
  rejected by rank upper   : 91
  rejected by rank lower   : 0
  SURVIVING both filters   : 20
```

**Counts, both filters, `mu <= 8`:** 437 admissible, 326 rejected by torsion,
91 further rejected by the rank upper bound (per model: `NODE` 0, `CUSP` 5,
`TWOCUSP` 86, `CUSPTRANS` 0, `CUSPNODE` 0), 0 by the lower bound `rank >= k`,
**20 survivors** (five of them the trivial `mu = 1` cases).

**The `CUSP` model in full.** For `D` the cuspidal cubic (the smallest
Chau-legal single-component shape: `xi -> (xi^2, xi^3)` has `r = 2, s = 3`,
`m'_1 = 1`, `gcd(r,s) = 1`), with `mu <= 8` the admissible passports are

| `mu` | meridian type | `m_1` | `d_1` | `H_1(H)` | verdict |
|---|---|---|---|---|---|
| 3 | `(2,1)` | 2 | 1 | `Z^2` | rejected (rank `2 > 1`) |
| 4 | `(3,1)` | 3 | 1 | `Z^2` | rejected (rank `2 > 1`) |
| 5 | — | | | | no admissible `rho` |
| 6 | `(4,1,1)` | 4 | 2 | `Z^3` | rejected (rank `3 > 2`) |
| 6 | `(5,1)` | 5 | 1 | `Z^2 (+) Z/2` | rejected (torsion, and rank) |
| 7 | `(6,1)` | 6 | 1 | `Z^2` | rejected (rank `2 > 1`), 2 classes |
| 8 | `(3,3,1,1)` | 6 | 2 | `Z^2` | **survives**, rank saturated |
| 8 | `(7,1)` | 7 | 1 | `Z^2 (+) Z/3` | rejected (torsion, and rank) |

so within this model `mu in {2,3,4,5,6,7}` is empty and `mu = 8` leaves exactly
one passport. This is a filter statement about `(D, rho)` only; see section 9.

**Weakest-form note.** I used `d_i <= fix(rho(m_i))`. The sharper
`d_i <= min(fix(rho(m_i)), mu - 1)` (valid since `m_i >= 1` for a genuine
component of `S_F`) would reject at least as much; I did not re-run with it, so
the 91 is a lower bound for the rank filter's strength, not its exact value.

## 9. First unsupported step, and what this is worth

The chain `L1 -> L2 -> the filter` is complete and proved. The **first
unsupported step is the input side, not the output side**:

1. **Realisability of the model divisors.** `NODE` and `CUSP` are genuine
   affine plane curve complements. `TWOCUSP`, `CUSPTRANS`, `CUSPNODE` are
   braid-monodromy models whose realisation by an affine plane curve I did not
   verify. Their 322 rejections are therefore rejections of models. The `CUSP`
   rejections (8 of 9) stand on classical ground.
2. **Realisability as an `S_F`.** Even for `CUSP`, that a Keller counterexample
   can have `S_F` equal to a single cuspidal cubic in `(P,Q)`-coordinates is
   only *shape*-legal by Chau. A full passport needs `deg P = 2K`,
   `deg Q = 3K` with `K = gcd >= 16` (Heitmann) and the whole framework
   section 2 data to be consistent. I did not construct or exclude that.
3. **The range `mu <= 8`.** I found no repository record bounding `mu` for a
   counterexample, so the filter as run may be exercising a range that is
   already empty for unrelated reasons. `mu` is `[L:K]`, not a polynomial
   degree; do not read `mu <= 8` as `deg <= 8`.
4. **No Keller exclusion is claimed.** `docs/proof-graph.yaml:7833`
   `target_curve_permutation_control_never_polynomial_keller` applies verbatim.

What survives as reusable, independent of all of the above:

- **L1** `H_1(C^2 - C; Z) = Z^(#comp C)`, proved from meridian normal
  generation (`route-ledger.md:234, :2347`) plus winding numbers. Short, exact,
  and it uses `X = A^2` in a place no other route in the programme does.
- **L2** `k <= rank H_1(pi_1(X - Sigma)) <= sum_i d_i`, an exact numerical
  constraint linking the monodromy `rho` (through `d_i = mu - m_i`) to a
  homological invariant of the cover. This is the genuinely new inequality; it
  is a passport constraint of the same species as (E2) and is computable for
  any candidate `(D, rho)`.
- The verified machinery (three agreeing implementations, five controls, two
  code mutations) is reusable for any other `D` a later route proposes.

## 10. PRIOR ART IN THE REPOSITORY — this idea is largely already recorded

The screener's ledger greps (run before this round's topological lane was
committed) reported no hit. **They are stale.** Re-running them today:

```
$ cd /home/ert/proj/jc2
$ grep -rniE "smith normal|alexander|torsion-free|torsion free|covering homology|free abelian" \
      docs/route-ledger.md docs/literature.md docs/literature-statements.yaml
docs/route-ledger.md:4640:- **Specification for MONO:** five finite necessary conditions on the complement monodromy (`UNBLOCK_20260920_MONODROMY_NECESSARY_CONDITIONS`), including torsion-freeness of the covering subgroup's abelianization and a rank identity for the covering boundary of the compact model; a finite survivor is not a polynomial candidate.
docs/route-ledger.md:4641:- **Exact computation retained:** all transitive representations of the trefoil group of degree 2..6 with first Betti numbers and torsion of the covering subgroups (four methods, GAP as external reference); positive control against the Alexander polynomial; a relator mutation that fails.
```

`docs/proof-graph.yaml:8688` `UNBLOCK_20260920_MONODROMY_NECESSARY_CONDITIONS`
(status AUTHOR-PROOF, `review: pending`, lane UNBLOCK-TOPO) already states
"... its abelianization is torsion-free ...", i.e. exactly the filter this task
assigned, and `docs/route-ledger.md:4638` already records "The cusp
`x^2 = y^3` is a known-impossible calibration, not a target" — the cuspidal
nonproper set is excluded outright by Chau (Ann. Polon. Math. 82 (2003), Cor. 3:
the nonproper set is not simply connected), and the cuspidal cubic is simply
connected. **So the whole `CUSP` column of section 8 is a calibration, not a
gain: Chau kills it for a better reason, and my filter even lets one passport
(`mu = 8`, type `(3,3,1^2)`) survive.**

### 10.1 What I ran that is genuinely new

1. **Independent replication of an unreviewed AUTHOR-PROOF node.** I ran their
   retained script and my numbers agree row by row on the overlap:

```
$ cd /home/ert/proj/jc2/research/unblock-round-20260920
$ python3 check_trefoil_covers_replication.py            [rows with #Fix >= 1 only]
  mu | rho(x)      | rho(y)      | cyc(rho(m)) | #Fix | b | b_1(H) | torsion
   3 | (2 3)       | (1 2)       | (2, 1)      |    1 | 2 |      2 | []
   4 | (2 3 4)     | (1 2 4)     | (3, 1)      |    1 | 2 |      2 | []
   6 | (3 4 5 6)   | (1 3 2 5)   | (4, 1, 1)   |    2 | 3 |      3 | []
   6 | (2 3 4 5 6) | (1 2 5 6 4) | (5, 1)      |    1 | 2 |      2 | [2]
  [external oracle] GAP LowIndexSubgroupsFpGroup(B_3, 6): 0 disagreements
```
   My section 8 `CUSP` rows for `mu = 3, 4, 6` are `Z^2/[]`, `Z^2/[]`,
   `Z^3/[]` and `Z^2/[2]` — identical, from three code paths written today
   without seeing theirs. That is a real independent check of a node whose
   `review:` is pending, and it also transitively confirms my machinery against
   **GAP**, which I do not call directly.
2. **`mu = 7` and `mu = 8` for the cusp**, beyond their degree `2..6`:
   `mu = 7`, type `(6,1)`, two classes, `H_1 = Z^2` torsion free;
   `mu = 8`, type `(7,1)`, `H_1 = Z^2 (+) Z/3` (rejected);
   `mu = 8`, type `(3,3,1^2)`, `H_1 = Z^2` (survives both filters).
3. **Four further model divisors** (`NODE`, `TWOCUSP`, `CUSPTRANS`,
   `CUSPNODE`), 428 further admissible `rho`, 324 further rejections.
4. **L2 is not the recorded rank condition, and looks sharper.** Their script
   (`check_trefoil_covers_replication.py:9`) defines `b = #orbits of
   <rho(m), rho(l)>`, i.e. **all** boundary tori of the compact model, and
   checks `(HLHD) b_1(H) >= b`. Their table has `b_1 = b` on every row. But
   `b` counts the missing-divisor orbits too: at `mu = 3`, type `(2,1)`,
   `b = 2` while the **retained** orbits number `d_1 = 1`. L2 gives the
   opposite-direction bound `b_1 <= sum_i d_i`, which at that row reads
   `b_1 <= 1` and contradicts `b_1 = 2`. So L2 and their `b_1 >= b` are
   different conditions, and the node's prose "equals the number of
   **retained** orbits" does not match what their own code computes
   (`b` = all orbits). **Flagged for the MONO reviewer**: either the node's
   wording needs "retained" removed, or the code needs restricting to retained
   orbits, and the two choices give genuinely different filters. I did not
   adjudicate this; I only observed the discrepancy.

### 10.2 Classical comparison

- **L1** is the `n = 2` case of the standard `H_1(C^n - V(f_1...f_r)) = Z^r`
  (Dimca, *Singularities and Topology of Hypersurfaces*, Ch. 4 —
  **verify at theorem level**; stated from memory, which is why I re-proved it
  above from meridian normal generation, `route-ledger.md:234, :2347`). The
  ledger already uses the same input at `:4638` ("the exact plane input: first
  Betti number of a curve complement equals its component count").
- The `B_3` Alexander polynomial `t^2 - t + 1` and the cyclic-cover torsion
  orders are classical knot theory, used only as controls.
- **Novelty of L2 is UNRESOLVED.** It is absent from this repository in the
  upper-bound form; I did no external literature search, and absence here is
  not absence in the literature.

## 11. Honest bottom line

- The task's mandatory question: **YES**, admissible `rho` are rejected; the
  idea is **not** `REFUTED-AS-USELESS`.
- But as assigned (torsion filter on the cusp and friends) it is **largely
  duplicate** of `UNBLOCK_20260920_MONODROMY_NECESSARY_CONDITIONS` from the
  same round, and its headline model (`CUSP`) is a calibration already killed
  by Chau. I would not claim a new result from section 7 alone.
- The two things worth keeping are (i) the independent three-method
  replication of that unreviewed node, including agreement with its GAP oracle
  through the overlap, and (ii) **L2's upper bound** `rank H_1(H) <= sum_i d_i`
  with its proof, together with the flagged retained-vs-all-orbits discrepancy
  in the recorded node.
- Nothing here excludes a Keller pair, and nothing here is a step toward
  constructing one.
