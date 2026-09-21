# The maximal-cusp universal group is Z for every d >= 2: a line-arrangement slice of X^(r,d)

Author: coordinator (Fable 5.1), 21 September 2026. Status: AUTHOR proof; the only imports are Lemma S (note 25, standard Zariski-van Kampen fibre surjectivity) and Hattori's theorem on complements of affine hyperplanes in general position. Exact check `sage/line_slice_check.sage`. Not Luna-reviewed. Consumer: note 26 theorem (generic-member identification), PLAN "remaining low-d universal groups" red box, the irreducible cusp sector of the primary route.

## 1. Theorem

For every `r >= 2` and every `d >= 2`, the stratum-wide maximal-cusp space of note 26 section 6,

    X^(r,d) = { (b, p, v) : b monic of degree d, p monic of degree r, Res_xi(p, Q_b(p) + v) != 0 },   Q_b(p) = int_0 p' b,

has `pi_1(X^(r,d)) = Z`. For `d = 1` the same slice degenerates and gives no conclusion (the group is `B_(r+1)`).

**Corollary (with note 26).** Every maximal-cusp polynomial curve of type `(r, r+d)`, `d >= 2`, whose `u`-line is off `Sigma^(r,d)` (distinct critical values of `p_0`, `(r-1)(r+d-3)/2` nodes at distinct `u`-coordinates disjoint from the critical values) has complement group `Z`. If it is coprime and primitive it is excluded as a complete Keller nonproper divisor by the reviewed abelian-complement theorem. This closes the "remaining low-d universal groups" item of the maximal-cusp programme; what remains in this stratum are the members on `Sigma` (degenerate members), which can have larger groups (`(t^3, t^5)`).

## 2. The slice

Fix `p_0 = xi^r - 1`, roots `xi_j = omega^j`, `omega = exp(2 pi i / r)`, `j = 0, ..., r-1`. Fix `b_0 = xi^d + c xi^2` with `c = 0` if `d = 2` and `c` outside the finite set of section 3 if `d >= 3`. Let `Z` be the line `{ (b_0 + t xi, p_0) : t in C }` in the base `Poly_d x Poly_r` (monic `b` of degree `d`, so `m = xi` is an admissible direction exactly when `d >= 2`). The slice `W_Z := { (b_0 + t xi, p_0, v) } cap X^(r,d)` is the `(t, v)`-plane minus the punctures

    v_j(t) = -Q_(b_0 + t xi)(p_0)(xi_j) = -int_0^(xi_j) r xi^(r-1) (xi^d + c xi^2 + t xi) dxi
           = -r [ omega^(jd)/(r+d) + c omega^(2j)/(r+2) ] - t r omega^j/(r+1),

because `Q_b(p)` is linear in `b` and the roots `xi_j` of the fixed `p_0` do not move. Hence `W_Z = C^2 minus (r affine lines L_j : v = A_j + B_j t)` with

    B_j = -r omega^j/(r+1),      A_j = -r [ omega^(jd)/(r+d) + c omega^(2j)/(r+2) ].

## 3. General position

The slopes `B_j` are distinct (the `omega^j` are), so no two lines are parallel and any two meet in exactly one point. Three lines `L_j, L_k, L_l` are concurrent iff the three points `(B_j, A_j), (B_k, A_k), (B_l, A_l)` are collinear. For `d = 2` (`c = 0`) these points are `(-r omega^j/(r+1), -r omega^(2j)/(r+2))`, which lie on the irreducible conic `A = kappa B^2`, `kappa = -(r+1)^2/(r (r+2))`; three distinct points of an irreducible conic are never collinear. For `d >= 3` the collinearity determinant of a triple is affine-linear in `c` with `c`-coefficient a nonzero multiple of the `d = 2` conic determinant, so each triple excludes at most one value of `c`; take `c` outside these at most `binom(r,3)` values (`c = 3` works for `r <= 8`, `d <= 5`, `line_slice_check.sage`). So the `r` lines are in general position: pairwise transverse, no triple points, no parallels.

