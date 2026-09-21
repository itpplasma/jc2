# Cycle linking (W5): exact target and first unsupported bridge

21 September 2026. Worker: Fable/Claude, reducible cycle lane (20%),
end-topology form. Predecessors: W3 `../RED-two-point-cycle/` (refuted the
universal two-point-cycle bound, isolated X), W4 `../RED-cycle-bridge-X/`
(Lemmas A--D: for immersed `D`, X = (CYC); `X_1^E` = connectivity of the
retained closure; `X_1^E & X_2^E` = linking number 2 at infinity).
Live main at start: `a6faf3ea3c6f610df7bbd8daafbbe4e07fc1b784`. Scratch
evidence only; no authoritative file edited; no git command used.
COMMITS: none (handed to coordinator).

## EXACT TARGET

Source. `F = (P,Q): A2 -> A2` polynomial Keller map, generic degree
`mu > 1`; `Y` the finite normalization of the target in `C(x,y)`,
`X = A2` open in `Y`, `M = Y \ X` the union of the missing primes
(C/201--202, C/03--04). `D = C_1 u C_2` the COMPLETE reduced nonproper
divisor; each `C_i` irreducible, `A1`-normalized (one place at infinity,
rational normalization) and immersed (every finite singularity of `D` is
an ordinary node: the two mutual nodes `y_1, y_2` and intrinsic nodes of
one component). Immersed consequences used (C/291--292, C/299, W3 Lemma 1):
all local defects vanish, `r = 0`, `A_{y_j} = {p_j}` (one source point over
each mutual node), `Y` is smooth along `M`, the missing primes `Z` are
pairwise disjoint affine lines of residue degree one with ramification
indices `a_Z >= 1`, `sum_Z a_Z = mu - 1` (ledger), and at every point of `Z`
over a smooth point of the branch `F(Z)` the local model is Kummer:
`(u,w) -> (u, w^{a_Z})` with `Z = {w = 0}` (C/291 (K), applicable at the
mutual nodes with `D' =` the other branch by C/126 (L)).

Notation. `Gamma_i := F^{-1}(C_i) subset X` (reduced, F etale);
`Gamma^Y` the closure in `Y`. `Gamma` = the irreducible component of
`Gamma_1` through `p_1`, `Gamma'` = the component of `Gamma_2` through
`p_1`. For a missing prime `Z` over `C_2` let `q_Z^{(j)}` be its unique
point over `y_j`; `Lambda_j := {Z over C_2 : q_Z^{(j)} in Gamma^Y}`,
`S_j := sum_{Z in Lambda_j} a_Z`. Symmetrically for `Gamma'` with the
primes over `C_1`.

Target theorem (as handed over).

    lk_infinity(Gamma, Gamma') = 2,
    equivalently (Gamma . Gamma')_{A2} = 2, i.e. p_2 in Gamma n Gamma',
    equivalently X_1^E and X_2^E (p_2 in Gamma and p_2 in Gamma').

Quantifiers: for EVERY Keller source of the displayed type; complete
divisor; both mutual nodes; `lk` taken in the source sphere at infinity
`S^3_R`, `R >> 0`, with the standard identity `lk(L_A, L_B) = (A.B)_{A2}`
for affine plane curves without common component.

Consumer. C/287 section 4 with `T = {y_1, y_2}`: the local groups
`K_{y_1}`, `K'_{y_2}` transported by ONE connector must share a fixed
sheet; W3's identity `|A_{y_1} n A'_{y_2}| = 1 + r - eps_i(tau)` in the
`C_i`-tube frame shows that ONE connector with `eps = 0` suffices, i.e.
`X_1^E` OR `X_2^E` (either tube). Then P3 joint generation in that frame
feeds C/273--274 (C/300 (F)). The statement that would become unnecessary:
C/287 (3)'s repeated cost `(c_j - 1)e_j = e_j` for the two-point cycle.

## FIRST UNSUPPORTED BRIDGE

W4 Lemma D reduces `X_1^E & X_2^E` to `nu(Gamma)^T (-Q^{-1}) nu(Gamma') = 2`
on the C/201 completion `S` (boundary tree `E`, intersection matrix `Q`).
This identity is a THEOREM (plumbing/linking formula = intersection of the
closures in `Pic(S) = (+) Z E_i`); it carries no information until
`nu(Gamma)` is constrained. The first unsupported arrow is therefore

    (reviewed local structure at y_1, y_2, intrinsic nodes and infinity)
    + (numerical end data: tree, weights, unimodular Q, pole orders d,
       dicritical degrees, numerical adjunction, ledger, chi(A2) = 1)
        ==>  nu(Gamma) is forced to satisfy nu(Gamma)^T Q^{-1} nu(Gamma') = 2.   (**)

What is NOT known: any reviewed statement that determines on which
boundary components the places at infinity of the single component
`Gamma` (as opposed to the whole divisor `Gamma_1 = div(c_1 o F)`) lie.

## Falsification plan (executed; results in `02-result.md`)

(a) Constrain `nu(Gamma)` from the reviewed local structure only: fibre
    degrees of `Gamma^Y -> C_1` over `y_1`, `y_2` and over infinity. This
    yields the exact signed-subset-sum criterion (Theorem S) and shows
    that the remaining unknowns (far places) enter `lk` only through the
    valuation vector of the factor `g_Gamma` of `c_1 o F`.
(b) Exact countercontrols: polynomial (non-Keller) maps `A2 -> A2` with a
    complete nonproper divisor of the target's exact type, `mu = 4` and
    `mu = 6`, a single etale source point over each mutual node, the
    Kummer structure at every missing point over the nodes, the ledger
    `e_1 + e_2 = mu - 1`, and `lk(Gamma, Gamma') = 1` (`X_1^E` fails,
    `X_2^E` holds). Every numerical end constraint that does not encode
    the vanishing of the finite ramification divisor is satisfied by
    these maps, so (**) cannot be proved from such constraints.
(c) Abstract boundary-tree scan (numerical adjunction included) to
    exhibit the degrees of freedom of `nu` on `E_infinity` explicitly;
    W3's degree-12 actions with `eps_1 = 2` are ledger-inconsistent
    (W4 section 2) and have no `A2` source end (no new computation).
