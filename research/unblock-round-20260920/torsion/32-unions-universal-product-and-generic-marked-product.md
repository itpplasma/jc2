# Unions: the universal space of a union is the product of the components' universal spaces, so the marked product holds universally and, by Lemma L, for every union member with the maximal number of finite mutual intersections; translates are degenerate members

Author: coordinator (Fable 5.1), 21 September 2026. Status: AUTHOR (Lemma S and Lemma L of notes 25-28 plus one algebraic isomorphism); exact check `sage/union_curves.sage two_dual34_generic` (`run_two_dual34_generic.log`, fingerprint `fp_two_dual34_generic.log`), `sage/vtrans_sing.sage`. Not Luna-reviewed. Consumer: the reducible/mixed-braid red head (Codex: C/87-95 conditional product-Euler theorem, C/93/98 peripheral image, C/96/99 countercontrol). This note is cross-lane work under the 21 September authorization; it does not edit any C/ file.

## 1. The translation trick

Every stratum `S` of polynomial curves used in notes 26-30 (coprime-pair space, cusp cells, fixed-`p` and joint linear strata, graph duals `P -> (P', xi P' - P)`) is closed under target translations `tau_(u,v) : (p, q) -> (p - u, q - v)` (for graph duals `P -> P - u xi + v`). Its universal space `Y_S = { (x, u, v) : x in S, (u, v) notin h(x) }` is therefore isomorphic to `Y_S^0 x C^2`, `Y_S^0 := { x in S : (0,0) notin h(x) }`, via `(x, u, v) -> (tau_(u,v) x, u, v)`. For graph duals `Y^0 = Poly_n minus Disc`.

For a union of `k` components with `x_i in S_i` the universal space is

    W := { (x_1, ..., x_k, u, v) : (u, v) notin h(x_i) for all i }  ~=  Y_(S_1)^0 x ... x Y_(S_k)^0 x C^2,

by the same map, an algebraic isomorphism. Hence

    pi_1(W) = pi_1(Y_(S_1)) x ... x pi_1(Y_(S_k)),

