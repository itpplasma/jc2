# Cycle bridge X: exact target and first unsupported bridge

21 September 2026. Worker: Fable/Claude, reducible overlap/cycle lane (20%).
Predecessor: W3 = `../RED-two-point-cycle/` (refuted (CYC), isolated X).
Live main at start: `cae7c442a52136cd63c6be3df5589f1c19491f77`. Scratch
evidence only; no authoritative status is edited. COMMITS: none.

## EXACT TARGET

Source. `F = (P,Q): A2 -> A2` polynomial Keller map, generic degree
`mu > 1`; `Y` the finite normalization of the target in `C(x,y)`, the
source `X = A2` open in `Y` with `M = Y \ X` a union of missing prime
divisors (C/201--202). `D = C_1 u C_2` the COMPLETE reduced nonproper
divisor, each `C_i` irreducible and `A1`-normalized, `C_1 n C_2 = {y_1, y_2}`
two transverse ordinary mutual nodes (smooth points of both components);
every other finite singularity of `D` is an intrinsic node or a unibranch
point of one component. `S` = special set (C/31/C/287), `T = {y_1, y_2}`,
`r := sum_{z in S \ T} Delta_z`. Frames as in C/300 section 3 and W3:
`E_i(y)`, `R_i(y) = Omega \ E_i(y)`, `A_y` the source sheets over `y`,
`T_1` the sheet transport of a C/284 tube connector `tau'` through the
`C_1` tube from `b_{y_1}` to `b_{y_2}` (ANY path in the normal tube `P_1`
over `C_1^o`; C/284 Lemma is pathwise), `A'_{y_2} := T_1^{-1} A_{y_2}`,
`E'_2 := T_1^{-1} E_2(y_2)`, and W3's exact identity (author-proof, checked
independently in `check_ledger_permutation.py`)

    |A_{y_1} n A'_{y_2}| = 1 + r - eps_1,   eps_1 := |A_{y_1} n E'_2|.

Claim X (universal form, as handed over):

    (X_i)  for every tube connector tau through the C_i tube,
           eps_i(tau) := |A_{y_1} n T_i^{-1} E_j(y_2)| <= r      (j != i).

Geometric reading (W3 section 5): no source point over `y_1` continues
along the retained closure `Gamma_i` of `F^{-1}(C_i^o)` into a point of a
missing prime over `C_j` lying over `y_2`, beyond the defect reserve `r`.
For immersed `D` (all `Delta = 0`, C/291--292, C/299): `eps_i = 0`.

Existential form (what the consumer can use, since the consumer CHOOSES
the connector and C/284 holds for every path in the tube):

    (X_i^E)  there is a tube connector tau with eps_i(tau) <= r.

Quantifiers: for EVERY Keller source of the displayed type; complete
divisor; both nodes selected, both tubes actual.

Consumer. C/287--288 (3) and C/300 (F): with the closing edge of the
two-point cycle charged `eps_i` instead of `e_j`, the selected local groups
`K_{y_1}, K'_{y_2}` share a fixed sheet; with based joint generation (P3)
this feeds the C/273--274 transitivity contradiction. If X succeeds, C/287
(3)'s repeated cost `(c_j - 1) e_j = e_j` for the two-point cycle becomes
unnecessary.

## FIRST UNSUPPORTED BRIDGE

Everything reviewed is local (C/31 (1)--(2), C/126 (L), C/284 pathwise
tube transport, C/291--292 Kummer local model, C/299 residue degree one)
or a global COUNT (source ledger `sum e_i + sum Delta = mu - 1`). W3
showed that these do not imply X at the permutation level, and that the
actual complement group of an actual divisor of the target's type
(two cubics) has transitive actions satisfying every local hypothesis with
`eps_1 = 1 > r`... but with the ledger violated. The first unsupported
arrow is therefore

    (local reviewed hypotheses) + (source ledger / chi(X) = 1)
    + (actual source structure: X = A2, pi_1(X) = 1, Y smooth along
       immersed M, missing primes = disjoint affine lines)
        ==>  eps_i <= r for the chosen connector.                   (*)

What is NOT known: any statement relating the continuation of a retained
sheet along the `C_1` tube to the missing primes over `C_2`. The reviewed
tube lemma constrains `T_1` on `R_1` as a set only.

## Falsification plan (executed; results in `02-result.md`)

(a) Permutation level with the ledger imposed (immersed sector, `mu <= 6`,
    independent re-implementation of W3's H1--H7): does the ledger remove
    every datum with `eps > r`?  Also: the role of H7 (transitivity of the
    displayed elements) and the prime-orbit refinement X'.
(b) Actual complement group of W3's two-cubic divisor, ALL transitive
    actions of degree `<= 12` (GAP low-index, extending W3's `<= 9`):
    search for an action with every local hypothesis AND the ledger
    (`chi(X) = 1`) AND `eps > r`; additionally test `pi_1(X) = 1`
    (`H/<<retained meridians>>_H`, `pi1_test.g`), a second necessary
    condition for `X = A2` that the ledger does not see.
(c) Exact structural reformulations of X in the immersed case (Euler
    characteristic of the retained closure, degree-one components,
    places at infinity), to locate the geometry that a proof must use.
