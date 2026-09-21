# SI-deepest-residual: result

Worker: Fable/Claude (special-infinity residual lane), 21 September 2026.
Status: AUTHOR-PROOF for Theorems 3.1 and 3.3 (elementary planar topology
on top of the reviewed C/293 section 2 lemma) plus exact computations
(scripts in this directory, `receipt.txt`). Evidence only; no promotion.
JC2 remains OPEN. Live main at start `98a8b9aee4ba111ef9db91611924581aa077020b`.

## 0. Summary

1. **Alternative (i) of the target is false in the rigid deepest residual.**
   For `p = t^4 + 4t`, `r = 2` and every odd `s in {5, 7, 9}` (full exact
   profile; the defining linear system is also verified for `s = 11, 13`)
   there is an explicit birational deepest member of type `(4, 2s)` with
   `nu_1 != 0`, exactly one bad point, a unibranch `A_(s-3)` point at
   `t = -1` with `delta = (s-3)/2 = beta := s-2-floor((s-1)/2)`, all other
   finite singularities ordinary nodes, and TWO smooth folds at
   `t = -zeta, -zeta^2` (`zeta^3 = 1`). The tool of torsion/48 confirms
   `nonshear(V) = 0` for `s = 5, 7, 9` (section 2). So the residual is not a
   no-fold class; the no-fold members (Codex's rotational multi-core type) are
   a proper closed sub-stratum (all `n - 1` roots of `p'` bad).
2. **Exact straight-chord corridor theorem (Theorem 3.1).** For
   `p = t^4 + 4t` and any REAL `q` with a single bad point at `t = -1`
   (any unibranch type) and only ordinary nodes otherwise, five exact
   real-root-counting certificates C1--C5 imply the ordered star tree of
   C/293 section 2 with root the `A_(2k)` cluster; hence the cusp local group
   surjects onto `pi_1(A2 minus C)` and C/267 excludes `C` as the complete
   irreducible Keller nonproper divisor for every `mu > 1`. This is C/293
   section 5 with the hand inequality replaced by a Sturm certificate valid
   for non-covariant `q`.
3. **Certified members (all in the rigid residual, delta_bad = beta):**
   the `s = 5` members with free parameter `a_3 = lam in {-1, 0, 1, 10}`, the
   `s = 7` member (`A_4` at `-1`), and the `s = 9` member (`A_6`; see
   receipt). Together with the C/293 control, these are exact instances of
   alternative (ii).
4. **The straight-chord bridge is not universal (section 4).** In the same
   `s = 5` residual family the member `lam = 3` has, on both rotated rays, a
   third puncture crossing the vanishing chord (exact: a real root of the
   chord norm `N(s)` in `(-2, -rho]` with chord parameter in `(0,1)`), and
   numerically every straight path from the fold value to any base point is
   crossed at distance about `1` from the fold value. Theorem 3.3
   (crossing-tolerant tree lemma) recovers such members when the crossing
   puncture is already acquired and the cut-off regions are puncture-free;
   its exact applicability to `lam = 3` is recorded in section 4.
5. **Mutation controls (section 5):** a non-deepest member with the same
   singularity profile is certified equally (the deepest hypothesis is not
   load-bearing for the corridor step; it is load-bearing only for
   membership in the torsion/48 residual); the `nu_1 = 0` member
   (`lam = 10/3`) leaves the target class and its straight chords are also
   crossed.

## 1. Setting and notation

`p = t^4 + 4t`, `p' = 4(t^3 + 1)`, critical parameters `-1, -zeta, -zeta^2`,
critical values `-3, -3zeta, -3zeta^2`. `q in R[t]` monic, `C(p,q) = C(t)`
(birational), `C = image`. Bad points: common roots of `p'` and `q'`.
Throughout sections 2--4 the only bad point is `t = -1` with a unibranch
`A_(2k)` germ (`k >= 1`), and every multiple-image point of `C` is an
ordinary node. `rho := 4^(1/3)`; the fibre `x = 0` has parameters
`0, -rho, -rho zeta, -rho zeta^2` and punctures `Y_0 = q(0)`,
`Y(-rho zeta^j)`.

Rays: `x = zeta^k u`, `u in [-3, 0]`, `k = 0, 1, 2`. On ray `k` write
`t = zeta^k z`, `z^4 + 4z = u`, and parametrize by `s := z_- + z_+`, the sum
of the two real `z`-roots, `s in [-2, -rho]`, `u = (16 - s^6)/(4 s^2)`
(strictly increasing on the interval):

    z_+- = (s +- d)/2,  d^2 = -(s^3+8)/s >= 0;   z_3,4 = -s/2 +- i b,  b^2 = (s^3-8)/(4s) > 0.

At `u = 0` (`s = -rho`): `z_- = -rho`, `z_+ = 0`, `z_3 = -rho zeta^2`,
`z_4 = -rho zeta`. Hence on ray 1 (`t = zeta z`) the chord pair ends at
`Y_0` and `Y(-rho zeta)`, the third puncture `Y_3` ends at `Y(-rho)` (the
endpoint of the real cusp spine) and `Y_4` ends at `Y(-rho zeta^2)` (the
endpoint of the other fold's spine); on ray 2 the roles of `Y_3, Y_4` are
exchanged (`Y_3 -> Y(-rho zeta)`, `Y_4 -> Y(-rho)`).

## 2. Falsification of alternative (i): residual members with folds

**Construction (script `si_residual_folds.py`).** `Qt = w^s + sum_(j odd < s) a_j w^j`
(the even `j` are shears `p^(j/2)`, irrelevant for the curve). The local
branch at `t = -1` is `(6 v^2, Y(v))` with `v = u sqrt(1 - 2u/3 + u^2/6)`,
`u = t + 1`; the germ is `A_(2k)` iff `[v^1] = [v^3] = ... = [v^(2k-1)] Y = 0`
and `[v^(2k+1)] Y != 0`. These are `k` linear conditions on the
`(s-1)/2` unknowns `a_1, a_3, ..., a_(s-2)`; with `k = (s-3)/2` they are
uniquely solvable for `a_1, ..., a_(2k-1)` in terms of the free `a_(s-2)`
(verified for `s = 5, 7, 9, 11, 13`; the receipt records `k`, the free
parameter and the nonvanishing of the top odd coefficient; the full
singularity profile and the torsion/48 tool were run for `s = 5, 7, 9`).

**Exact data** (`profile` + torsion/48 tool, receipt):

    s  germ at -1  delta  beta  nodes  gcd(p',q')  e_2  dim V_inf  dim V  shears  nonshear(V)  smooth folds
    5  A_2         1      1     7      t+1         -1   4          3      3       0            t^2-t+1
    7  A_4         2      2     10     t+1         -1   6          4      4       0            t^2-t+1
    9  A_6         3      3     13     t+1         -1   8          5      5       0            t^2-t+1

The resultant `Res_u(A, B)` of the divided differences is
`(t+1)^(2 delta) R(t)` with `R` squarefree and coprime to `p'` (so every
multiple-image point is an ordinary node, no triple points, and the germ at
`-1` is the only non-node singularity; argument as in C/293 section 3).
`nu_1 != 0` because `e_2 = -1` (torsion/48 Proposition 3). Therefore each
member lies in the rigid deepest residual (`delta_bad = beta`, `nu_1 != 0`)
and has two smooth folds. **Alternative (i) fails**, and the failure is an
family: for each odd `s in {5, 7, 9}` a one-parameter (`a_(s-2)`) family
inside the `(s+1)`-dimensional level (and the same construction is
solvable for `s = 11, 13`; no all-`s` proof of solvability is given).

Quantifier coverage of this negative result: it removes the possibility of
proving the residual by the no-fold producer alone; it does not remove any
member from the residual.

## 3. Straight-chord certificate theorem and its crossing-tolerant extension

**Certificates (script `si_corridor_certificate.py`; all exact, `QQ`
real-root isolation).** Let `B(x)` be the squarefree polynomial of node
`x`-coordinates (resultant of `R` and `p - x`).

    C1  B(0) != 0                                   (x = 0 regular; fold values are -3 zeta^k != 0)
    C2  B has no real root in [-3, 0]              (real corridor free of node values)
    C3  |B(zeta u)|^2 = B(zeta u) B(zeta^2 u) has no root in u in [-3, 0]   (rotated rays free of node values)
    C4  for k = 1, 2:  N_k(s) := Norm_(Q(sqrt3)/Q)(G_3 G_4) != 0 on (-2, -rho],
        G_j := Im[(Y_j - Y_-) conj(Y_+ - Y_-)] on ray k  (both other punctures off the chord's supporting line);
        computed as: the cofactor of N_k after removing the factor (s+2)^m has no root in [-2, -1.5874] (which contains [-2, -rho]).
    C5  the three spines [Y_0, Y(-rho)], [Y_0, Y(-rho zeta)], [Y_0, Y(-rho zeta^2)] meet only at Y_0
        (Im[(Y_a - Y_0) conj(Y_b - Y_0)] != 0 in Q(rho, sqrt3), exact basis test).

**Theorem 3.1 (straight-chord star).** Let `q in R[t]` be monic with
`C(p,q) = C(t)`, `p = t^4 + 4t`, the only bad point `t = -1` with a unibranch
germ, and all multiple-image points ordinary nodes. If C1--C5 hold, then the
ordered tree lemma of C/293 section 2 applies with `D_0` the transported
local disk of the `A_(2k)` point (spine `[Y_0, Y(-rho)]`) and `E_1, E_2`
thin disks about the two rotated spines; hence the `A_(2k)` local group
surjects onto `pi_1(A2 minus C)`, and by C/267 `C` is not the complete
irreducible nonproper divisor of any polynomial Keller map with `mu > 1`.

Proof. Identical to C/293 sections 5--6 with the following replacements.
Real corridor: for `u in (-3, 0]` the two real parameters have distinct
real `q`-values (a coincidence would be a multiple-image point with
`x = u`, excluded by C2), and the nonreal conjugate pair has nonreal
conjugate `q`-values (equality would again be a node at `x = u`). So the
real chord is an embedded arc avoiding the other punctures for the whole
corridor, shrinking into the local two-sheet disk at the unibranch point
(whose local complement group is generated by that disk's meridians for
every `A_(2k)`). C3 makes the rotated rays paths in the regular locus (the
only critical values on ray `k` are its endpoint `-3 zeta^k`; the other
fold/cusp values are off the ray, and C3 excludes node values). C4: the
factor `(s+2)^m` is the degenerate chord at the fold itself; for
`s in (-2, -rho]` the cofactor is nonzero, so `G_3 G_4 != 0`, so neither
other puncture is on the chord's supporting line; the chord is
nondegenerate by C3. So the family of straight chords is a continuous
family of embedded arcs avoiding the other punctures, i.e. an actual
transport of the fold's vanishing arc to `x = 0`, where it is the straight
spine. C5 gives the disjoint star; the based tree is C/293 section 6
verbatim. QED.

Scope: all real members with this singularity profile satisfying the
finitely many certificates; the certificate is decidable exactly for each
member. It is NOT restricted to deepest members (section 5).

**Lemma 3.2 (transported arc after one crossing).** Suppose along a path in
the regular locus the chord pair `Y_-, Y_+` is joined by the straight chord
and exactly one other puncture `Y_c` crosses the open chord transversally
once (at a parameter where `G_c = 0` with chord parameter in `(0,1)`), the
other puncture never meeting the supporting line. Then the transported
vanishing arc at the endpoint fibre is isotopic, rel punctures, to the
straight chord modified by a small detour around `Y_c` on the side of the
chord line away from `Y_c`'s original side (so that `Y_c` stays on its
original side of the arc).

Proof. Standard continuation of an embedded arc family avoiding a moving
point: before the crossing the chord is an embedded arc missing `Y_c`; as
`Y_c` approaches the chord, push the arc locally away from `Y_c`; after the
crossing the pushed arc is the chord with the described detour; all other
punctures stay away from the supporting line, hence from the pushed arc for
a small push. QED.

**Theorem 3.3 (crossing-tolerant ordered tree; author).** In the setting of
C/293 section 2 replace the hypothesis "`E_j intersect D_(j-1)` is a disk
enclosing only the old puncture" by: the transported arc `e_j` (spine of
`E_j`) meets `D_(j-1)` in a finite set of transversal crossings of its
boundary plus the old-puncture overlap, and every bounded component of
`L minus (D_(j-1) union e_j)` that is cut off by these crossings contains no
puncture at all. Then the conclusion
`K -> pi_1(A2 minus C)` surjective still holds.

Proof. Let `W_j` be the union of `D_(j-1)`, a thin neighbourhood `N(e_j)`
and the puncture-free cut-off components. `W_j` is a disk containing exactly
the punctures of `D_(j-1)` and the new one. Its punctured fundamental group
is generated by the images of `pi_1(D_(j-1) minus punctures)` and
`pi_1(N(e_j) minus punctures)` connected through the overlap at the old
puncture: van Kampen for a union whose intersection has several components
adds, for each extra component, one loop running through `N(e_j)` and back
through `D_(j-1)`; each such loop bounds a puncture-free cut-off region and
is therefore trivial in `L minus punctures`. The `N(e_j)` group is generated
by the meridians of its two punctures based at the overlap; the fold
relation (C/293 section 2, the same based meridian at the overlap)
identifies them, so its image lies in `K`. Hence the image of the `W_j`
group lies in `K`; replace `D_j := W_j` and iterate. The fibre surjection is
unchanged. QED.

Theorem 3.3 is what makes a single crossing by an ALREADY ACQUIRED puncture
harmless: in the star construction the last fold (`E_2`) can only be
crossed by acquired punctures, and `E_1` is harmless iff its crossing
puncture is `Y_3 -> Y(-rho)` (ray 1) and the cut-off region is free of
`Y(-rho zeta^2)`. The exact obstruction to Theorem 3.3 is therefore a
crossing of the first fold's chord by the OTHER fold's endpoint puncture
(`Y_4` on ray 1), for both orders. Section 4 records where `lam = 3` falls.

Refinement of the proof of Theorem 3.3 (connecting loops). With
`A = D_(j-1) minus punctures` and `B = (N(e_j) union cut-off components) minus punctures`,
`A intersect B` has one punctured component (the overlap at the old
puncture) and finitely many contractible strips (boundary crossings and the
filled cut-off boundaries). `pi_1(A union B)` is generated by `pi_1(A)`,
`pi_1(B)` and one connecting loop per extra component, running from the
basepoint through `A` to that strip and back through `B`. Choose the
`A`-path to hug `e_j` where `e_j` runs inside `D_(j-1)` (a thin
puncture-free strip) and to hug the boundary arc of `D_(j-1)` adjacent to
each cut-off component; the `B`-path runs back along `e_j`. Each connecting
loop then bounds a union of thin puncture-free strips and puncture-free
cut-off components, hence is trivial in `L minus punctures`. `pi_1(B)` is
free on the overlap meridian and the meridian of the new puncture with tail
along `e_j`; the fold relation identifies them in `G`. So the image of
`pi_1(A union B)` lies in `K`. Since all bounded complementary components are
filled, `W_j` is a disk. QED.

## 4. The straight-chord bridge fails inside the residual family: lam = 3

Member: `s = 5`, `a_3 = 3`, `a_1 = -2`, `q = t^10 + 10t^7 + 3t^6 + 30t^4 + 18t^3 - 2t^2 + 20t`
(`Qt = w^5 + 3w^3 - 2w`). Exact profile: one `A_2` at `t = -1`, seven
ordinary nodes, birational, `e_2 = -1` (`nu_1 != 0`), `nonshear(V) = 0`:
a rigid residual member. C1, C2, C3, C5 hold. C4 FAILS on both rotated rays:
the cofactor of `N_k` has exactly one distinct real root `s_c` in
`(-2, -rho]`, isolated to width `< 10^-14`, `u(s_c) = -1.99418...`, i.e. at
distance `1.006` from the fold value along the ray (`si_crossing_detail.py`,
receipt [7]). Exact identification of the crossing puncture: `G_3 = d(alpha + b beta)`,
`G_4 = d(alpha - b beta)`; on the isolating interval `alpha, beta` have
constant signs, and

    ray 1: sign alpha = -1, sign beta = -1  =>  G_4(s_c) = 0: the crossing puncture is Y_4 -> Y(-rho zeta^2),
    ray 2: sign alpha = +1, sign beta = -1  =>  G_3(s_c) = 0: the crossing puncture is Y_3 -> Y(-rho zeta),

in both cases the endpoint puncture of the OTHER fold's spine, not the
acquired `Y(-rho)`. The chord parameter at the crossing is `0.41774...`
(real to `10^-14` at the isolating midpoint, 50 digits), so the crossing is
through the open chord. Before the crossing `G_3 G_4 < 0` (the two other
punctures on opposite sides of the supporting line), after it `G_3 G_4 > 0`
(same side), exactly at rational test points with root-freeness.

Consequences. (a) Theorem 3.1 does not apply. (b) Theorem 3.3 does not apply
in either order on the symmetric rays: whichever fold is added first, its
arc is crossed by the unacquired endpoint of the other fold. (c) The
crossing is not an artefact of the ray: numerically (`si_path_tracker.py`,
receipt [9]) every straight path from either fold value to base points
`x_0 in {0, +-1, +-2, +-i, +-2i, +-1+-i, 3, 4, -4, -0.5, 0.5i}` is crossed
once, at distance about `1` from the fold value, by the other fold's endpoint
puncture (the on-chord collinearity locus appears to encircle each fold
value). Only far base points `x_0 = 3 +- 3i` show an order-compatible
pattern, and there the ROOT (cusp) arc is itself crossed, so the
straight-chord tree test of Theorem 3.1 is not available and Theorem 3.3
would need a certified non-symmetric path analysis.

Exact status of `lam = 3`: NOT excluded by this packet. It is the isolated
instance of the strictly smaller open bridge:

> For a rigid residual member whose first-added fold corridor is crossed,
> on every straight path to the reference fibre, by the other fold's
> endpoint puncture, produce either (a) a corridor system (paths/base
> fibre, possibly curved) with all crossings by acquired punctures and
> puncture-free cut-off regions (Theorem 3.3), certified exactly, or (b) a
> group-level argument that the two mutually twisted fold relations
> `m_1 = mu_c^(+-1) k mu_c^(-+1)`, `mu_c = m_1^(+-1) k' m_1^(-+1)`
> (`k, k' in K`) together with the remaining relations force `m_1, mu_c in K`.

Tooling residual for (a): exact real-root certificates exist only along the
`zeta`-symmetric rays (real parametrization by `s`); non-symmetric straight
paths need validated root continuation (interval/Kantorovich) or a
symmetric-function elimination not available here.

The one-parameter family `a_3 = lam` (receipt [8], numeric scan): C4 holds
for `lam in {-20, -10, -5, -2, -1, 0, 1, 10, 20, 50}` (exact for
`-1, 0, 1, 10`; receipt [3], [6]) and fails for `lam in {3, 10/3, 5}`
(exact for `3` and `10/3`); `lam = 2` is a near-tangency
(`min |Im lambda| = 4e-6`). The failure window in `lam` is a bounded
interval near `(2, 6)`; its exact endpoints (double roots of the cofactor in
`s`) are not computed.

## 5. Mutation controls (receipt [6], [8])

* **Non-deepest, same singularity profile** (`q_5 + (t+1)^2`, `lam = 0`):
  still one `A_2` at `-1`, seven nodes, birational, but `e_2 = 1 > -1`, i.e.
  not deepest; `dim V_inf = 5`, `dim V = 4`, `nonshear(V) = 1`, so it is
  OUTSIDE the residual (Astra's separation route would apply to it). C1--C5
  hold EXACTLY (receipt [6], `CERTIFIED=True`). Reading: the corridor mechanism does
  not use the deepest normal form; "deepest" is load-bearing only for
  placing the member in the torsion/48 residual (where the separation route
  fails), not for the exclusion step.
* **`nu_1 = 0`** (`lam = 10/3`, `Qt = w^5 + (10/3) w^3`): `e_2 = -3`, six
  nodes, `nonshear(V) = 0`, outside the target class. Its straight chords are
  crossed exactly as for `lam = 3`. Reading: the tail condition does not
  interact with the corridor geometry either way.
* **Boundary parameter:** the family window `lam in (about 2, about 6)`
  where C4 fails, with `lam = 2` as a near-tangency of the collinearity
  locus with the ray: the certificate is sharp, not slack.
* **Script controls:** the C/293 member reproduces the hand proof of C/293
  section 5 (C1--C5 all pass); the symbolic chord function agrees with
  direct floating-point evaluation to `10^-14` (receipt [8]).

## 6. SCOPE, CONSUMER, RESIDUAL, NON-CLAIMS

**SCOPE.** Negative: alternative (i) is refuted on explicit one-parameter
sub-families of the rigid residual (`p = t^4 + 4t`, `r = 2`, `s = 5, 7, 9`
with full exact profile). Positive: Theorem 3.1 closes every real member with
`p = t^4 + 4t`, one unibranch bad point at `-1`, ordinary nodes otherwise,
satisfying C1--C5 (decidable per member); Theorem 3.3 extends it to members
whose transported arcs are crossed only by acquired punctures with
puncture-free cut-off regions. Exactly certified rigid residual members:
`s = 5` with `lam in {-1, 0, 1, 10}`, `s = 7`, `s = 9` (receipt [5]). These
are examples and a decidable class, not a parameter family closed in full.

**CONSUMER.** C/293 section 2 (reviewed, C/294) with root `D_0` the
`A_(2k)` local disk, then C/267 (reviewed): the `A_(2k)` local group
surjects, the source Euler theorem supplies a retained fixed sheet, so the
member is not the complete irreducible nonproper divisor of a Keller map
with `mu > 1`. Theorem 3.3 feeds the same consumer.

**MUTATION CONTROLS.** Section 5.

**RESIDUAL.** Rigid deepest residual members not covered here:
(R1) `p = t^4 + 4t`-type members for which C4 fails on both rays with the
crossing puncture the other fold's endpoint (exact instance `lam = 3`);
(R2) members with several bad points (delta_bad spread over `>= 2` roots of
`p'`): the root cluster union needs the C/284--285 multi-core consumer and
the same-tube whiskers (Codex's rotational-core statement) — not touched;
(R3) all members with `p` not affinely equivalent to `t^4 + 4t` (no
rotational ray structure; type `(m'r, m's)` with `m'r > 4` or `r >= 3`):
the certificates C1--C5 have no exact analogue here yet;
(R4) non-real members (the real-corridor argument for `D_0` uses `q in R[t]`);
(R5) the no-fold sub-stratum (all roots of `p'` bad): worker R1-nofold.
As a formula for the `(4, 2s)` real one-bad-point sector: residual =
`{ q : C4 fails on both rays with unacquired crossing puncture }`, a
semi-algebraic subset of the level; in the `s = 5` family it is the window
`lam in (about 2, about 6)` (endpoints not computed exactly).

**NON-CLAIMS.** No universal corridor theorem for the rigid residual; no
claim that `lam = 3` is not excluded by some other corridor system (only
that the symmetric-ray straight-chord and crossing-tolerant methods do not
apply, and that straight paths to 20 base points fail numerically); no
review of Astra's Theorems A/B or of torsion/48's counts (used only to
define the residual); no statement about `m' >= 3`, `r >= 3`, multibranch
bad points, several bad points, or complex `q`; Theorem 3.3 is author-level
and needs independent review together with its interaction with C/293's
based conventions; no promotion; no JC2 closure.
