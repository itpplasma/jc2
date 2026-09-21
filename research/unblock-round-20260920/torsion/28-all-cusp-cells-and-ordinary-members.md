# Every cusp cell except the graph duals has universal group Z, and every ordinary member of a coprime cusp cell has the universal group: Z, or B_(r+1) for graph duals

Author: coordinator (Fable 5.1), 21 September 2026. Status: AUTHOR proofs built on notes 25-27 (Lemma S, Lemma L, the two Zariski-van Kampen presentations, Hattori); exact checks `sage/uniform_cell_witness.sage` (368 cells, no failure) and `sage/cell_slice_certificate.sage`. Not Luna-reviewed. Consumer: C/88 section 6's ordinary fixed-frame conjecture (proved here at author scope for ordinary members), PLAN "X_b / strata" red box, the E6/degeneration lane (what remains is non-ordinary members).

## 1. Uniform witness for all cusp cells

Cell `(r, s, c)`: `w in Poly_c`, `a in Poly_(r-1-c)`, `b in Poly_e` monic with `e = s - 1 - c`, `p' = w a`, `q' = w b`, universal space `Y^(r,s,c)` (note 26 section 6). Exclude the graph duals `(c, s) = (r-1, r+1)`, i.e. assume `e >= 2`.

Take `w = xi^c`, `a = r xi^(r-1-c)`, so `p = xi^r - 1` with roots `omega^j`; direction `m = xi^k` and `b_0 = xi^e + gamma xi^(k')`. Along `b_0 + t m` the punctures are the lines `v_j(t) = A_j + t B_j` with

    B_j = -omega^(j alpha)/alpha,  alpha = c + k + 1;
    A_j = -omega^(j s)/s - gamma omega^(j beta)/beta,  beta = c + k' + 1.

Sub-maximal cells (`c <= r-2`): `alpha = r - 1` (`k = r - 2 - c in [0, e-1]`), so the slopes are the distinct `omega^(-j)`. If `s = r + 1` take `gamma = 0`: the points `(omega^(-j), omega^(j(r+1))) = (omega^(-j), omega^j)` lie on the hyperbola `xy = 1`, no three collinear. If `s >= r + 2` take `beta = r + 1` (`k' = r - c <= e - 1`) and generic `gamma`: each triple determinant is affine in `gamma` with `gamma`-coefficient the hyperbola determinant, nonzero. Maximal cells (`c = r-1`, `e = d >= 2`): note 27 (`alpha = r+1`, `beta = r+2`, conic). In all cases the `r` lines are in general position, so Lemma S and Hattori give:

**Theorem 1.** `pi_1(Y^(r,s,c)) = Z` for every `r >= 2`, `s > r`, `0 <= c <= r-1` with `(c, s) != (r-1, r+1)`; for the graph-dual cells `Y = ` discriminant complement of `Poly_(r+1)` and `pi_1 = B_(r+1)`. (`c = 0` is the coprime-pair space `E(r,s)` of note 22.) `uniform_cell_witness.sage` verifies distinct slopes and all triple determinants for `r <= 9`, `s <= 15`, every `c`: 368 cells, 0 failures; `cell_slice_certificate.sage` gives independent random witnesses for the 49 coprime cells with `r <= 6`, `s <= 11`.

## 2. Ordinary members without the Sigma condition

Lemma L (note 26) was stated for the fibration of `Y` by the constant term `v` of `q` over the constant term `u` of `p`. Two refinements.

(a) Coprimality. Lemma L needs every `u`-line of the base to meet `Y`, i.e. `Bif` contains no whole `u`-line. A `u`-line inside `Bif` means two distinct roots of `p_0 - u` with equal `q_0`-values for every `u`, i.e. `xi -> (p_0, q_0)` non-birational, i.e. `(p_0, q_0) = (P(g), Q(g))` with `deg g >= 2`, impossible when `gcd(r, s) = 1`. So for coprime `(r, s)` the hypothesis holds for every member simultaneously (this was implicit in note 26; it is the only place coprimality enters).

(b) Direction. Replace the vertical fibration by the fibration of the `(u, v)`-planes by lines parallel to a direction `(alpha, beta) != (0, 1)`. Since the closure of every member meets the line at infinity only at `[0:1:0]`, such lines meet a member in exactly `s` finite points: the fibration is monic in the fibre coordinate, the base is again an affine space, and presentations (a), (b) and Lemma L hold verbatim with `F_s` in place of `F_r` and `Sigma_(alpha,beta)` := lines with fewer than the generic number of distinct singular fibres.

