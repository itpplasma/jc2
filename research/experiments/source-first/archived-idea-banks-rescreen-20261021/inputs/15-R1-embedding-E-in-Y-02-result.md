# Result: sphere-like normal form of the one-bad sector and its q=1 intersection system

21 September 2026. Fable/Claude worker (Opus 5). **AUTHOR/EVIDENCE level;
not independently reviewed; no promotion.** Base `e01a5235`. Scripts:
`check_normal_form.py`, `check_mu.py`, `torsor_diophantine.py`,
`torsor_diophantine2.py`, `torsor_chains.py`; runs in `receipt.txt`.

Status in one line: the target (a contradiction) is NOT reached. What is
new is (A) an exact normal form of the pair `(Y, M)` and of the map, which
turns the H_A geometric residual into a finite-dimensional algebraic
statement, and (B) the exact intersection system for the `q=1` case asked
for by the coordinator, with its structural consequences and a bounded
search that finds no solution but is not exhaustive. Non-Keller controls
show that all inputs except the two Keller-specific constraints are
realizable.

## Part A. Sphere-like normal form (author proof)

Hypotheses throughout: `F` actual Keller, `Y` its finite normalization,
`X = Y \ M` with one missing prime `M = A^1` (reviewed, 01-target), `Y`
smooth (normalizer germs of review-global-line Section C plus regularity
over nodes/smooth points; the BGV dossier records this as DERIVED), residue
degree one, index `e` along `M`.

**A.1 (fibration coordinate; BGV Lemma 11.1 and Thm 11.2(1)).** For every
coordinate system `(x', y')` of `X = A^2`, the map `(x', y'): X -> P^1 x P^1`
extends to a morphism on `Y` that is CONSTANT on `M`. Hence there is a
coordinate system `(x, y)` with `x|_M = infinity`, `x: Y -> P^1` an
`A^1`-fibration, `x^{-1}(A^1) = A^2` with `x` the first coordinate, and
`M = x^{-1}(infinity)_red` of multiplicity `q := -v_M(x) >= 1`. (`q=1` is
possible: `P^1 x P^1` minus the graph of a degree-`k` map is affine,
sphere-like, with reduced fibre at infinity; BGV 11.2(2)'s "line bundle"
means an `A^1`-torsor, dossier Section 11.) The second coordinate satisfies
`y|_M = y_0 in P^1` constant.

**A.2 (chart at infinity and gluing data).** Base change `x = w^q` and
normalize: `Y~ -> Y` is a connected etale `mu_q`-cover (free action, since
`Y` is smooth), `Y~ contains A^2_{w,y}`, and the fibre of `Y~ -> P^1_w` over
`w = infinity` is `q` disjoint lines `M~_0, ..., M~_{q-1}` permuted
transitively. `Y~_0 := Y~ \ (M~_1 u ... u M~_{q-1})` is an affine `A^1`-bundle
over `P^1_w` with all fibres reduced (Kambayashi--Miyanishi), hence Zariski
locally trivial with affine transition function. So there is a chart
`(c, u) in A^1 x A^1_u`, `u = 1/w`, on `Y~_0` near `M~_0 = {u = 0}` with

    x = u^{-q},   y = u^{n} (c - beta(1/u)),   beta(w) = sum_{k=1}^{d} b_k w^k,

after the allowed coordinate changes (`y -> a y + p(x)` on `A^2`, `c -> c +
gamma(u)` on the chart). Conditions: separatedness of `Y~` (the `q` central
lines are distinct) iff `gcd(q, {k - n : b_k != 0}) = 1` (`q >= 2`);
affineness of `Y~_0` forces the torsor to be nontrivial: some `b_k != 0`
with `1 <= k <= n-1`. `M = A^1_c` globally (the `mu_q`-action is free on the
central lines). `Y(q, n, beta)` denotes this surface; its regular functions
are exactly

    O(Y) = { g in C[x,y] : ord_u g(u^{-q}, u^n (c - beta(1/u))) >= 0 }   (A.2.1)

(normality: `O(Y)` is the intersection of `C[x,y]` with the DVR of `M`).

**A.3 (canonical class and the Keller identity `n = q + e`).**
`dx ^ dy = -q u^{n-q-1} du ^ dc` (exact, `check_normal_form.py` A1), so
`ord_M(dx ^ dy) = n - q - 1` and `K_Y = (n-q-1)[M]`. Keller gives
`dP ^ dQ = dx ^ dy`, and the tame different gives `ord_M(dP ^ dQ) = e - 1`
(C/immersed-source-extension Section 4). Hence

    n = q + e.                                                       (A.3.1)

