# R1-fold-inclusive: exact target and first unsupported bridge

Worker: Fable/Claude frontier worker (lane H_A heavy R1 with folds, 40%),
21 September 2026. Live `refs/heads/main` at start:
`3c5ca55043da2cf86a455c5240828168bab4528b`. Scratch evidence only; no
authoritative status edits; no Git operations. Sibling worker
`../R1-straight-arm/` owns the no-fold straight-arm statement; this packet
covers curves WITH smooth folds only.

Consumed inputs (path, blob): C/284 `5b6ef6cf` (AUTHOR, reviewed by C/285
`3a7fc90f` PASS scoped); C/295 `3ba4fa73` (section 5: node groups); C/31
`63a86c53`; `deepest-rotational-multicore-20260921.md` `9ae96a3f` (section
5, smooth critical point in the same tube); W1 = `../R1-nofold/02-result.md`
`41b3549d` (AUTHOR: model 1.1--1.4, hypertree 3.1--3.3, tube realization
5.2--5.3); W2 = `../R1-clean-chain/02-result.md` `bcbb119a` (AUTHOR: Theorem
T, straight-arm bases); two-critical A6 curve
`R1-TUBE/session-astra-two-critical/proof.md` `4843216b`; cross-model
review `final-assembly-20260921/cross-model-review-same-tube-chain-fable-20260921.md`
`a22ee853` section 4.

## EXACT TARGET (restated)

Let `C` be the complete irreducible `A1`-normalized nonproper divisor of a
polynomial Keller map with `mu > 1`, given by a finite birational
parametrization `t -> (p(t), q(t))`, `n = deg p`, whose finite
singularities are `k >= 1` unibranch bad points `y_1..y_k` (the images of
the roots `t` of `p'` with `q'(t) = 0`, arbitrary unibranch analytic type)
and `N` ordinary nodes, and whose remaining `p`-critical points are smooth
folds `z_1..z_m` (simple roots of `p'` with `q' != 0`, `m >= 1`). Let `P`
be one normal circle bundle over `C^o = C \ Sing C` embedded in
`V = A^2 \ C` (C/284 section 2), `b_0 in P`, and let `tau_i` (bad) and
`sigma_f` (fold) be paths IN `P` from `b_0` to points `b_i`, `b_f` on the
normal circles over smooth points of the local balls `B_i`, `B_f`. Put

    K_i = tau_i . im(pi_1(B_i \ C, b_i)) . tau_i^{-1},
    K_f = sigma_f . im(pi_1(B_f \ C, b_f)) . sigma_f^{-1}   (subgroups of G = pi_1(V, b_0)).

CLAIM (fold-inclusive tube generation). (a) Consumer: for every such
connector system, `R ∩ ⋂_i Fix rho(K_i) ∩ ⋂_f Fix rho(K_f)` is nonempty
(`R` the retained set, `rho` the source action; C/284 (4.1) extended by the
fold groups). (b) Producer: there EXISTS one tube connector system for
which `< K_i, K_f : i bad, f fold >` is not contained in any proper
finite-index subgroup of `G`. Then `mu > 1` is contradicted: (a)+(b) give a
transitive action with a global fixed point.

The quantifiers are those of C/295's `(BAD)` reading (exists one tube
system), extended to the fold groups; C/284's theorem is `for every` tube
system, so (a) must hold for every system. The claim concerns the complete
nonproper divisor (irreducible); the consumer is C/284 Theorem 4.1 + C/285
composed with C/201--202, C/31, C/126. If (b) is proved for a class of fold
curves, the statement "bad tube-whiskered groups alone generate" (W1's
`(EXISTS-BAD)`) becomes unnecessary for that class -- OR SO THE TARGET
ASSUMES; section 2 below shows the two are the same statement.

## FIRST UNSUPPORTED BRIDGE

(a) is not the bridge: Lemma F of `02-result.md` (section 1) proves that a
tube-whiskered fold group is exactly the base-meridian group `< g_0 >` in
`G`, which fixes `R` pointwise (C/284 Lemma 3), so (a) is C/284 (4.1)
verbatim, and C/295 section 5's objection to node groups (two branches,
retained fixed set of size `2d - mu < d`) does not apply (one branch,
retained fixed set `R`, deficit `0` in the union bound).

Consequently `< K_i, K_f > = < K_i >` for every tube system (since
`g_0 in K_i` for every `i`), and (b) is LITERALLY W1's `(EXISTS-BAD)` for
the same tube system: the fold groups add nothing in `G`. The first
unsupported bridge is therefore NOT "fold groups may be added" but the
FIBRE-LEVEL statement where folds do matter:

> (FOLD-CLEAN-CHAIN) for the fold curve `C` there is ONE geometric basis
> `B` (system of base arms) and one base sheet `j_0` whose fold-inclusive
> chain configuration `H^{ch}_all(B, j_0) = < X_t^{ch} : t bad or fold >`
> (cactus hypertree with bad hyperedges of size `m_t` and fold hyperedges
> of size 2) generates the fibre group `F_n`.

Theorem 5.2 of W1 extended to cacti with fold black vertices (section 2 of
`02-result.md`) then gives `< K_i(tube) : i bad > = u . im(H^{ch}_all) . u^{-1}`
in `G`, so FOLD-CLEAN-CHAIN => (b) => exclusion. Without folds in the
chain, the bad clusters alone span a hyperforest with `m + 1` components
and cannot generate `F_n` (W1 3.3's count `sum_bad (m_t - 1) = n - 1 - m`),
so the bad-only fibre criterion is always FALSE on fold curves; the folds
are exactly what connect the hyperforest at fibre level while being
invisible in `G`.

## Falsification log (chronological; details and outputs in `receipt.txt`)

F1. (Lemma F, exact) tube-whiskered fold group = `< g_0 >`; checked in the
ZvK model on every curve below: the two generators of each fold factor are
equal in `G` (GAP), and each fold chain factor's image is contained in the
image of the first bad chain factor.
F2. Two-critical A6 curve (`p = t^4+t^3+t^2, q = t^5+t^4/2`): straight-arm
fold-inclusive chain clean for all base sheets; `G = Z` (Tietze), so the
target is moot for it (`02-result.md` section 3 (1)).
F3. Eight further fold curves of types (3,4),(3,5),(3,7),(4,5)x2,(4,7),
(5,6)x2 with one to three cusps: all clean, all `G = Z`. Rotated c295, A1,
E5 (folds with nonabelian `G`): clean from every base point tested, bad
tube groups generate `G` (index 1), explicit tube words verified (R295).
F4. Adversarial bases: Hurwitz-moved bases of R295 that are fibre-dirty;
two of them (`hw1m_1m`, `hw3p_3p`) are `G`-level dirty (intransitive
`S_4` image in the `S_5` action): generation is basis-dependent in `G`.
F5. Wrong-frame control passed (`wrong_frame_control.py`): a non-tube
whisker of a fold group destroys the common retained fixed sheet.
F6. Coordinator addendum: C/284 section 2 and C/285 section 3 state no
coprimality hypothesis (quoted in `02-result.md` section 6); the `lam =
3` and `s = 7` special-infinity members both have `G = Z`; `lam = 3` is
straight-arm DIRTY from five base points (fold-inclusive STRAIGHT-ARM
refuted) but clean after one Hurwitz move; the whole `s = 5` family has
`G = Z` outside an explicit 25-element set (Theorem 3 (iii)).
