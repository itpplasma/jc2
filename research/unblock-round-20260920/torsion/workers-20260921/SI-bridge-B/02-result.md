# Result: Bridge B at the smallest special-infinity types — the cap lattice is target-explicit (Lemma Lambda), the two-piece end has no central element, and the exact mu <= 6 end enumeration

22 September 2026. Fable/Claude worker (Opus 5). **AUTHOR/EVIDENCE level; not
independently reviewed; no promotion.** Live main
`85e080d07d466db17fe384c2b3a2f4089dadb309`. Scripts: `cable_invariants.py`
(sympy: Puiseux data, coprime reproduction), `wirtinger_cable.py` (peripheral
systems of the link-at-infinity groups), `end_covers.g` (GAP: enumeration of
end covers, fillings, framing), `alexander_fox.py` (Fox calculus for `K_cap`).
Runs: `receipt.txt`. Section numbering follows the assignment (i)--(iii).

Status in one line (continued instance, coordinator addendum applied): the
general Bridge B is NOT closed. Reconciliation (section 5): my Lemma Lambda and
its corollary are the same statements as the now independently reviewed
Astra reduction `SI-stein-trace/bridge-b-astra/proof.md` (1.3), (3.1)--(3.3)
(`D = B`, `o_2 = N_*`, cone order `|A_*|`); they are kept here only as an
independent rederivation and are consumed from Astra's packet. What is new in
this packet: (1) the exact enumeration of all transitive end covers of degree
`mu <= 8` (`e <= 5` for `mu <= 6`, `e <= 4` for `mu = 7, 8`) with the
prescribed local data for EVERY two-pair level of types `(4,6)` and `(4,10)`,
with the complete list of `H_1(dW_X) = 0` covers and, for each, the actual
`n`, `K_cap`, `n + e`, the transverse test and the finite-quotient/order test
of `pi_1(dW_X)` (section 4): all seven such covers are excluded, three of them
by the reviewed source-end adapter C/03--04 rather than by Theorem T (their
cap-filled end is the Poincare sphere); (2) exact controls of Astra's
reviewed identities (3.1), (6.1), (6.3) on actual covers, including the `B=0`
level `a_2 = 3` of `(4,6)` (section 4.4); (3) an orientation-world control
that pins the chirality conventions of the pipeline by a mirror-sensitive
invariant (section 4.2); (4) for the `B != 0` branch, the author-level
"JSJ-piece framing" proposition: if the cap-filled end is `S^3`, then either
the distinguished cable lift is `T^2 x I`, or `|B|` divides `e` and
`n = F + sign(B) e/|B|` with `F` the fibre framing of the JSJ piece of
`E(K_cap)` at `K_cap` (section 6); this converts Astra's open coefficient
`A_* n - N_*` into a knot-type datum and gives the exact residual formula of
section 7; (5) the coprime reproduction and sign calibration (section 1).

## 1. Falsification-first: the coprime case reproduced (m' = 1)

**1.1 Arithmetic.** For `m' = 1` the end exterior `E = E(T(r,s))` is Seifert
with central fibre `h = lambda_K + rs mu_K`. The retained-deck argument
(rank-one-normalizer s.1, PASS-WITH-SCOPE): `rho(h)` is central in the
transitive image, hence acts freely with orbits of one size `o`; `o` divides
`mu, d, e, n_y, Delta_y`, and the source Euler formula `mu - 1 = e + sum Delta_y`
forces `o = 1`. Hence every boundary torus of `E~` covers `T_K` with fibre
degree one, the retained tori have `f_j = 1` (`d + 1` tori), the base of `E~`
is a `mu`-fold orbifold cover of `D^2(r,s)`, and Riemann--Hurwitz gives
`2 - (d+1) - t + sum 1/A_i = mu(1/r + 1/s - 1)`. The transfer of the target
relation `[h] = rs[mu_K]` gives `sum_j [m_j] = (mu/rs)[h]`; killing the
retained meridians and filling the cap along `lambda = a m_M - h`
(`ea = r + s - 1`) gives the Seifert determinant `a prod A_i |mu/rs - 1/a| = 1`.
Solving (T123/07 s.4--5, rank-one s.4) yields (0.1): `a = 1`, `t = 2`,
`e = 2AB - A - B - 1`, `E_fill = -1/(AB)`, `mu = rs(AB-1)/(AB)`. Then
`H_1(E(K_cap)) = Z<lambda>` with `[h] = -AB[lambda]`, so `K_cap` is a regular
fibre with `lk(K_cap, h) = -AB`, i.e. `T(A,-B)`, and `m_M = h + lambda`
gives `n = 1 - AB`. Theorem T: `n + e = AB - A - B = 2g(T(A,B)) - 1 >= 1`
while `2 tau(T(A,-B)) - 1 = -2g - 1`: contradiction. `cable_invariants.py`
Part B lists all integer-`mu` rows with `A < B <= 11`; the smallest is
`(A,B) = (2,3)`, `(r,s) = (3,4)`, `mu = 10`, `e = 6`, `d = 4`, `n = -5`,
`n + e = 1`, exactly Theorem S s.5.4.

**1.2 The same case from the covering side (pipeline control).** Section 4.1
runs the GAP pipeline on `K_inf = T(3,4)`: among all transitive
`rho: pi_1(E(T(3,4))) -> S_10` with `rho(mu_K)` a 6-cycle plus 4 fixed
points, exactly those satisfying `rho(h) = 1` produce `H_1(partial W_X) = 0`,
`pi_1(partial W_X) = 1` (so `partial W_X = S^3`), `n = -5`,
`Delta(K_cap) = t^2 - t + 1` (trefoil). This validates the sign conventions
(including the chirality calibration of section 4.1) end to end against the
reviewed (0.1). No other index-`<= 10` cover of `T(3,4)` with the local data
gives `S^3`.