Check on the classical torsor `P^1 x P^1 \ Gamma_k` (`q=1, n=2k, beta=-w^k`):
`K = 2(k-1)[M]` from `Pic(P^1 x P^1)/(k,1)`, and `n-q-1 = 2k-2`, agree.

**A.4 (polynomial chart map with monomial Jacobian).** Put
`theta(c,u) = (u^{-q}, u^{q+e}(c - beta(1/u)))` and `Pi := F o theta`. By
(A.2.1), `Pi in C[c,u]^2` is a POLYNOMIAL map `A^2_{c,u} -> T` with

    Jac(Pi) = det(d(Pi_1,Pi_2)/d(u,c)) = -q u^{e-1},     Pi(c, 0) = (p~(c), q~(c)),

where `(p~, q~)` is the birational parametrization of `C` (residue degree
one). `theta` is a `q`-sheeted etale cover `{u != 0} -> {x != 0}`, so `Pi`
is quasi-finite of degree `2eq`, ramified exactly along `{u=0}` with index
`e`, and its nonproper set is `C u F({x=0})`. Conversely `F` is recovered as
`F = Pi o theta^{-1}`; `F` is polynomial iff for every `i >= 0`

    sum_{j>=i} sum_m pi_{jm} C(j,i) w^{i(q+e) - m} beta(w)^{j-i} in C[w^q]. (A.4.1)

In particular the `y`-leading coefficients satisfy `q deg P_a <= a (q+e)`,
`q deg Q_b <= b (q+e)` (`a = deg_y P`, `b = deg_y Q`), and `deg_c p~ = a` iff
equality holds for `P`. So the sector is equivalent to the existence of
`(q >= 1, e >= 3, beta, Pi)` with `Pi` polynomial, `Jac Pi = -q u^{e-1}`,
(A.4.1), and the numerical sector data; all of H_A's geometry is now a
statement about two polynomial maps related by a Puiseux substitution.

**A.5 (resultant identity).** For any polynomial coordinate `x'` with
`v_M(x') = -q' < 0`, `div_Y(x' - lambda) = L'_lambda - q' M` and the norm
`N(x'-lambda) c(U,V)^{q'}` is the polynomial of the image curve
`pi_*(L'_lambda)`; hence `G := c^{q'} chi_{x'}(lambda) in C[U,V,lambda]`
is primitive in `lambda` with leading coefficient `c^{q'}`, and

    Res_{y'}(P - U, Q - V) = rho(x') * c(U,V)^{q'} * chi_{x'}(x'),  rho in C[x'] \ 0.

For the fibration coordinate of A.1 the fibres `L_lambda` are closed in `Y`
and disjoint from `M`, so `Gamma_lambda = F(L_lambda)` is closed and the
family `{Gamma_lambda}` degenerates to `q C` as `lambda -> infinity`.
Checked on all controls (`check_normal_form.py` A2--A4): exponent `q'=1`
for the fibration coordinate, constant leading coefficient for a coordinate
regular along `M`.

**A.6 (q=1 torsor model).** For `q=1`, `Y = Y~ = Y~_0` is an affine
`A^1`-torsor over `P^1`, compactified by the section at infinity `S`:
`Y = F_m \ S`, `S ~ S_inf + k f`, `k > m >= 0`, `S^2 = 2k - m = n = e + 1`,
so `e = 2k - m - 1`, `M = f_inf \ S`, `Pic(Y) = Z[f]`, `K_Y = (e-1)[f]`,
`K_{F_m} = (e-1) f_inf - 2 S = div(dx ^ dy)`. This agrees with the
coordinator's addendum and the dossier's DERIVED `O(-(e+1))`-torsor line.

**A.7 (Keller leading forms contract `S`).** With `a = deg_y P`, `b = deg_y Q`,
`a + b >= 2`, the `y^{a+b-1}` coefficient of `Jac(P,Q) = 1` is
`b P_a' Q_b - a P_a Q_b' = 0`, so `P_a^b = const Q_b^a`. Therefore the point
at infinity of every image line `F({x = lambda})` is the same point
`p_inf in L_inf`, i.e. the rational extension `Pi: F_m --> P^2` contracts `S`
to `p_inf`. (The non-Keller control `F_2` of Part C happens to satisfy
`P_a^b = Q_b^a` as well; the classical control `(x, xy^2-y)` does not.)

## Part B. The q=1 intersection system (coordinator thread), derived exactly

