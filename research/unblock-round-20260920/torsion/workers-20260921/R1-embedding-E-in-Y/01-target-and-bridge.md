# R1-embedding-E-in-Y: target and first unsupported bridge

21 September 2026. Fable/Claude worker (Opus 5), lane H_A, under
`docs/agent/worker-preamble.md`. LIVE SHA at start:
`e01a523571fefeb1acf1472e1abd0c607eb3ab60` (main). Dependency blobs are
pinned in `deps_blobs.txt`. AUTHOR/EVIDENCE scope only; no status file edited.

## EXACT TARGET

Equality-sector embedding exclusion. Let `F=(P,Q): X=A^2_C -> T=A^2_C` be a
polynomial Keller map with field degree `mu>1` whose COMPLETE reduced
nonproper divisor `C` is irreducible with normalization `A^1`, exactly one
non-node finite singular point `y` of multiplicity two (type `A_{2h}`), and
`N>=1` ordinary nodes. Reviewed inputs (source-equality proof.md Sections
1--6 with reviews `review-source-index-663c97d4` (Sections 1--4, PASS-WITH-
SCOPE) and `review-global-line-51b82ecf` (PASS: `v=1`)) give

    mu = 2h+2,  e = h+1 >= 3 (e=2 excluded classically, Domrina--Orevkov),
    finite normalization pi: Y -> T of degree 2e, X = Y \ M, one missing
    prime M = A^1 (BGV Thm 11.2(5)), residue degree one, normal index e,
    Ram(pi) = (e-1) M, Cl(Y) = Z[M], K_Y = (e-1)[M], Y smooth,
    pi^*(C) = E + e M with E = closure of F^{-1}(C), E -> C of degree e,
    F^{-1}(node) = empty, F^{-1}(y) = {omega_0}, local degree 2e-1 at the
    point z of M over y; E.M (finite part) = 2N + 2(e-1) (retained-cover.md,
    author level).

Claim to prove: no such `(Y, M, E, pi)` exists. Quantifiers: for every
`e>=3`, `N>=1`, every actual Keller source in this sector. The claim concerns
the complete nonproper divisor (irreducible). Consumer: the reviewed one-bad
reduction (source-equality Sections 5--6 plus review-global-line) and PLAN
head H_A; success would discharge the entire one-bad-multiplicity-two
`N>=1` sector of H_A and make the same-tube generation for it unnecessary.

## FIRST UNSUPPORTED BRIDGE

Every reviewed input above is local (Kummer/normalizer germs), topological
(source Euler ledger), or divisorial (class group, canonical class). The
bridge that is not reviewed is GLOBAL: that these data are inconsistent with
`Y` being the actual finite normalization of a polynomial map with source
`A^2`. Concretely, after this note the first open implication is

    (Y, M) = sphere-like surface Y(q, q+e, beta) of Part A
    + pi finite of degree 2e with Ram = (e-1) M, residue degree 1
    ==> contradiction,

i.e. the finite feasibility question of the intersection system in Part B
(q=1) and its cyclic-quotient analogue (q>=2). Part B derives the system;
it does not close it. Nothing here is promoted.

## Falsification phase (done before proof writing)

1. The abstract numerical data `(Y, M, K_Y=(e-1)M, Cl(Y)=Z[M])` are
   realized by smooth affine surfaces for every odd `e` (`P^1 x P^1` minus
   the graph of a degree-`k` map, `e=2k-1`) and, via Part A, for every `e`
   by the torsor `Y(1, e+1, beta)`; the intersection theory of `(Y, M)`
   alone cannot exclude anything.
2. Non-Keller controls on exactly these surfaces exist with an irreducible
   cuspidal (or cuspidal-plus-nodal) nonproper curve, one missing prime of
   index `e` and residue degree one (`check_normal_form.py`, `check_mu.py`):
   any exclusion must use the absence of interior ramification, which enters
   Part B only through E2 (contraction of the section at infinity) and E6
   (ramification supported on `M` and the boundary).
3. The `h=1` (`e=2`) positive control is imported (Domrina--Orevkov); Part
   B's system is stated for all `e>=2` and its small-tree emptiness includes
   `e=2`, but a small-tree search is not a proof for any `e`.