## 2. Lemma Lambda: the cap lattice is explicit on the target side, for every m'

**Setting.** Corner chart `(u, w)` at `Mbar n E_0` (T123/05 s.4, local; uses
residue degree one, the Keller divisor `K_Y = (e-1)M` and adjunction on
`Mbar = P^1` with `Mbar^2 = -b`):

    Q = u^{-n_2},  P = u^{-n_1}(A_0(u) + u^k w^e),  A_0(0) != 0,
    k = eb + n_1 + n_2 - 1,   m_M = h_0 (positive w-circle),
    lambda = d_0 - b h_0 (cap meridian; slack-one/03 (8)),

valid for every `(n_1, n_2) = (m'r, m's)`: the adjunction
`K_S . Mbar = -2 + b` with `K_S = (e-1)Mbar + (k - n_1 - n_2 - 1)E_0 + ...`
gives `k - n_1 - n_2 - 1 = eb - 2` verbatim. The M-torus
`T_M = {|u| = eps, |w| = delta}` maps `e:1` onto a torus `T_K` around `K_inf`
provided the image tube radius `eps^k delta^e` is below the cluster
separation `eps^kappa` (`kappa = n_2 - beta_2`; choose `delta` accordingly).

**Lemma Lambda (author).** With `mu_K` the positive meridian and `lambda_K`
the Seifert longitude of `K_inf` in `S^3_T`, and `g = g(K_inf)`,

    pi_*(m_M) = e mu_K,      pi_*(lambda) = -(lambda_K + 2g mu_K).            (L)

Consequently the sublattice of `H_1(T_K)` of loops that lift to closed loops on
the M-sheets is `<e mu_K, lambda_K + 2g mu_K>`, i.e.

    (Lambda1)   rho(lambda_K) = rho(mu_K)^{-2g}  on the e M-sheets.

Proof. `h_0` maps to `e` positive turns of `eta = u^k w^e` around `0`, i.e.
`e mu_K`. The loop `d_0` (`u = eps e^{i phi}`, `w = delta`) traverses `K_inf`
backwards (the complex orientation of the end of `C` is `arg t` increasing,
`u = Q^{-1/n_2} ~ 1/t`) with `eta` turning `k` times; reversed it is the
parallel `gamma_{-k}` with `lk(K_inf, gamma_j) = f_0 + j`, where `f_0` is the
linking number of `K_inf` with its constant-`eta` parallel at a radius below
the cluster separation. Computing `f_0` as the closed-`n_2`-braid linking
number over the `Q`-axis (sum over ordered strand pairs of the winding of the
difference, the calibration of Theorem T 2.3 / review 1.3): the `n_2` diagonal
pairs contribute `n_1/n_2` each (difference `-c u^{-n_1}`), and every
off-diagonal pair contributes the same winding as for `K_inf` itself since
`|c| << |u|^kappa`; hence `f_0 = n_1 + w_Q`, `w_Q` = writhe of the `Q`-braid.
So `pi_*(d_0) = -(lambda_K + (f_0 - k) mu_K)` and
`pi_*(lambda) = -(lambda_K + (w_Q + n_1 - k + eb) mu_K) = -(lambda_K + (w_Q - n_2 + 1) mu_K)`.
Finally `w_Q - n_2 + 1 = (n_1 - 1)(n_2 - 1) - (m'-1) kappa = 2g(K_inf)` by
the Eisenbud--Neumann genus formula for `C_{m',a_2}(T(r,s))` with
`a_2 = m'rs - kappa` (checked symbolically in `cable_invariants.py`, and
against the lam=3 braid data `w = 19`, `g = 8`). The lattice statement
follows because `(h_0, lambda)` is a basis of `H_1(T_M)` (`h_0 . lambda = +-1`)
and the cover `T_M -> T_K` is the regular `Z/e` cover with `mu_K -> 1`. QED.

**Coprime check.** `m' = 1`: `2g = rs - r - s + 1`, and `rho(h) = 1` gives
`rho(lambda_K) = rho(mu_K)^{-rs}`; (Lambda1) then reads `e | r + s - 1`, i.e.
`a = (r+s-1)/e in Z`, the marked-cap identity (9); `lambda = m_M - h` for
`a = 1` maps to `e mu_K - (lambda_K + rs mu_K) = -(lambda_K + 2g mu_K)`. (L)
is the `m'`-free form of the cap slope.

**Corollary (cap cone order and fibre degree in the cable piece).** The cable
space `E_2 = C(m', a_2)` has fibre `h_2 = lambda_K + m'a_2 mu_K` on `T_K`
(cabling-annulus framing `pq`). Put

    D := m'a_2 - 2g(K_inf) = a_2 - 1 - m'(2g(T(r,s)) - 1).

Then on `T_M`: `|lambda . h~_2| = |D| / gcd(e, D)` (the cone order of the cap
core in the extended fibration of the `E~_2`-component `N_2` containing
`T_M`; a fibre filling iff `D = 0`), the fibre degree of `N_2` is
`o_2 = e / gcd(e, D)` (`rho(h_2)` is central in `rho(pi_1(E_2))`, which is
transitive on the sheets of `N_2`, hence acts freely with orbits of size
`o_2`; on the M-sheets `rho(h_2) = rho(mu_K)^D`), and every retained end in
`N_2` covers the end of `C` with longitudinal degree `f_j = o_2`. Note
`D >= -1` iff `a_2/m' >= 2g(T(r,s)) - 1` iff `K_inf` is an L-space cable of
`T(r,s)` (Hedden/Hom criterion, import, not used in a proof).