Setting of A.6. Let `Lambda = pi^*|O_{P^2}(1)|` be the net spanned by
`P, Q, 1` on `Y`; on `F_m` its members lie in `|n_0 S|`, `n_0 = max(a,b)`
(pole order along `S` = fibre degree). Let `sigma: F~ -> F_m` be the
composite of point blowups at the base points `p_1,...,p_t` of `Lambda`
(all on `S`, infinitely near allowed; proximity `j > i` means `p_j` lies on
`E_i`), with total transforms `EE_i` (`EE_i^2 = -1`, orthogonal) and proper
transforms `E~_i = EE_i - sum_{j > i} EE_j`, `S~ = sigma^*S - sum s_i EE_i`,
`f~_inf = sigma^*f_inf - sum phi_i EE_i` (`s_i, phi_i in {0,1}`, at most one
point per exceptional curve on each of the smooth curves `S`, `f_inf`; `s_i
= phi_i = 1` only for `p_1 = s_inf := S cap f_inf`). Let `Pi~: F~ -> P^2`
be the resolved morphism, degree `mu = 2e`, and `mu_i` the multiplicity of
the net at `p_i` (`mu_i >= sum_{j > i} mu_j`, PROX). Then, exactly:

    Pi~^*L = n_0 sigma^*S - sum mu_i EE_i,   (Pi~^*L)^2 = 2e             (E1)
    Pi~^*L . S~ = n_0 (e+1) - sum s_i mu_i = 0            (A.7: S~ contracted) (E2)
    Pi~^*L . f~_inf = n_0 - sum phi_i mu_i = deg C =: D_C >= 2e-1          (E3)
    d_i := Pi~^*L . E~_i = mu_i - sum_{j > i} mu_j >= 0  (= degree of E~_i over L_inf) (E4)
    Pi~^*L_inf = n_0 S~ + sum c_i E~_i,  c_i = n_0 s_i - mu_i + sum_{i > i'} c_{i'} >= 1 (E5)
    R := K_{F~} - Pi~^*K_{P^2} = (e-1) f~_inf + (3n_0-2) S~ + sum r_i E~_i,
        r_i = (e-1) phi_i + (3n_0-2) s_i + 1 - 3 mu_i + sum_{i > i'} r_{i'} >= 0,
        r_i >= 1 if d_i = 0,   c_i = r_i + 1 if d_i > 0                    (E6)
    sum_{d_i > 0} c_i d_i = 2e                                              (E7)

Derivations. (E1): `deg Pi~ = (Pi~^*L)^2`, `(sigma^*S)^2 = e+1`. (E2): A.7.
(E3): projection formula with `Pi~_*(f~_inf) = C-bar` (residue degree one);
`D_C >= 2e-1` because the tangent at the `A_{2e-2}` cusp meets `C` with
multiplicity `2e-1`. (E5): `Pi~^{-1}(L_inf)` is supported on `S~ u U E~_i`
(`f~_inf` maps to the finite curve `C`), and `c_i >= 1` for EVERY `i`: an
exceptional curve mapping into `T` would lie in `Pi~^{-1}(T)`, whose Stein
factorization is the finite normalization `Y` itself; `Pi~^{-1}(T) -> Y`
would then be a proper birational map contracting a curve to a point of the
smooth surface `Y`, impossible since no point of `Y` was blown up. The
coefficients follow from `n_0 sigma^*S - sum mu_i EE_i = n_0 S~ + sum c_i
E~_i` in the `EE`-basis. (E6): Keller makes `K_{F~} = div(dx ^ dy)`,
`K_{F_m} = (e-1) f_inf - 2S` (A.6), `K_{F~} = sigma^*K_{F_m} + sum EE_i`,
and `Pi~^*K_{P^2} = -3 Pi~^*L`; `R` is effective, supported on `f~_inf`
(coefficient exactly `e-1`, index `e` along `M`, no ramification in `X`)
and on the boundary; a contracted curve has `r >= 1`; a horizontal curve
(`d_i > 0`, i.e. `E~_i -> L_inf` onto) has coefficient `c_i` in `Pi~^*L_inf`
equal to its ramification index, hence `r_i = c_i - 1`. (E7):
`Pi~^*L_inf . Pi~^*L = mu` and `S~ . Pi~^*L = 0`.

**B.1 (order of the 2-form).** `rho_i := r_i - 3 c_i = ord_{E~_i}(dx ^ dy)`
satisfies the tree recursion, independent of `n_0, mu`:

    rho_i = 1 - 2 s_i + (e-1) phi_i + sum_{i > i'} rho_{i'},   rho_S = -2, rho_{f_inf} = e-1.

