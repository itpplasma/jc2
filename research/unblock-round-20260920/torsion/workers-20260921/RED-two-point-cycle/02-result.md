# Two-point cycle: exact identity, refutation of (CYC), and the residual

21 September 2026. Fable/Claude, reducible cycle lane. Scratch evidence;
computation = evidence only. Notation and target as in
`01-target-and-bridge.md`. Frames: `y_1` based at its tube points (equivalent
to the vertical whisker), `K_{y_1} = <m_1, m_2>`; `T_1, T_2` the sheet
transports of the two tube connectors `y_1 -> y_2`; `h = tau'' tau'^{-1}`;
`E'_2 := T_1^{-1} E_2(y_2) = rho(h)-image of E_2`, `A'_{y_2} := T_1^{-1} A_{y_2}`.

## 1. Lemma (ordinary mutual nodes carry no defect)

At an ordinary mutual node `y` of two immersed branches, C/126 (L) and C/31
give `Delta_y = 0`. Proof: `K_y = <m_1, m_2>` is abelian with both meridians
commuting; a `K_y`-orbit `O` on which both meridians act trivially is a
singleton, hence a source point by C/31 (1) unless one branch is missing on
it (order-one missing), in which case it is in `E_1 u E_2`. An orbit of size
`>= 2` has some meridian nontrivial, say `m_2`; by (L) `m_1` is trivial on `O`
and `O n E_1 = empty`, so `O` is one `m_2`-cycle and `O subset E_2`. Thus
`Omega = A_y u E_1 u E_2` exactly, `V_y = empty`. (Matches C/291--292's
`Delta = 0` for immersed points; used only at the two selected nodes.)

## 2. Exact identity (AUTHOR-PROOF; set-theoretic)

With the frames above and `r = sum_{z in S \ T} Delta_z`, the reviewed ledger
(B) and Lemma 1 give `n_{y_1} = mu - e_1 - e_2 = 1 + r` and

    |A_{y_1} n A'_{y_2}| = 1 + r - eps_1,      eps_1 := |A_{y_1} n E'_2|,
    0 <= eps_1 <= min(1 + r, e_2).

Proof: `Omega \ A'_{y_2} = E_1 u E'_2` (tube lemma: the `C_1` missing set at
`y_2` pulled back through the `C_1` tube is `E_1`; Lemma 1 at `y_2`). Hence
`A_{y_1} \ A'_{y_2} = A_{y_1} n E'_2` since `A_{y_1} n E_1 = empty`. The
same holds in the `C_2`-tube frame with `eps_2 := |A_{y_1} n E'_1|`,
`E'_1 = T_2^{-1} E_1(y_2)`. Consequences:

* (CYC) `rho(h) R_2 = R_2` implies `eps_1 = 0` and the C/300 bound `1 + r`.
* Whenever `min(e_1, e_2) <= r` the bound `|A n A'| >= 1 + r - min(e_1,e_2)
  >= 1` holds in the better frame: this is exactly C/287 (3) with cost
  `(c_i - 1) e_i = e_i` for the repeated component, now seen to be sharp
  only when `eps_i = e_i`.
* The common set is empty in the `C_i`-frame iff `eps_i = 1 + r`, i.e. every
  source sheet over `y_1` continues along `C_i` into a missing sheet of the
  other component over `y_2`.

Geometric reading: `eps_1` is the number of source points over `y_1` whose
continuation along the closure `Gamma_1` of the `C_1`-retained cover (along
the chosen arc) closes over `y_2` at a point of the missing curve `Z_2`.
No reviewed statement bounds this number.

## 3. Refutation of (CYC) and of the bound `1 + r` (falsification phase)

(a) Permutation level, all reviewed local hypotheses (`check_two_point_cycle.py`,
H1--H7: node commutation, supports inside missing sets, C/126 separation,
orbitwise (L), C/284 tube conjugation and set transport, ledger (B),
transitivity of the displayed elements).
* The C/300 section-5 S5 datum satisfies H1--H7 with `eps_1 = eps_2 = 1 >
  r = 0`; the common set is empty in BOTH tube frames; `rho(h)` preserves
  neither `R_1` nor `R_2`.
* Exhaustive `mu <= 5`, `r <= 2`: 25,800 valid data at `mu = 5`; profiles
  with empty common set exist for every `(e_1, e_2)` with
  `min(e_1,e_2) >= 1 + r`, e.g. `mu = 5, e = (1,2), r = 1, eps_1 = 2`.
  No valid datum violates `eps_i <= min(1+r, e_i)`.
* (c) Wrong-frame control: a forest-compatible datum (`eps = 0`, common
  sheet `{4}`) loses its shared sheet when the `C_1` connector to `y_2` is
  replaced by a non-tube path moving one `C_1`-missing sheet.

(b) Geometric level: actual complement group of an actual divisor of the
target's exact type. `C_1: y^2 = x^3`, `C_2: y^2 = (x+3)(x-3/2)^2`, both
`A1`-normalized of Chau type `(2,3)` (`m_i = 1`, one point at infinity,
`I_infinity = 7`), meeting transversally exactly at `(1, +-1)`; `C_1` has
one cusp, `C_2` one ordinary node. `G = pi_1(A2 \ D)` by affine
Zariski--van Kampen (projection to `x`, no vertical asymptotes, branch
values `-3, 0, 1, 3/2`, 16 relators computed by exact Hurwitz transport of
the four fibre generators; `H_1(G) = Z^2`). The tube connectors, the `C_i`
tube-group generators (loops around every puncture of `C_i^o`), the
tube-whiskered cusp and `C_2`-node local groups and the branch-B transport
`theta_A` are literal paths (section 6 of `README.md`); their words are in
`words.json`. GAP lists all 193 subgroups of index `<= 9`, i.e. all
transitive actions of degree `<= 9`. For each action the missing sets are
the minimal tube-group-invariant sets containing the meridian supports
(plus every choice of order-one missing orbits; 474 data).