Control: for `d = 1` the only admissible direction is `m = 1`, `B_j = -int_0^(xi_j) p_0' = -p_0(xi_j) + p_0(0) = p_0(0)` for all `j`: all lines parallel, `W_Z = (C minus r points) x C`, `pi_1 = F_r`, consistent with `F_r ->> B_(r+1)` and with the general-position failure printed by the check.

## 4. Proof of the theorem

Hattori (1975; Zariski for lines): the complement in `C^2` of `r` affine lines in general position has `pi_1 = Z^r`. Lemma S (note 25 section 3) applies to any line `Z` of the base not contained in `Bif` (the slice contains the whole fibre `C minus r points` over every point of `Z`, and over generic `t` the punctures are distinct because the lines are distinct), giving a surjection `pi_1(W_Z) ->> pi_1(X^(r,d))`. Hence `pi_1(X^(r,d))` is abelian, and `H_1(X^(r,d)) = Z` (irreducible `D^(r,d)`, note 26 section 6) gives `pi_1(X^(r,d)) = Z`. QED.

The corollary is note 26's theorem (Lemma L: `Gamma_ell = Gamma^(r,d)` off `Sigma^(r,d)`, presentation comparison) applied with `pi_1(X^(r,d)) = Z`. The certified samples of notes 06 and 25 (`(3,5)`, `(3,7)`, `(3,8)`, `(4,7)`, `(4,9)`, `(5,7)`, `(5,8)`, `(5,9)`, `(7,9)`) are now consistency checks of the theorem, not its evidence.

## 5. Scope and next

1. The argument uses only: the stratum is the open subset of an affine space cut out by a hypersurface monic in `v`; the base is simply connected; there is a base line along which the punctures move affinely in the parameter with distinct slopes and no concurrency. Sub-maximal cusp cells `Y^(r,s,c)` (note 26 section 6) have the same `b`-direction slices with `B_j = -int_0^(xi_j) w m`, `A_j = -int_0^(xi_j) w b_0`; the direction `m = xi` exists iff `deg b = s - 1 - c >= 2`, and the general-position witness must be chosen per cell (open: an explicit `(w, a)` for each `(r, s, c)` with `s - c >= 3`; for `s - c = 2` the cell is the graph dual with `B_(r+1)`). The coprime-pair space `E(r,s)` of note 22 (no shared roots) is the case `c = 0` and gives an elementary proof of `pi_1(E(r,s)) = Z` and of the generic nodal theorem for off-`Sigma` members.
2. Not covered: members on `Sigma` (degenerate singular fibres), non-linear strata (tacnodes, triple points), reducible divisors, `m' > 1` beyond the same universal-space description, and any source/Keller statement. The review should check Lemma S's fibre-surjectivity proof and the two presentations of note 26 section 2; the line-arrangement step is classical.

## 6. Exact certificates for the sub-maximal cusp cells

`sage/cell_slice_certificate.sage R S` searches, for every coprime cell `(r, s, c)` with `r <= R`, `s <= S`, `1 <= c <= r-1`, `s - c >= 3`, small-integer `(w, a, b_0)` and a direction `m = xi^k` such that the `b`-direction slice of `Y^(r,s,c)` is `r` affine lines in general position (distinct slopes, all `binom(r,3)` triple determinants nonzero, exact arithmetic in `QQbar`). Each hit is a complete certificate that `pi_1(Y^(r,s,c)) = Z` (Lemma S plus Hattori), independent of SIROCCO. Result (`cell_slice_certificates.log`, `R = 6`, `S = 11`): every one of the 49 non-graph-dual cells is certified, all on the first sampled `(w, a, b_0)` with `m = xi`; the six graph-dual cells `(r, r+1, r-1)` are skipped (`B_(r+1)`). Combined with note 26's theorem, every member of these cells whose singular `u`-fibres are distinct (off `Sigma^(r,s,c)`) has complement group `Z`; the note 06 SIROCCO values for these cells are consistency checks. A uniform witness for all `(r, s, c)` (as `p_0 = xi^r - 1` is for the maximal cells) is the remaining step for the cusp sector; the condition is Zariski-open and has been nonempty in every cell tried.
