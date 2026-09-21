# The maximal-cusp universal space X_b as a linear discriminant section, the surjection from every member, and a scoped replacement for Conjecture A'

Author: coordinator (Fable 5.1), 21 September 2026. Status: one elementary lemma (section 3, Zariski-van Kampen surjectivity, standard) plus certified group computations (Sage 10 / SIROCCO, `one_curve.sage`, `cusp_curve.sage`); the identification of the generic member with the universal space (note 24 section 2) stays AUTHOR. Not Luna-reviewed. Consumes C/88 (`research/frontier-global-20260920/C/88-geometry-reduction-controls.md`) and supersedes the literal statements listed in section 0. Consumer: PLAN item 4 (universal geometry), notes 22-24, the degeneration lane (PLAN item 3).

## 0. Scope corrections after C/88

C/88's controls are accepted. The following statements in notes 22-24 are withdrawn or rescoped; the notes carry a pointer to this section.

1. Note 22 section 6, "Conjecture A' (sharpened)", and note 23 section 2 as literal statements about all irreducible polynomial curves: **withdrawn**. The coprime `(3,5)` curve `(t^3, t^5)` has `q' = (5/3) t^2 p'`, lies in the maximal-cusp stratum of `(3,5)` (degenerate member, all cusps collapsed), and has the nonabelian `(3,5)` torus-knot group. The surviving statement is the universal-space form in section 6 below, together with C/88 section 6's ordinary fixed-frame conjecture.
2. Note 22 section 6, table row "(control) A_4 with p of degree 2: r = 2, always abelian": **wrong**. The cuspidal cubic `(t^2, t^3)` is the `r = 2` graph dual (dual of the graph of a cubic), group `B_3`. Correct statement: the generic `(2, s)` curve is nodal, hence abelian (reviewed nodal theorem); the `r = 2` graph-dual stratum is `(2,3)`.
3. Note 23 section 2, "every m' > 1 component contributes an abelian factor" and the displayed product `B_(r+1)^a x Z^b` for all admissible nonproper sets: **withdrawn** as stated. C/88 section 2 (shear `(x, y+x^k)` of the canonical quartic, `B_4` complement, degree pair `3(1,k)`) shows the abelian claim depends on the target frame; C/88 section 3 (`(t^(n-1), t^n)`, torus-knot group, graph-dual derivative condition satisfied) shows that "graph-dual stratum and its degenerations" does not give `B_n`. Note 23's section 1 lemma (algebra) stands. The product hypothesis P remains Codex's separate open hypothesis (C/87, C/93).
4. Note 24 section 3, "the extra commutations force the value-braid group to contain a half twist, after which the meridians are identified and the group is abelian": **withdrawn** as a mechanism. C/88 section 4 exhibits a monic projection of the canonical quartic whose braid image contains a half twist and has full permutation image while the group is `B_4`. Abelianity of `X_b` is now obtained for specific `(r, d)` by section 3 below, not by half twists.
5. Note 24 section 3, local coefficient at a `Delta_r` meridian: the leading term of `Q_b(xi_i) - Q_b(xi_j)` is `(4/3) h(t_0) b'(t_0) eps^3` (C/88 equation (2), rederived in section 2 below), not `(p'' b)(t_0)`-proportional. The order `eps^3` (three half twists, a braid relation) is correct at every double root `t_0` of `p` with `b'(t_0) != 0`; at `b'(t_0) = 0` the collision has order `eps^5`. That locus (double root of `p` at a root of `b'`) has codimension 2 in `Poly_r`, so generic `Delta_r` meridians are unaffected, but it matters for the degenerate members.
6. Note 22 section 6 heuristic "polynomial envelopes only for linear g": **wrong** (C/88 section 5, `R' = b' p`). The correct content of the heuristic is section 2: `X_b` is a linear section of a discriminant complement with the `d - 1` "extra discriminant" hyperplanes filled.

**Update (note 27).** `pi_1(X^(r,d)) = Z` is now proved for every `r` and every `d >= 2` by a line-arrangement slice; the table below is a consistency check.

## 1. Setup

