# Overlap credit with closing edges: exact identity, leak, where the Jacobian enters, sharpened residual

21 September 2026. Fable/Claude, H_C reducible-cycle lane (BP21-04).
Scratch evidence; computation = evidence only; author-level statements are
marked AUTHOR-PROOF. Notation as in `01-target-and-bridge.md`, W3
(`RED-two-point-cycle`), W4 (`RED-cycle-bridge-X`), W5/W6b
(`RED-cycle-linking`). Consumed inputs and blob ids are in `README.md`.

## 1. Theorem 1: exact overlap-credit identity for any incidence graph (AUTHOR-PROOF)

Setting: C/300 section 3 connectors on a spanning forest `Phi` of the
selected incidence graph `Q`; for a closing edge `(i,y)` the tube path of
`P_i` from the reference `v_i` to `v_iy`; all sets read in the one common
frame. Reviewed inputs: C/126 (L) separation at `y` (the incident branch
missing sets and `V_y` are pairwise disjoint in the frame of `y`), C/284
pathwise transport of the retained SET along `P_i`, C/287 (B) and (2),
C/300 (1). For a closing edge the transported `C_i` retained set at `y` is
`g_iy R_i` with `g_iy = rho(h_iy)`, `h_iy` the closing loop; for a tree edge
it is `R_i` (C/300 section 3). Put `E_i^(y) = g_iy E_i` or `E_i`,
`I = {i : c_i >= 1}` (components incident to `T`; `e_0 := sum_(i notin I) e_i`),
`U_Phi = union_(i in I) E_i union union_(y in T) V_y`,
`c_Phi(omega) = sum_(i in I) [omega in E_i] + sum_y [omega in V_y]`,
`Ovl_Phi = sum_omega max(c_Phi(omega) - 1, 0) >= 0`,
`l_iy = |g_iy E_i \ U_Phi|` for closing edges,
`L = |union_(closing) (g_iy E_i \ U_Phi)|`, `r = sum_(z in S\T) Delta_z`,
`c_i = #{y in T : b_(i,y) = 1}`, `c_i^Phi = #tree occurrences of i`.

**Theorem 1.** With `B_y = Omega \ A_y = (disjoint union_(i in I_y) E_i^(y))
disjoint_union V_y`:

    (a) |intersection_y A_y| = mu - sum_y |B_y| + Ovl                (BP21-04 (8), no hypothesis)
    (b) sum_y |B_y| = sum_i c_i e_i + sum_(y in T) Delta_y           (C/287 (2))
    (c) |intersection_y A_y| = 1 + r + e_0 + Ovl_Phi - L             (uses (B))
    (d) Ovl = sum_(i in I) (c_i - 1) e_i + Ovl_Phi - L               (ledger-free)
    (e) L <= sum_(closing) l_iy,   0 <= l_iy <= e_i
    (f) |intersection_y A_y| >= 1 + r + e_0 - sum_(closing) l_iy
    (g) Ovl >= sum_(i in I) (c_i^Phi - 1) e_i + sum_(closing (i,y)) (e_i - l_iy).

Proof. (a) is inclusion-exclusion: `sum_omega c(omega) = sum_y |B_y|` and
`|union_y B_y| = sum_omega c(omega) - sum_omega max(c(omega)-1, 0)`.
(b) is the disjoint decomposition at each `y` with `|E_i^(y)| = e_i`,
`|V_y| = Delta_y`. (c): `union_y B_y = U_Phi union union_(closing)(g_iy E_i
\ U_Phi)` because every tree-edge set is a subset of `U_Phi`; so
`|union B_y| = |U_Phi| + L` and `|U_Phi| = sum_(i in I) e_i + sum_T Delta_y -
Ovl_Phi`; then (B) gives `mu - |union B_y| = 1 + r + e_0 + Ovl_Phi - L`.
(d) is (a) with (b) and `|intersection A_y| = mu - |U_Phi| - L`; it does
not use (B). (e),(f),(g): `L` is a union of the per-edge leak sets and
`Ovl_Phi >= 0`. The term `e_0` is C/287 (1)'s nonincident credit; it
vanishes when every component meets `T`, the case of the cycle lane. QED