Horizontal curves need `rho_i` odd and `<= -3`, with `c_i = (-rho_i - 1)/2`;
contracted curves need `3 c_i + rho_i >= 1`. Every leaf of the base-point
tree is horizontal (`d = mu >= 1`).

**B.2 (all base points on the proper transform of `S` are contracted).**
Along an `S~`-chain from a root `p` (`rho_root = -1 + (e-1)phi_root`), the
`j`-th point has `rho_j = rho_root - j` and `c_j = sum_{i<=j}(n_0 - mu_i)
>= j+1` (each `mu_i <= n_0 - 1` by (E5) at the root and PROX), while a
horizontal point would need `c_j = (-rho_j - 1)/2 = (j - (e-1) phi_root)/2
<= j/2 < j+1 <= c_j`. Hence `d_j = 0` on every
`S~`-chain point: horizontal curves arise only from free or satellite points
off `S~`. Consequently a pure `S~`-chain cannot end in a leaf, and the
`S~`-chain multiplicities are forced by their off-chain children.

**B.3 (size bound).** (E2) with `mu_i <= n_0 - 1` on `S~` gives at least
`n_0 (e+1)/(n_0 - 1) > e+1` base points on `S~`; (E1) then forces
`sum_{off S~} mu_i^2 >= n_0(e+1) - 2e`. For `e=3` the smallest trees have
`t >= 7` (`n_0 = 2`: eight points of multiplicity 1 on `S~`; `n_0 = 5`:
five points of multiplicity 4 on `S~` plus off-chain points of total
`sum mu^2 = 14`). Euler characteristic: `t = 4e - 2 - Delta_inf`, where
`Delta_inf` is the (signed) fibre-deficiency integral over `L_inf`.

**B.4 (computations; evidence only).** `torsor_diophantine.py`: exhaustive
over all proximity trees with `t <= 4`, `n_0 <= 6`, `e in {2,3,4,5}`: no
solution (expected from B.3, inconclusive). `torsor_diophantine2.py`
(`t <= 6`, `n_0 <= 8`): timed out at 590 s without output (no result).
`torsor_chains.py`: satellite-free trees (roots on `S`, `S~`-chains, linear
free side branches off chain points, no branching inside branches):
`n_0 <= 10`, chains `<= 8`, branches `<= 5`, `<= 3` branches per point,
`<= 4` ordinary roots plus an optional `s_inf` root, `e in {2,3,4,5}`: no
solution. A free branch of length `k`, multiplicity `m`, off a point `p`
exists iff `rho_p + 2 c_p + 1 = k(2m-1)` and `k <= -rho_p - 3`, so branches
hang only off chain points of depth `>= 3 + (e-1) phi_root`. These runs do NOT prove
(E1)--(E7) infeasible: satellites are excluded in the structured search and
the exhaustive search does not reach `t >= 7`.

**B.5 (q >= 2).** Not done. The analogue replaces `F_m` by the minimal
resolution of the `mu_q`-quotient of the compactified `Y~`; `f_inf` becomes
`q M-bar + (chain)`, `Y` is smooth iff the quotient is free (Thm 11.2(6),(7)
give at most one cyclic quotient point otherwise), and (E1)--(E7) persist
with `sigma^*S` replaced by the boundary section and `f~_inf` by `M-bar`.

## Part C. Controls (exact, `check_normal_form.py`, `check_mu.py`)

C.1 Classical `F = (x, x y^2 - y)`: `Jac = 2xy - 1`; normalization
`Y = {t^2 - t = U V}` (smooth quadric, `t = xy`), one missing prime
`M = {U = 0, t = 1} = A^1`, residue degree one, index ONE, fibration
coordinate `y` (`v_M(y) = -1`, `q = 1`), `n = 2`, `K_Y = 0`: the normal form
with `e = 1`; `lc_y Res_x(P-U,Q-V) = U^1 = c^q`.

C.2 `F_e = (g_1^2 + y, g_1^{2e-1})`, `g_1 = x^{e+1} y + x` on `Y(1, e+1, w)`
(`g_1|_M = c`): `Jac = -(2e-1) x^{2e-2} (x^e y + 1)^{2e-2} ((e+1) x^e y + 1)`
(nonconstant, interior ramification along `{g_1 = 0}` and `{(e+1) x^e y+1=0}`);
nonproper set exactly `C = {V^2 = U^{2e-1}}` (`lc_x Res_y = V^2 - U^{2e-1}`,
exponent `q = 1`); `(P,Q)|_M = (c^2, c^{2e-1})` birational (residue degree
one); `v_M(Jac) = 0` so index `= n - q = e`; `mu = 9` (`e=2`), `20` (`e=3`)
by exact standard-monomial count; missing sheets over a smooth point of `C`
`= e` (`= index x residue degree`); `y` is regular along `M` and
`lc_y Res_x = 1`. All numerical inputs of Part A except Keller are realized.

