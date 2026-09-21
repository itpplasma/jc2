# Cycle bridge X: falsification results, exact reformulations, residual

21 September 2026. Fable/Claude, reducible cycle lane. Scratch evidence;
computation = evidence only; author-level lemmas are marked AUTHOR-PROOF.
Notation as in `01-target-and-bridge.md` and W3. Immersed = all `Delta = 0`
(C/291--292, C/299): then `r = 0`, `n_{y_1} = n_{y_2} = 1`, `A_{y_j} = {p_j}`,
`Y` is smooth, the missing primes `M_j` are pairwise disjoint affine lines
of residue degree one with ramification indices `a_j`, `sum a_j = mu - 1`
(C/299, `immersed-source-extension-20260921.md` sections 2--3).

## 1. Permutation level with the ledger (question 1 of the assignment)

W3's checker already imposes the ledger as H6 (`sum e_i + sum Delta + r =
mu - 1`); the C/300 S5 datum satisfies it with `eps = 1 > r = 0`
(`check_ledger_permutation.py`, independent re-implementation). So the
ledger does NOT remove permutation failures. But the immersed scan
(`mu <= 6`, conjugation-reduced meridian pairs, `r <= 2`, all `H`) shows
that the failures are an artifact of H7:

**Lemma A (AUTHOR-PROOF, immersed sector).** In the `C_1`-tube frame with
`Delta_{y_1} = Delta_{y_2} = r = 0`: `eps_1 = 0` iff `E'_2 = E_2`, i.e. iff
the cycle holonomy `rho(h)` preserves `R_2` (W3's (CYC)). In that case the
displayed elements `m_1, m_2, m'_2, rho(h)` all preserve `E_2`, so they
cannot act transitively when `0 < e_2 < mu`.

Proof. `Omega = E_1 u E_2 u {p_1}` and `Omega = E_1 u E'_2 u A'_{y_2}` with
`|A'_{y_2}| = 1` (Lemma 1 of W3 at both nodes and `n = 1 + r = 1`).
`eps_1 = 0` means `p_1 notin E'_2`; also `p_1 notin E_1`; hence
`A'_{y_2} = {p_1}` and `E'_2 = Omega \ (E_1 u {p_1}) = E_2`. Conversely
`E'_2 = E_2` gives `p_1 notin E'_2`. Supports of `m_2, m'_2` lie in
`E_2 = E'_2`, `m_1` has support in `E_1`, and `rho(h) E_2 = E'_2 = E_2`. QED

Consequences. (i) Every H1--H7 datum with `r = 0` has `eps >= 1` (scan:
`eps > r` for 100% of the `r = 0` profiles at `mu = 3..6`, e.g.
`(e_1,e_2) = (2,2)`: 184 of 184), while with H7 dropped `eps = 0` data
exist for every profile (e.g. 444 of 1332). Transitivity of a Keller
source comes from the other tube loops (cusp/infinity/node loops), not
from the displayed elements; the permutation model therefore neither
refutes nor supports X. (ii) For immersed `D`, X (for a given connector)
is exactly (CYC) for that connector; W3's X is strictly weaker than (CYC)
only through the reserve `r`. (iii) The prime-orbit refinement X'
(`rho(h)` fixes each `m_2`-cycle of `E_2` as a set) is not implied by
`eps = 0` (scan column X'-fail); it is not needed by the consumer.

## 2. Actual complement group, degree <= 12, with ledger and pi_1 tests

Test bed: W3's exact two-cubic divisor `C_1: y^2 = x^3`, `C_2: y^2 =
(x+3)(x-3/2)^2`, presentation and loop dictionary frozen in W3's
`words.json`/`gap_lowindex.g` (not re-derived here). GAP
`LowIndexSubgroupsFpGroup(G, 12)`: 722 subgroups (index 1 included), i.e.
721 transitive actions of degree 2..12 (47 of degree 10, 38 of 11, 444 of
12; 280 s). `analyse_actions.py` (independent re-implementation of W3's
analysis, reproducing #14/#15) examined 2120 (action, order-one-orbit
choice) data:

    local hypotheses at y_1, y_2 (all four arc pairs), cusp, node:   79
    ledger  e_1 + e_2 + sum Delta = mu - 1  (chi(X) = 1):            15
    both:                                                             0

Every local-consistent datum has `mu = 3k`, `e_1 = 2k`, `n_cusp = 0`,
`Delta_cusp = k`, hence ledger excess `1 + e_2` and `chi(X) = -e_2 <= -1`;
`pi1_test.g` gives `H_1(X) = Z^{1+e_2}` for all 79 (never simply
connected). Cycle data: `eps_2 = 0` always (the `C_2` frame keeps a shared
sheet), `eps_1 in {0,1,2}` with `eps_1 >= 1` whenever `n_{y_1} >= 1`;
`eps_1 = 2` occurs at `mu = 12, e = (8,2), n_{y_1} = 2` (`|A n A'| = 0`
in the `C_1` frame). Result: the two-cubic test bed contains NO
ledger-consistent countercontrol up to degree 12, for a structural reason
(the cusp of `C_1` absorbs all sheets: `e_1 + Delta_cusp = mu`), so it
cannot decide X either way. A ledger-consistent control needs an immersed
nonabelian test bed; nodal affine curves with transverse infinity have
abelian complements (Zariski--Fulton--Deligne), and the two-strand
projections tried (line + nodal cubic, two parabolas) give `Z^2`. No
such test bed was built here.

## 3. Exact reformulations (immersed case; AUTHOR-PROOF)

Let `G_1` be the image of the tube group `pi_1(P_1)` acting on `R_1`; by
C/31 and C/284 its orbits on `R_1` are the connected components of the
retained cover `Gamma_1^o = F^{-1}(C_1^o) -> C_1^o`, and two tube
connectors differ by an element of `G_1`.

**Lemma B.** (i) `X_1^E` (some connector has `eps_1 = 0`) iff `p_1` and
`p_2` lie in one connected component of `Gamma_1^o u {p_1, p_2}` iff the
sheets of `p_1` and `T_1^{-1} p_2` lie in one `G_1`-orbit.
(ii) Universal `X_1` (every connector) iff the `G_1`-orbit of the `p_1`
sheet is a singleton iff the irreducible component `Gamma` of
`F^{-1}(C_1)` through `p_1` has degree one over `C_1`; it then contains
`p_2`. (iii) If moreover `C_1` is smooth, universal `X_1` forces
`Gamma ~ A1` closed in the source; by Abhyankar--Moh--Suzuki `Gamma` and
`C_1 = F(Gamma)` are coordinate lines and, in adapted coordinates,
`P(x,0) = x`, `Q = y (kappa + y Q_2)`.

Proof. (i) A path in `Gamma_1^o u {p_1,p_2}` from `p_1` to `p_2` with
interior in `Gamma_1^o` projects to a path in `C_1^o` between the tube
points, i.e. a connector; conversely a connector with `T_1 p_1 = p_2`
lifts to such a path (C/284). (ii) `eps_1(tau g) = 0` for all `g in G_1`
iff `g` fixes the `p_1` sheet for all `g`, iff the orbit is a singleton;
a singleton orbit is a degree-one component of the finite etale cover
over `C_1^o`; with `Delta = 0` its closure has no missing point over
`C_1^o` (all `n_y = d_1`), only `p_1, p_2` over the mutual nodes, and
over an intrinsic node of `C_1` a source point or an order-one missing
point (`a_{Z'} = 1`). (iii)
degree-one, finite, birational over smooth `C_1 ~ A1` gives `Gamma ~ A1`;
AMS twice; `F|_Gamma` is an isomorphism, whence the normal form. QED

Universal X is therefore a rigidity statement (a section of `F` over each
nonproper component), far stronger than the consumer needs. The consumer
needs `X_i^E`.

**Lemma C (Euler ledger of the retained closure).** Immersed, `C_1` with
`N_1` intrinsic nodes, `d_1 = mu - e_1 = e_2 + 1`:
`chi(Gamma_1^s) = 1 - e_2 - N_1 mu`; the normalization `hat Gamma_1 -> A1`
has degree `e_2 + 1`, profile `(1, (a_Z)_{Z/C_2})` over each of `t_1, t_2`,
profile `(1^{n_y}, (a_{Z'})_{Z'/C_1})` over each node branch, and is
unramified elsewhere. These invariants do NOT obstruct `X_1^E`-failure:
the monodromy model `d_1 = 4`, `e_2 = 3`, primes over `C_2` with
`a = (1,2)`, `N_1 = 0`, `sigma_{t_1} = (c d)`, `sigma_{t_2} = (a b)`, has
`p_1 = a`, `p_2` in `{c,d}`, two components each `~ A1 minus 2 points`,
`chi = -2 = 1 - e_2`, ledger satisfied. So mechanism (2) of the
assignment (curve Euler characteristics + `chi(X) = 1`) cannot prove X.

**Lemma D (where the actual source enters).** `X_1`-failure for `Gamma ni
p_1` means `Gamma^s` (an irreducible affine plane curve) has a place at
infinity along which `F -> y_2` (the point `q_Z in Z n Gamma_1`, `Z` a
missing prime over `C_2`); in the C/201 completion `S` with boundary tree
`E`, the closure of `Gamma^s` meets the dicritical leaf `E_Z` (leaves:
`E_Z` is adjacent to exactly one vertex of the connected subtree
`S \ Y`, by the tree property and Hartshorne connectedness of `S \ Y`).
For `Gamma' ni p_1` the component of `F^{-1}(C_2)`:

    (Gamma^s . Gamma'^s)_{A2} = 1 + [p_2 in Gamma n Gamma']
                              = lk(L_Gamma, L_Gamma')  (links at infinity)
                              = nu(Gamma)^T (-Q^{-1}) nu(Gamma')

when the closures meet `E` at distinct smooth points (`Q` = intersection
matrix of `E`, `nu` = boundary incidence vectors; plumbing linking
formula). Hence `X_1^E and X_2^E` iff this linking number equals 2. The
local model at `q_Z` (`(u,w) -> (u, w^a)`, source `= {w != 0}`, e.g.
`x = 1/w, y = u w^2` with Jacobian 1) shows no local or Jacobian
obstruction, so this global end-topology identity is the first place a
proof of X must use the actual source.

## 4. SCOPE / CONSUMER / MUTATION CONTROLS / RESIDUAL / NON-CLAIMS

SCOPE. No example, family or subclass is closed. X is neither proved nor
refuted. Removed: (a) the hope that the source ledger (`chi(X) = 1`)
alone, or curve Euler characteristics of the retained closure, imply X
(section 1 Lemma A, section 3 Lemma C); (b) the permutation-level
"failures" as evidence against X (H7 artifact); (c) universal X as a
sensible target (Lemma B: it is a rigidity/section statement). Retained:
the exact existential target `X_i^E`, equivalent for immersed `D` to the
existence of a connector with (CYC).

CONSUMER. Unchanged from W3: C/287--288 (3) / C/300 (F) with the closing
edge charged `eps_i(tau)` for the CHOSEN connector `tau`; C/284 being
pathwise, the consumer may choose `tau` freely, so `X_i^E` suffices
provided P3 joint generation is stated in the same frame (it is a frame
statement in C/300 section 3). Then C/273--274.

MUTATION CONTROLS. (i) Ledger `mu` instead of `mu - 1` in
`check_ledger_permutation.py`: the immersed forcing `r = n - 1 - e_1 - e_2`
becomes `r = n - e_1 - e_2`, `n_{y} = 2 + r`, and Lemma A's dichotomy
fails (`A'_{y_2}` has two sheets). (ii) Drop (L): orbits with two missing
branches are admitted and `V != empty` returns the `Delta_{y_2}` term of
W3's identity. (iii) Non-pathwise connector (a path leaving the tube):
`E_1` is not transported (W3 (c)), Lemma B(i) fails. (iv) Actual group
with the ledger relaxed: #14/#15 and the new degree-12 actions
(`eps_1 = 2`) are exact examples where every local hypothesis holds and
`X_1` fails in every arc frame, with `chi(X) = -e_2`, `H_1(X) = Z^{1+e_2}`.
(v) Lemma C model with `a = (3)` instead of `(1,2)`: `sigma_{t_j}`
3-cycles on 4 sheets fixing `p_j`; transitivity of `<sigma_1, sigma_2>`
then forces `p_1, p_2` in one component (`X_1^E` holds), showing the
Euler data can go either way.

RESIDUAL. Unchanged class, sharpened statement: Keller sources of the
displayed type in which, for EVERY tube connector, the retained
continuation of the source sheet over `y_1` closes over `y_2` in a
missing prime of the other component beyond the reserve, i.e.
`min_tau eps_i(tau) > r` for `i = 1` (and likewise `i = 2`); for
immersed `D`: `p_1` and `p_2` lie in different connected components of
`Gamma_i^o u {p_1,p_2}` for both `i`, equivalently `rho(h) R_j != R_j` for
every connector, equivalently `lk(L_Gamma, L_Gamma') = 1` at infinity.

NON-CLAIMS. No proof of `X_i^E` or of X; no ledger-consistent
topological countercontrol (none exists in the two-cubic test bed up to
degree 12, and no immersed nonabelian test bed was built); Lemma D's
linking identity is stated for transverse boundary incidence at distinct
smooth points and standard sign conventions and is not a proof
ingredient here; no statement for cycles of length `> 2`, intrinsic
multibranch selected points or non-immersed mutual points beyond W3;
the observed regularities of the two-cubic test bed (`mu = 3k`,
`e_1 = 2k`, `chi(X) = -e_2`) are observations to degree 12, not theorems;
GAP low-index completeness is for degree `<= 12` only.

## 5. First open implication after this note (strictly smaller bridge)

    X_1^E:  some tube connector tau has  T_1(tau)(p_1) = p_2
            (immersed: p_1, p_2 in one component of Gamma_1^o u {p_1,p_2}).

By Lemma D this is a statement about the boundary tree of the C/201
completion: the linking number at infinity of the two retained
components through `p_1` equals their finite intersection number, and
X-failure puts a place of `Gamma` on the dicritical leaf `E_Z` of a
missing prime over the OTHER component. The bridge for a new worker:
express `lk(L_Gamma, L_Gamma') = nu(Gamma)^T(-Q^{-1})nu(Gamma')` through
the leaf structure (each `E_Z` is a leaf attached to the connected subtree
`S \ Y` at its point over `L_infinity`, with `(F^*L_infinity) . E_Z =
deg C_j`) and decide whether the value 1 (X-failure) is compatible with
`Gamma, Gamma'` both passing through `p_1` and the source being `A2`.
This is a T123-type (source-faithful end topology) computation with a
named consumer; no local or counting invariant can replace it.