Coprime `1 < r < s`, `d = s - r`. The maximal-cusp stratum of type `(r, s)` is `{ (p, q) : q' = b p', deg b = d }` (`p' | q'`; `r - 1` cusps for generic data, `(r-1)(r+d-3)/2` nodes). Fix `b`. With `Q_b(p) := int_0 p' b`, every member is `(p, Q_b(p) + v)`, `(p, v) in Poly_r x C` (`Poly_r` = monic degree `r`), and

    X_b := { (p, v) in Poly_r x C : Res_xi(p, Q_b(p) + v) != 0 },
    D_b := its complement, irreducible (image of { (p, xi) : p(xi) = 0 }, an affine bundle over C_xi).

The complement of the member curve `h` through `(p_0, v_0)` is the plane slice `{ (p_0 - u, v_0 - v) }` of `X_b` (note 24 section 1). `H_1(X_b) = Z` since `D_b` is irreducible. `Res(p, Q_b(p) + v)` is monic of degree `r` in `v`, so the fibre of `X_b -> Poly_r` over every `p` is `C` minus at most `r` points and no puncture escapes to infinity.

## 2. X_b as a linear section of the discriminant complement

Integrate by parts: `Q_b(p) = b p - int_0 p b'`. A common root `xi_0` of `p` and `Q_b(p) + v` therefore satisfies `p(xi_0) = 0` and `W(xi_0) = 0` with

    W := int_0 p b' - v,      deg W = n := r + d,      W' = p b'.