C.3 `F_2' = (g_1^2 + y, g_1^3 + g_1^5)` (cusp `(2,3)` and one node at
`(-1,0)`): `mu = 15`, missing `2 = e`, nonproper set exactly `C`, and
`F^{-1}(node)` has 11 source points with multiplicity (5 distinct):
`F^{-1}(node) = empty` is Keller-forced (through the C/284--285 Euler ledger),
not a consequence of the divisor/normalization data.

C.4 What the controls violate in Part B: (E6) (their ramification divisor
has interior components) and, for C.1, (E2). `F_2`, `F_3` satisfy `P_a^b =
const Q_b^a`, so (E2) alone does not separate Keller from non-Keller.

## SCOPE

Part A: every actual Keller map whose finite normalization has exactly one
missing prime `M = A^1` of residue degree one, index `e`, with `Y` smooth
(this includes the reviewed one-bad `N >= 1` sector, and more). Part B:
the `q = 1` subcase only; `q >= 2` not treated. No member is excluded by
this note. Quantifier coverage: none removed; the universal producer is
rewritten, not reduced.

## CONSUMER

(i) The reviewed one-bad reduction (source-equality Sections 5--6, review-
global-line) and PLAN head H_A: Part A replaces "exploit or exclude the
embedding `E subset Y`" by the finite system "polynomial `Pi` with
`Jac = -q u^{e-1}` and (A.4.1)" and, for `q=1`, by (E1)--(E7). (ii)
`C_20260921_CA_TWO_TRACE_ENDPOINT`: the fibration coordinate `x` has
`Tr(x)` regular along `C` automatically when `q < e` (local Kummer trace:
`x = t^{m} z^{r} u`, `-q = em + r`, `0 < r < e`, `m = -1`), which is a
usable input for the Route-A trace regularity but is not proved here beyond
the local computation. (iii) `docs/ramification-controls-normalization-
singularities.md` (QS2) and the T123 templates: the smooth `mu_q`-quotient
structure of A.2 is the `n_z = 1` case.

## MUTATION CONTROLS

1. Drop Keller: C.2/C.3 realize the surface, index, residue degree, cusp
   (and node) with nonconstant Jacobian; (E6) fails, (E2) may hold.
2. `e = 1`: C.1, `K_Y = 0`, exists (non-Keller); in the Keller case `e=1`
   is the automorphism case (C/immersed-source-extension Section 4).
3. `h = 1` (`e = 2`): imported Domrina--Orevkov exclusion; Part B's system
   is stated uniformly in `e`, and the small searches are also empty at
   `e = 2`, which is consistent but proves nothing for any `e`.
4. Two missing primes: A.1--A.2 apply to each `X u M_j` (BGV Cor. 11.4), but
   `n = q + e` and (E2)--(E7) are stated for one prime only; the resultant
   identity becomes `prod_j c_j^{q_j}`.
5. Torsor triviality (`beta in C[1/w] + w^n C[w]`): `Y~_0` is not affine,
   so such data never come from a finite normalization.

## RESIDUAL

Exactly the sector of 01-target, now in the form: `(q >= 1, e >= 3, beta)`
with `n = q+e`, `gcd(q, {k-n: b_k != 0}) = 1`, some `b_k != 0` with
`1 <= k <= n-1`, and a polynomial `Pi(c,u)` with `Jac Pi = -q u^{e-1}`,
`Pi(c,0)` a birational parametrization of an `A_{2e-2}`-plus-`N`-nodes
rational curve of one place at infinity, `F = Pi o theta^{-1}` polynomial
(A.4.1), `deg F = 2e`, and (for `q=1`) a base-point tree solving
(E1)--(E7) with `t >= e+2`.

## NON-CLAIMS

No exclusion of any Keller member; no proof that (E1)--(E7) is infeasible;
no `q >= 2` system; no universal same-tube generation; no trace regularity
theorem; no JC2 statement. A.1--A.7 and Part B are author-level and the
BGV imports are used only at the reviewed Theorem 11.2(5) scope plus
Lemma 11.1/Thm 11.2(1) read in the primary PDF (pp. 51--53) by this worker.