Result: two transitive actions of degree `mu = 9`,

    #14: g1 = (2 4 9 7 3 5), g2 = (6 8), g3 = (1 2 6 9 8 3), g4 = (4 7)
    #15: g1 = (2 4 3 5)(7 9), g2 = (6 8), g3 = (1 2 6 3)(8 9), g4 = (4 7)

satisfy separation and (L) at `y_1`, `y_2` and at the `C_2` node, with
`E_1 = {2,3,4,5,7,9}` (`e_1 = 6`), `E_2 = {6,8}` (`e_2 = 2`), `A_{y_1} = {1}`,
`A_{y_2} = {5}`, `Delta = 0` at both selected nodes and at the `C_2` node,
`Delta_cusp = 3`. For all four arc choices: `rho(h)` preserves `R_1` but
NOT `R_2` (`E'_2 = {1,6}` or `{1,8}`), `eps_1 = 1`, `A_{y_1} n A'_{y_2} =
empty` in the `C_1`-tube frame, while `eps_2 = 0` and the `C_2`-tube frame
keeps the sheet `{1}`. Every other fully consistent action (`mu = 6, 9`)
has `n_{y_1} = n_{y_2} = 0` and `eps = 0`. Below degree 9 no action passes
all local checks with a source point at a node.

So (CYC) fails for an actual `pi_1(A2 \ D)` of the target's type with every
reviewed local hypothesis satisfied. The only hypothesis separating these
actions from a Keller source is the global ledger: `e_1 + e_2 + sum Delta =
11 != mu - 1 = 8` (they are normal topological covers with `chi(X) != 1`).
The permutation controls in (a) satisfy the ledger but are not actions of
an actual complement group. No control satisfies both.

## 4. SCOPE / CONSUMER / MUTATION CONTROLS / RESIDUAL / NON-CLAIMS

SCOPE. Theorem 2 is an exact identity for every two-point cycle of
immersed branches with the C/300 frames; it closes no example by itself.
It removes the universal statement (CYC) (refuted at permutation level
with the ledger, and at actual-`G` level without it) and shows C/287 (3)'s
repeated cost `e_2` is the sharp worst case (`eps_2 = e_2` attained at
permutation level).

CONSUMER. Composition into C/287--288 (3) and C/300 (F): for a selected
component-simple set `T` whose incidence graph has exactly one cycle,
choose a spanning forest, base as in C/300 section 3, and charge the closing
edge `(i, y)` the cycle excess `eps_{i,y} := |A_y n (E'_i)|` instead of
`e_i`; then `|n_{y in T} A_y| >= 1 + sum_{S \ T} Delta_z - eps_{i,y}`.
Joint generation (P3) in these frames still yields the C/273--274
contradiction whenever `eps_{i,y} <= sum_{S \ T} Delta_z`. For immersed `D`
(C/291--292: `Delta = 0`) this needs `eps = 0` exactly, which is the open
producer below.

MUTATION CONTROLS. (i) ledger `mu` instead of `mu - 1`: identity forces
`|A n A'| = r - eps`, empty at `r = eps` (checker H6 rejects). (ii) drop
(L): H4 rejects data with two branches missing on one orbit; the identity
then needs `Delta_y > 0` terms. (iii) non-tube connector (c): shared sheet
lost even with `eps = 0`. (iv) actual `G` with a non-transitive image or a
component with no missing sheet: rejected (H7 / `e_i = 0`).

RESIDUAL. The strongest surviving class after this note: two-point cycles
(and, by the same identity applied to any closing edge, all one-cycle
incidence graphs) with `min_i eps_i > sum_{S \ T} Delta_z`; for immersed
`D` this is `eps_1 > 0` and `eps_2 > 0`, i.e. some source point over `y_1`
continues along EACH component into the other's missing curve over `y_2`
for every arc choice. Equivalently the residual is the set of Keller
sources for which the tube monodromies of `Gamma_1` and `Gamma_2` both
carry an `X`-point over `y_1` into `Z` over `y_2`.

NON-CLAIMS. No proof that an actual Keller source has `eps_i = 0`; no
claim that the degree-9 actions extend to Keller sources (they violate the
ledger); no joint-generation statement (P3); no extension to intrinsic
multibranch selected points or to non-immersed mutual points (Lemma 1 uses
smooth branches); no statement about cycles of length `> 2` beyond the
one-closing-edge remark; no independent review of the numerical ZvK data
(exact Hurwitz words were calibrated against 14/16 bump-isotopy words; the
two mismatches are a documented failure of the bump method on a stretched
long path, and the Hurwitz words satisfy the expected node/cusp/tangency
relations); GAP's low-index enumeration is complete only for degree `<= 9`.

## 5. First open implication after this note

    (TUBE) + (L) + ledger  =/=>  eps_1 = 0.
    Missing statement X: for an actual Keller source, the `C_1`-retained
    continuation along the arc of every source point over y_1 closes over
    y_2 at a source point or a V-sheet, never at a Z_2-point (and the
    same with 1 <-> 2), or a weaker bound eps_i <= r.

Any proof of X must use the global Keller structure (`chi(X) = 1` and the
actual source), since the topological covers #14/#15 satisfy every local
hypothesis and violate X.