## 3. What the two-piece end does and does not give

**3.1 Structure of `E` and of its covers.** `E = E_1 u_T E_2`,
`E_1 = E(T(r,s))` Seifert over `D^2(r,s)` with fibre `h_1 = lambda_1 + rs mu_1`
on `T = partial N(T(r,s))`, `E_2 = C(m',a_2)` Seifert over the annulus with
one cone point of order `m'`, fibre `h_2 = m' lambda_1 + a_2 mu_1` on `T` and
`lambda_K + m'a_2 mu_K` on `T_K`; `h_1 . h_2 = a_2 - m'rs = -kappa`,
`kappa = n_2 - beta_2 in [1, rn_2]`, `kappa = 1` exactly at generic infinity.
`pi_1(E) = pi_1(E_1) *_{Z^2} pi_1(E_2)` has trivial centre. For a transitive
`rho: pi_1(E) -> S_mu` the preimages `E~_1`, `E~_2` are unions of Seifert
manifolds (components indexed by the orbits of `rho(pi_1(E_i))`), each with
its own fibre degree `o_i^{(N)} = |rho(h_i)|` on its sheet set (free action of
the central element of a transitive group), none a solid torus or `T^2 x I`
(their groups are not virtually abelian), hence all with incompressible
boundary. The retained tori and `T_M` lie in `E~_2`.

**3.2 Where the coprime chain breaks.** The retained-deck step needs a
central element of the FULL transitive image to divide `mu, d, e, n_y,
Delta_y` simultaneously; `h_2` is central only in `rho(pi_1(E_2))`, whose
orbits are the components of `E~_2`, so the Euler formula (1.2) constrains
nothing per component. Without `o_2 = 1` on every component the transfer of
`[h_2]` is not `mu[h~_2]`, the retained tori need not have `f_j = 1`, and
there is no single Seifert base for a Riemann--Hurwitz/determinant equation.
Lemma Lambda replaces the missing `a`-integrality by (Lambda1) and fixes
`o_2 = e/gcd(e,D)` on the M-component, but the `E~_1` components and the
gluing along the preimages of `T` remain free.

**3.3 The S^3 constraints (all imports classical).** In `partial W_X = S^3`
every preimage torus `T~` of `T` separates; the side not containing the cap
`V_lambda` is a solid torus, or the side containing it is (Alexander's torus
theorem). An `E~_1`-component `N` with one boundary torus has
`S^3 = N u (solid torus)`, so `N` is a Seifert-fibred knot exterior, hence
`N = E(T(A,B))` (Burde--Murasugi 1970, import), whose unique Seifert fibration
covers that of `E(T(r,s))`: `1/A + 1/B - 1 = k_b(1/r + 1/s - 1)`, `A | r` or
`s`, `B | s` or `r`, and the filling meridian on `T~` meets `h~_1` once. When
all tori adjacent to a component are of this kind the fillings are non-fibre
(Burde--Murasugi), giving Seifert pieces with cone orders in `{1, A, B}`.
Components with several boundary tori can sit inside solid tori (cable-space
like), and no uniform statement was proved here.

**3.4 The exact datum Bridge B needs, and why it is not available in general.**
`n = [m_M]/[lambda]` in `H_1(E(K_cap)) = Z`, `E(K_cap) = E~ u (retained solid
tori)`. Transfer gives `tr[mu_K] = [m_M] + sum_j f_j[m_j] = [m_M]` in
`H_1(E(K_cap))`, and `tr[lambda_K] = [-e d_0 - (f_0 - k) h_0] + sum_j [K_j]`,
where `K_j` are the cores of the retained solid tori (ends of retained
primes). So `n` is determined by the linking numbers `lk(K_j, K_cap)` in
`partial W_X = S^3` of the retained ends with the cap core, equivalently by
the splice diagram of the graph manifold `E(K_cap)`. In the coprime case
these are supplied by the Seifert structure (`f_j = 1`, all fibres
homologous, one relation). For `m' >= 2` the first computation that cannot
be done uniformly is: **classify the transitive covers of the two-piece
graph manifold `E` with the local data (e-cycle meridian, (Lambda1)) whose
`lambda`/retained filling is `S^3`, i.e. their splice diagrams.** Section 4
does this exactly for `mu <= 6` in the two smallest types; there the answer
is decided by the group `pi_1(E)` alone.

## 4. Exact enumeration of the end covers for types (4,6) and (4,10)