and the divisor `D_i = { (u,v) in h(x_i) }` corresponds to `(discriminant of factor i) x (other factors) x C^2`, so a meridian of `D_i` lies in the `i`-th factor: the universal group of a union is the MARKED direct product of the universal groups of the components. Examples: two graph duals of degree `n`: `B_n x B_n`; graph dual plus a nodal `(3,4)` curve: `B_4 x Z` (note 06's fingerprints); `k` components from certified `Z`-strata: `Z^k`.

The peripheral group of `D_i` in `W` is likewise a product: the boundary of a tubular neighbourhood of `D_i^0 x prod_(j != i) Y_j^0` is `(boundary of a tubular neighbourhood of D_i^0) x prod_(j != i) Y_j^0`, so its image is `Per(D_i^0 in Y_i^0) x prod_(j != i) pi_1(Y_j)`; for graph duals `Per = C_(B_n)(half twist)` (note 20 / C/70, C/77), i.e. the universal-level statement `(H*)`/`(Hroot)` of C/87 and C/93.

## 2. Lemma S and Lemma L for unions

`W` is the complement in the affine space `prod S_i x C^2` (or its linear parametrization) of a hypersurface monic in `v` (each `D_i` is monic in `v`; the product is), with simply connected base. Lemma S: every union member's complement group surjects onto `pi_1(W) = prod pi_1(Y_(S_i))`. Lemma L needs: no whole `u`-line inside `Bif`. Coincident punctures for all `u` come from a non-birational component (excluded for coprime types, codimension `>= 2` otherwise, note 30) or from two equal components `h_i = h_j` (codimension `dim S_i >= 2`), so the bad locus has codimension at least two in the `u`-quotient and Lemma L holds, in its generic-direction form.

The generic count. For a generic direction, the singular fibres of a union member are: for each component its own singular fibres (nodes, cusps and other prescribed points, plus `s_i - 1 - c_i - (higher contributions)` simple tangencies), and one fibre per mutual intersection point. For the generic member of `W` the number of finite mutual intersections of `h_i` and `h_j` is the maximal one, `I_max(S_i, S_j)`; for two graph duals of degree `n` it is `n(n-2) + (n-1)` (C/86: `n(n-2) + deg(P_i - P_j)`, and `deg(P_i - P_j) = n - 1` for generic monic `P_i, P_j`).

**Theorem (author).** Let `h = h_1 cup ... cup h_k` with `h_i` in strata `S_i` as above, such that (i) each `h_i` has exactly the generic singularities of `S_i`, (ii) all mutual intersections are transverse double points at smooth points and there are no triple points, and (iii) each pair has the maximal number `I_max(S_i, S_j)` of finite mutual intersections. Then the slice inclusion induces

    pi_1(A^2 minus h) = pi_1(Y_(S_1)) x ... x pi_1(Y_(S_k)),

with the meridians of `h_i` in the `i`-th factor (the marked product), and the peripheral group of `h_i` maps into `Per(D_i^0) x prod_(j != i) pi_1(Y_(S_j))`.

Proof. Under (i)-(iii) the member has, for a generic direction, the same number of distinct singular fibres as the generic member of `W`, each containing one special point, so it is off `Sigma_(alpha,beta)`; Lemma L gives `Gamma_ell = Gamma` and the two presentations coincide; the marking is transported by the same isomorphism. QED.

**Corollary (graph duals).** For `P_1, ..., P_k` monic of degree `n` with ordinary duals, `deg(P_i - P_j) = n - 1` for all `i != j`, all mutual intersections transverse at smooth points and no triple points, the complement of the union of the duals has group `B_n^k` as a marked product. This is the hypothesis `(P)` of the product-Euler consumer C/87 for this class.

## 3. Why the C/96/99 countercontrol is not a counterexample

Vertical translates `P_2 = P_1 + c` have `deg(P_1 - P_2) = 0`, hence only `n(n-2)` finite mutual intersections: `n - 1` intersection points have escaped to infinity. Such a pair has fewer singular fibres than the generic member of `W` in every direction, so it lies on `Sigma` and Lemma L makes no statement; Lemma S still gives a surjection onto `B_n x B_n`, and C/99 shows that surjection is not injective on the marked structure (two component meridians with noncommuting images under the total root map). So the marked product is exactly the generic-member statement, false on the translate locus, in complete agreement with the reviewed countercontrol. The same mechanism (escaped intersections) is what the mixed-braid kernel measures.

Exact check (`two_dual34_generic`): `P_1 = xi^4/4 - 3 xi^2/2`, `P_2 = xi^4/4 + xi^3 - xi`, `deg(P_1 - P_2) = 3`: the union has affine Tjurina length 21 = 4 cusps (8) + 2 nodes (2) + 11 mutual nodes (11), i.e. exactly `n(n-2) + (n-1) = 11` transverse mutual points; certified presentation 6 generators, 17 relators, `H_1 = Z^2`; the low-index fingerprint against `B_4 x B_4` (per index `[1, 3, 6, 15, 8, 61]`) is in `fp_two_dual34_generic.log` (section 5). For comparison the translate with `c = 3` had a triple point (length 19) and `c = 5` the 8 transverse mutual nodes (length 18), `vtrans_sing.sage`.

## 4. Consequences for the reducible lane

1. Generic unions of ordinary graph duals (condition `deg(P_i - P_j) = n - 1` plus transversality) satisfy the marked product `(P)` and the universal-level peripheral hypothesis; if C/87's product-Euler contradiction applies with these hypotheses (its `(H*)` at member level should be checked against the peripheral transport of section 1), these unions are excluded for every covering degree.
2. The surviving reducible geometry is the degenerate locus `Sigma` of the union universal space: pairs with `deg(P_i - P_j) < n - 1` (escaped intersections; translates are the extreme case), non-transverse mutual intersections, triple points, and components that are themselves degenerate. This is a proper closed subset of the union stratum, described explicitly by the leading coefficients: the same "degenerate member" structure as in the irreducible sector.
3. Mixed unions (graph dual plus components from `Z`-strata): the marked product `B_n x Z^(k-1)` for generic members; the abelian factors then contribute nothing to the nonabelian part, which is the content of note 16's product-action reduction, now with an actual hypothesis.
4. For `k` graph duals of the same degree, the generic condition is pairwise; for different degrees `n_i != n_j` the maximal finite intersection count must be computed (the closures share the point `[0:1:0]`), but the product structure of `W` is unconditional.

## 6. The degenerate union strata are linear: one universal group per k

For two graph duals of degree `n` put `k := deg(P_1 - P_2)`, `0 <= k <= n-1` (`k = n-1` generic, `k = 0` vertical translates); the number of finite mutual intersections is `n(n-2) + k` (C/86), and `n-1-k` intersections sit at infinity. The stratum `T_k := { (P_1, P_2) : deg(P_1 - P_2) <= k }` is a LINEAR subspace of `Poly_n x Poly_n` (equal coefficients above degree `k`), invariant under the target translations, so its universal union space

    W_k := { (P_1, P_2, u, v) in T_k x C^2 : (u,v) notin dual(P_1) cup dual(P_2) }  ~=  { (Q_1, Q_2) notin Disc x Disc : deg(Q_1 - Q_2) <= k } x C^2

is an open subset of an affine space, monic in `v`, with simply connected base, and Lemma S and Lemma L apply verbatim (the locus `Q_1 = Q_2` has codimension `n >= 2`). Consequences:

1. Each `T_k` has ONE universal group `G_k := pi_1(W_k)`, and every pair in `T_k` off `Sigma_k` (its own singularities ordinary, all `n(n-2) + k` finite mutual intersections transverse at smooth points, no triple points, exactly `n-1-k` at infinity, all singular fibres distinct in a generic direction) has complement group `G_k`, marked by the same identification. For `k = n-1`, `G_(n-1) = B_n x B_n` (section 2). The reducible graph-dual sector of degree `n` is therefore a list of `n` universal groups `G_0, ..., G_(n-1)`, each determined by one certified sample.
2. Translates, `k = 0`: `W_0 ~= { (Q, c) : Q notin Disc, Q + c notin Disc } x C^2`, fibred over `Poly_n minus Disc` with fibre `C_c` minus the negatives of the `n-1` critical values of `Q`; the fibre loses points over the Maxwell locus (equal critical values), so `G_0` is an extension-like group in which the two projections `(Q, c) -> Q` and `(Q, c) -> Q + c` give the tuple root map `G_0 -> B_n x B_n` (surjective by C/98 for the translates it treats), and the mixed-braid kernel of C/99 is exactly `K_0 := ker(G_0 -> B_n x B_n)`. Lemma L identifies `G_0` (for `n = 4`) with the certified group of any off-`Sigma_0` translate pair: `dual34_vtranslate` (`c = 5`: 8 transverse mutual nodes, `G_dual34_vtranslate_full.g`, 6 generators, 14 relators, `H_1 = Z^2`) once its singular fibres are checked distinct in some direction (the `u`-direction has the cusps of the two components over the same `u`, so a generic direction is needed; `vtrans_sing.sage` gives the singular scheme). So `K_0` for `n = 4` is the kernel of an explicit map from an explicit presentation, and every translate pair with a transverse configuration has the same `K_0`.
3. Intermediate `k`: `W_k` interpolates; `1 <= k <= n-2` are the pairs with some but not all intersections at infinity. Their universal groups are equally computable from one sample each (`union_curves.sage` with `P_2 = P_1 + (polynomial of degree k)`), and the source-side constraints Codex derives for `K_0` should be stated for `K_k := ker(G_k -> B_n x B_n)` uniformly, since only `k = n-1` has `K = 1`.
4. For `m` components the same holds with the pairwise degrees `deg(P_i - P_j)`; the generic stratum (all pairwise degrees `n-1`) has the marked product `B_n^m`.

## 7. Samples for the strata T_k, n = 4

`union_curves.sage two_dual34_k1`, `two_dual34_k2` (`run_two_dual34_k1.log`, `run_two_dual34_k2.log`), `P_1 = xi^4/4 - 3xi^2/2`, `P_2 = P_1 + (polynomial of degree k)`:

    == two_dual34_k1: deg 8, factors 2, sing length 19, group: 6 gens 15 rels, AbelianInvariants [ 0, 0 ], 3s
    == two_dual34_k2: deg 8, factors 2, sing length 20, group: 6 gens 15 rels, AbelianInvariants [ 0, 0 ], 4s

`k = 1`: affine Tjurina 19 = 4 cusps (8) + 2 nodes (2) + 9 mutual nodes (`n(n-2) + 1`), as predicted for `T_1`; its certified presentation (6 generators, 15 relators) is, by Lemma L, the universal group `G_1` once its singular fibres are checked distinct in a generic direction. The first `k = 2` sample (`P_2 = P_1 + xi^2 - 2xi + 1`) had length 23, a degenerate member of `T_2` (three extra units: a non-transverse mutual point), and was replaced. Together with `k = 0` (`dual34_vtranslate`, length 18) and `k = 3` (`two_dual34_generic`, length 21, universal group `B_4 x B_4`) these are one certified sample per stratum `T_0, ..., T_3` of degree-4 graph-dual pairs.

## 8. Member-level peripheral groups equal the universal ones (the hypothesis H* of C/87 for generic unions)

Let `h = h_1 cup h_2` be off `Sigma` as in the theorem of section 2, so `pi_1(A^2 minus h) = pi_1(W) = G_1 x G_2` via the slice inclusion. The peripheral group of `h_1` in the member is the image of `pi_1(dN(h_1) minus h_2)`, where `dN(h_1) minus h_2` is a circle bundle over `h_1^sm minus h_2` (smooth points of `h_1` not on `h_2`), and `h_1^sm minus h_2 = C_xi` minus the finitely many parameters `xi` mapping to singular points of `h_1` or to `h_1 cap h_2`. In `W` the corresponding object is `dN(D_1) minus D_2`, a circle bundle over

    D_1^sm minus D_2 = { (x_1, x_2, xi) : h_(x_1)(xi) a smooth point of h_(x_1), not on h_(x_2) },

which is fibred over the parameter space `(x_1, x_2)` (an affine space) with fibre exactly the member's `h_1^sm minus h_2 = C_xi minus (finitely many points)`. **Correction after C/144.** The mutual-intersection factor of the removed-point polynomial in `xi` does NOT have constant leading coefficient over the whole parameter base: for degree-four graph duals its generic degree is 11 with leading coefficient proportional to the `xi^3`-coefficient difference `e` of `P_2 - P_1`, and on the vertical-translate locus `e = 0` three of the eleven roots escape to infinity (C/144, in agreement with section 3). So the escape locus must be included in the closed bifurcation set `Sigma_d` of the boundary fibration over the parameter base. The fibre-surjectivity lemma is then applied to the fibration over the complement of `Sigma_d` (collision or escape), and the member's fibre is a generic fibre exactly when the member has the generic number of removed points, i.e. the maximal `n(n-2) + (n-1)` finite mutual intersections plus the generic singular-point parameters; the translate locus is inside `Sigma_d`, as it must be. With this scope the surjection below holds for members off `Sigma_d`; the earlier sentence claiming no escape was wrong. The fibre-surjectivity lemma (Lemma S) therefore gives `pi_1(h_1^sm minus h_2) ->> pi_1(D_1^sm minus D_2)` for the member, and since the circle fibre maps to the circle fibre, `pi_1(dN(h_1) minus h_2) ->> pi_1(dN(D_1) minus D_2)`. Hence the member-level peripheral group of `h_1`, transported by the identification `pi_1(member) = pi_1(W)`, EQUALS the universal peripheral group

    Per_W(D_1) = Per(D_1^0 in Y_1^0) x G_2,

and for a graph dual `Per(D_1^0 in Poly_n minus Disc) = C_(B_n)(half twist)` (C/70, C/77 reviewed at scope). So for generic pairs of graph duals the member-level statement `(H*)`: peripheral group of `h_i` `= C_(B_n)(sigma_i) x B_n`, holds, with the meridian of `h_i` the half twist in the `i`-th factor. This is the input C/87's product-Euler consumer requires beside the marked product `(P)` (section 2); both are now supplied for every pair with `deg(P_1 - P_2) = n - 1`, transverse mutual nodes and ordinary components. The same argument gives the peripheral groups for `k`-fold unions and for mixed unions with `Z`-strata components. (Author scope; the universal peripheral computation is the reviewed C/70-77 input, the transport is Lemma S applied to the boundary bundle.)

## 5. Fingerprint

`fp_two_dual34_generic.log`: `two_dual34_generic_full`, conjugacy classes of subgroups per index up to 6: `[1, 3, 6, 15, 8, 61]`, identical to `B_4 x B_4` (`fp_models.log`); the generic pair with 11 mutual nodes has the product fingerprint, as the theorem of section 2 predicts (the fingerprint is evidence for the abstract group only; the marked statement is the theorem).