The credit of a closing edge is `kappa_iy = e_i - l_iy = |g_iy E_i n
U_Phi|`, the number of its transported missing sheets already charged in
the forest frame. The leak sheets are exactly the sheets that are source
sheets at every tree-only point (they avoid all `E_j` and all `V_y`) and
are carried by the closing tube path of `C_i` into a `C_i`-missing sheet at
`y`; for a one-cycle graph `L = l` and
`l = |(intersection_(y' != y_0) A_(y')) n (intersection_j R_j) \ (A_(y_0)
union V_(y_0))|`. Specializations: no closing edge gives C/300 (F); the
two-point cycle in the `C_1`-tube frame gives W3's identity
`|A_(y_1) n A'_(y_2)| = 1 + r + Delta_(y_2) - |A_(y_1) \ A'_(y_2)|`,
i.e. `1 + r - eps_1` at immersed nodes.

CONSUMER composition. In C/287 (3) / C/300 (F) charge every closing edge
`l_iy` instead of `e_i`: the selected local groups share a sheet whenever
`sum_(closing) l_iy <= r`, and then P3 joint generation in this frame gives
the C/273--274 contradiction. Nothing else in the chain changes.

## 2. Falsification replay (`check_overlap_identity.py`)

* 30,000 random instances (`mu <= 9`, two or three components, up to four
  points, arbitrary forests/closing holonomies/defect sets satisfying (B),
  nonincident components allowed), 9,164 passing the separation
  hypothesis: no failure of (a)--(g). (A first version without the `e_0`
  term failed (c),(d) on exactly the 1,053 instances with a nonincident
  component; the term is C/287 (1)'s and was added, not tuned.)
* Exhaustive two-point four-cycle, `3 <= mu <= 7`, all `E_1, E_2`, every
  image set `g E_2` (the only datum the identity sees), `V = 0`: 18,406
  data, no failure; leak histogram `L = 0: 2538, 1: 11258, 2: 4470,
  3: 140` (every `L <= min(1+r, e_2)` occurs, as W3 found).
* Control I (W6b; sets reconstructed from its exact facts `B ni p_1`,
  `A ni p_2`, both of degree one over `C_1`, `a^(1) = (1,1)`, `a^(2) = (1)`):
  in the `C_1`-tube frame `Omega = {s_B, s_A, z_1, z_2}`, `E_1 = {z_1, z_2}`,
  `E_2(y_1) = {s_A}`, `A_(y_1) = {s_B}`, closing transport `s_B -> q_Z`,
  `s_A -> p_2`: (a),(c),(d) hold with `Ovl = 2`, `L = 1`,
  `|A n A'| = 0`; the C/300 bound `>= 1` fails exactly by `L = 1`.
* W3 action #14 (relabelled): (a) holds (`Ovl = 7`, `|A n A'| = 0`); the
  ledger fails (`sum e + r = 11 != 8`) and so does the ledger form (c);
  the ledger-free form `|A n A'| = n_(y_1) - L = 0` holds. The failing
  hypothesis is (B), as required.
* C/300 S5 datum in the `C_1`-tube frame: `L = 1`, `|A n A'| = 0`.
* Ledger mutation (`sum e + r = mu`): (a),(d) hold (ledger-free), (c) fails.
* Non-tube mutation (closing transport lands inside `E_1`): rejected by
  separation, i.e. the decomposition hypothesis of (c) is void.

So the identity is topological and the bound fails on the controls only
through `L`. The exact term where the Jacobian must enter is the leak.

## 3. The leak in terms of retained closures, and where etaleness enters

Immersed two-component `D` (all `Delta = 0` by C/299): every mutual point
`y` has `n_y = mu - e_1 - e_2 = 1` source point `p_y`; every intrinsic node
`z` of `C_i` has `n_z = mu - 2e_i`. Let `Gamma_i = F^(-1)(C_i) n X` (the
retained closure: `F` etale, so it is reduced, equals the closure of the
degree-`d_i` etale cover of `C_i^o`, and is singular exactly at the source
points over intrinsic nodes of `C_i`). Let `Gamma(p)` denote the component
of `Gamma_1` through a source point `p` over `C_1`, `Gamma'(p)` the
component of `Gamma_2`.

**Theorem 2 (leak = component incidence; AUTHOR-PROOF).** Select mutual
nodes `T = {y_1, ..., y_M'}`, forest `1 - y_1 - 2`, `1 - y_k` (`k >= 2`),
closing edges `(2, y_k)`. In this `C_1`-tube frame `R_1 n R_2 = A_(y_1) =
{s_1}` (sheet of `p_1`), `Ovl_Phi = 0`, every leak set is a subset of
`{s_1}`, and for the connectors minimizing the leak

    L = 1 - [p_(y_k) in Gamma(p_1) for all k >= 2],
    |intersection_(y in T) A_y| = [T subset T_Gamma],
    T_Gamma := {mutual nodes y : p_y in Gamma(p_1)}.

Proof. `U_Phi = E_1 disjoint_union E_2`, so a leak sheet lies in `R_1 n R_2
= A_(y_1)`; `s_1 in g_k E_2` iff the `C_1`-tube transport of `s_1` to `y_k`
is not `p_(y_k)`; the tube paths to different `y_k` are independent tree
edges and by W4 Lemma B(i) a path sending `s_1` to `p_(y_k)` exists iff
`p_(y_k) in Gamma(p_1)`. QED

Hence: selecting `T = T_Gamma` (all mutual nodes whose source point lies on
one retained component) gives the C/300 bound with all closing edges
charged zero; the credit bound for the pair `{y_1, y_2}` in the `C_1`
frame is exactly `X_1^E`, in the `C_2` frame exactly `X_2^E` (W4/W5).
Intersection form (W4 Lemma D for `M'` nodes): with transverse mutual
nodes, `(Gamma(p_1) . Gamma'(p_1))_(A2) = #{y : p_y in Gamma(p_1) n
Gamma'(p_1)} >= 1 + (1 - l_1^E)(1 - l_2^E)`, `l_i^E := [X_i^E fails]`;
the credit bound holds for both closing frames iff the two retained
closures through `p_1` meet at two selected source points.

**Proposition 3 (etale intersection structure; AUTHOR-PROOF, elementary).**
For a Keller `F`: (i) `Gamma_i n Gamma_j = F^(-1)(C_i n C_j) n X` for
`i != j`, and at a source point `p` over `y` the local intersection number
is `(Gamma_i . Gamma_j)_p = (C_i . C_j)_y` (F is a local isomorphism);
so `(Gamma_i . Gamma_j)_(A2) = sum_(y in C_i n C_j) n_y (C_i . C_j)_y`.
(ii) Two DISTINCT components `Gamma, Gamma~` of the same `Gamma_i` meet
only at source points over intrinsic multibranch points of `C_i`, with
`(Gamma . Gamma~)_p` = the local intersection number of the two branches of
`C_i` they carry; in particular `(Gamma . Gamma~)_(A2) = 0` whenever every
intrinsic multibranch point of `C_i` has `n_z = 0`, and then `Gamma_i` is a
smooth curve with pairwise disjoint components. (iii) The link at infinity
satisfies `lk(L_Gamma, L_Gamma~) = (Gamma . Gamma~)_(A2)` (Seifert-surface
argument with complex orientations).

Where the Jacobian enters (the term asked for): Control I has `Gamma_1 =
A u B` over the SMOOTH `C_1 = {U = 0}` with `A n B` = two points on the
ramification curve `2xy = 1` and `(A . B)_(A2) = 2`; (ii) fails, and the
`X_1^E`-failure `p_2 in A`, `p_1 in B` is realized. Control II is the same
with `a^(1) = (2,2)`. Every other hypothesis of Theorem 2 and of W5 holds
in both controls. For W3's #14/#15 no source curve exists (ledger). So the
exact source input that a proof of `L = 0` must use is (ii) applied to the
components through `p_1` and `p_2`, together with the end data; scalar
Euler characteristics do not suffice (W4 Lemma C). No bound on `L` is
proved here from (ii); see section 7.

## 4. Lemma 4: capacity and the line-component theorem sharpen the residual

**Lemma 4 (AUTHOR-PROOF from reviewed inputs).** Let `C_i` be a component of
the complete nonproper divisor of a Keller map. (i) If `C_i` has a point
`z` with `b_(i,z) >= 2` then `2 e_i <= b_(i,z) e_i <= mu - Delta_z <= mu`
(C/287 section 2, `Delta_z >= 0`, reviewed by C/288). (ii) If `C_i` is
immersed (all branches smooth) and has no multibranch point, it is a
smooth closed curve with normalization `A1`, hence isomorphic to `A1`,
contradicting the imported theorem CHAU07-LINECOMP (`docs/literature-
statements.yaml`: no component of the nonproper set of a Keller map is
isomorphic to the affine line). Hence every immersed component has an
intrinsic multibranch point and satisfies `2 e_i <= mu`.

Consequences for immersed nodal `D = C_1 u C_2` (`e_1 + e_2 = mu - 1`):
`{e_1, e_2} = {floor((mu-1)/2), ceil((mu-1)/2)}`; each `C_i` has `N_i >= 1`
intrinsic nodes with `n_z = mu - 2 e_i in {0, 1, 2}` source points
(`0` or `2` for `mu` even, `1` for `mu` odd). W5's smallest residual
profiles `((1),(2,1))` and `((2,1),(1))` at `mu = 5` force the heavier
component to be smooth, hence a line: EXCLUDED. `check_residual_profiles.py`
(purity, Theorem S, Lemma 4): residual count per `mu` = 0, 0, 0, 2, 3, 10,
8, 34 for `mu = 3..10`; the smallest surviving profiles are `mu = 6`,
`(a^(1), a^(2)) = ((2,1),(1,1))` and `((1,1),(2,1))`, where the `e = 3`
component has `n_z = 0` at every intrinsic node (so by Proposition 3(ii)
its retained closure is smooth with pairwise disjoint components) and the
`e = 2` component has `n_z = 2`. Lemma 4 removes an infinite structural
subclass (every profile with an unbalanced pair, `max e_i > mu/2`).

## 5. Proposition 5: generic-line Euler count (AUTHOR-PROOF; novelty unverified)

Let `F = (P,Q)` be Keller with complete nonproper divisor `D`, `mu > 1`,
and let `l` be a generic affine line in the target, in an arbitrary fixed
direction. Write `N_i = #(l n C_i)` (the degree of the projection of `C_i`
along the direction of `l`; `= deg C_i` for a generic direction) and
`m_i` = number of cycles of the meridian permutation `rho(gamma_i)` on
`E_i` (`= sum_Z f_Z` over the missing primes over `C_i`; `e_i - m_i =
sum_Z f_Z (a_Z - 1)`). Let `F_l = F^(-1)(l)`, `g` its genus, `n_inf` the
number of its places over the point at infinity of `l`. Then

    2 g + n_inf = 2 - mu + sum_i N_i (e_i - m_i),     n_inf >= 1,        (G)

hence `sum_i N_i (e_i - m_i) >= mu - 1` for EVERY direction.

Proof. `F_l = {aP + bQ = t}` is smooth (`d(aP+bQ) != 0` since `dP ^ dQ !=
0`) and irreducible: `aP + bQ` is primitive, for `aP + bQ = h(g)` with
`deg h >= 2` gives `kappa = J(aP+bQ, Q)/a = h'(g) J(g,Q)/a`, so `h'(g)` is
a unit; and a primitive polynomial has irreducible generic fibres (Stein).
Over `l \ D` the map is finite etale of degree `mu` (F is proper over the
complement of the nonproper set), so `chi(F^(-1)(l \ D)) = mu (1 - sum_i
N_i)`; over each `y in l n C_i` (generic, smooth, transverse for generic
`l`) there are `d_i = mu - e_i` source points, whence `chi(F_l) = mu -
sum_i N_i e_i`. Places of `F_l`: none over `l \ D` (properness); over `y
in l n C_i` exactly one per missing point `q in M` over `y`, i.e. per cycle
of `rho(gamma_i)` on `E_i`: locally `Y -> A2` is Kummer `(u', v) -> (u'^a,
v)` at `q` (normal finite cover branched along a smooth curve), so
`F_Y^(-1)(l)` is smooth at `q` with one place of local degree `a`; and
`n_inf >= 1` places over infinity since `Q|_(F_l)` is nonconstant. Then
`2 - 2g - sum_i N_i m_i - n_inf = mu - sum_i N_i e_i`. QED

Inputs: only the definitions of `D`, `e_i`, the Kummer local structure at
generic points, and Keller (smoothness + primitivity). The Euler part
`chi(F_l) = mu - sum N_i e_i` is Chau 1999 Theorem C's ingredient
(`R19_EULER_ARITHMETIC`); the genus/place resolution with the missing cycle
counts `m_i` is what (G) adds. Novelty is NOT verified (Chau 1999
sections 4--5 may contain it); no priority claim.

Mutation control (`check_generic_line_count.py`, exact sympy): for maps
with finite branch curve `B` the same count gives `2g + n_inf = 2 - mu +
sum_i N_i (e_i - m_i) + sum_(y in l n B) delta_y`, `delta_y = mu -
#F^(-1)(y)`. Verified on `H_k = (x, x y^k - y)`, `k = 2,3,4` (`mu = k`,
`D = {u=0}`, `e = k-1`, `m = 1`, `deg B = k`, `delta = 1`, `g = 0`,
`n_inf = k`), on `(x, xy)` (`mu = 1`, `e = m = 1`) and on `(x, y + x^2)`.
The pure form (G) fails on `H_k` by exactly `k = N_B delta`: the Jacobian
enters as the vanishing of the finite branch term.

Application (evidence): with a component `C_j` that is a line `{u = 0}` in
some coordinates, lines parallel to it miss `C_j`, so (G) reads
`sum_(i != j) N'_i (e_i - m_i) >= mu - 1`. For W5's `mu = 5` profiles the
other component has `e_i = m_i`, giving `0 >= 4`: an independent
re-exclusion of exactly the profiles Lemma 4 removes there (and of every
profile in which the heavier component is smooth and all other missing
indices are one). On the surviving residual (G) is a degree bound: at
`mu = 6`, `((2,1),(1,1))` needs `N_1 >= 5` in every direction.

## 6. SCOPE / CONSUMER / MUTATION CONTROLS / RESIDUAL / NON-CLAIMS

SCOPE. Theorem 1 is an exact identity for every selection on every
complete divisor (all incidence graphs, all `Delta`); it closes no example
by itself. Theorem 2 reduces the credit bound for cycles of immersed
two-component divisors to component incidence of the retained closure and
makes it automatic for `T = T_Gamma`. Lemma 4 removes an infinite
structural subclass of the cycle residual (all unbalanced profiles, in
particular both `mu = 5` residual profiles of W5) from reviewed inputs plus
the imported CHAU07-LINECOMP. Proposition 5 is evidence-level and adds a
per-direction degree inequality. No universal producer is closed.

CONSUMER. Theorem 1 (f) composes into C/287 (3) / C/300 (F) with closing
edges charged `l_iy`; Theorem 2 identifies `l` with W4/W5's `X_i^E`; the
composition still requires P3 joint generation in the same frame and then
C/273--274. Lemma 4 feeds the residual description consumed by the cycle
lane (W5 section 5) and by BP21-04.

MUTATION CONTROLS. (i) Ledger `mu` for `mu - 1`: (c) of Theorem 1 fails
while (a),(d) hold. (ii) Non-tube closing connector: separation fails and the
decomposition hypothesis is void (W3 (c) shows the shared sheet is lost).
(iii) Controls I/II: all local hypotheses, `L = 1`; Proposition 3(ii)
fails (`A . B = 2` over smooth `C_1`). (iv) #14/#15: ledger fails. (v)
Lemma 4 without immersion: a component with only unibranch singular points
(cusps) is not excluded (LINECOMP needs `C_i ~ A1`); without completeness
of `D`, `e_i` is not the total missing degree. (vi) Proposition 5 on
`H_k`: the branch term `N_B delta = k` is exactly the violation.

RESIDUAL (credit bound undecided). Immersed nodal `D = C_1 u C_2`, `mu >= 6`,
`{e_1, e_2} = {floor((mu-1)/2), ceil((mu-1)/2)}`, `N_i >= 1` intrinsic
nodes with `n_z = mu - 2e_i`, `1 in Sigma(a^(1))`, `1 in Sigma(a^(2))`, not
all indices one, `sum_i N_i^(dir) (e_i - m_i) >= mu - 1` in every direction,
and BOTH `p_2 notin Gamma(p_1)` and `p_2 notin Gamma'(p_1)` with W5's
signed-sum bookkeeping `S_2 - S_1 = 1`, `S'_2 - S'_1 = 1`. Smallest:
`mu = 6`, `((2,1),(1,1))` (and symmetric), where `Gamma_1` is smooth with
pairwise disjoint components, `Gamma(p_1)` has degree one or two over
`C_1`, and `Gamma(p_1) . Gamma~(p_2) = 0`.

NON-CLAIMS. No bound on `L` from Keller data; no proof of `X_1^E` or
`X_2^E` on the residual; Proposition 3(ii) is not shown to force `L = 0`;
Proposition 5's novelty is unverified and its application is a degree
bound, not an exclusion, on the residual; Lemma 4 needs immersion (cusps
excluded from its scope) and the exact scope of CHAU07-LINECOMP as
imported; nothing for three or more components, tangential mutual points,
or intrinsic multibranch selected points; no P3 statement; no independent
review of anything here.

## 7. First open implication after this note (strictly smaller bridge)

    For an immersed nodal two-component Keller source with mu = 6,
    (a^(1), a^(2)) = ((2,1),(1,1)): Gamma_1 = F^(-1)(C_1) is a smooth curve
    with pairwise disjoint components (Prop. 3(ii), n_z = 0). Show that the
    component Gamma(p_1) contains p_2, or that Gamma'(p_1) does.

Exact data available for it: `Gamma_1 -> C_1^nu = A1` has degree 3,
profile `(2,1)` over each of the `2N_1` intrinsic branch points, profile
`(1,1,1)` over every mutual node, so its monodromy is generated by `2N_1`
transpositions and the far-place permutation; `X_1^E`-failure means
`Gamma_1 = Gamma(p_1) disjoint_union Gamma~(p_2)` splits as degrees `1 + 2`
with `(S_1, S_2) = (0,1)` (`Gamma(p_1)` of degree one, an `A1` minus at
least `2N_1 + 1` points) or `(1,2)` (`Gamma(p_1)` of degree two, `Gamma~`
of degree one), both inside the zero fibre of the primitive polynomial
`c_1 o F` (primitive
by the argument of Proposition 5 applied to `c_1`) which has no critical
points; `lk(L_Gamma, L_Gamma~) = 0` and `(Gamma . Gamma'(p_1)) = 1 +
[p_2 in Gamma'(p_1)]`. The missing input is the same as W5 section 5: the
splitting of the far places of `c_1 o F` between `Gamma` and `Gamma~`
constrained by `R = K_S + 3 phi^* L` supported on `E`; this is a
T123-type end computation on ONE now-explicit profile.