**4.1 Method (evidence level).** `wirtinger_cable.py` writes the Wirtinger
groups of `K_inf = C_{2,a_2}(T(2,s))` as closed 4-braids
`(s2 s1 s3 s2)^s s1^(a_2 - 2s)` with meridian `mu = x_1` and the Seifert
longitude `lam` (blackboard longitude corrected by the writhe); `s = 3`,
`a_2 in {1,3,5,7,9,11}` (all levels of type `(4,6)`, `a_2 = 2rs - kappa`),
`s = 5`, `a_2 in {1,3,...,19}` (all levels of type `(4,10)`).
`enum_reps.py` enumerates every transitive `rho: pi_1(E(K_inf)) -> S_mu`
with `rho(mu)` = one `e`-cycle plus `mu - e` fixed points (all Wirtinger
generators are conjugate to `mu`, so their images are `e`-cycles; the images
of the four top arcs determine the rest by the crossing relations; classes
up to conjugation in `S_mu`), then imposes (Lambda1)
`rho(lam) = rho(mu)^(-2g)` on the `e` moved sheets (Astra (3.1)). Range:
`mu <= 6` with all `2 <= e <= mu - 1`; `mu = 7, 8` with `e <= 4`
(`mu = 7, 8` with `e >= 5` were not run: see the receipt). `fill_reps.g`
computes for each class `H_1(dW_Y)` (all lifted meridians filled),
`H_1(dW_X)` (cap filled along `lambda`), `H_1(E(K_cap))`, `n = [m_M]/[lambda]`
and a simplified presentation of `pi_1(E(K_cap))`; `alexander_fox.py` gives
`Delta(K_cap)`; `survivor_analysis.g` gives the cover structure (components
of `E~_1`, `E~_2`, preimages of the splice torus `T_0` and of `T_1`, fibre
degrees), the lattice classes `[h_*]`, `[h~_0]`, the retained-core linking
numbers, and `|pi_1(dW_Y)|`, `|pi_1(dW_X)|` by coset enumeration;
`probe_pi1_C23_7.g` tests finite quotients. An independent GAP
`LowIndexSubgroupsFpGroup` route (`end_covers.g`: `mu <= 6` for `(4,6)`,
`mu <= 5` for `(4,10)`) gives the same `H_1 = 0` survivors on its range.
Counts per level (sum over the 16 `(mu, e)` runs, raw tuples 4,390,248 each):
(4,6): `a_2 = 1,3,5,7,9,11`: closure-valid 209, 454, 259, 396, 454, 209;
transitive 38, 111, 65, 109, 111, 38; (Lambda1) 35, 94, 30, 44, 44, 23.
(4,10): `a_2 = 1,...,19`: valid 236, 256, 1106, 238, 256, 686, 271, 676,
686, 236; transitive 29, 33, 263, 30, 33, 107, 50, 189, 107, 29;
(Lambda1) 8, 23, 14, 1, 15, 36, 23, 65, 44, 0. Note the generic level
`a_2 = 2rs - 1` of `(4,10)` has no (Lambda1)-cover at all in range.

**4.2 Calibration and orientation world.** Section 1.2 (the `T(3,4)`,
`mu = 10`, `e = 6` control) reproduces `n = -5`, `K_cap` with
`Delta = t^2 - t + 1`. The trefoil calibration fixes only the relative sign
of `lam` and `mu^6`; four "worlds" remain, of which the global inverse pair
`(mu, lam) -> (mu^-1, lam^-1)` leaves `n`, all slopes and all group orders
invariant, while the mirror worlds would flip the sign of `n`. Since the
reviewed (0.1) gives `n = 1 - AB = -5 < 0` and the pipeline returns `-5`,
the pipeline is in the correct orientation world up to the harmless global
inverse. Mirror-sensitive confirmation (`world_check_T34.g`): for all four
coprime survivors `|pi_1(dW_Y)| = |pi_1(S^3_{-5}(K_cap))| = 5`, i.e. the lens
space `-S^3_5(T(2,3))`, as `K_cap = T(2,-3)` requires; in a mirror world it
would be `S^3_{-5}(T(2,3)) = Sigma(2,3,11)` with infinite `pi_1`. Astra's
(6.1) with the retained cores oriented as lifts of `lam^-1` holds on every
survivor below (values in 4.3), which fixes the remaining global inverse
consistently with reading `(mus, lams) = (mu_1, ell_1^-1)`.

**4.3 Complete list of `H_1(dW_X) = 0` covers in range, with their data.**
Every other class has `H_1(dW_X) != 0` (control (c) in bulk: e.g. 51 classes
at the `B = 0` level `a_2 = 3`, all with `H_1(dW_X) != 0`).

(A) Type `(4,6)`, `a_2 = 7` (`beta_2 = 1`, `kappa = 5`, `g = 5`, `c = 10`,
`B = 4`), `mu = 7`, `e = 4`, `d = 3`, one class. Structure: `E~_1` connected
(7 sheets, fibre degree 7: the fibrewise 7-fold cover of `E(T(2,3))`, one
boundary torus of degree 7), `E~_2 = C_*` connected (7 sheets, `N_* = 1`,
`k_* = 3`, `t = 1`), retained `f_j = (1,1,1)`. Base of `C_*(ret)`: annulus
with one cone of order 2 (Riemann--Hurwitz `-7/2 = 2 - 5 - (1 - 1/alpha)`),
i.e. a cable space `C(2, q)`; `Q_1 = E~_1 = E(T(2, eps 3))` (Burde--Murasugi).
Data: `H_1(dW_Y) = 0`, `n = -1`, `n + e = 3`, `[h_*] = -2 [lambda]`
(Astra (6.3): `A_* n - N_* = -2`, check passes), `h_* = ell_K - 2 lambda`,
hence `2q = -2`, `q = -1`, `K_cap = C_{2,-1}(T(2, eps 3))`,
`Delta(K_cap) = t^4 - t^2 + 1 = Delta_{T(2,3)}(t^2)` (Fox calculus, consistent
with `Delta_{T(2,+-1)} = 1`). Linking: `lk(K_cap, R_j) = (-2,-2,-2)`, sum `-6
= e + c n` (Astra (6.1) passes). `[h~_0] = -12 [lambda]`. Transverse test:
`tau(C_{2,-1}(T(2,3))) = 1` and `tau(C_{2,-1}(T(2,-3))) = -2` (cable formula,
import below), so `2 tau(K_cap) - 1 in {1, -5} < 3 = n + e`: **excluded by
Theorem T for both chiralities**, provided `dW_X = S^3`. `pi_1(dW_X)`:
3 generators, 4 relators after Tietze; no epimorphism onto `A_5`, `SL(2,5)`,
`PSL(2,7)`, `PSL(2,11)`, `PSL(2,13)`; coset enumeration undecided at
3 x 10^7 cosets. Since `dW_X = Q_1 u (C_*(ret) u_lambda cap)` is a Dehn
filling of `E(T(2, eps 3))` with `H_1 = 0`, it is `S^3` or a Brieskorn sphere
`Sigma(2,3,|6b +- 1|)`; the latter have `PSL(2,7)`- or `PSL(2,13)`-type
quotients for the small `b` tested, so the evidence favours `S^3`; either way
the cover is excluded (Theorem T if `S^3`, C/03--04 otherwise).

