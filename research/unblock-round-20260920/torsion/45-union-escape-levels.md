# Union escape levels: the contact of two components at infinity is a joint-linear condition, every escape level k <= s - r has universal group Z^2 by a joint line slice (interpolation), the roots-of-unity witness reaches k <= s - 3, and the residual is the last levels containing the vertical translates

Author: coordinator (Fable 5.1), 21 September 2026. Status: AUTHOR (union machinery of note 32, level machinery of note 35, interpolation of note 36, Lemma S, Hattori, Lemma L with the member adapter of note 40); exact witness check `sage/union_level_witness.sage` (five types, all levels). Not Luna-reviewed. Consumer: the "intersecting nongraph unions at low contact" red head (Codex owns the source side; C/188-190 cover the high-contact nodal case by a simultaneous Nori inequality), note 32 section 6.

## 1. Escape levels as strata

Two components `h_i = (p_i, q_i)` of the same coprime type `(r, s)`, both with the point `[0:1:0]` at infinity and Puiseux expansions there

    v = u^(s/r) ( 1 + c_1^(i) u^(-1/r) + c_2^(i) u^(-2/r) + ... ).

The intersection multiplicity at infinity `I_inf(h_1, h_2)` is determined by the first index `j` with `c_j^(1) != c_j^(2)`: escape level `k` means `c_j^(1) = c_j^(2)` for `j = 1, ..., k`, and the number of finite mutual intersections is `I_fin(k) = I_total - I_inf(k)`, strictly decreasing in `k`. Each `c_j^(i)` is affine-linear in the coefficients of `q_i` for fixed `p_i` (note 35 section 1), so for fixed `(p_1, p_2)` the level-`k` stratum `T_k` is an affine subspace of `(q_1, q_2)`-space, and the union universal space `W_k = { (q_1, q_2, u, v) in T_k x C^2 : (u, v) notin h_1 cup h_2 }` is an open subset of an affine space, monic of degree `2r` in `v`, with simply connected base. When `p_1 = p_2 = p` the coupling is simply the agreement of the top `k` coefficients of `q_1` and `q_2`, and the deepest level `k = s - 1` is `q_2 = q_1 + c`: the vertical translates.

## 2. Certificates

A joint line slice moves both components: `(q_1 + t m_1, q_2 + t m_2)` with `(m_1, m_2)` in the direction space of `T_k`. Over `u_0` the punctures are the `r` values `q_1(eta_i) + t m_1(eta_i)` (`eta_i` roots of `p_1 - u_0`) and the `r` values `q_2(xi_j) + t m_2(xi_j)`: an arrangement of `2r` lines. If all `2r` slopes are distinct and no three lines are concurrent, Hattori gives `Z^(2r)`, Lemma S gives `pi_1(W_k)` abelian, and `H_1(W_k) = Z^2` (two irreducible discriminant components, note 32) gives `pi_1(W_k) = Z^2`, marked (each component's meridian generates its factor).

**Theorem (interpolation range).** For nodal components (or components from any strata whose direction spaces contain the polynomials of degree `<= s - k - 1` vanishing appropriately) and any fixed `p_1, p_2`: if `k <= s - r`, the level-`k` union universal space has `pi_1(W_k) = Z^2`.

Proof. The coupling fixes the top `k` coefficients, so all pairs `(m_1, m_2)` with `deg m_i <= s - k - 1` lie in the direction space (they change no constrained coefficient), and `s - k - 1 >= r - 1`. Lagrange interpolation at the `r` roots of `p_1 - u_0` and at the `r` roots of `p_2 - u_0` (distinct sets, or the same set if `p_1 = p_2`) lets us prescribe the `2r` slopes arbitrarily, in particular pairwise distinct, and likewise the intercept shifts (the intercepts can be moved by adding any polynomial of degree `<= s - k - 1` to `q_i`); a generic choice avoids the finitely many concurrency conditions. QED.

**Witness beyond the interpolation range.** `union_level_witness.sage`: `p_1 = p_2 = xi^r - 1`, `m_1 = xi^a`, `m_2 = xi^a + 3 xi^(a')`, `q_1 = xi^s + 2 xi^(b_1)`, `q_2 = xi^s + 5 xi^(b_2) + 7`, all exponents below the constrained range: exact general position (distinct slopes, all triples nonconcurrent, in `QQbar`) for every level `k <= s - 3` for the types `(3,5), (3,7), (4,5), (4,7), (5,7)`, and no free exponent at `k = s - 2` and `k = s - 1`. So for these types every level except the last two has `pi_1(W_k) = Z^2` for that `p`, and the residual is `k in { s - 2, s - 1 }`; for `r = 3` the interpolation range `k <= s - 3` already gives the same.

## 3. Members

Lemma L (generic-direction form, note 28; member adapter, note 40; C/122 line lemma) applies to `W_k`: no whole `u`-line inside `Bif` (coprime types, distinct components have codimension `>= 2`), and a member of level exactly `k` whose components have their strata's generic singularities and whose `I_fin(k)` mutual intersections are transverse double points at smooth points has the level's generic singular-fibre count in a generic direction. Hence:

**Corollary (author).** For nodal components of coprime type `(r, s)` and any `(p_1, p_2)`, every union of two components at escape level exactly `k <= s - r`, with transverse mutual intersections and no triple points, has complement group `Z^2`, hence is excluded as a complete Keller nonproper divisor. For `p_1 = p_2 = xi^r - 1` (and, by the certificate criterion, for every `p` for which the witness directions separate the roots) this extends to `k <= s - 3`.

## 4. Where this leaves the reducible branch

1. C/188-190 exclude complete nodal unions with `I_fin > (r-1)(s-1)` for every pair (a simultaneous Nori inequality); the corollary above excludes, for two components, every escape level down to `k = s - r` regardless of the contact count, and the generic members of the levels below. The two statements overlap and complement: the Nori criterion is uniform in the number of components, the level criterion reaches low contact.
2. The residual for two nodal components is the last `r - 1` levels `s - r < k <= s - 1` (for `r = 3` the last two; the witness reduces `r = 3, 4, 5` to the last two in the tested types), i.e. pairs whose Puiseux expansions agree in all but the last few coefficients: vertical translates (`k = s - 1`) and their nearest relaxations. This is exactly where the C-lane's vertical-translate theorems (C/149-155 for graph duals) and the mixed-braid/spider machinery live; for nodal components those levels need the analogous source composition.
3. Components from non-nodal strata: the same statements hold with `L_0^(i)` the component's direction space; the interpolation range shrinks by the jet weights (Theorem M), and the deepest union levels of heavy components are the intersection of the two residuals (rigid components in vertical-translate position).
4. Unions of `m >= 3` components: pairwise escape levels; the joint slice moves all components; the interpolation theorem holds with the same bound for each pair, and C/188-190's `>= 3` `A^1`-normalized component theorem covers the disjoint case.

## 5. Files

`sage/union_level_witness.sage` (exact check of section 2); the union machinery is notes 32 and 35; no further computation is needed for the theorem, whose proof is interpolation.
