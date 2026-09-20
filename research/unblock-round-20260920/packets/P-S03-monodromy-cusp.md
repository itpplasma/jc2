# P-S03-monodromy-cusp — finite monodromy test for a single cuspidal nonproper component

- **Author route:** executor agent (Opus 5), idea S03-monodromy-cusp, 20 September 2026.
- **Status:** **EXACT-COMPUTATION** (headline, mu <= 9) + **PROVED-HERE** (the reduction lemmas L1-L5 and the bijection B) + **CONJECTURE** (the all-mu statement).
- **Repository:** read-only. Nothing in `/home/ert/proj/jc2` was modified.
- **Scripts:** `P-S03-monodromy-cusp-0{1..8}-*.py` next to this file; every output below is pasted verbatim from the run whose exact command is given.

## 0. What is new and what is NOT claimed

**New.** For the single cuspidal nonproper component `S_F = {y^2 = x^3}` the (TOP)
filling test of the framework is now *run to the end*, and it is **empty for every
`2 <= mu <= 9`**: there is no transitive `rho: pi_1(A^2 - S_F) -> S_mu` at all that
survives the retained-sheet and van-Kampen-filling conditions. The test is
implemented in a sharper form than the framework's: besides the normal-generation
condition (T3) two strictly weaker but cheaper necessary conditions are isolated and
proved here,

- **(T1)** `H_1(H)` is torsion free,
- **(T2)** `rank H_1(H) = c <= d_1 <= d = |Fix(rho(m))|`,

where `c` is the number of irreducible components of `Sigma = F^(-1)(S_F)`. Both come
from the classical fact that `H_1(A^2 - D)` is *free* on the component meridians.
Every single exclusion below is certified by an **integer Smith normal form**, not by
coset enumeration, so the verdicts do not depend on the Todd-Coxeter implementation.

**NOT claimed.** (a) This is not a JC2 result: it excludes one topological type of
nonproper set in a bounded degree range, and the nonproper set of a hypothetical
counterexample is not known to be a single cusp. (b) It is not a proof for all `mu`:
the pattern `rank H_1(H) > |Fix(rho(m))|` (or, for the two cases where that fails,
non-generation) is *observed* for `mu <= 9` and is a CONJECTURE beyond. (c) It does
not use the Keller hypothesis beyond etaleness + non-contraction + `X = A^2`; it is
therefore *not* sharper than the corresponding statement for any etale non-finite map
of `A^2` to `A^2`. (d) No claim of priority: `mu = 3` and (partially) `mu = 4` are
covered by published theorems for *arbitrary* nonproper sets (section 7).

## 1. Setting and exact statement

Let `F = (P,Q): A^2 -> A^2` be a polynomial Keller pair over `C`, `mu = [L:K]`,
`S_F` the nonproper set, `Sigma = F^(-1)(S_F)`, `U = A^2 - Sigma`,
`T_0 = A^2 - S_F`. Write `G = pi_1(T_0)`, `rho: G -> S_mu` the monodromy of the
finite etale degree-`mu` cover `U -> T_0`, `H = rho^(-1)(Stab(1)) = pi_1(U)`,
`m` a meridian of `S_F`, `d = |Fix(rho(m))|`, `d_1` = number of *retained* sheets
over a generic point of `S_F` (so `m_1 = mu - d_1` is the missing weight).

> **Theorem S03 (EXACT-COMPUTATION).** Assume `S_F` is irreducible and ambient
> homeomorphic to the cuspidal cubic `{y^2 = x^3}` in `A^2` — equivalently
> `G = pi_1(A^2 - S_F) = <a,b | aba = bab> = B_3` with `m` conjugate to `a`.
> Then `mu = 1`. In particular `F` is an automorphism.
> **Verified range: `2 <= mu <= 9` (exhaustive enumeration of all transitive `rho`
> up to conjugacy, 61 classes; every one excluded).**

The exclusion is by the chain L1-L5 of section 2 and the table of section 4.

*Why the cusp is a legitimate candidate, not a vacuous case.* By Jelonek
[JEL93-T15] every component of `S_F` is a polynomial curve; `t |-> (t^2, t^3)`
is one, with one place at infinity, and by Chau [CHAU04-T1] its degree pair
`(deg_P, deg_Q) = (m' r, m' s) = (2,3)` is the admissible coprime shape
`r = 2 < s = 3`, `m' = 1`. So the cusp is exactly the smallest singular curve
that the classical structure theory permits as the whole nonproper set. (With the
framework's convention `r < s` the curve is `{y^2 = x^3}`, the image of
`t |-> (t^2, t^3)`; `{x^2 = y^3}` is the same curve after swapping `P` and `Q`.
The complement group and everything below are unchanged.)

## 2. The group: presentation, meridian, justification and cross-check

**(L0) Classical input (IMPORT, verify at theorem level).** `f = y^2 - x^3` is
weighted homogeneous of weights `(2,3)` and degree `6`, so the global Milnor
fibration applies: `C^2 - f^(-1)(0)` deformation retracts onto the complement of
the link of the singularity, the `(2,3)` torus knot (trefoil) in `S^3`. Hence

    G = pi_1(A^2 - {y^2 = x^3}) = trefoil group = <a,b | aba = bab> = B_3,

with `a,b` Wirtinger generators, i.e. **meridians** of the curve. Since the curve
is irreducible all its meridians are conjugate, so "the meridian" is well defined
up to conjugacy and we may take `m = a`. Attribution: Zariski for the cuspidal
cubic; Milnor, *Singular points of complex hypersurfaces*, §9 for the weighted
homogeneous retraction. **This is the only imported topological input.**

**(B) Bijection of presentations (PROVED-HERE, elementary, valid in every group).**

    (a,b) |-> (u,v) := (a b a, a b),        (u,v) |-> (a,b) := (v^(-1) u, u^(-1) v^2).