(B) Type `(4,10)`, `a_2 = 17` (`beta_2 = 7`, `kappa = 3`, `g = 12`,
`c = 24`, `B = 10`), `mu = 5`, `e = 2`, `d = 3`, three classes with identical
invariants. Structure: `E~_1` connected (5 sheets, fibre degree 1, base degree
5, three boundary tori of degrees 3, 1, 1), `E~_2`: `C_*` with 3 sheets
(`N_* = 1`, `A_* = 5`, `k_* = 1`) plus two one-sheet leaves. `n = -1`,
`n + e = 1`, `[h_*] = -6 [lambda] = A_* n - N_*` (6.3 passes),
`h_* = 5 ell_K - 6 lambda`, linking `(-6,-8,-8)`, sum `-22 = e + c n` (6.1
passes); `pi_1(E(K_cap))` one-relator with `Delta = t^2 - t + 1` (a trefoil
exterior: `Q_1` is a solid torus, `C_*(ret)` a cable space with cone 2,
`E(K_cap)` Seifert over `D^2(2,3)`). Decisive: **`|pi_1(dW_X)| = 120`**
(coset enumeration terminates), so `dW_X` is the Poincare homology sphere
(`C_*(ret)(lambda)` is Seifert over `D^2(2,5)`, the cap adds the cone of
order `|A_*| = 5`, and `Q_1`'s meridian meets the fibre three times), not
`S^3`: **excluded by the reviewed source-end adapter C/03--04**, independently
of Theorem T. This is the requested abstract non-`S^3` control with
`H_1 = 0`: the homology test of the pipeline is strictly weaker than the
`S^3` hypothesis. (Ignoring C/03--04, `n + e = 1 = 2 tau(T(2,3)) - 1` would
make Theorem T sharp here.)

(C) Type `(4,10)`, `a_2 = 5` (`beta_2 = -5`, `kappa = 15`, `g = 6`,
`c = 12`, `B = -2`), `mu = 5`, `e = 2`, `d = 3`, three classes with identical
invariants. Structure as in (B) (`E~_1` connected, tori 3,1,1; `C_*` 3
sheets, `N_* = 1`, `A_* = -1`, two leaves). `pi_1(E(K_cap)) = Z` (Tietze:
one generator, no relator), so `E(K_cap)` is a solid torus, `K_cap` the
unknot, `dW_X = S^3` (`H_1 = 0` lens space); `n = +1`, `n + e = 3`,
`[h_*] = -2 [lambda] = A_* n - N_*` (6.3 passes, `h_* = -ell_K - 2 lambda`,
`K_cap = C_{2,1}(U) = U`), linking `(-2, 8, 8)`, sum `14 = e + c n` (6.1
passes). Transverse test: `2 tau(U) - 1 = -1 < 3`: **excluded by Theorem T**.

**4.4 Controls.** (i) Coprime reproduction: section 1 and 4.2. (ii) Astra
(3.1) `rho(h_C)|M = sigma^B` holds on all seven covers (printed check).
(iii) `B = 0` level `a_2 = 3` of `(4,6)` (Astra's deepest example
`p = t^4 + t`, `q = t^6 + 3/2 t^3`): 51 (Lambda1)-classes in range, none with
`H_1(dW_X) = 0`, so Astra's `B = 0` exclusion is vacuously consistent on this
range and is not tested nonvacuously here (its (5.2) needs
`D_* = 2(e - t + 1) <= mu`, e.g. `mu >= 4` at `e = 2`; no such `S^3` cover
exists at `mu <= 8`). (iv) lam=3 consistency: the lam=3 member of `(4,10)`
(`a_2 = 9`, `B = 2`) has `pi_1(A^2 \ C) = Z` (SI-crossed-corridor, author
level); an actual source cover would then be cyclic, with the meridian a
`mu`-cycle, so `e = mu`, `d = 0`, contradicting `mu - 1 = e + sum Delta_y`;
consistently, no `H_1 = 0` end cover exists at `a_2 = 9` in range (classes
1, 1, 2 at `(3,2)`, `(5,3)`, `(5,4)`, all with `H_1(dW_X) != 0`). The end
enumeration cannot see the finite singularities, so this is a consistency
check, not an implication. (v) Non-`S^3` fillings: (B) above, and the
`T(3,4)` covers of section 1.2 with `mu = 4, 6, 8` having `H_1(dW_X) = Z`.

## 5. Reconciliation with the reviewed Astra packets

Read at the start of this instance: `SI-stein-trace/bridge-b-astra/proof.md`
(review PASS, scoped), `.../companion-b0-continuation/proof.md` (review PASS,
scoped). Dictionary between this packet and Astra's:

| here (section 2) | Astra | status |
|---|---|---|
| `pi_*(m_M) = e mu_K`, `pi_*(lambda) = -(lambda_K + 2g mu_K)` (L) | (1.2)--(1.3), `c_inf = 2g(J)` (2.1) | identical; consumed from Astra |
| (Lambda1) `rho(lambda_K) = rho(mu_K)^(-2g)` on M | (3.1) `rho(ell_1)|S_M = sigma^(-c_inf)` | identical |
| `D = m'a_2 - 2g` | `B = ma - c_inf` (0.2) | identical (`D = B`) |
| `o_2 = e/gcd(e,D)`, cone order `|D|/gcd(e,D)` | `N_* = e/g_*`, `A_* = B/g_*` (3.2) | identical |
| `pi_*(h_2)` on `T_K`: `lambda_K + m'a_2 mu_K` | `h_C|T1 = ma m_1 + ell_1` (2.2) | identical |
| section 3.1--3.2: no central element, per-piece degrees | section 3 (orbit `O_*`), section 4 (star) | Astra's star (4.1) is stronger and reviewed |
| section 3.3: one-boundary `E~_1`-pieces are `E(T(A,B))` or solid tori (Alexander + Burde--Murasugi) | B=0 continuation section 4 (cases 1--3, via the sphere-filling orbifold group) | mine holds for every `B` (needs only `dW_X = S^3`); theirs is the `B = 0` instance |
| section 3.4: `n` from `lk(K_j, K_cap)` | (6.1)--(6.2) | identical in content; Astra's is the reviewed form |

My proof of (L) computed `f_0 = n_1 + w_Q` with the same diagonal/off-diagonal
split as Astra's Section 1 and used the Eisenbud--Neumann genus formula
where Astra uses the writhe identity (2.1); both give `2g(K_inf) = w_Q - n_2 + 1`.
Nothing in section 2 is claimed beyond Astra's reviewed scope; the only
additions of this packet are section 3.3 (for all `B`), section 4 (exact
covers) and section 6.

Two further reviewed packets landed in `bridge-b-astra/b-nonzero-continuation/`
after the coordinator addendum (read at HEAD `4defacbe`): `zero-edge.md`
(review PASS: in the `B != 0` branch no companion edge has `X_j = 0`, so
Astra (2.5) always applies) and `nine-sheet-control.md` (review PASS: an
actual transitive `mu = 9` action on the polynomial end
`J = C_{4,23}(T(3,4))`, `m' = 4`, `B = 2`, `e = 2`, seven retained sheets,
with `dW_X = S^3`, `K_cap = U`, `n = -3`, `n + e = -1 = 2 tau(U) - 1`). The
latter shows that the end/action/cap package plus the transverse bound cannot
finish the all-nonzero branch; PLAN P1-SI (after `0ce464e8`) records this.
This packet's enumeration is the complementary statement for `m' = 2`:
at `mu <= 8` (with the stated `e` range) no `S^3`-filled cover of any
`(4,6)` or `(4,10)` level satisfies the bound, with or without equality.

Agreement test requested by the coordinator: Astra's `B = 0` theorem predicts
that any `S^3`-filled `B = 0` cover has `n + e = 2G + 2u - 1 > 2 tau - 1`;
in the enumerated range there is no `S^3`-filled cover at the `B = 0` levels
(`a_2 = 3` for `(4,6)`, `a_2 = 7` for `(4,10)`: one class at `(7,4)`, not
`H_1 = 0`), so the prediction is consistent but untested nonvacuously.

## 6. The B != 0 branch: JSJ-piece framing (author level)

**Setting.** Astra's reviewed reduction plus `dW_X = S^3` (C/03--04). The
distinguished lift `C_*` after its retained fillings, `C_*(ret)`, is Seifert
with fibre `h_*`, boundary `T_M u T_1 u ... u T_t`, `t >= 1`; the companion
pieces `Q_j` are solid tori or torus-knot exteriors (section 3.3). By the
classification of Seifert pieces of knot exteriors in `S^3` (Jaco--Shalen,
Budney; import), the JSJ piece `P` of `E(K_cap)` containing `T_M` is one of:
`E(K_cap)` itself a solid torus (`K_cap = U`); a torus-knot exterior; a cable
space `C(p,q)`; a composing space. In each case except the unknot the
Seifert fibre of `P` restricted to `T_M` is a longitude:
`h_P = +-(ell_K + F lambda)` with `F = AC` (torus knot `T(A, +-C)`, sign
included), `F = pq` (cable, `p` = cone order, `q` = meridional winding),
`F = 0` (composing space, `K_cap` a connected sum).

**Proposition 6.1 (author).** Assume `B != 0`, `dW_X = S^3`, and that
`C_*(ret)` is not `T^2 x I` (i.e. it has a cone or `t >= 2`). Then `P`
contains `C_*(ret)` with the same fibration, `h_* = h_P`, and comparing with
Astra (6.3) `h_* = A_* ell_K + (A_* n - N_*) lambda`:

    |B| divides e,   A_* = sign(B),   N_* = e/|B|,
    n = F + sign(B) e/|B|,   n + e = F + e (1 + sign(B)/|B|).                 (6.1)

Proof. `C_*(ret) c P` as a Seifert submanifold whose boundary tori are
incompressible in `P` (they are not `T^2 x I` or solid-torus sides by the
hypothesis) or are absorbed regular fillings; the Seifert fibration of `P` is
unique up to isotopy unless `P` is a solid torus or `T^2 x I`, so `h_*` is
isotopic to `h_P` on `T_M`. Primitive comparison of `A_* ell_K + (A_* n - N_*)
lambda` with `+-(ell_K + F lambda)` gives `A_* = +-1`, i.e. `|B| = gcd(e,B)`,
and `F = n - A_* N_*`. QED.

If `C_*(ret) = T^2 x I` (Euler count: `t = 1`, no cone, `g_b = 0`;
this forces `d_* = (m-1) e` by Astra (3.4)), then `E(K_cap) = Q_1` and `K_cap`
is a torus knot or the unknot with `n` unconstrained by `h_*`; the constraint
is then Astra's per-companion transfer (2.5) with `t = 1`.

**Controls.** (A): `B = 4 = e`, `sign(B) = 1`, `N_* = 1`, `F = pq = -2`,
`n = -1` ✓. (C): `B = -2`, `e = 2`, `N_* = 1`, `A_* = -1`, `K_cap = U`
(the unknot case: `F = 2 = pq` of `C(2,1)` still fits `n = 2 - 1 = 1` ✓,
although the proposition does not claim uniqueness there). (B): the
hypothesis `dW_X = S^3` fails (`|pi_1| = 120`) and indeed `A_* = 5`, `|B| = 10`
does not divide `e = 2`: the proposition's arithmetic condition detects the
non-`S^3` filling without a coset enumeration. Reviewed nine-sheet control (`B = 2 = e`, `A_* = N_* = 1`, distinguished
piece with one cone of order `4 = m'`, `h_* = m_M - lambda`, `[h_*] = -4
[lambda]`): (6.1) gives `F = n - 1 = -4 = pq` with `p = 4`, `q = -1`, i.e. the
cable piece `C(4,-1)` and `K_cap = C_{4,-1}(U) = U` ✓ (exactly their
Sections 4--5). Coprime limit (`m' = 1`,
`h_* = h` the torus-knot fibre): `B = r + s - 1`, `F = -AB` for
`K_cap = T(A,-B)`, and (6.1) reads `n = -AB + e/(r+s-1) = 1 - AB` since
`e = r + s - 1` (`a = 1`): this is (0.1).

