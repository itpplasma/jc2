# Result: a conditional chart trace identity and the remaining special-infinity end adapter

21 September 2026. Fable/Claude worker (Opus 5), repaired 22 September 2026
after fresh Luna audit. **AUTHOR/EVIDENCE level; repaired bytes await focused
follow-up review; no promotion.** Live main
`57276463ef21dea44e103c42bd88403958bd81ca`. Scripts:
`linking_framing_check.py` (numeric Gauss-integral oracle, Hopf-calibrated),
`chart_trace_identity.py` (exact sympy checks); runs in `receipt.txt`.

Status in one line: under the reviewed smooth residue-one one-prime marked
source/cap contract, and conditional on the relative framed
good-neighbourhood import stated in Section 2.2, the chart data satisfy
`n+|c_1.Sigma|=sl(beta_M)-1`, so chart-side MPV failure cannot be the
producer at that scope.  This does not exclude special infinity.  Theorem S
(coprime) remains valid: its content is that the reviewed end arithmetic
(0.1) is not chart-realizable. The first open implication for special
infinity is the two-piece end arithmetic for `n+e` (Section 5).

## 1. The link at infinity for nonprimitive `(m'r, m's)`, and what (0.1) loses

Write `n_1 = m'r`, `n_2 = m's`, `z = p^{1/n_1} = t + O(1)`, and expand
`q = sum_{e <= n_2} c_e z^e` (torsion/35 s.1, torsion/42 s.1). The Puiseux
characteristic at infinity of the (unique) branch is the sequence of
exponents `beta_1 = n_2 > beta_2 > ...` at which `gcd(n_1, beta_1, ..., beta_i)`
drops; birationality of `t -> (p,q)` is exactly the statement that the
chain reaches `1` (C/277's test). With Newton pairs `(p_i, q_i)` defined by
`beta_i/n_1 = q_1/p_1 + q_2/(p_1 p_2) + ...` and Eisenbud--Neumann cabling
pairs `a_1 = q_1`, `a_{i+1} = q_{i+1} + p_i p_{i+1} a_i`, the link at
infinity `K_inf` is the iterated torus knot with these cabling pairs; the
braid on the polydisc face `|p| = R` is literally the same "Puiseux braid"
as for a singularity, with decreasing instead of increasing exponents.

* First pair: `(p_1, q_1) = (r, s)`, i.e. the `T(r,s)` clusters.
* Second characteristic exponent: `beta_2` = the largest `e < n_2` with
  `m' not | e` and `c_e != 0`. At special-infinity level `ell` this is the
  `(ell+1)`-st admissible index; at the DEEPEST level (torsion/42 normal
  form `q = Pol_{>=1}(Q(p^{1/r})) + c`) every admissible `e in [1, n_2-1]`
  vanishes, so `beta_2 = -k_1 < 0` with `k_1 = min{k >= 1 : m' not | k, c_{-k} != 0}`,
  and `k_1 <= (r-1) n_2` by torsion/42 (c).
* `q_2 = beta_2 - n_2`, hence `a_2 = n_2 (r-1) + beta_2 = m's(r-1) + beta_2`.
  Generic infinity: `a_2 = m'rs - 1`. Deepest level: `a_2 = m's(r-1) - k_1 >= 1`.
* Exactly two Puiseux pairs iff `gcd(m', beta_2) = 1`; automatic for `m'`
  prime, NOT forced by the deepest level for composite `m'` (e.g. `m'=4`,
  `k_1 = 2`). So the answer to "exactly two pairs?" is: two iff
  `gcd(m', k_1) = 1`.
* `K_inf = C_{m', a_2}(T(r,s))` (two pairs), and since
  `a_2 <= m'rs - 1 < p_1 p_2 a_1 = m'rs`, `K_inf` is a positive iterated
  torus knot that is NOT an algebraic (singularity) knot: the reverse of
  the Eisenbud--Neumann inequality holds, as for every regular link at
  infinity. `g(K_inf) = m' g(T(r,s)) + (m'-1)(a_2-1)/2`.

Exact instances (`chart_trace_identity.py`, Section A): the lam=3 member of
SI-crossed-corridor (`p = t^4+4t`, degree 10) has exponents
`10, 6, 2, 0, -1, ...`, characteristic `[10, -1]`, `K_inf = C_{2,9}(T(2,5))`,
`g = 8`, two JSJ pieces; this reproduces the packet's within-pair
`-1/4`-turn and cross-pair `5/2`-turn crossing data. The C/280 family
`p = t^4 + t`, `q = t^6 + (3/2)t^3` has `[6, -3]`, `K_inf = C_{2,3}(T(2,3))`,
`g = 3`. The C/277 nonbirational control `p = t^4+t^2` keeps all exponents
even (chain stuck at 2), as it must. The generic `(4,6)` control gives
`[6,5]`, `C_{2,11}(T(2,3))`.

**What is lost from (0.1).** `E(K_inf)` has `>= 2` JSJ pieces
(`E(T(r,s))` and cable spaces); no regular fibre is central in
`pi_1(E(K_inf))`. The retained-deck argument for fibre degree `N = 1`, the
single transfer relation `sum [m_j] = mu/(rs) [h]`, the Seifert filling
determinant and `E_fill` are therefore unavailable; residue degree one
becomes a hypothesis (H2') instead of a consequence. **What survives** (no
Seifert input): the corner normal form `Q = u^{-m's}`,
`P = u^{-m'r}(A_0(u) + u^k w^e)` with `k = eb + m'r + m's - 1` (T123/05
s.4 is local), the cap meridian `lambda = d_0 - b h_0`, the surgery slope
`m_M = h_0`, the compact core `W_X = B^4` and `W_Y = X_n(K_cap)` for the
normal circle `K_cap` of `M` (Theorem S s.1 uses only H2'), and
`|c_1.Sigma| = e - 1` (s.3). The SOURCE boundary `partial W_X` is `S^3`
for every `m'` (it is the sphere at infinity of the literal `A^2`); the
OUTGOING boundary `partial W_Y = S^3_n(K_cap)` is a graph manifold. The
trace formalism does not change; only the identification of `(K_cap, n)`
through the end does. Section 2 identifies them through the source instead.

## 2. Theorem T: the chart trace identity

**Setting.** `Y` a smooth affine surface containing `X = A^2_{x,y}` with
`Y \ X = M = A^1` (sphere-like). No map is needed for 2.1--2.4; for a
Keller normalization `e` is the normal index of `M` and `N_c = q + e`.

**2.1 Chart (R1-embedding Part A, PASS-WITH-SCOPE).** After an affine
change of the plane coordinates, `x: Y -> P^1` is an `A^1`-fibration with
`M = x^{-1}(infty)_red` of multiplicity `q >= 1`, and near `M` there is a
chart `(c, u)` on the degree-`q` cyclic cover `Y~` (branched only along
`{x = 0}`, unramified near `M`; review repair R-a) with

    x = u^{-q},   y = u^{N_c} (c - beta(1/u)),   beta(w) = sum_k b_k w^k,

`M~_0 = {u = 0} = A^1_c`, `y|_M` constant (finite, or `infty` when `beta`
has terms `k > N_c`; review repair R-b), separatedness
`gcd(q, {k - N_c : b_k != 0}) = 1`, and `dx ^ dy = -q u^{N_c - q - 1} du ^ dc`,
so `K_Y = (N_c - q - 1)[M]` in `Cl(Y) = Z[M]`. With Keller,
`N_c - q - 1 = e - 1` (A.3, using only the tame different).

**2.2 The attaching knot is a transverse-disk braid closure.** Let
`Gamma = {c = c_0, 0 < |u| <= eps}` be a punctured transverse disk to `M`
at a finite point; it is a properly embedded punctured holomorphic disk in
`X = A^2` and `K_cap = partial Gamma` is the attaching knot of Theorem S
(the normal circle `{t_0} x S^1_z`; all normal circles over the finite disk
`Delta` are isotopic in `D^2_t x S^1_z`). In the plane coordinates, with
`t = 1/u`,

    Gamma:  x = t^q,   y = Y(t) := c_0 t^{-N_c} - sum_k b_k t^{k - N_c},

a Laurent polynomial. On the polydisc face `{|x| = R}` (`R = eps^{-q}`) the
curve is a closed `q`-braid with strands `Y(zeta^k t)`, `zeta = e^{2 pi i/q}`,
as `arg x` increases by `2 pi` (`arg t` increases by `2 pi/q`). Call this
braid `beta_M = beta_M(q, N_c, beta)`; its exponent sum (writhe) is

    w(beta_M) = sum_{k=1}^{q-1} M_{0k},   M_{0k} = top t-exponent of Y(t) - Y(zeta^k t).

Put

    h=max({q} union {k-N_c : b_k != 0}).

Choose the radius beyond every zero of every strand difference for both
parallel disks `c=c_0,c_1`. After zero terms are deleted, the squared radial norm of
`(t^q,Y(t))` has a positive leading term of order `|t|^(2h)`.  Its radial
derivative is therefore positive uniformly in the compact angular parameter
for all sufficiently large radii.  Radial projection is injective on the
polydisc face: two points on one positive ray have the same `|x|`, hence the
same `x`, and separatedness then gives the same `y`.  Thus the face moves
through regular radial levels to a large round source sphere, preserving the
complex transverse orientation and the braid.

To identify that round-sphere knot with the attaching knot in Theorem S's
plumbing sphere, use the standard good-neighbourhood invariance of links at
infinity (Durfee 1983; Neumann 1989): the intersection of this algebraic
normal-disk curve with the boundary of a rounded SNC boundary neighbourhood
is isotopic to its intersection with a sufficiently large round sphere.
The place `u=0` meets `M` transversely at a smooth boundary point; further
resolution at its other place is disjoint from that normal circle.  Hence
`K_cap` is the closure of `beta_M` in the same oriented source `S^3` used by
the marked cap.  This good-neighbourhood statement is an explicit imported
hypothesis until its cited relative formulation is entered in the literature
registry.  If `y|_M` is finite, every exponent of `Y` is negative and
`K_cap` is the MIRROR of the algebraic knot of the germ `(u^q,y(u))`; in
general it is the iterated torus knot of the signed Puiseux data of `Y`.

**2.3 Framing.** The generator `Sigma` of `H_2(W_Y) = H_2(Y) = Z` is
`F u D`, `F` a Seifert surface of `K_cap` in the ball `W_X` and `D` the
normal disk (Theorem S s.3), so `n = Sigma . Sigma = F . F' = lk(K_cap, K'_cap)`,
where `Sigma' = F' u D'` is the push-off along `M` to a second finite point
`c_1` (`D` and `D'` are disjoint parallel normal disks; the ball is disjoint
from both). Both `K_cap` and `K'_cap` are closed `q`-braids on the same
face, with strands `Y(zeta^i t)` and `Y'(zeta^j t)`; the linking number of
two closed braids in the unknotted solid torus `{|x| = R} x D_y` of
`partial(D x D)` is the sum over ordered strand pairs of the winding of the
difference (calibration: a strand rotating once positively around another
contributes `+1`, because the complex disks `y = 0` and `y = c x^m` meet
positively `m` times). Diagonal pairs: `Y(zeta^i t) - Y'(zeta^i t) = (c_0 - c_1) t^{-N_c}`
winds `-N_c/q` per turn, total `-N_c`; off-diagonal pairs give
`(1/q) sum_{i != j} M_{ij} = w(beta_M)`. Hence

    n = -N_c + w(beta_M) = w(beta_M) - q - e.                                (T1)

Cross-check (same value, different route): on the cyclic cover
`Y~ = A^2_{w,y} u (M~_0 u ... u M~_{q-1})`, `pi^* Sigma = sum_i Sigma~_i` with
`(pi^* Sigma)^2 = q Sigma^2`, `Sigma~_i^2 = -N_c` (the torsor value, A.6:
`Y~_0 = F \ S`, `S^2 = N_c`) and `Sigma~_i . Sigma~_j = lk(K~_i, K~_j) = -m_{ij}`;
summing gives (T1) again. Numeric oracle: the Hopf-calibrated Gauss
integral reproduces (T1) on seven charts (`receipt.txt`), and the exact
boundary plumbing of the Danielewski surfaces `D_n = {x^n z = y^2 - 1}`
(chart `q = n`, `N_c = n+1`, `w = -(n-1)`) has `|det G_B| = 2n = |n|`.

**2.4 Chern class.** `<c_1(T_Y), Sigma> = -(N_c - q - 1)(M . Sigma) = -(e - 1)`,
so `|c_1.Sigma| = e - 1` (Theorem S (3.2), unchanged).

**2.5 The identity.** From (T1) and 2.4,

    n + |<c_1, Sigma>| = w(beta_M) - q - 1 = sl(beta_M) - 1,                 (T2)

where `sl(beta_M) = w(beta_M) - q` is the self-linking number of the transverse
closed braid `beta_M` in the standard contact `S^3`. Consistency checks:
`n = c_1.Sigma (mod 2)` iff `w(beta_M) = q - 1 (mod 2)`, the classical parity
of a braid closing to a knot; Theorem S's affine controls `Y_k` give
`q = 1`, `w = 0`, `n + |c_1| = -2`; the two-prime affine control of
`multi-prime-stein-e7d79aad-astra` (`Y = {xz = y(y^2-1)}`, two missing lines
with `q = 1`, `e = 1`) has diagonal entries `-2 = -N_c` as (T1) predicts.

**2.6 Consequence: the Stein-trace inequality holds with slack `>= 2`.**
Plamenevskaya's stated theorem is the Legendrian inequality
`tb(L)+|r(L)| <= 2 tau(K)-1`.  Every oriented transverse knot in standard
contact `S^3` is the positive transverse push-off of an oriented Legendrian
approximation, and under the standard convention
`sl(T)=tb(L)-r(L)`.  Therefore
`sl(T)<=tb(L)+|r(L)|<=2 tau(K)-1`.  Applying this explicit adapter to (T2)
gives

    n + |<c_1, Sigma>| = sl(beta_M) - 1 <= 2 tau(K_cap) - 2 < 2 tau(K_cap).   (T3)

With the classical Bennequin bound `sl <= 2 g(K) - 1` one gets the Stein
adjunction `Sigma^2 + |c_1.Sigma| <= 2g(Sigma) - 2` (FORSTN03) for free, and
with the slice-Bennequin bound `sl <= 2 g_4 - 1`. In the finite-`y|_M` case
(all exponents negative) `w(beta_M) = -(mu_0 + q - 1)` with `mu_0` the Milnor
number of the germ, and the slack in (T3) is exactly `2q`.

Thus, under the reviewed smooth residue-one one-prime marked source/cap
contract and the explicit good-neighbourhood import above,
MPV17-STEIN-TRACE-TAU cannot be violated on the chart side.  This statement
does not cover singular normalizations, higher residue degree, arbitrary
several-prime sources, or the open source-to-end Bridge B. QED (author).

## 3. Consequences for the target and for Theorem S

**3.1 The chart-side producer at the reviewed scope.** Under the exact
smooth residue-one one-prime marked source/cap contract, and conditional on
the relative framed import in Section 2.2, (T2)--(T3) show that MPV failure
cannot occur on the chart side.  This does not refute Statement 4 of
01-target for every special-infinity source and does not compute the missing
end data.  Any exclusion at this scope must be an incompatibility between
the source-end data and the chart.

**3.2 Theorem S re-read.** In the coprime H1--H2 sector the reviewed end
arithmetic (0.1) gives `n = 1 - AB`, `e = 2AB - A - B - 1`, `K_cap = T(A,-B)`.
Through (T2) this says the transverse-disk braid `beta_M` closes to
`T(A,-B)` with

    sl(beta_M) = n + e = AB - A - B = 2 g(T(A,B)) - 1,

which violates `sl <= 2 tau(T(A,-B)) - 1 = -(A-1)(B-1) - 1`. This is
Theorem S's inequality (4.2) shifted by one, so the chart reproduces the
reviewed contradiction exactly (`chart_trace_identity.py`, Section C); the
Floer input is the same. Two remarks at author level: (i) if `y|_M` is
finite (all exponents of `Y` negative) then `w(beta_M) < 0` and
`sl(beta_M) < -q`, so (0.1) is contradicted without any Floer input; (ii)
(0.1) plus (T1) would force the cone orders `{A, B}` to be `{q, j_1}` of the
chart (`j_1` = smallest `u`-exponent of `Y`), an exact identification that
is now moot because the sector is closed.

**3.3 Multiple primes.** For smooth `Y` with primes `M_1, ..., M_k`, each
`X u M_j` is smooth sphere-like (BGV C11.4, T11.2), so (T1)--(T3) hold for
each diagonal entry of the trace intersection form and its Chern
coordinate: `Q_jj + |c_j| = sl(beta_{M,j}) - 1`. The off-diagonal entries are
linking numbers of the normal-circle braids `beta_{M,j}` of different primes. This is a
per-prime constraint that any multi-prime end arithmetic must reproduce;
it is not a proof of anything about the two-prime packet.

## 4. Controls

* **`m' = 1` reproduces Theorem S:** Section 3.2. The mechanism itself does
  not see `m'`; the difference between `m' = 1` and `m' >= 2` is entirely in
  whether (0.1)-type end data exist.
* **Localized Keller control `(-x^{-a}/a, x^{a+1} y)`:** Jacobian `1` on
  `C[x^{+-1}, y]`, `mu = a`. It never enters the construction: the source
  is `C^* x C`, not `A^2`, so `X -> Y` is not the open immersion of
  `Spec C[x,y]`, `W_X` has `H_1 = Z` (no `B^4` core, Lemma 1.1 fails), the
  BGV fibration/chart (A.1) needs `A^2 subset Y`, and `Cl(Y) = Z[M]` fails.
  The first failed hypothesis is "`X = A^2`", before any trace or Chern
  statement.
* **Non-Keller sphere-like charts** (`Y_k`, `D_n`, the reviewer witness
  `Y(2,3,w+w^4)` with `y|_M = infty`, and knotted `K_cap = T(2,-3)`,
  `T(3,-2)`, `T(3,-4)`): (T1) holds numerically in all seven cases, the
  mirror mutation `y -> conj(y)` flips every sign, and `D_n` is fixed in
  magnitude by an independent plumbing determinant. These show (T1)--(T3)
  are statements about `(Y, M)`, not about Keller maps.
* **lam = 3 deepest member** (`p = t^4 + 4t`, degree 10, complement group
  `Z`): target-side link `K_inf = C_{2,9}(T(2,5))`, `g = 8`, two JSJ pieces,
  `a_2 = 9 < 20 = m'rs` (not algebraic). Its hypothetical `Y` is unknown;
  Theorem T says that whatever it were, MPV would hold there.
* **Mutation of (T2):** dropping the diagonal term (`-N_c`) or the
  off-diagonal writhe gives `n + |c_1| = -q - 1` resp. `w - 2q - e - 1`,
  both violating the `D_n`/`Y_k` determinants; using the outgoing framing
  `lambda` instead of `m_M` gives the meridian, not a framing.

## 5. SCOPE / CONSUMER / RESIDUAL / NON-CLAIMS

**SCOPE.** Theorem T is claimed for an actual smooth one-prime Keller
normalization satisfying the reviewed residue-one marked source/cap
contract.  At that scope `N_c=q+e>=q+1`, so the absolute Chern evaluation
used in (T2) has the displayed sign.  The identity closes no source class.
It retires only the producer "MPV Stein-trace failure on the chart side" at
this reviewed source scope; special/nonprimitive infinity and Bridge B,
singular normalizations, higher residue degree and arbitrary several-prime
sources remain outside it.

**CONSUMER.** (a) `C_20260921_SPECIAL_INFINITY_NONPRIMITIVE_FRONTIER`
(PLAN Q5): only chart-side MPV failure at the reviewed source/cap scope is
retired as a producer; the special-infinity end residual is re-scoped below.
(b) `C_20260921_R1_SMOOTH_ONE_PRIME_STEIN_TRACE_EXCLUSION`
(reviewed): an exact source-side consistency check of its (n, K_cap, c_1)
data; proposed as an evidence dependency, not a change of status. (c) The
two-prime packet: per-prime constraint (3.3).

**RESIDUAL (exact).** Conditional on Theorem T, the surviving special-infinity class
is the full H_B residual: pairs `(P,Q)` with `C` of type `(m'r, m's)` and a
smooth one-prime `Y`, whose chart data `(q, e, beta)` and polynomial map
`Pi = F o theta` (R1-embedding A.4, `Jac Pi = -q u^{e-1}`,
`Pi(c,0) = (p(c), q(c))`) satisfy, on the end, that
`partial W_Y = S^3_n(K_cap)` with `n = w(beta_M) - q - e` is a `mu`-fold
branched cover of the target sphere at infinity, branched along
`K_inf = C_{m', a_2}(T(r,s))` (`a_2 = m's(r-1) + beta_2`) with one component
of index `e` (the end of `M`, degree one) and `d = mu - e` unbranched sheets.
MPV imposes no condition on this class.

**FIRST OPEN IMPLICATION (re-scoped).** Bridge B: from the actual
`mu`-fold branched cover `S^3_n(K_cap) -> S^3` over `C_{m',a_2}(T(r,s))`
(two JSJ pieces), compute the integer `n + e = [m_M]/[lambda] + e` in
`H_1(E(K_cap)) = Z` (equivalently the self-linking `sl(beta_M)` of the
normal-circle braid) and show it contradicts `sl(beta_M) <= 2 tau(K_cap) - 1`,
as (0.1) does in the coprime case with `sl = 2g(T(A,B)) - 1`. This is the
"multi-piece version" of T123/07 with a precise unknown; the coprime value
came from the Seifert transfer, which is not available. The purely
algebraic alternative is A.4's polynomial system with `Pi(c,0)` of type
`(m'r, m's)`.

**NON-CLAIMS.** No exclusion of any Keller source class; no statement about
singular `Y`, several primes beyond the per-prime remark, or residue degree
`> 1` (the chart needs smooth sphere-like `X u M`); no new end arithmetic
for `m' >= 2`; no claim that `K_inf` is an L-space knot (the cabling
condition `a_2/m' >= 2g(T(r,s)) - 1` can hold or fail; e.g. it holds for
`C_{2,9}(T(2,5))`); no independent re-review of Theorem S, the rank-one
packet, or the chart normal form; no novelty claim (the identity
`n + |c_1| = sl - 1` is likely a known instance of transverse-knot theory in
Stein fillings; not searched).

## 6. Explicit unverified imports and dependencies

* MPV17-STEIN-TRACE-TAU, OS03-TORUS-TAU-MIRROR (registry, QUOTED-CHECKED):
  used only to state what is being tested.
* FORSTN03-STEIN-ADJUNCTION (registry, new): consistency remark only.
* **PRIMARY INPUT WITH EXPLICIT ADAPTER:** Plamenevskaya, "Bounds for the
  Thurston--Bennequin number from Floer homology", Algebr. Geom. Topol. 4
  (2004), Theorem 1, states
  `tb(L)+|r(L)| <= 2 tau(K)-1`.  The standard Legendrian approximation and
  positive transverse push-off formula `sl=tb-r` give the transverse bound
  used in (T3).  A registry entry for the approximation/push-off adapter is
  still required before literature promotion.
* **UNVERIFIED IMPORT:** good-neighbourhood invariance of the link at
  infinity, in the relative form identifying the normal-disk component in a
  rounded SNC plumbing sphere with its component on a large round source
  sphere (Durfee 1983; Neumann 1989).  This is used only to identify the
  chart braid knot with Theorem S's attaching knot; (T1)--(T2) as intrinsic
  chart/framing identities do not depend on the citation.
* **UNVERIFIED IMPORT:** self-linking of a closed braid `sl = w - q`
  (Bennequin), writhe = blackboard framing of a closed braid: standard,
  used in 2.3/2.5; the numeric oracle checks the resulting (T1) directly.
* **UNVERIFIED IMPORT:** Eisenbud--Neumann cabling-pair formula
  `a_{i+1} = q_{i+1} + p_i p_{i+1} a_i` (Three-dimensional link theory, App.
  to Ch. I) and Neumann's identification of links at infinity with the
  same braid data; used only in Section 1 (target-side description).
* Reviewed inputs consumed at their scopes: Theorem S ss.1, 3 (trace and
  Chern pairing; independent of the Seifert structure), R1-embedding Part
  A.1--A.3 with the two review repairs, BGV L11.1/T11.2/C11.4 (dossier),
  C/immersed-source-extension s.4 (`K_Y = (e-1)M`, C/299).
* Classical facts used without citation: `mu = 2 delta` for a branch
  (Milnor) and `ord_x Disc = mu + q - 1` (only for the finite-`y|_M` remark
  in 2.6); intersection numbers of surfaces in `B^4` equal linking numbers
  of their boundaries; projection formula for finite maps (cross-check).