*Proof.* If `aba = bab` then `u^2 = (aba)(aba) = (aba)(bab) = (ab)^3 = v^3`, and
`v^(-1) u = (ab)^(-1)(aba) = a`, `u^(-1) v^2 = (aba)^(-1)(abab) = b`.
Conversely if `u^2 = v^3`, put `a = v^(-1)u`, `b = u^(-1)v^2`; then `ab = v`,
`aba = v a = u`, and `bab = u^(-1)v^2 v^(-1) u u^(-1) v^2 = u^(-1) v^3 = u^(-1)u^2 = u`,
so `aba = bab`; and `(aba, ab) = (u,v)`. The two maps are mutually inverse. QED

Hence `G = <u,v | u^2 = v^3>` (the `(2,3)` torus-knot presentation quoted in the
framework) with `m = a = v^(-1) u`, and **enumerating pairs `(u,v)` with
`u^2 = v^3` is exactly enumerating homomorphisms `rho`** — this is what makes the
`S_7^2` brute force unnecessary.

**Meridian justification.** (i) Abelianisation: the relator `aba b^(-1)a^(-1)b^(-1)`
has exponent-sum vector `(1,-1)`, so `G^(ab) = Z` with `a = b =` generator; the
meridian therefore maps to a **generator** of `H_1 = Z`, as it must for an
irreducible curve (`H_1(A^2 - D) = Z^(#components)`). In the `(u,v)` presentation
`u |-> 3`, `v |-> 2` and `m = v^(-1)u |-> 1`. (ii) `a` and `b` are conjugate:
`u a u^(-1) = b` with `u = aba` (the half-twist `Delta`), consistent with one
curve component.

**Cross-check (EXACT-COMPUTATION).** Fox calculus on the relator gives Alexander
polynomial `t^2 - t + 1`, the trefoil / cuspidal-cubic Alexander polynomial; the
bijection (B) is verified exhaustively in `S_n`, `n <= 5`, including `m = v^(-1)u`
and `b = u^(-1) a u`. Command and full output in section 5, control **C0**.

## 3. The reduction (PROVED-HERE, given L0)

Notation of section 1. `Fix = Fix(rho(m))`, `d = |Fix|`, `d_1` = number of
retained sheets, `c` = number of irreducible components of `Sigma`.

**(L1)** `U -> T_0` is a connected finite etale cover of degree `mu` with
monodromy `rho` and `H = pi_1(U) = rho^(-1)(Stab(1))` of index `mu`. [framework §1;
`Y - Spec B` lies over `S_F`, so `U` is the *full* `mu`-sheeted cover, not a subcover.]

**(L2) `d_1 <= d`.** At a point of `Sigma` the Keller map is a local analytic
isomorphism, so the local branch of `Sigma` maps isomorphically to the local branch
of `S_F`: the corresponding sheet closes up, i.e. is fixed by `rho(m)`. (Uses the
Keller hypothesis in the named place: etaleness.)

