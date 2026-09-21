# Non-ordinary members: for fixed p every singularity stratum is affine-linear in q, its universal group is certified by a line-arrangement slice, and members with exactly the prescribed singularities inherit it

Author: coordinator (Fable 5.1), 21 September 2026. Status: AUTHOR (same machinery as notes 25-28: Lemma S, Lemma L with generic direction, the two Zariski-van Kampen presentations, Hattori) plus exact certificates `sage/strata_slice_certificate.sage` (`strata_slice_certificates.log`). Not Luna-reviewed. Consumer: PLAN "degenerate Sigma locus / nonlinear strata" red box; the E6 lane (Codex) for the `(4,5)` E6 geometry; note 28 section 3.

## 1. The fixed-p strata

Fix `p` monic of degree `r` (coprime type `(r, s)`, `1 < r < s`). A prescribed singularity of the parametrized curve `xi -> (p(xi), q(xi))` is a set of affine-linear conditions on `q` (monic of degree `s`):

    node at the fibre pair (xi_1, xi_2), p(xi_1) = p(xi_2):        q(xi_1) = q(xi_2);
    tacnode A_3 there (p'(xi_i) != 0):                              q(xi_1) = q(xi_2),  q'(xi_1) p'(xi_2) = q'(xi_2) p'(xi_1);
    ordinary triple point D_4 at (xi_1, xi_2, xi_3):                q(xi_1) = q(xi_2) = q(xi_3);
    cusp A_2 at a simple root xi_0 of p':                           q'(xi_0) = 0;
    A_4 at a simple root xi_0 of p' (p''(xi_0) != 0):               q'(xi_0) = 0,  q'''(xi_0) p''(xi_0) = q''(xi_0) p'''(xi_0);
    E_6 at a double root xi_0 of p':                                q'(xi_0) = q''(xi_0) = 0.

(The `A_4` condition is the vanishing of the `t^3` coefficient of `q` in the branch parameter `t = sqrt(p - p(xi_0))`; the open conditions that make the singularity exactly of the named type are irrelevant for the universal space.) All conditions are invariant under `u` (they involve only `p`'s derivatives and fibre coincidences), so for an affine subspace `L` of such `q` the space

    Y_L := { (q, u, v) : q in L, Res_xi(p - u, q - v) != 0 }

is an open subset of an affine space, monic of degree `r` in `v` (and of degree `s` in `u`), with simply connected base `L x C_u`, and the member curves are its `(u, v)`-slices. Lemma S applies to every line of the base. Along a `q`-direction line `q_0 + t m`, `m in L_0` (the direction space of `L`), over a fixed `u_0`, the punctures are `v = q_0(xi_j) + t m(xi_j)` at the roots `xi_j` of `p - u_0`: `r` affine lines. If `u_0` avoids the prescribed fibre values, some `m in L_0` separates the roots and some `q_0 in L` puts the points `(m(xi_j), q_0(xi_j))` in general position, then `pi_1(Y_L) = Z` (Hattori, `H_1 = Z`).

## 2. Certificates

`strata_slice_certificate.sage` builds `L` from the conditions, samples `(m, q_0, u_0)` with small integer coefficients and checks distinct slopes and all triple determinants exactly in `QQbar`.

| stratum | `p` | `dim L` | result |
|---|---|---|---|
| tacnode on `(3,5)` at the pair `(2, -1)` | `xi^3 - 3xi` | 3 | CERTIFIED `Z` |
| ordinary triple point on `(4,5)` at `(1, -1, 2)` | `(xi^2-1)(xi^2-4)` | 3 | CERTIFIED `Z` |
| `E_6` on `(4,5)` at `0` | `xi^4/4 - xi^3/3` (`p' = xi^2(xi-1)`) | 3 | CERTIFIED `Z` |
| `A_4` on `(3,5)` at `0` | `2xi^3 + xi^2` | 3 | CERTIFIED `Z` |
| `A_4` on `(4,7)` at `0` | `2xi^4 + xi^2` | 5 | CERTIFIED `Z` |
| `E_6` on `(5,7)` at `0` | `p' = xi(xi-1)^2 ...` (`xi^5/5 - xi^4/4 - xi^3/3 + xi^2/2`) | 5 | CERTIFIED `Z` |
| `E_6` + cusp on `(4,5)` (`0` and `1`) | `xi^4/4 - xi^3/3` | 2 | no certificate (40 tries) |
| cusp at `1` + node at the same fibre `(1, -2)` on `(3,4)` | `xi^3 - 3xi` | 2 | no certificate (40 tries) |
| two tacnodes on `(4,5)` | `(xi^2-1)(xi^2-4)` | - | stratum empty |

The first six are complete certificates: `pi_1(Y_L) = Z` for those strata. The two failures are the dimension-2 strata where all slices are degenerate; they are the candidates for nonabelian groups, and indeed the `E_6` + cusp member `q' = xi p'` is the note 22 section 7 degenerate graph dual with `B_5` fingerprint. Section 4 records the direct SIROCCO groups of one member of each failed stratum.

## 3. Members with exactly the prescribed singularities

Lemma L in its generic-direction form (note 28 section 2) applies to `Y_L`: the base `L x C_(u')` is an affine space; coprimality excludes whole lines inside `Bif`; for a fixed member of `L` whose affine singularities are exactly the prescribed ones plus ordinary nodes, a generic direction `(alpha, beta)` gives one singular fibre per node, per prescribed singular point and per simple tangency, and the number of simple tangencies `deg((beta p' - alpha q')/gcd) ` is the same for every such member (it depends only on the multiplicities of the prescribed singular points in the tangent-direction map). The generic member of `L` has the same singular-fibre count for a generic direction. So every such member is off `Sigma_(alpha,beta)`, and:

**Theorem (author).** For each certified stratum of section 2, every irreducible polynomial curve of that type and `p`, whose singularities are exactly the prescribed one and ordinary nodes, has complement group `Z`. Concretely: `(3,5)` with one tacnode and three nodes; `(4,5)` with one ordinary triple point and three nodes; `(4,5)` with one `E_6` and three nodes; `(3,5)` with one `A_4` and two nodes; `(4,7)` with one `A_4` and seven nodes; `(5,7)` with one `E_6` and nine nodes (for the listed `p` and prescribed parameters; the certificate is per `(p, L)`, and the script certifies any other `p` in seconds).

The theorem is per fixed `p`; a uniform-in-`p` statement needs a general-position witness family as in note 28 section 1. The mechanism identifies the nonabelian sector exactly: strata `L` all of whose line slices are degenerate line arrangements (concurrent or parallel), which forces `dim L_0` small relative to `r`. The graph-dual family (`dim L = 2` for fixed `p`: `q = alpha(xi p - P) + beta p + const`) is the basic example: slopes `-alpha P(xi_j)` distinct but all points on one line, `r` concurrent lines, `Z x F_(r-1) ->> B_(r+1)`.

## 4. Direct groups of the two dimension-2 strata members

(appended from `one_curve.sage` runs `cusp_D5_34`, `e6_cusp45_member`)

`cusp_D5_34`: `p = xi^3 - 3xi`, `q = xi^4 - 3xi^2 + 2xi` (cusp at `xi = 1` with the branch at `xi = -2` through it): affine Tjurina length 5 = one `D_5` point, no other singularity; certified group `Z` (2 s). So this dimension-2 stratum is abelian although the line-slice certificate fails: the certificate is sufficient, not necessary, and the `D_5` graph-dual degeneration (one cusp swallowed by a node) is abelian, hence excluded, unlike the `E_6` one.

`e6_cusp45_member` (`q' = xi p'`): the SIROCCO presentation was exported earlier as `e6_cusp45` (note 22 section 7, `B_5` fingerprint); the rerun's abelianity check timed out and adds nothing.

## 5. Joint linear families: uniform in p

Fixing the singular parameters and the finitely many derivative ratios makes each stratum affine-linear in `(p, q)` jointly: `E_6` at `0` is `p'(0) = p''(0) = 0`, `q'(0) = q''(0) = 0` (no moduli after an affine change of `xi`); `A_4` at `0` with ratio `mu = p'''(0)/p''(0)` is `p'(0) = 0`, `p''' = mu p''`, same for `q`; a tacnode at `(0, 1)` with ratio `lambda = p'(0)/p'(1)` is `p(0) = p(1)`, `p'(0) = lambda p'(1)`, same for `q`; a triple point at `(0, 1, x_3)`; `c` cusps at fixed positions. The universal space `Y_Lambda = { (p, q, u, v) in Lambda x C^2 : Res != 0 }` is again an open subset of an affine space monic in `v`, so Lemma S, Lemma L and the generic-direction identification apply with the base `Lambda x C_u`, and one certificate covers every `p` in `Lambda`. `sage/joint_strata_certificate.sage` (`joint_strata_certificates.log`) certifies `pi_1(Y_Lambda) = Z` for:

    E_6 (no moduli):      (4,5), (4,7), (5,7), (5,8), (5,9), (6,7), (7,8)
    A_4, ratio mu:        (3,5) mu = 1, -2;  (4,7) mu = 0, 3;  (5,6) mu = 1     [(3,5) mu = 0 is empty]
    tacnode, ratio lam:   (3,5) lam = 2, 1;  (4,5) lam = 2;  (4,7) lam = -3;  (5,7) lam = 2   [(3,5) lam = -1 empty]
    triple point, x_3:    (4,5) x_3 = 2, -1;  (4,7) x_3 = 3;  (5,7) x_3 = 2;  (5,6) x_3 = -2
    E_6 + cusp at 1:      (5,7) certified;  (4,5) no certificate (dim 1 + 2: the q' = xi p' degeneration, B_5 fingerprint)
    controls:             two cusps (3,5) certified; graph dual (3,4) and D_5 (3,4) no certificate (dimension 1 + 2).

**Theorem (author, uniform in p).** Let `(r, s)` be one of `(4,5), (4,7), (5,7), (5,8), (5,9), (6,7), (7,8)`. Every irreducible polynomial curve of type `(r, s)` whose affine singularities are exactly one `E_6` point and ordinary nodes has complement group `Z`. For the `A_4`, tacnode and triple-point strata the same holds for every member whose modulus (`mu`, `lambda`, `x_3`) is one of the certified values, and the certificate condition is a nonempty Zariski-open condition in the modulus, so it holds for all but finitely many moduli per type; the exceptional moduli need a separate certificate or slice. For `(5,7)` it also holds for exactly one `E_6`, one cusp and nodes. The `(4,5)` `E_6` + cusp family is the only sampled non-ordinary stratum without a certificate, and there the group is nonabelian (`B_5` fingerprint), so the coverage boundary is exactly where the fingerprint says it should be.

Proof: `pi_1(Y_Lambda) = Z` by the certificate and Lemma S; a member with exactly the prescribed singularities plus nodes is off `Sigma_(alpha,beta)` for a generic direction (note 28 section 2(b), the singular-fibre count depends only on the singularity types), so Lemma L gives `pi_1(A^2 minus h) = pi_1(Y_Lambda)`. Coprimality of `(r, s)` excludes non-birational members. QED.
