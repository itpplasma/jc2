# RED-overlap-credit: exact target and first unsupported bridge

21 September 2026. Fable/Claude frontier worker, H_C reducible-cycle lane
(BP21-04). Live main at start: `33a89022`; refreshed to `834f1b8d` before
the mathematics (the new commits `fa17f8cb`, `9edaecca`, `77102108` touch
UNION-CORE ramification cores, T123 polar tails and the BP21-01 review, not
this target). Write scope: this directory only. No git operations.

## EXACT TARGET

Let `F: X=A2 -> A2` be a polynomial Keller map of degree `mu>1` with
COMPLETE reduced nonproper divisor `D = union_i C_i`, every `C_i^nu = A1`.
Let `S` contain all singular points of `D`, `T subset S` a finite set of
selected component-simple points (`b_(i,y) <= 1`); the component-point
incidence graph `Q` may contain cycles. Fix a spanning forest `Phi` of `Q`
and the C/300 section-3 connectors on `Phi` (root references `v_i`, tube
paths `gamma_iy` in the normal tubes `P_i`, whiskers `lambda_iy`, `tau_y`).
For a closing edge `(i,y) notin Phi` use the tube path `gamma'_iy` of `P_i`
from `v_i` to `v_iy`; its transported `C_i` branch retained set at `y`, read
in the common frame, is `g_iy R_i` with `g_iy = rho(h_iy)` the holonomy of
the closing loop. Let `K_y`, `A_y subset Omega` be the local groups and the
actual source-sheet sets in this ONE frame, `E_i = Omega \ R_i`,
`V_y = (intersection_(i in I_y) R_i^(y)) \ A_y`, `r = sum_(z in S\T) Delta_z`.

Claim (identity + bound), in the notation of BP21-04 (8):

    Ovl := |intersection_y A_y| - mu + sum_y |Omega \ A_y|
         = sum_i (c_i - 1) e_i + Ovl_Phi - L,

where `Ovl_Phi >= 0` is the forest overlap and `L` is the LEAK of the closing
edges, `L = |union_(closing (i,y)) (g_iy E_i \ U_Phi)|`,
`U_Phi = union_i E_i union union_y V_y`; hence the credit lower bound

    Ovl >= sum_i (c_i^Phi - 1) e_i + sum_(closing (i,y)) (e_i - l_iy),
    l_iy := |g_iy E_i \ U_Phi|  (per-edge leak, 0 <= l_iy <= e_i),

and `|intersection_y A_y| >= 1 + r - sum_closing l_iy`. (Found during the
replay: when a component meets no selected point its `e_i` must be moved
from the sums over `i` into the C/287 (1) credit `e_0`; see Theorem 1.)
For immersed `D`
and a closing edge whose continuation of every common source sheet lands in
a source point (`l = 0`; W3's `eps = 0`; Theorem S's condition), the C/300
bound `|intersection_y A_y| >= 1 + r` holds for the cycle.

Then (the mathematical part): express `L` through the retained closures
`Gamma_i = F^(-1)(C_i) n X` and their actual intersections in `A2`, and
find the exact Keller input that bounds `L`.

Quantifiers: all Keller sources with the stated `D`; all selections `T`
and forests `Phi`; the set identity is for the complete divisor; the
geometric statements are for two components and ordinary mutual nodes
unless stated. Consumer: C/287 (3) and C/300 (F) with the closing edges
charged `l_iy` instead of `e_i`; then C/273--274 once P3 joint generation
in the same frame is supplied. Statement made unnecessary if the target
succeeds with `L = 0` proved: W5's residual `X_1^E and X_2^E` open
implication (RED-cycle-linking section 5) for the covered class.

## FIRST UNSUPPORTED BRIDGE

The identity part is elementary inclusion-exclusion plus the reviewed
decomposition `Omega \ A_y = (disjoint union of transported missing sets)
disjoint_union V_y` (C/300 section 4, applied edge by edge). The bridge is

    (LEAK) for an actual Keller source the leak of a closing edge is bounded
           by source data that the reviewed inputs control;

concretely, for immersed two-component `D` with selected mutual nodes,
`l_(2,y_2) = [p_2 notin Gamma(p_1)]` (W4 Lemma B), and no reviewed statement
bounds this. W6b's Controls I/II (actual polynomial maps, nonconstant
Jacobian, `lk = 1`) satisfy every local hypothesis and have `l = 1`; W3's
actions #14/#15 satisfy every local hypothesis except the ledger and have
`l = 1`. Any proof of (LEAK) must use the vanishing of the finite
ramification divisor globally.

Falsification phase (section 2 of `02-result.md`): the identity is
replayed on Control I, on #14/#15 and on a non-tube connector; the bound
fails on the first two exactly at `L`; the term where the Jacobian enters
is isolated (Proposition 3: distinct components of `F^(-1)(C_i)` meet only
at source points over intrinsic multibranch points of `C_i`; Control I has
`A . B = 2` over a smooth `C_1`).

Compact contract:

    CLAIM:   overlap-credit identity with closing edges; leak bound.
    SOURCE:  original F, complete D, C/201-202 normalization Y, X = Y \ M.
    INPUTS:  C/31, C/126 (L), C/284-285 transport, C/287-288 (B),(2),(3),
             C/300 (F), C/299 (immersed Delta = 0), CHAU07-LINECOMP
             (established/reviewed); W3 identity, W4 Lemmas A-D, W5/W6b
             Theorem S (author scope); generic-line count (this note,
             evidence, novelty unverified).
    DELTA:   general-graph identity; capacity+line-component residual
             sharpening; exact place where etaleness enters; a new
             degree inequality on the residual.
    FIRST GAP: (LEAK) on the sharpened residual.
    CONTROLS: Control I/II, #14/#15, S5 datum of C/300, non-tube mutation,
             maps (x, x y^k - y) for the Euler count.
    OUTPUT:  02-result.md, three checkers, receipt.txt; consumer C/287-288,
             C/300, then C/273-274.
    CHECK:   exhaustive finite replay of the identity; sympy replay of the
             Euler count with a ramification correction on non-Keller maps.