For a fixed member `h` with exactly `c` ordinary cusps and `delta - c` ordinary nodes (`delta = (r-1)(s-1)/2`) and a generic direction `(alpha, beta)`: no fibre line contains two singular points, none is tangent at a smooth point and contains a singular point, no line is bitangent, and the tangency points are the `s - 1 - c` simple roots of `(beta p' - alpha q')/w` (generic member of a pencil without base points is squarefree). So `h` has exactly `N = (delta - c) + c + (s - 1 - c)` distinct singular fibres, one special point each. The generic member of the cell has the same singularities and, for a generic direction, the same count. Hence `h` is off `Sigma_(alpha,beta)` and Lemma L applies:

**Theorem 2.** Let `1 < r < s` be coprime and `h` an irreducible polynomial curve of type `(r, s)` whose affine singularities are `c` ordinary cusps and otherwise ordinary nodes. Then `pi_1(A^2 minus h) = pi_1(Y^(r,s,c))`, i.e. `Z`, unless `c = r - 1` and `s = r + 1`, where it is `B_(r+1)`.

Theorem 2 with `c = 0` is the nodal theorem (Nori route, C/01-02) by an elementary argument; with `c = r-1`, `s = r+1` it is the ordinary graph-dual `B_(r+1)` statement of C/84 for every ordinary member; and for all other `(r, s, c)` it proves the ordinary fixed-frame conjecture retained in C/88 section 6: an ordinary irreducible primitive polynomial curve with nonabelian complement is a graph dual. Every non-graph-dual ordinary member is excluded as a complete Keller nonproper divisor by the reviewed abelian-complement theorem.

Consistency: all `Z` entries of note 06 and 25 and the `B_(r+1)` fingerprints of the ordinary graph duals; `(t^3, t^5)`, `(t^(n-1), t^n)` and the `E_6` degeneration of note 22 section 7 are non-ordinary and outside the theorem.

## 3. What remains: non-ordinary members, and the fixed-p principle

The theorem leaves exactly the members with a non-ordinary singularity (`A_k`, `k >= 3`; `D_4`; `E_6`; `A_4`; ...) or a coincidence of singular points. For these the same machinery applies stratum by stratum, because for a FIXED `p` every singularity stratum is affine-linear in `q`: a node or tacnode at the fibre pair `(xi_1, xi_2)` with `p(xi_1) = p(xi_2)` is `q(xi_1) = q(xi_2)` (plus `q'(xi_2) p'(xi_1) = q'(xi_1) p'(xi_2)`), a triple point `q(xi_1) = q(xi_2) = q(xi_3)`, a cusp `q'(xi_0) = 0` at a root of `p'`, `A_(2k)` and `E_6` are vanishing conditions on jets of `q` at `xi_0` determined by `p`; the open genericity conditions do not matter for the universal space. All are invariant under `u`, so `Y_L := { (q, u, v) : q in L, Res(p - u, q - v) != 0 }` is an open subset of an affine space, monic in `v`, and Lemma S with a `q`-direction line slice `q_0 + t m`, `m in L_0`, gives `r` lines `v = q_0(xi_j) + t m(xi_j)` at the roots `xi_j` of `p - u_0` (`u_0` chosen so that the prescribed fibre pairs are not among the roots). `pi_1(Y_L) = Z` as soon as some `m in L_0` has distinct values at the roots and the points `(m(xi_j), q_0(xi_j))` are not collinear for some `q_0 in L`; the graph-dual family shows the failure mode (all points collinear: `r` concurrent lines, `Z x F_(r-1)`). Since `dim L_0 >= s - (number of conditions)`, general position is available whenever the stratum is not tiny, and a Lemma L / generic-direction argument then identifies the members with the prescribed singularities and no further degeneration. Concrete targets, in this order: tacnode `A_3` and triple point `D_4` strata (note 22 section 6 samples are `Z`), `A_4`, `E_6` on `(4,5)` (the degeneration Codex studies; its `q' = xi p'` member lies in the two-dimensional graph-dual `L`, where general position fails and the group is `B_5`), and cusp + node coincidences. An exact certificate script for these strata is the next file.

## 4. Files

`sage/uniform_cell_witness.sage` (grid check of section 1), `sage/cell_slice_certificate.sage` and `cell_slice_certificates.log` (random certificates), notes 25-27 for Lemma S, Lemma L, the presentations and `X^(r,d)`.