**What (6.1) does and does not give.** It converts the open coefficient
`A_* n - N_*` into the fibre framing `F` of the JSJ piece at `K_cap`, so the
transverse bound becomes

    F + e (1 + sign(B)/|B|)  <=  2 tau(K_cap) - 1,                             (6.2)

with `K_cap` a torus knot (`F = +-AC`), a cable `C_{p,q}(K_1)` (`F = pq`,
`K_1` a torus knot or unknot, `p | m'`), or a connected sum (`F = 0`). For
`B > 0` the left side is `F + e + e/B >= F + e + 1`; for `B < 0` it is
`F + e - e/|B| >= F + e/2` (`|B| >= 2` when `B < 0`, `B` even for `m' = 2`).
The residual therefore reduces to a finite list of knot types with one free
integer `F` and one free divisor relation `|B| | e`; the tau values are
explicit (torus: `+-g`; cables: Hom/Hedden formula; sums: additive). Equality locus for `K_cap = U` through a cable piece `C(p,-1)`
(`F = -p`, `p | m'`): `p = 1 + e + sign(B) e/|B|`; for `m' = 4` this is the
nine-sheet control (`p = 4`, `e = B = 2`); for `m' = 2` it forces `B = -2`,
`e = 2`, `p = 2`, `n = -3`, i.e. the levels `a_2 = 2g(K_inf) - 1` (`a_2 = 1`
for `(4,6)`, `a_2 = 5` for `(4,10)`), which is precisely the level of the
excluded family (C) but with the opposite cable sign (`q = -1` instead of
`+1`); no such cover exists at `mu <= 8`. Positive torus knots `T(A,C)` never
satisfy (6.2) (`e(1 + sign(B)/|B|) > 0 > -A - C`); negative torus knots,
cables (`pq + e(1 + sign(B)/|B|) <= 2 tau(C_{p,q}(K_1)) - 1`, e.g. for
`K_1 = T(2,3)`, `p = 2`: `q <= 2 - e(1 + sign(B)/|B|) <= 0`) and sums depend
on the numbers. Since the nine-sheet control realizes an end/action/cap package with
equality, (6.1)--(6.2) are necessary conditions that organize the branch, not
an exclusion mechanism. What is NOT supplied: which `(F, K_cap)` are realized
by actual covers, the unknot case (where `F` is only the cable-piece framing),
the `T^2 x I` case, and any source-to-cap entrance.