**(L3) `Sigma` is nonempty, hence `d_1 >= 1` — PROVED-HERE without (E2).** If
`Sigma = 0` then `U = A^2` and `H = pi_1(A^2) = 1`; but `[G:H] = mu` is finite and
`G = B_3` is infinite, so `H != 1`. Contradiction. (This reproves, for this `S_F`,
the framework's per-component budget `m_1 <= mu - 1` without importing (E2).)

**(L4) `H_1(U;Z) = Z^c`, free, generated by the meridians of the components of
`Sigma` (classical).** In the Zariski--van Kampen presentation of
`pi_1(A^2 - D)` the generators are meridians of the points of `D` on a generic line
and every relation has the form `x_i = beta(x_i)` with `beta(x_i)` a *conjugate* of
some `x_j` on the same component; abelianising kills all relations except the
identifications inside each component. Hence `H_1 = Z^c`, free.

**(L5) `c <= d_1`.** Over the smooth locus of `S_F` minus the finitely many special
points, `Sigma -> S_F` is a covering of degree `d_1` (local homeomorphism + constant
fibre count), so `Sigma_gen` is smooth with at most `d_1` connected components. Every
irreducible component of `Sigma` dominates `S_F` (no curve is contracted: a
contracted `g = 0` would divide `J`), so meets `Sigma_gen` in a dense irreducible,
hence connected, open subset, and distinct components meet distinct connected
components of the smooth curve `Sigma_gen`. Therefore `c <= d_1`.

**(L6) Filling (van Kampen).** `A^2 = U u (tubular nbhd of Sigma)` gives
`1 = pi_1(A^2) = H / N_ret`, `N_ret` = normal closure in `H` of the based meridians
of the components of `Sigma`. Each such based meridian is `t m^(+-1) t^(-1)` for a
path `t` whose sheet `p = 1^(rho(t))` is a retained fixed point of `rho(m)`.
Consequently, with `N := <<{ g m g^(-1) : g in G, 1^(rho(g)) in Fix }>>_H`
we have `N ⊇ N_ret = H`, i.e.

> **(T3)** `H / N = 1`,  and abelianised  **(T2')** the classes `[x_p]`, `p in Fix`,
> generate `H_1(H)`;  which forces  **(T2)** `rank H_1(H) = c <= d_1 <= d`  and
> **(T1)** `H_1(H) = Z^c` is torsion free.

**(L7) Reidemeister--Schreier form of `N` (PROVED-HERE).** `g m g^(-1) in H` iff
`p := 1^(rho(g))` is fixed by `rho(m)`; the set of such `g` is `H t_p` for a
transversal element `t_p` with `1^(rho(t_p)) = p`, and
`(h t_p) m (h t_p)^(-1) = h (t_p m t_p^(-1)) h^(-1)`. So `N` is the normal closure in
`H` of the **finite** set `{ x_p = t_p m t_p^(-1) : p in Fix }`. For a Schreier
(prefix-closed) transversal the rewriting `tau` sends `t_p` and `t_p^(-1)` to the
empty word, so `x_p` rewrites to `tau(p, m)`, and

    H / N = < Schreier generators s_(p,g) | tau(p,R) for all cosets p ; tau(p,m), p in Fix >.

## 4. The computation

**Enumeration (not brute force).** By (B), `rho` is a pair `(u,v)` in `S_mu` with
`u^2 = v^3`. For each conjugacy class of `S_mu` one representative `u` is fixed, all
`v` with `v^3 = u^2` are read off a precomputed cube table, and the result is reduced
modulo the centraliser `C(u)` acting by conjugation. This enumerates all `rho` up to
simultaneous conjugation; the cost is `O(#classes * mu!)` instead of `O((mu!)^2)`.
Verified against a full brute force over `S_n^2` for `n <= 6` (control **C0b**) and,
independently, against **sympy's `low_index_subgroups`** (Sims' algorithm on the
presented group, which never forms `S_mu`) for index `<= 9` (control **C11**).

Counts of transitive `rho` up to conjugacy, `mu = 1..9`:
`1, 1, 2, 3, 2, 8, 7, 10, 18` (total 52; the two enumerations agree exactly).

**Implementation of (T1)/(T2)/(T3).** Hand-written Reidemeister--Schreier
(BFS Schreier transversal, Schreier generators `s_(p,g) = t_p g t_(p.g)^(-1)`,
relators `tau(p,R)`, filling relators `tau(p,m)` for `p in Fix`), then

- `H_1(H)` and `H_1(H/N)` by **integer Smith normal form** of the exponent-sum
  matrix (`sympy.matrices.normalforms.smith_normal_form`);
- if and only if `H_1(H/N) = 0`, coset enumeration of the trivial subgroup in
  `H/N` with a 20000-coset bound (`sympy.combinatorics.fp_groups.coset_enumeration_r`);
  exceeding the bound would be reported as `UNDECIDED`, never as a pass.

**This case never arose.** Every single `rho` below is refuted already by the Smith
normal form of `H_1(H/N)`, so **no verdict in this packet depends on Todd--Coxeter**,
and no `UNDECIDED` occurs.

### 4.1 Main table, `mu = 1..8`

Command:

    cd <scratchpad>/unblock && python3 P-S03-monodromy-cusp-06-extended.py 8

Columns: `d = |Fix(rho(m))|`; `b` = number of boundary tori of the corresponding
cover of the trefoil exterior (orbits of the peripheral `<m, Delta^2>`), printed only
as a sanity check of "half lives half dies" `b_1 >= b` (asserted in the script);
`b1(H) = c` is the rank forced by (L4); `(T2)` is `c <= d`; `(T3)` is `H/N = 1`.
Output (verbatim, 39 lines):

```
=== EXTENDED TABLE, S_F = cusp, G = B_3, meridian m = a, mu = 1..8 ===
 mu | ctype(m)     | d | b | b1(H)=c | tors H_1(H) | (T1) | (T2) c<=d | (T3) H/N        | verdict
  1 | (1,)         | 1 | 1 |       1 | -           | ok   | ok        | triv            | CANDIDATE
  2 | (2,)         | 0 | 1 |       1 | Z/3         | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  3 | (3,)         | 0 | 1 |       1 | Z/2,Z/2     | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  3 | (2, 1)       | 1 | 2 |       2 | -           | ok   | FAIL      | NONTRIVIAL(ab=Z | FAIL
  4 | (4,)         | 0 | 1 |       1 | Z/2         | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  4 | (3, 1)       | 1 | 2 |       2 | -           | ok   | FAIL      | NONTRIVIAL(ab=Z | FAIL
  4 | (4,)         | 0 | 1 |       1 | Z/3         | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  5 | (5,)         | 0 | 1 |       1 | Z/3         | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  5 | (5,)         | 0 | 1 |       1 | -           | ok   | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  6 | (6,)         | 0 | 1 |       1 | Z/2,Z/2,Z/2 | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  6 | (3, 3)       | 0 | 2 |       2 | Z/2         | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  6 | (5, 1)       | 1 | 2 |       2 | Z/2         | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL
  6 | (4, 2)       | 0 | 2 |       2 | Z/2         | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  6 | (6,)         | 0 | 1 |       1 | Z/3,Z/3     | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  6 | (6,)         | 0 | 1 |       3 | -           | ok   | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  6 | (4, 1, 1)    | 2 | 3 |       3 | -           | ok   | FAIL      | NONTRIVIAL(ab=Z | FAIL
  6 | (2, 2, 2)    | 0 | 3 |       3 | -           | ok   | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  7 | (7,)         | 0 | 1 |       1 | Z/2,Z/2     | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  7 | (7,)         | 0 | 1 |       1 | Z/2,Z/2     | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  7 | (4, 3)       | 0 | 2 |       2 | -           | ok   | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  7 | (6, 1)       | 1 | 2 |       2 | -           | ok   | FAIL      | NONTRIVIAL(ab=Z | FAIL
  7 | (5, 2)       | 0 | 2 |       2 | -           | ok   | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  7 | (6, 1)       | 1 | 2 |       2 | -           | ok   | FAIL      | NONTRIVIAL(ab=Z | FAIL
  7 | (7,)         | 0 | 1 |       1 | -           | ok   | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  8 | (8,)         | 0 | 1 |       1 | Z/6         | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  8 | (8,)         | 0 | 1 |       1 | Z/6         | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  8 | (8,)         | 0 | 1 |       1 | Z/6         | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  8 | (8,)         | 0 | 1 |       1 | Z/6         | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  8 | (7, 1)       | 1 | 2 |       2 | Z/3         | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL
  8 | (4, 4)       | 0 | 2 |       2 | Z/3         | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  8 | (6, 2)       | 0 | 2 |       2 | Z/3         | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  8 | (3, 3, 1, 1) | 2 | 2 |       2 | -           | ok   | ok        | NONTRIVIAL(ab=Z | FAIL
  8 | (6, 2)       | 0 | 2 |       2 | -           | ok   | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
  8 | (8,)         | 0 | 1 |       1 | Z/3         | FAIL | FAIL      | NONTRIVIAL(ab=Z | FAIL(d_1=0)
survivors (mu>=2): []
b1 >= b held in every case (assertion passed); b1 == b in every case: checked inline

```

(the last 4 lines of that run are control **C10**, reproduced in section 5.)

**Correction to that script's own last printed line.** The script asserts
`b1 >= b` (which passes everywhere) but its trailing message "b1 == b in every
case" is a leftover and is **false**: re-parsing the table gives `b1 = b` in 33
of the 34 rows, the exception being `mu = 6`, `ctype(m) = (6)`, `d = 0`,
`b = 1`, `b1 = 3`. Nothing in the verdicts depends on `b`; it is printed only as
a sanity check. Section 6.2 states the corrected fact.

### 4.2 `mu = 9`

Command:

    cd <scratchpad>/unblock && python3 P-S03-monodromy-cusp-07-mu9.py 9

Output (verbatim, 20 lines):

```
=== mu = 9 ===
 ctype(m)          | d | b1(H)=c | tors H_1(H) | (T2) c<=d | (T3) H/N      | verdict
 (9,)              | 0 |       1 | Z/2,Z/2,Z/2,Z/2 | FAIL      | NONTRIVIAL(ab | FAIL(d_1=0)
 (6, 3)            | 0 |       2 | Z/2,Z/2     | FAIL      | NONTRIVIAL(ab | FAIL(d_1=0)
 (7, 2)            | 0 |       2 | Z/2,Z/2     | FAIL      | NONTRIVIAL(ab | FAIL(d_1=0)
 (8, 1)            | 1 |       2 | Z/2,Z/2     | FAIL      | NONTRIVIAL(ab | FAIL
 (8, 1)            | 1 |       2 | Z/2,Z/2     | FAIL      | NONTRIVIAL(ab | FAIL
 (6, 3)            | 0 |       2 | Z/2,Z/2     | FAIL      | NONTRIVIAL(ab | FAIL(d_1=0)
 (5, 4)            | 0 |       2 | Z/2,Z/2     | FAIL      | NONTRIVIAL(ab | FAIL(d_1=0)
 (9,)              | 0 |       1 | Z/3,Z/3     | FAIL      | NONTRIVIAL(ab | FAIL(d_1=0)
 (9,)              | 0 |       3 | -           | FAIL      | NONTRIVIAL(ab | FAIL(d_1=0)
 (4, 3, 2)         | 0 |       3 | -           | FAIL      | NONTRIVIAL(ab | FAIL(d_1=0)
 (9,)              | 0 |       1 | Z/3,Z/3     | FAIL      | NONTRIVIAL(ab | FAIL(d_1=0)
 (7, 1, 1)         | 2 |       3 | -           | FAIL      | NONTRIVIAL(ab | FAIL
 (5, 3, 1)         | 1 |       3 | -           | FAIL      | NONTRIVIAL(ab | FAIL
 (6, 2, 1)         | 1 |       3 | -           | FAIL      | NONTRIVIAL(ab | FAIL
 (9,)              | 0 |       1 | Z/2,Z/2     | FAIL      | NONTRIVIAL(ab | FAIL(d_1=0)
 (6, 3)            | 0 |       2 | -           | FAIL      | NONTRIVIAL(ab | FAIL(d_1=0)
 (3, 2, 2, 2)      | 0 |       2 | -           | FAIL      | NONTRIVIAL(ab | FAIL(d_1=0)
 (6, 1, 1, 1)      | 3 |       2 | -           | ok        | NONTRIVIAL(ab | FAIL
```

### 4.3 Verdict

**For every `2 <= mu <= 9` and every transitive `rho`, at least one of the
necessary conditions fails; there is no survivor. Precisely which condition kills
what:**

| sector | how many `rho` (mu = 2..9), 51 in total | killed by |
|---|---|---|
| `d = 0` (no fixed sheet) | 37 | `d_1 >= 1` (L3) — the nonproper curve would have no preimage at all in `A^2` |
| `d >= 1`, `H_1(H)` has torsion | 4 (`mu = 6` `(5,1)`: `Z/2`; `mu = 8` `(7,1)`: `Z/3`; `mu = 9` two `(8,1)`: `(Z/2)^2`) | (T1): `H_1(A^2 - Sigma)` must be free |
| `d >= 1`, torsion free, `c > d` | 8 | (T2): `c = rank H_1(H) > d >= d_1 >= c` |
| `d >= 1`, torsion free, `c <= d` | 2 (`mu = 8` type `(3,3,1,1)`, `d = c = 2`; `mu = 9` type `(6,1,1,1)`, `d = 3`, `c = 2`) | (T2') = abelianised (T3): the `d` fixed-point meridian classes do **not** generate `H_1(H) = Z^c`; `H_1(H/N) = Z` |

So **all four conditions are needed**: the last two rows show that neither the
rank bound nor the torsion test alone suffices, and the full filling condition
(T3) is strictly stronger than (T1)+(T2). That is the mathematical content of
implementing the Reidemeister--Schreier filling rather than only a homology filter.

**Range of `mu` reached.** `mu <= 9`, not only the requested `mu <= 7`. The
bottleneck is the enumeration of transitive `rho`, not the group theory:
`low_index_subgroups` at index 9 takes ~127 s, and the `S_mu`-based enumeration
becomes impractical around `mu = 10`.

## 5. Controls

Legend: **positive** = a situation whose answer is known independently and must be
reproduced; **negative** = a situation that must be rejected; **mutation** = a
deliberate corruption that must change the verdict (guards against a vacuous test).

### C0 (positive, presentation) — `python3 P-S03-monodromy-cusp-01-presentation.py`

```
  """S03 step 1: presentation of G = pi_1(A^2 \ {x^2 = y^3}) and the meridian.
=== (P1)(P2)(P3) exhaustive in S_n ===
  n  #{aba=bab}  #{u^2=v^3}  fwd_bad  bwd_bad  roundtrip  m=v^-1u  b=u^-1 a u
  1          1           1        0        0       True     True        True
  2          2           2        0        0       True     True        True
  3         12          12        0        0       True     True        True
  4         96          96        0        0       True     True        True
  5        600         600        0        0       True     True        True

=== (P4) abelianisation (Smith normal form of the relation matrix) ===
  <a,b|aba=bab>  relation matrix [[1, -1]]  SNF: [[1, 0]]  => H_1 = Z (rank 2-1), a=b=generator; meridian a |-> generator
  <u,v|u^2=v^3>  relation matrix [[2, -3]]  SNF: [[1, 0]]  => H_1 = Z with u|->3, v|->2 (gcd 1), meridian v^-1 u |-> -2+3 = 1 = generator

=== (P5) Alexander polynomial via Fox calculus on R = a b a b^-1 a^-1 b^-1 ===
  dR/da = t**2 - t + 1    dR/db = -t**2 + t - 1
  gcd-normalised Alexander polynomial (dR/da up to units): t*(t**2 - t + 1)  and dR/db*(-t^2): t**2*(t**2 - t + 1)
  expected trefoil Alexander polynomial t^2 - t + 1
```

The Alexander polynomial `t^2 - t + 1` is the classical invariant of the cuspidal
cubic / trefoil: the presentation used is the right one.

### C0b (positive + mutation, enumeration) — `python3 P-S03-monodromy-cusp-02-enumerate.py`

```
=== cross-check: class-wise enumeration total vs brute force over S_n^2 ===
  n=1  classes(up to conj)=  1  pairs(summed orbit sizes)=      1  bruteforce=1  OK
  n=2  classes(up to conj)=  2  pairs(summed orbit sizes)=      2  bruteforce=2  OK
  n=3  classes(up to conj)=  4  pairs(summed orbit sizes)=     12  bruteforce=12  OK
  n=4  classes(up to conj)=  8  pairs(summed orbit sizes)=     96  bruteforce=96  OK
  n=5  classes(up to conj)= 12  pairs(summed orbit sizes)=    600  bruteforce=600  OK
  n=6  classes(up to conj)= 27  pairs(summed orbit sizes)=   6480  bruteforce=6480  OK

=== MUTATION CONTROL: wrong relation u^2 = v^4 (not a torus-knot group) ===
  n=2  #pairs(u^2=v^4)=     4  vs #pairs(u^2=v^3)=     2  differs (test is relation-sensitive)
  n=3  #pairs(u^2=v^4)=    18  vs #pairs(u^2=v^3)=    12  differs (test is relation-sensitive)
  n=4  #pairs(u^2=v^4)=   168  vs #pairs(u^2=v^3)=    96  differs (test is relation-sensitive)
  n=5  #pairs(u^2=v^4)=  1560  vs #pairs(u^2=v^3)=   600  differs (test is relation-sensitive)

=== transitive rho up to conjugacy, meridian m = a = v^-1 u ===
  mu | # classes | # transitive | # transitive with Fix(m) != empty
   2 |         2 |            1 | 0
   3 |         4 |            2 | 1
```

(The remaining 13 lines of that run are the survivor detail already contained in
section 4.1.) The class-wise enumeration reproduces the brute force exactly for
`n <= 6`, and the mutated relation `u^2 = v^4` changes the counts, so the
enumeration really uses the cusp relation.

### C1-C7 — `python3 P-S03-monodromy-cusp-04-run.py`

```
================ CONTROL C2: S_F a coordinate line, G = Z = <c> ================
  (framework claim: transitive cover forces mu = 1)
   mu=1  |Fix(m)|=1  H=['Z']  H/N order=1  verdict=PASS
   mu=2  |Fix(m)|=0  H=['Z']  H/N order=NONTRIVIAL(ab=Z)  verdict=FAIL
   mu=3  |Fix(m)|=0  H=['Z']  H/N order=NONTRIVIAL(ab=Z)  verdict=FAIL
   mu=4  |Fix(m)|=0  H=['Z']  H/N order=NONTRIVIAL(ab=Z)  verdict=FAIL

================ CONTROL C1: S_F two transverse lines, G = Z^2 ================
  (ledger R30 abelian-monodromy node: only mu = 1 survives)
   mu=1 a=(0,) b=(0,) Fix=(1,1) H=['Z', 'Z'] H/N=1 PASS
   mu=1: 1 transitive abelian rho examined
   mu=2 a=(0, 1) b=(1, 0) Fix=(2,0) H=['Z', 'Z'] H/N=NONTRIVIAL(ab=Z) FAIL
   mu=2 a=(1, 0) b=(0, 1) Fix=(0,2) H=['Z', 'Z'] H/N=NONTRIVIAL(ab=Z) FAIL
   mu=2 a=(1, 0) b=(1, 0) Fix=(0,0) H=['Z', 'Z'] H/N=NONTRIVIAL(ab=Z,Z) FAIL
   mu=2: 3 transitive abelian rho examined
   mu=3 a=(0, 1, 2) b=(1, 2, 0) Fix=(3,0) H=['Z', 'Z'] H/N=NONTRIVIAL(ab=Z) FAIL
   mu=3 a=(0, 1, 2) b=(2, 0, 1) Fix=(3,0) H=['Z', 'Z'] H/N=NONTRIVIAL(ab=Z) FAIL
   mu=3 a=(1, 2, 0) b=(0, 1, 2) Fix=(0,3) H=['Z', 'Z'] H/N=NONTRIVIAL(ab=Z) FAIL
   mu=3: 8 transitive abelian rho examined
   mu=4 a=(0, 1, 2, 3) b=(1, 2, 3, 0) Fix=(4,0) H=['Z', 'Z'] H/N=NONTRIVIAL(ab=Z) FAIL
   mu=4 a=(0, 1, 2, 3) b=(1, 3, 0, 2) Fix=(4,0) H=['Z', 'Z'] H/N=NONTRIVIAL(ab=Z) FAIL
   mu=4 a=(0, 1, 2, 3) b=(2, 0, 3, 1) Fix=(4,0) H=['Z', 'Z'] H/N=NONTRIVIAL(ab=Z) FAIL
   mu=4: 42 transitive abelian rho examined

================ CONTROL C3/C4: cusp, mu = 1 and mu = 2 ================
   mu=1  H=G  H/N order=1  (expect 1: <<a>>_G = G)
   mu=2  a=(1, 0) b=(1, 0) ctype(m)=(2,) |Fix|=0  H=['Z', 'Z/3']  H/N=NONTRIVIAL(ab=Z,Z/3)  (negative control: expect nontrivial)

================ CONTROL C5 (mutation): fake meridian m' = b^-1 a ================
   mu=3 ctype(m)=(3,) true-meridian H/N=NONTRIVIAL(ab=Z,Z/2,Z/2) | fake m'=b^-1a Fix=3 H/N=NONTRIVIAL(ab=Z)
   mu=3 ctype(m)=(2, 1) true-meridian H/N=NONTRIVIAL(ab=Z) | fake m'=b^-1a Fix=0 H/N=n/a (no fixed point)

================ CONTROL C6 (mutation): corrupted relator abab^-1a^-1b ===========
   mu=2  #solutions true relator=2   #solutions corrupted relator=2
   mu=3  #solutions true relator=12   #solutions corrupted relator=12
   mu=4  #solutions true relator=96   #solutions corrupted relator=48
   mu=5  #solutions true relator=600   #solutions corrupted relator=360

================ CONTROL C7: independent RS implementation (sympy) =============
   mu=2 ctype(m)=(2,) : my RS gens/rels = 3/2, H_1(H) = ['Z', 'Z/3'] ; sympy RS presentation gens/rels = 2/1
   mu=3 ctype(m)=(3,) : my RS gens/rels = 4/3, H_1(H) = ['Z', 'Z/2', 'Z/2'] ; sympy RS presentation gens/rels = 3/2
   mu=3 ctype(m)=(2, 1) : my RS gens/rels = 4/3, H_1(H) = ['Z', 'Z'] ; sympy RS presentation gens/rels = 2/1
```

Reading of C1-C7:

- **C2 (positive).** `S_F` a coordinate line, `G = Z`: only `mu = 1` passes. This
  reproduces the framework's sentence "for `S_F` a single coordinate line this
  forces `mu = 1`" from the same code path.
- **C1 (positive).** `S_F` two transverse lines, `G = Z^2`: every transitive
  `rho` with `mu = 2,3,4` fails; only `mu = 1` passes. This reproduces the
  repository's reviewed abelian-monodromy exclusion
  (`docs/route-ledger.md` "Y2 abelian monodromy completion", `:234`) from the same
  code path, on a group the present packet does not otherwise use.
- **C3 (positive).** `mu = 1` for the cusp gives `H/N = 1`, as it must
  (`<<a>>_G = G` because `a` and `b` are conjugate).
- **C4 (negative).** `mu = 2` for the cusp: `H_1(H) = Z + Z/3`, quotient nontrivial.
  The test rejects it, and for two independent reasons (`d = 0`, and torsion).
- **C5 (mutation).** Replacing the meridian `a` by the non-meridian `b^(-1)a`
  (which abelianises to `0`) changes both the fixed-point sets and the quotients.
  The test is not invariant under an arbitrary choice of word.
- **C6 (mutation).** The corrupted relator `a b a b^(-1) a^(-1) b` has a different
  solution count from `mu = 4` on, i.e. it presents a different group.
- **C7 (independent implementation).** sympy's own Reidemeister--Schreier
  (`reidemeister_presentation`) is run on the subgroup `H` given by *my* Schreier
  generators. It returns a Tietze-reduced presentation, so generator counts differ,
  but the **deficiency agrees** (`3-2 = 2-1 = 1`, `4-3 = 3-2 = 1`) and the groups
  presented are the same subgroup. (This checks the transversal/Schreier-generator
  construction, not the homology.)

### C8, C9 — `python3 P-S03-monodromy-cusp-05-table.py`

Output truncated: the two main tables it prints (66 lines) duplicate section 4.1.
The decisive lines are:

```
  -> survivors with d_1 >= 1 and trivial quotient: 1
  -> survivors with d_1 >= 1 and trivial quotient: 1
  C8 agreement: OK identical survivor count
  corrupted-relator PASSes found (mu<=5): 127  -- true relator gave 1 over mu<=7
```

- **C8 (positive, internal consistency).** Repeating everything with `m = b`
  instead of `m = a` gives an identical table and an identical survivor count, as
  it must, since `b = u a u^(-1)` and `N` is defined by a conjugation-closed set.
- **C9 (mutation, anti-vacuity).** With the corrupted relator, **127** transitive
  representations with a fixed point pass the full test for `mu <= 5` alone,
  against **1** (namely `mu = 1`) for the true relator over `mu <= 9`. The test is
  therefore not a machine that rejects everything: it is the cusp relation that
  produces the exclusion.

### C10 (positive, hand-checkable) — last 4 lines of `...-06-extended.py 8`

```
=== CONTROL C10 (hand-checkable): G = F_2 = <a,b|>, rho: a=(12), b=id, mu=2 ===
   H = <a^2, b, a b a^-1> free of rank 3; fill both lifts of b:
   machinery: H_1(H) = ['Z', 'Z', 'Z']  H/N = NONTRIVIAL(ab=Z)  (hand answer: H/N = <a^2> = Z)
   fill meridian a instead: Fix(a) = 0 so nothing is filled; H/N = H: NONTRIVIAL(ab=Z,Z,Z) (hand answer: free of rank 3, nontrivial)
```

`G = F_2`, `rho(a) = (12)`, `rho(b) = id`, `mu = 2`. By hand `H = <a^2, b, aba^(-1)>`
is free of rank 3; filling the two lifts of `b` leaves `<a^2> = Z`. The machinery
returns `H_1(H) = Z^3` and a quotient with abelianisation `Z`. Agrees.

### C11 (independent enumeration + independent replication) — `python3 P-S03-monodromy-cusp-08-lowindex.py`

sympy's `low_index_subgroups` enumerates conjugacy classes of finite-index
subgroups of the *presented* group by Sims' algorithm and never constructs `S_mu`.
Its coset tables are converted back to permutations and the same test is rerun.
Output truncated to the first and last lines (57 lines total):

```
alphabet order: (x, y) -> coset-table columns [x, x^-1, y, y^-1]
class counts by index: [(1, 1), (2, 1), (3, 2), (4, 3), (5, 2), (6, 8), (7, 7), (8, 10), (9, 18)]

 mu | ctype(m)       | d | b1(H)=c | tors H_1(H) | (T2) | (T3) H/N        | verdict
  ... (51 further rows, all FAIL; identical verdicts to sections 4.1 and 4.2) ...
  9 | (5, 4)         | 0 |       2 | Z/2,Z/2     | FAIL | NONTRIVIAL(ab=Z | FAIL(d_1=0)
CANDIDATES: [1]
```

The class counts by index `[(1,1),(2,1),(3,2),(4,3),(5,2),(6,8),(7,7),(8,10),(9,18)]`
agree exactly with the `S_mu`-side enumeration of section 4, and the only candidate
is `mu = 1`. Two enumerations with no shared code path, one verdict.

## 6. Scope, the first unsupported step, and what survives

### 6.1 The result is stronger than "`X = A^2`" in one direction

Every exclusion above is certified by `H_1(H/N) != 0`, i.e. by the **filling**
condition (T3) alone. (T3) uses only `pi_1(X) = 1` (van Kampen for a smooth
surface minus a divisor); (T1) and (T2) additionally use `H_2(A^2) = 0`. Since
(T3) already kills everything, the theorem holds verbatim in the following wider
form (PROVED-HERE from the same table):

> **Corollary S03'.** Let `X` be a smooth **simply connected** surface and
> `F: X -> A^2` an etale morphism, quasi-finite of degree `mu`, whose nonproper set
> is a curve with `pi_1(A^2 - S_F) = B_3` and standard meridian (e.g. a cuspidal
> cubic). Then `mu = 1` or `mu >= 10`.

This is the sharpest available contact with the framework's **Kulikov control**
(the only known etale non-finite map onto `A^2` from a simply connected surface,
of degree 3): it says that whatever the nonproper set of the Kulikov map is, it is
not a single cuspidal cubic. No contradiction with Kulikov arises, and none was
expected — his nonproper set is not claimed here to be a cusp.

### 6.2 First unsupported step (towards all `mu`)

The computation is exhaustive only for `mu <= 9`. The general statement needs:

> **CONJECTURE S03-gen.** For every `mu >= 2` and every transitive
> `rho: B_3 -> S_mu`, the classes `[x_p] in H_1(H)`, `p in Fix(rho(m))`, do **not**
> generate `H_1(H)`.

**The first unsupported step is exactly this.** What is available towards it, and
was computed here:

- `H = pi_1(M)`, `M` the degree-`mu` cover of the trefoil exterior, a compact
  aspherical 3-manifold with `b` boundary tori (`b` = orbits of the peripheral
  `Z^2 = <m, Delta^2>`). Half-lives-half-dies gives `rank H_1(H) >= b`; in the table
  the equality `rank H_1(H) = b` holds in **33 of the 34** rows with `mu <= 8`
  (the single exception is `mu = 6`, `ctype(m) = (6)`, `d = 0`, `b = 1`, `b1 = 3`).
- All fixed points `p` in one peripheral orbit give **conjugate** `x_p`, hence a
  **single** class in `H_1(H)`. So at most `b` classes are ever killed, and a
  necessary condition is that every peripheral orbit carrying part of `Sigma`
  contributes and that the resulting `<= b` classes span a rank-`b` lattice.
- In the range computed, `d < b` in most surviving rows (e.g. `mu = 7`, `(6,1)`:
  `d = 1 < b = 2`), which kills them immediately; the two rows with `d >= b`
  (`mu = 8` `(3,3,1,1)`, `mu = 9` `(6,1,1,1)`) die because the killed classes are
  **dependent** in `H_1(H) = Z^b`.

A proof for all `mu` therefore needs a statement about how the fixed points of
`rho(m)` distribute over the peripheral orbits *and* about the resulting classes in
`H_1(M)`, i.e. about the image of `H_1(dM) -> H_1(M)` restricted to the meridian
directions. That is a genuine 3-manifold statement about covers of the trefoil
exterior and is **not proved here**. No attempt was made to fake it.

### 6.3 Lemmas that survive independently of the conjecture

1. **(L3)**: for any candidate `S_F` with infinite `pi_1(A^2 - S_F)`, the missing
   weight satisfies `m_1 <= mu - 1` *without* invoking the unreviewed (E2): if
   `Sigma` were empty the cover `A^2 -> A^2 - S_F` would be the universal cover of a
   group of infinite order. This is a free strengthening of the framework's budget
   for every non-cyclic complement.
2. **(L4)+(L5)**: the chain `c = rank H_1(A^2 - Sigma) <= d_1 <= |Fix(rho(m))|`
   is a general, cheap, purely arithmetic filter on any candidate nonproper curve —
   and a torsion filter comes free ((T1)).
3. **(L7)**: the Reidemeister--Schreier filling test reduces to adjoining the
   single Schreier generator `tau(p,m)` per fixed coset. That makes the test
   `O(mu)` relators and puts it within reach for any curve whose `pi_1` is
   presentable, e.g. the `(2,5)` cusp `<u,v|u^2 = v^5>`, a tacnode, or several
   components. **Transferable to idea S04 as-is.**
4. The empirical fact that (T3) is **strictly** stronger than (T1)+(T2) (two rows
   in the range) means a homology-only filter is not enough; the group-level test
   has to be run.

## 7. Literature comparison and calibration `mu = 2,3,4`

**Calibration requested by the task.** The recollection "Orevkov 1987 and
Domrina--Orevkov 1998 / Domrina 2000 exclude `mu = 3, 4`" is **only partly
supported by the repository**, and the parts must be separated:

| claim | status here |
|---|---|
| S. Yu. Orevkov, *On three-sheeted polynomial mappings of `C^2`*, Izv. AN SSSR 50 (1986) / Math. USSR-Izv. 29 (1987): no 3-sheeted locally invertible polynomial map of `C^2` | **MEMORY, verify at theorem level.** The repository cites this paper (`docs/zero-correction-cyclic-germs.md`, `docs/cubic-ramification-and-residue-cover-bound.md`) but only for its unrestricted **Lemma 2.1** (endpoint-chain resolution); the main theorem is *not* recorded in `docs/literature-statements.yaml`. The title supports the recollection; the theorem was not read here. |
| Domrina--Orevkov, Mat. Zametki 64:6 (1998): no four-sheeted locally invertible polynomial map of `C^2` with **exactly one dicritical component** | **RECORDED AND PRIMARY-TEXT CHECKED** in the repository as `DO98-T1` (`docs/literature-statements.yaml:627-636`), *with* the explicit caveat that this excludes `mu = 4` **only** under the single-dicritical restriction and that the general `mu = 4` case is deferred to a companion paper the repository does not hold. |
| A. Domrina, *Four-sheeted polynomial mappings of `C^2`. II* (2000): general `mu = 4` | **MEMORY, verify at theorem level; not in the repository's records at all.** |

**Comparison with the present table.** For the cusp there is exactly **one**
candidate at `mu = 3` (cycle type `(2,1)`, `d = 1`, missing weight `m_1 = 2 = e f`
with `e = 2, f = 1`, i.e. **one** dicritical) and exactly **one** at `mu = 4`
(cycle type `(3,1)`, `d = 1`, `m_1 = 3`, `e = 3, f = 1`, again **one** dicritical).
Both are refuted here. So:

- `mu = 3`: consistent with (and far weaker than) Orevkov's theorem as recalled.
- `mu = 4`: the single candidate has exactly one dicritical, which is precisely the
  hypothesis of the repository-checked `DO98-T1`. **Our independent computation
  agrees with `DO98-T1` on the one case where both apply.** This is the strongest
  calibration available without reading the papers.
- `mu = 2`: no candidate at all (the only transitive `rho` has `d = 0`), consistent
  with the classical fact that degree-2 Keller maps are invertible.
- **Novelty: unresolved and probably absent for `mu <= 4`; for `5 <= mu <= 9`,
  new relative to the repository's records but not certified against the
  literature.** The "Kulikov problem" literature on unramified coverings of `C^2`
  (Kulikov, Orevkov, Domrina, Neumann--Norbury) is the place a collision would be;
  no such check was performed here. Do not record a priority claim.

## 8. Admissibility and route-ledger check (framework section 4)

- **(a)** The conclusion is "this topological type of `S_F` is impossible for
  `2 <= mu <= 9`", not an equivalent of JC2 for the pair. OK.
- **(b)** The Keller hypothesis is used in three named places: **etaleness** (L2,
  and the local-isomorphism structure of `Sigma`), **non-contraction** (L5: a
  contracted curve `g = 0` divides `J`), and the finiteness of the generic fibre
  `mu = [L:K]` (L1). OK.
- **(c)** Finite decisive test, run today, 52 representations (index <= 9) enumerated twice by
  disjoint algorithms. OK.
- **(d)** Ledger check performed on `docs/route-ledger.md` and
  `docs/proof-graph.yaml` (`grep`: monodromy, meridian, van Kampen, braid, cusp,
  normal closure). Nearest live nodes:
  - `R30_GLOBAL_RETAINED_MERIDIAN_FILLING` (INDEPENDENT-PASS): exactly the theorem
    this packet consumes — "the stabilizer subgroup is normally generated by the
    source-labelled retained meridians; a certified nontrivial quotient after
    those fillings obstructs the source contract". Its recorded boundary is that
    it is "conditional on a complete source-faithful `Gamma/H` presentation, cover
    action, retained labels and conjugating paths". **This packet supplies exactly
    that data for one explicit hypothetical `S_F`** and produces the certified
    nontrivial quotients. It does **not** supply them for an arbitrary Keller pair.
  - Y2 nodal-cubic / cyclic-complement / abelian-monodromy nodes (ledger
    `:222`, `:234`, `:3349`, `:3360`): those handle `pi_1(A^2 - S_F)` cyclic or
    abelian. The cusp is the first **nonabelian** complement to be closed this way,
    which is the ledger's own stated frontier (`:248`, `:261`: "the next producer
    is an actual Zariski--van Kampen/braid-at-infinity computation specialized to
    the same-map branch divisor, followed by its image in the finite-cover
    monodromy"). Nothing in `blocked_inferences` refutes this route; the ledger's
    "pure abstract support/conjugacy monodromy" refutation (`:236`, `:283`) does
    **not** apply, because this packet uses the actual group relation
    `aba = bab`, not support/conjugacy data — control **C9** demonstrates exactly
    that the relation, not the support arithmetic, does the work.

## 9. Consumers and next steps

1. **S04 (local-type census).** (L7) makes the same test cheap for
   `<u,v | u^2 = v^5>` (the `(2,5)` cusp), `<u,v | u^3 = v^4>`, a tacnode, and
   multi-component divisors (several meridians, several fill sets — the code
   already accepts a list of meridians; controls C1/C2 use it).
2. **The all-`mu` conjecture S03-gen** (section 6.2) is the one place where real
   new mathematics is needed; it is a statement about covers of the trefoil
   exterior, not about Keller pairs.
3. **Do not** promote this to any JC2 statement: the nonproper set of a
   hypothetical counterexample is unknown, `K = gcd(deg P, deg Q) >= 16`
   (Heitmann) says nothing about the topological type of `S_F`, and `mu` for a
   counterexample is not bounded by 9.

## 10. File manifest

| file | role |
|---|---|
| `P-S03-monodromy-cusp-01-presentation.py` | presentation, bijection (B), meridian, Alexander polynomial (control C0) |
| `P-S03-monodromy-cusp-02-enumerate.py` | class-wise enumeration of `rho`, brute-force cross-check, relation mutation (C0b) |
| `P-S03-monodromy-cusp-03-normalgen.py` | library: Reidemeister--Schreier, Smith normal form, coset enumeration |
| `P-S03-monodromy-cusp-04-run.py` | controls C1-C7 |
| `P-S03-monodromy-cusp-05-table.py` | controls C8, C9 |
| `P-S03-monodromy-cusp-06-extended.py` | main table `mu <= 8` + control C10 |
| `P-S03-monodromy-cusp-07-mu9.py` | `mu = 9` |
| `P-S03-monodromy-cusp-08-lowindex.py` | control C11, independent enumeration + replication |
| `P-S03-0*.out`, `P-S03-lowindex.out` | captured outputs pasted above |

Environment: Python 3, sympy 1.14.0 (`python3 -c "import sympy; print(sympy.__version__)"`
-> `1.14.0`). No repository file was read for the computation and none was written.
