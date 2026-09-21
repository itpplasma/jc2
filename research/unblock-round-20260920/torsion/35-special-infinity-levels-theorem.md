# Special infinity for nonprimitive types: the levels are joint-linear strata, all but the deepest have universal group Z by the roots-of-unity certificate, and Lemma L applies at every level with codimension margin

Author: coordinator (Fable 5.1), 21 September 2026. Status: AUTHOR (Lemma S, Hattori; the level description is an exact series identity) with exact certificates `sage/special_infinity_levels.sage` (`special_infinity_levels.log`). Not Luna-reviewed. Consumer: PLAN item 2 (special-infinity / nonordinary m' > 1, Fable primary); supersedes the withdrawn fixed-p transfer of note 30 section 3 (ii) by a joint-stratum statement with the C/121 codimension requirement made explicit.

## 1. Levels

Type `(n_1, n_2) = (m' r, m' s)`, `gcd(r, s) = 1`, `m' >= 2`. For a member `(p, q)` write `z = p^(1/n_1)` at infinity and expand `q = z^(n_2) (c_0 + c_1 z^-1 + c_2 z^-2 + ...)`. The branch at infinity is determined by the indices `j` with `c_j != 0` and `(n_2 - j) mod m' != 0`; the generic member has the first such index `j = 1` active. **Level `ell`** is the stratum where the first `ell` indices `j >= 1` with `(n_2 - j) mod m' != 0` have `c_j = 0`. The number of levels is the number of such indices in `[1, n_2 - 1]`, namely `n_2 - 1 - (s - 1) = n_2 - s`.

For fixed `p` each `c_j` is affine-linear in the coefficients of `q`, so a level is a fixed-`p` linear stratum, and after fixing the translation gauge it is joint-linear in `(p, q)` (note 29 section 5). At the witness `p = xi^(n_1) - 1` the identity `xi = z (1 - z^(-n_1))^(-1/n_1)` shows that `xi^i / z^i` is a power series in `z^(-n_1)`, so `c_j = a_(n_2 - j) + (contributions of a_(n_2 - j + t n_1), t >= 1)`: for `j < n_1` simply `c_j = a_(n_2 - j)`, and for `j >= n_1` the extra terms involve only coefficients that are themselves fixed by lower levels (if `j` is a level index so is `j - n_1`) or the leading coefficient. Hence at the witness the level-`ell` conditions read `a_(n_2 - j) = const_j` for the `ell` level indices `j`, and every other coefficient `a_k`, `1 <= k < n_2`, is free.

## 2. Certificate theorem

**Theorem.** Let `F_ell := { k : 1 <= k < n_2, k not of the form n_2 - j for a level index j <= ell }` be the free exponents at level `ell`. If there are `k, k' in F_ell`, `k != k'`, with `gcd(k, n_1) = 1` and `k' = 2k` or `k' = -k (mod n_1)`, then the universal group of the level-`ell` joint stratum is `Z`.

Proof. Direction `m = xi^k`, base point `q_0 = q_* + gamma xi^(k')` with `q_*` any point of the stratum (its constrained coefficients are the constants above). Over `u_0 = 0` the fibre roots are the `n_1`-th roots of unity `omega^j`; slopes `omega^(jk)` are distinct since `gcd(k, n_1) = 1`; the triple determinants are affine in `gamma` with `gamma`-coefficient the determinant of `(omega^(jk), omega^(jk'))`, nonzero because these points lie on the conic `y = x^2` or the hyperbola `xy = 1`. So for generic `gamma` the `n_1` lines are in general position, independently of `q_*`; Lemma S and Hattori give `pi_1 = Z` (and `H_1 = Z` since the discriminant divisor is irreducible in the stratum). QED.

`special_infinity_levels.sage` evaluates the exact determinants for `gamma = 3` and finds, for the types `(4,6), (4,10), (6,8), (6,9), (6,10), (8,12), (6,15), (8,10), (9,12), (10,15)`: **every level except the deepest one (m' = 2) or two (m' >= 3) is certified `Z`**; the uncertified levels are those where `F_ell` no longer contains a suitable pair (`(4,6)`: level 3 of 3; `(6,9)`: levels 5-6 of 6; `(10,15)`: levels 11-12 of 12, etc.). At the deepest level all non-multiple coefficients vanish and the witness `(xi^(n_1) - 1, q)` is itself non-birational (`q` becomes a polynomial in `xi^(m')`), so those levels are the closure of the non-birational locus; their birational members are the near-quasi-homogeneous curves, to be treated with the common-power/link adapters or separately.

## 3. From the universal group to members: Lemma L with the C/121 requirement

For the joint level-`ell` stratum the non-birational locus `NB_k` (`k | m'`, `k >= 2`) has dimension at most `k - 1 + (n_1 + n_2)/k` (note 30 section 2, C/121), while the stratum has dimension `n_1 + n_2 - ell` (before the `u`-quotient; `NB` is translation-invariant, so the codimension is unchanged in the quotient). Hence the crude bound

    codim >= (n_1 + n_2 - ell) - max_k (k - 1 + (n_1 + n_2)/k),

which is `>= 2` for every certified level in the grid (log). With that, Lemma L in its generic-direction form applies to the joint stratum (base an affine space minus a codimension-two set, no whole line in `Bif` off `NB`), and:

**Corollary (author).** For the listed types and every level `ell` marked both "certified" and "codim >= 2", every birational member of level exactly `ell` (its Puiseux coefficients vanish through level `ell` and not beyond) whose affine singularities are exactly the generic ones of that level (ordinary nodes, with the level's `delta_aff`) has complement group `Z`, hence is excluded as a complete Keller nonproper divisor by the reviewed abelian-complement theorem.

The level-exactness matters: a member of level `ell + 1` lies on `Sigma` of level `ell` (fewer affine nodes), which is why the levels are treated separately. Together with C/145-146 (generic infinity, level 0) this covers the ordinary nonprimitive sector at all levels below the deepest for these types; the general statement is the theorem of section 2 plus the codimension bound, both explicit functions of `(n_1, n_2, ell)`.

## 4. What remains for the m' > 1 head

1. The deepest levels (`n_2 - s` and, for `m' >= 3`, `n_2 - s - 1`): closure of the non-birational locus; birational members there are near-quasi-homogeneous. A separate argument is needed (common-power adapter for actual quasi-homogeneous members; otherwise the fixed-`p` machinery with a per-stratum non-birational codimension check, per C/121).
2. Nonordinary affine singularities combined with special infinity: joint strata again (jet conditions at finite points plus level conditions); the roots-of-unity witness handles finite conditions at `0` (note 34 Theorem U) simultaneously with level conditions as long as the free exponent set still contains a suitable pair; multi-point finite configurations need the note 29 certificates.
3. The `r = 1` wall (types `(m', m's)`) is excluded from the Chau frame `1 < r < s` and is not treated.