## 7. SCOPE, CONSUMER, MUTATION CONTROLS, RESIDUAL, NON-CLAIMS, IMPORTS

**SCOPE.** (a) Exact exclusion of examples: every transitive end cover of
`C_{2,a_2}(T(2,3))` (all six levels) and `C_{2,a_2}(T(2,5))` (all ten levels)
with the one-prime residue-one local data, degree `mu <= 6` (all `e`) or
`mu in {7, 8}` with `e <= 4`, is excluded as the end of a smooth one-prime
residue-one Keller normalization: 7 covers have `H_1(dW_X) = 0`; 4 of them
are `S^3`-consistent and violate Theorem T (`n + e = 3 > 2 tau - 1`), 3 have
`dW_X` = Poincare sphere (C/03--04); all others have `H_1(dW_X) != 0`.
This closes no infinite class: it is a bounded control of the conditional
theorem, exactly as the coordinator asked. (b) Proposition 6.1 is a
structural statement for the whole `B != 0` branch under `dW_X = S^3` and
"`C_*(ret)` not `T^2 x I`": it does not exclude anything by itself.
(c) Section 3.3 (companion pieces are solid tori or torus-knot exteriors for
every `B`) is a structural statement at the same contract.

**CONSUMER.** `C_20260921_SPECIAL_INFINITY_NONPRIMITIVE_FRONTIER` / PLAN
P1-SI, through Astra's reviewed reduction: (6.1)--(6.2) replace the open
coefficient `A_* n - N_*` by `F`, so the P1-SI live task "compute
`A_* n - N_*` from the companion edge maps" becomes "determine the JSJ piece
at `K_cap` and its fibre framing `F` from the same edge maps"; the divisibility
`|B| | e` is an immediately usable necessary condition (it fails on the
non-`S^3` control (B)). The enumeration data are controls for any future
uniform theorem on this branch (it must reproduce (A) and (C) as excluded and
(B) as non-`S^3`).

