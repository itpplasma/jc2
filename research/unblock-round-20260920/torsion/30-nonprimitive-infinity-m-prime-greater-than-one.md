# Nonprimitive infinity (m' > 1): Lemma L survives because the non-birational locus has codimension at least two; generic-infinity ordinary members are abelian; special-infinity strata are fixed-p linear

Author: coordinator (Fable 5.1), 21 September 2026. Status: AUTHOR (notes 25-29 machinery) plus exact certificates `sage/mprime_certificates.sage` (`mprime_certificates.log`), example computations `sage/mprime_check.sage`, `one_curve.sage` runs `mp2_46_gen`, `mp2_46_special`. Not Luna-reviewed. Consumer: the "m' > 1 / nonprimitive infinity" red head of the live frontier (Astra's graph, 21 September): the flagged failure "Lemma L breaks on the non-birational locus" is repaired here for every type relevant to Chau's frame.

## 1. Setting

Chau: a nonproper component may have Chau type `(n_1, n_2) = (m' r, m' s)` with `gcd(r, s) = 1`, `1 < r < s`, `m' >= 2`, the parametrization `xi -> (p, q)` birational (one place at infinity, nonprimitive branch). All universal spaces of notes 26-29 (`E(n_1,n_2)`, cusp cells `Y^(n_1,n_2,c)`, fixed-`p` and joint linear strata) are defined for arbitrary degree pairs, and Lemma S and Theorem 1 of note 28 (universal cusp-cell groups `Z` for non-graph-dual cells; graph duals need `n_2 = n_1 + 1`, impossible for `m' >= 2`) never used coprimality. Two things did: Lemma L (no whole `u`-line inside `Bif`) and the singular-fibre count of the ordinary-member theorem (it assumed `delta_aff = (r-1)(s-1)/2`, which for `m' > 1` depends on the branch at infinity).

## 2. The non-birational locus has codimension at least two

A `u`-line lies inside `Bif` iff for all but finitely many `u` two distinct roots of `p_0 - u` have equal `q_0`-value, iff `xi -> (p_0, q_0)` is non-birational, iff `(p_0, q_0) = (P(g), Q(g))` with `deg g = k >= 2`, `k | gcd(n_1, n_2)`. In the base `Poly_(n_1) x Poly_(n_2)` (dimension `n_1 + n_2`) the locus `NB_k` is the image of `(g, P, Q)` with `g` monic, `g(0) = 0`, `P`, `Q` monic of degrees `n_i/k`, a generically finite map, so

    dim NB_k = (k - 1) + (n_1 + n_2)/k,      codim NB_k = (n_1 + n_2)(1 - 1/k) - k + 1 >= (n_1 + n_2)/2 - 1.

`NB` is invariant under the `u`- and `v`-translations (`(P(g) - u, Q(g) - v) = ((P - u)(g), (Q - v)(g))`), so its image `Bad` in the `u`-quotient `B'` has the same codimension. For `n_1 + n_2 >= 6`, i.e. for every Chau type with `m' >= 2` (`n_1 + n_2 >= 2(2+3) = 10`, codimension `>= 4`), `codim_(B') Bad >= 2`.

For a cusp cell `Y^(n_1,n_2,c)` the same count with the shared-root constraint gives `codim >= (n_1 + n_2 - c - 3)/2 >= (n_2 - 2)/2 >= 2` for `n_2 >= 6` (worst case `k = 2`, using `c <= n_1 - 1`); for `k >= 3` the bound is larger. For the linear strata `Y_Lambda` the count is done per stratum by the same parametrization (the certificate script can print it).

**Lemma L for `m' > 1`.** In the proof of Lemma L (note 26 section 3) replace `B'` by `B'' := B' minus Bad`. `rho : Y -> B''` is surjective, locally trivial off `Sigma`, its vertical divisors map meridians to meridians, and `pi_1(B'') = pi_1(B') = 1` because `Bad` has complex codimension at least two. Hence `Gamma_ell = Gamma` off `Sigma` exactly as before. The generic-direction form (note 28 section 2(b)) is unchanged. Nothing else in notes 26-29 used coprimality.

**Correction after C/121 (REPAIR).** The codimension count above is correct for the universal cusp cells (C/121 confirms it with the closure convention made explicit, and C/145-146 close the ordinary generic-infinity m' > 1 case on that basis). It does NOT transfer to fixed-p or other fixed-linear strata: a fixed-p slice can meet the non-birational locus in a divisor, and deleting a divisor changes the base fundamental group, so Lemma L cannot be applied there without a separate check. Consequently the special-infinity identification claimed in section 3 (ii) for fixed-p strata is withdrawn as stated; it holds only for strata in which the non-birational locus has codimension at least two in the u-quotient, to be verified per stratum, or after replacing the fixed-p family by a joint family with that property. The certificates of section 4 for the universal groups of the special-infinity strata (Lemma S) are unaffected.

## 3. The infinity structure and the singular-fibre count

For `(n_1, n_2) = (m'r, m's)` the closure of a member meets the line at infinity only at `[0:1:0]` (top form of the implicit equation is `c u^(n_2)`), with a unibranch point whose Puiseux data beyond the first pair `(n_1, n_2)` are NOT fixed by the degrees. Hence `delta_inf` varies, and `delta_aff = (n_2 - 1)(n_2 - 2)/2 - delta_inf` varies with it. Example, type `(4,6)`: after the translation making `p` free of `xi^3`, the coefficient `a_5` of `xi^5` in `q` decides: `a_5 != 0` gives the characteristic exponent `7/2` at infinity, `delta_inf = 3`, `delta_aff = 7`; `a_5 = 0` gives exponent `9/2`, `delta_inf = 4`, `delta_aff = 6`; and so on.

Consequences. (i) The generic member of `E(n_1,n_2)` (and of every cusp cell) has the minimal `delta_inf`; a member with special infinity has fewer affine singularities, hence fewer singular fibres in every direction, hence lies on `Sigma` of that cell. The ordinary-member theorem therefore extends verbatim to members with generic infinity: **every birational curve of type `(m'r, m's)` with generic infinity structure, `c` ordinary cusps and otherwise ordinary nodes has complement group `Z`** (no graph duals exist for `m' >= 2`). (ii) Members with special infinity live on the strata cut out by the vanishing of the corresponding Puiseux coefficients; for fixed `p` these are linear conditions on `q` (the coefficients are linear in `q`), so they are fixed-`p` linear strata in the sense of note 29 and the same certificates and identification apply, per stratum. After the normalizing translation the first such condition is a fixed coefficient of `q`, so the joint `(p, q)`-linear form is available too.

## 4. Certificates and examples

`mprime_certificates.sage` (joint-linear certificates, exact `QQbar`):

    E(4,6), E(6,9), E(4,10), E(6,8): CERTIFIED Z  (generic infinity, no cusps)
    (4,6) special infinity a_5 = 0 (with p'''(0) = 0):  CERTIFIED Z
    (6,9) special infinity a_8 = 0 (with p^(5)(0) = 0): CERTIFIED Z
    (4,6) two cusps, (4,6) three cusps (maximal, d = 2): CERTIFIED Z

Examples (`one_curve.sage`): `mp2_46_gen`, `p = xi^4 - xi`, `q = xi^6 + xi^5`: seven ordinary nodes (`delta_aff = 7`, generic infinity), three distinct critical values and seven distinct node `u`-values, all distinct, so off `Sigma`; certified group `Z`, in agreement with Lemma L. `mp2_46_special`, `q = xi^6 + xi^3`: group `Z`, Tjurina length 7 with `delta_aff = 6`, a symmetric member (`xi -> omega xi`) of the special-infinity stratum with one non-ordinary affine point, so a degenerate member of that stratum, still abelian. Note 06's `mp2_a,b,c` (length 6) are members of the `a_5 = 0` stratum.

## 5. Status of the m' > 1 head

Repaired: the identification lemma (section 2). Proved at author scope: generic-infinity ordinary members are abelian, hence excluded, for every `m' >= 2` type; the special-infinity strata of `(4,6)` and `(6,9)` at the first level have universal group `Z`. Open: a uniform statement over all special-infinity levels (each level is a further linear condition; the certificate is a per-stratum computation and has not failed), and the non-ordinary affine strata with `m' > 1` (same fixed-`p` machinery as note 29). No source-side input is needed for what is proved here; the sector is being handled by geometry-to-group coverage exactly as the coprime sector.