The map `(p, v) -> W` identifies `Poly_r x C` with the affine space

    L_B := { W in Poly_n (monic) : B | W' },     B := b' of degree d - 1,

i.e. polynomials with prescribed critical points `c_1, ..., c_(d-1)` (the roots of `b'`, with multiplicity). Let `H_j := { W in L_B : W(c_j) = 0 }` (hyperplanes). The discriminant restricted to `L_B` factors, up to a nonzero constant, as

    disc(W) = prod_j W(c_j) * Res(p, W),     W in L_B,

because the critical points of `W` are the `c_j` and the roots of `p`. Hence

    D_b = { Res(p, W) = 0 } = closure of (Disc cap L_B) minus (H_1 cup ... cup H_(d-1)),
    X_b = L_B minus D_b  =  (L_B minus Disc) cup (H_1 cup ... cup H_(d-1)) cap X_b,

so `pi_1(X_b) = pi_1(L_B minus Disc) / << meridians of H_1, ..., H_(d-1) >>`. `L_B minus Disc` is the space of monic degree-`n` polynomials with the prescribed critical points and simple roots; the `H_j` are exactly the "extra discriminant lines" of C/88 section 5. For `d = 1` there is no `H_j`, `L_B = Poly_(r+1)`, and `X_b` is the discriminant complement, group `B_(r+1)` (note 14).

Local check that filling `H_j` is consistent. Near a generic point of `{ p(c_j) = 0 }` write `p(c_j) = eps`; then `W(xi) = const + B'(c_j) [ eps (xi - c_j)^2 / 2 + p'(c_j) (xi - c_j)^3 / 3 ] - v`, a cubic without linear term. In the `(eps, v)`-plane the discriminant is `W(c_j) * (W(c_j) + const * eps^3)`: the line `H_j` and the branch `D_b` meet with contact order 3. The local group is the `(2,6)` torus-link group `< x, y | (xy)^3 = (yx)^3 >`; killing the `H_j`-meridian `y` leaves no relation, in agreement with the fact that `X_b -> Poly_r` is locally trivial over `{ p(c_j) = 0 }` (the `r` punctures stay distinct there).

Local check at `Delta_r` (C/88 equation (2)). For `p = ((xi - t_0)^2 - eps^2) h(xi)`, `Q_b(t_+) - Q_b(t_-) = - int_(t_-)^(t_+) p b' dxi = (4/3) h(t_0) b'(t_0) eps^3 + O(eps^5)`; at `b'(t_0) = 0` the leading term is `(2/15) h(t_0) b'''(t_0) eps^5` (for `h` constant). So generic `Delta_r` meridians give braid relations and the locus where a double root of `p` sits at a root of `b'` is a codimension-2 caustic/Maxwell interaction.

Dependence on `b`. `b -> b + mu` changes `q` by `mu p`, a target shear `(u, v) -> (u, v + mu u)`; on `X_b` it is `(p, v) -> (p, v - mu p(0))`. `b -> lambda b` scales `v`. Affine reparametrization `xi -> alpha xi + beta` acts on `Poly_r` after renormalization. Hence `X_b` depends, up to isomorphism compatible with the slice structure, only on the affine equivalence class of the root multiset of `b'`. Consequences: for `d = 2` there is exactly one universal space `X_(r,2)`; for `d = 3` there are two (`b'` with two distinct roots, and `b' = (xi - c)^2`); for `d >= 4` the moduli space has dimension `d - 3` plus the degenerate root patterns.

## 3. Lemma S: every member's complement group surjects onto pi_1(X_b)

**Lemma S.** For every `(p_0, v_0) in X_b`-stratum data (every `p_0 in Poly_r`, every `v_0`), with `h` the member curve, the inclusion of the plane slice induces a surjection

    pi_1(A^2 minus h)  ->>  pi_1(X_b).

Proof. Let `pi : X_b -> Poly_r` be the projection and `Bif subset Poly_r` the bifurcation hypersurface (`p` with a multiple root, or with two distinct roots of equal `Q_b(p)`-value). Over `Poly_r minus Bif`, `pi` is a locally trivial fibration with fibre `F = C minus r points`: the `r` punctures `v = -Q_b(p)(xi_i)` are the roots of a polynomial monic in `v` (section 1), so they stay distinct and finite, and Ehresmann applies to the compactified family. Since `Poly_r = C^r` is simply connected, `pi_1(Poly_r minus Bif)` is normally generated by meridians of the components of `Bif`. Put `X' := X_b minus pi^-1(Bif)`. The fibration exact sequence gives `pi_1(F) -> pi_1(X') -> pi_1(Poly_r minus Bif) -> 1` with normal image `N_F` of `pi_1(F)`. Removing the hypersurface `pi^-1(Bif) cap X_b` from `X_b` gives `pi_1(X_b) = pi_1(X') / << meridians of the components of pi^-1(Bif) cap X_b >>`, and each such meridian maps to a meridian of `Bif`. Hence in `pi_1(X_b)` the image of `pi_1(X')/N_F = pi_1(Poly_r minus Bif)` is killed, so `pi_1(X_b)` is the image of `pi_1(F)` for any fibre `F` over `Poly_r minus Bif`. Now the slice plane `{ (p_0 - u, v_0 - v) }` contains the whole fibre `pi^-1(p_0 - u)` for every `u`, and for generic `u` the point `p_0 - u` lies outside `Bif`: `p_0 - u` is squarefree for all but `r - 1` values of `u`, and if two distinct roots of `p_0 - u` had equal `q_0`-value for every `u` the map `xi -> (p_0(xi), q_0(xi))` would be non-birational onto its image, which the squarefree check of the implicit equation excludes (for a non-birational member the same argument applies to the reduced image curve with the induced parametrization). So `pi_1(F) -> pi_1(X_b)` factors through `pi_1(A^2 minus h)`, which is therefore surjective. QED.

**Corollary.** If one member with this `b` (up to the affine equivalence of section 2) has abelian complement, then `pi_1(X_b)` is a cyclic quotient of `Z` with `H_1 = Z`, so `pi_1(X_b) = Z`.

Consistency checks. (i) `d = 1`, member `(t^(n-1), t^n)` (C/88 section 3): its group `< a, b | a^(n-1) = b^n >` surjects onto `B_n = < a, b | a^(n-1) = b^n, [a b^-1, b^i a b^-1 b^-i] (2 <= i <= n/2) >` (Artin's two-generator presentation, `a = delta sigma_1`, `b = delta`), as Lemma S requires; `n = 3` is the trefoil group `= B_3`. (ii) `(t^3, t^5)` in `X_(3,2)`: the surjection onto `Z` is the abelianization, no constraint. (iii) The canonical quartic and every ordinary graph dual: group `B_n` (C/14-20, C/84), equality.

## 4. Certified values of pi_1(X_b)

Lemma S applied to the certified computations of note 06 (`cusp_curve.sage`, admissibility = implicit equation of degree `s`, squarefree, affine Tjurina length `delta + c`, which forces exactly `c` ordinary cusps and otherwise nodes) and to the new run below. `bprime_roots.sage` recovers `b = q'/p'` from `curve_*.txt` and shows that every `d >= 2` sample has `b'` with distinct roots (generic root pattern).

| `(r, s)`, `d` | universal space | samples with certified group `Z` | conclusion |
|---|---|---|---|
| `(3,5)`, 2 | unique `X_(3,2)` | cusp35b, k35c2s1-3 (note 06); `gen35_bt2` = C/88 section 5's `p = t^3 - 3t`, `q = (3/5)t^5 - t^3`, `b = t^2`: length 6 = 2 cusps + 2 nodes, group `Z` in 2 s (`run_gen35_bt2.log`) | `pi_1(X_(3,2)) = Z` |
| `(5,7)`, 2 | unique `X_(5,2)` | k57c4s1, k57c4s2 | `pi_1(X_(5,2)) = Z` |
| `(4,7)`, 3 | generic `X_(4,3)` (two distinct roots of `b'`) | k47c3s1 (`b' ~ xi(xi-1)`), k47c3s2 | `pi_1(X_(4,3)^gen) = Z` |
| `(5,8)`, 3 | generic `X_(5,3)` | k58c4s1 (`b' ~ xi^2 - 1/2`) | `pi_1(X_(5,3)^gen) = Z` |
| `(3,7)`, 4 | one-parameter family | k37c2s1, k37c2s2 (two moduli values) | `Z` at those two `b` |
| `(3,8)`, 5 | two-parameter family | k38c2s1 | `Z` at that `b` |
| `(3,4)`, `(4,5)`, `(5,6)`, `(6,7)`, 1 | discriminant complement | nonabelian samples (note 06) | `B_(r+1)` (note 14 / C/84 for ordinary members) |

Beyond samples: for `d >= 2r - 2` Nori's inequality `4(r-1) < r + s - 1` holds for every member with `r - 1` ordinary cusps and nodes, so the generic member is abelian by the finite-cost extension recorded in note 06 section 2 / C/02, and Lemma S gives `pi_1(X_b) = Z` for every `b` of degree `d >= 2r - 2`.

Note 26 section 6 removes the moduli caveat: the stratum-wide space `X^(r,d)` over all monic `b` is again a hypersurface complement in an affine space, so one abelian member per `(r, d)` gives `pi_1(X^(r,d)) = Z` and every `X_b` is `Z`. New runs (`maxcusp_curve.sage`, `run_maxcusp_queue.sh`, logs `run_mc_*.log`): `mc49_gen` (4,9), `d = 5`, ordinary, off `Sigma`, group `Z`; `mc59_gen` (5,9), `d = 4`, ordinary, off `Sigma`, `Z`; `mc47_bcube` (4,7) with `b = xi^3` and a cusp at the double root of `b'` (non-ordinary, Tjurina 13), `Z`, so also the degenerate-pattern `X_(xi^3)` is `Z`. Certified so far: `pi_1(X^(r,d)) = Z` for `(r,d) = (3,2), (3,4), (3,5), (4,3), (4,5), (5,2), (5,3), (5,4)`; open cells with `2 <= d <= 2r - 3` not yet sampled: `(6,5)`, `(6,7)`, `(7,2)`, `(7,3)`, ... (queued: `(7,2)`, `(5,6)`, `(6,5)`).

## 5. What remains open, precisely

1. **Generic-member identification** (note 24 section 2, the note-14 slice argument): for `(p_0, v_0)` in a Zariski-open subset of the stratum, `pi_1(A^2 minus h) = pi_1(X_b)`. Lemma S is the easy inclusion; the identification needs the normality of the image of the `u`-line group in `pi_1(Poly_r minus Bif)` and the meridian-generation of that image, both AUTHOR. Only with it does `pi_1(X_b) = Z` become "the generic maximal-cusp curve of this type has abelian complement"; without it, the certified samples remain samples and `pi_1(X_b) = Z` is a statement about the universal space alone.
2. **Degenerate members.** Every member surjects onto `pi_1(X_b)`, so degenerate members can only have larger groups: `(t^3, t^5)` in `X_(3,2)`, `(t^(n-1), t^n)` in the `d = 1` space. The degenerate members of a stratum with `pi_1(X_b) = Z` are the non-generic `(p, v)`: double roots of `p` at roots of `b'` (section 2), coincidences of cusps with nodes, non-birational members. Their groups are not controlled by this note; the link-type ones are covered by the reviewed common-power adapter, the rest need the degeneration lane (PLAN item 3) or a separate exclusion.
3. **Direct proof of `pi_1(X_b) = Z` for `2 <= d <= 2r - 3`.** For `d = 2` (take `c_1 = 0`) the map `W -> W(0)` makes `X_b minus H_1` a `C^*`-bundle with fibre `F = { W monic of degree n : W(0) = 1, W'(0) = 0, disc(W) != 0 }`, and reversal `W -> x^n W(1/x)` identifies `X_b minus H_1` with `Omega minus F_0`, where `Omega` is the space of centred squarefree monic polynomials of degree `n` (`pi_1(Omega) = B_n`) and `F_0 = { V(0) = 0 }`. Thus `X_b` and `Omega` are two fillings of the same space by a smooth divisor over `0` respectively `infinity` of the `C^*`-base, and `pi_1(X_b)` and `B_n` are two coinvariant quotients of `pi_1(F)` under two lifts of the monodromy. This is a lead for a direct computation (the difference between the two meridian classes is one explicit element of `pi_1(F)`), not a proof.

## 6. Scoped replacement for A'

**Conjecture A'' (universal-space form).** Let `S` be a stratum of the space of primitive polynomial curves of coprime type `(r, s)`, `1 < r < s`, in the fixed degree-reduced frame, defined by the root-sharing pattern of `(p', q')` and the prescribed ordinary singularities (the cusp cells `(r, s, c)` of note 06 and the maximal-cusp spaces `X_b` of this note; tacnode, triple-point and higher cells of note 22 section 3 have analogous universal spaces). Then the universal group `pi_1(X_S)` is nonabelian only for the graph-dual cell `s = r + 1`, `c = r - 1` (`d = 1`), where it is `B_(r+1)`.

Together with the generic-member identification (section 5.1) this is exactly C/88 section 6's ordinary fixed-frame conjecture for generic members, and it says nothing about degenerate members. Its status: proved for `d = 1` (note 14, C/84 for ordinary members); certified by Lemma S for the maximal-cusp cells of section 4; a theorem for `d >= 2r - 2` by Nori's inequality; open for the remaining maximal-cusp cells and all other cells, where it is a computation of one group per cell rather than per curve. Non-claims: no statement about `m' > 1` (C/88 section 2 shows the frame dependence), about reducible divisors, about polynomial target automorphisms, or about any degenerate member. A degenerate member of a `Z`-cell can have a nonabelian group and must be treated by the degeneration lane or the link adapters; the reduction of note 23 does not follow from A''.

What A'' buys the primary route if proved with 5.1: every irreducible primitive Keller nonproper component that is generic in its stratum and not a graph dual has abelian complement and is excluded by the reviewed abelian-complement theorem, so the hard geometry of irreducible components is the graph-dual cell (Codex's C/84-85) plus the degenerate members of all cells. The degenerate members are a closed subset of positive codimension in each stratum, but no dimension count excludes them: `(t^3, t^5)` is such a member.

## 7. Union calculations for the product/peripheral adapters (C/87, C/93)

C/93 needs translates of one ordinary graph dual with only transverse mutual nodes at smooth points. `vtrans_sing.sage` checks the affine Tjurina scheme of `D_34 cup (D_34 + c e_v)` for the canonical `(3,4)` dual `p = t^3 - 3t`, `q = t^4 + 4t^3 - 2t^2 - 12t`: for `c = 1, 5, 7` the total length is 18 = 4 cusps (2 each) + 2 self-nodes + 8 mutual nodes (the C/86 count `n(n-2) + deg(g - f) = 8`), with squarefree mutual `u`-resultant; for `c = 3` the length is 19 because the translate's node lies on the first curve (an ordinary triple point of length 4 replaces a node plus two mutual nodes). So `c = 3` is outside C/93's hypothesis and `c = 5` is inside it.

Certified groups (`union_curves.sage`, `run_dual34_vtranslate.log`, `G_dual34_vtranslate_full.g`): `dual34_vtranslate` (`c = 5`): `H_1 = Z^2`, simplified presentation 6 generators, 14 relators. `two_dual45` (two different `(4,5)` graph duals through `O`, `G_two_dual45_full.g`, 8 meridian generators, 31 relators): `H_1 = Z^2`. Fingerprints against `B_4 x B_4` (`fp_models.log`: per index `[1, 3, 6, 15, 8, 61]` up to 6) and `B_5 x B_5` are in `fp_dual34_vtranslate.log` and `fp_two45.log` (appended below when finished). A matching fingerprint is evidence about the abstract (unmarked) group only. C/96 with review C/99 has since refuted the *marked* vertical product for two translates of the canonical quartic: two actual component meridians have noncommuting images under the total root map. So these unions are data for the unmarked group and for the mixed-braid kernel Codex now attacks, not for a marked product.