**MUTATION CONTROLS.** (i) (Lambda1) is a nontrivial filter consumed from the
reviewed (3.1): local-data covers failing it exist at every type (`T(3,4)`:
`mu = 9, e = 5`, section 1.2; `(4,6)`: 65 - 30 = 35 transitive classes at
`a_2 = 5`, section 4.1); their fillings were not computed, so no claim is made
that an `S^3` filling would survive without it. (ii) Drop `dW_X = S^3` and keep `H_1 = 0`: (B)
survives Theorem T with equality `n + e = 1 = 2 tau(T(2,3)) - 1`; the `S^3`
hypothesis is load-bearing. (iii) Mirror world: `n -> -n` and the coprime
control would give `n = +5`, `|pi_1(dW_Y)|` infinite; observed `-5` and `5`.
(iv) Wrong retained-core orientation (lifts of `lam` instead of `lam^-1`)
negates the linking sums and breaks (6.1) on all three survivors. (v) Wrong
cable fibre (`h_C = lam^-1 mu^(2a_2 +- 2)`): (3.1) fails (it is checked as an
equality of permutations on `M`). (vi) In Proposition 6.1, replacing `h_*` by a
non-longitude (`A_* != +-1`) is exactly what happens in (B), where the filling
is not `S^3`.

**RESIDUAL (exact, after all four Astra packets and this one).** Under the
literal smooth one-prime residue-one marked-cap contract with a two-pair cable
end `C_{m',a_2}(T(r,s))`: `B = 0` is excluded (reviewed); `B != 0` with a zero
companion edge is excluded (reviewed); the surviving class is `B != 0`, all
`X_j != 0`, `dW_X = S^3`, where by Proposition 6.1 either `C_*(ret) = T^2 x I`
(`t = 1`, no cone, `d_* = (m'-1) e`, `K_cap` a torus knot or unknot), or
`|B| | e` and

    F + e (1 + sign(B)/|B|) <= 2 tau(K_cap) - 1,   K_cap in {T(A,-C), C_{p,q}(K_1), K_1 # K_2, U},
    F in {-AC, pq, 0, -p}, p | m',

and this class is nonempty at the end level (nine-sheet control, `m' = 4`,
equality). For `m' = 2` the unknot-equality configuration requires
`B = -2`, `e = 2`, cable piece `C(2,-1)`, `n = -3`, at the level
`a_2 = 2g - 1`, with `mu >= 9` (none at `mu <= 8`). By PLAN P1-SI the next
producer is not more end topology but the extension of the labelled end
action across the finite singularities against the source Euler/defect
ledger (`mu - 1 = e + sum Delta_y`, finite branch data) or the Keller
coframe. Outside this packet: composite `m'` with `gcd(m', beta_2) > 1` or
more than two Puiseux pairs (Astra's Section 1 and (3.1)--(3.3) apply to the
terminal cable once its `c_inf` is supplied; the two-piece star does not),
higher residue degree, several missing primes, singular `Y`, and the
source-to-cap entrance for arbitrary special-infinity sources.

**NON-CLAIMS.** No universal exclusion at special infinity; no statement for
`mu >= 9`, or `mu in {7,8}` with `e >= 5`; no proof that `dW_X = S^3` in (A)
(only finite-quotient evidence); no independent review of Proposition 6.1 or
of section 3.3; no claim that the enumerated abstract covers are ends of
actual Keller sources (the source Euler formula `mu - 1 = e + sum Delta_y`
and the finite singularities are not imposed; e.g. (A) would need
`sum Delta_y = 2`); no cable recognition theorem; no JC2 conclusion.

**Explicit imports (unverified here, statement level).** Burde--Murasugi
1970 (knots with Seifert-fibred exteriors are torus knots); Alexander's
torus theorem; Jaco--Shalen / Budney 2006 classification of Seifert JSJ pieces
of knot exteriors in `S^3` (torus-knot exteriors, cable spaces, composing
spaces); Hom 2014 / Hedden 2009 cable formula
`tau(K_{p,q}) = p tau(K) + (p-1)(q -+ 1)/2` for `epsilon(K) = +-1`, giving
`tau(C_{2,-1}(T(2,3))) = 1`, `tau(C_{2,-1}(T(2,-3))) = -2`; Ozsvath--Szabo
`tau(T(2,3)) = 1`, mirror formula (registry `OS03-TORUS-TAU-MIRROR`);
Perelman (a closed 3-manifold with trivial `pi_1` is `S^3`; a compact
orientable 3-manifold with torus boundary and `pi_1 = Z` is a solid torus;
finite perfect `pi_1` of order 120 with `H_1 = 0` is the Poincare sphere);
Moser's torus-knot surgery classification (used only in the evidence remark
on `dW_X` in (A)). GAP 4 (`LowIndexSubgroupsFpGroup`, coset enumeration,
`IsomorphismSimplifiedFpGroup`, `GQuotients`) and sympy are computational
imports; the coset-table limits are stated per run in `receipt.txt`.
