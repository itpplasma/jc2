# Luna proof audit: frozen torsion/25--29, member adapter

VERDICT: FAIL WITH SCOPE

REVIEWED SCOPE:

- `research/unblock-round-20260920/torsion/25-universal-space-surjection-and-scoped-a-prime.md`, §§1--6 (Lemma S and its use as the universal-to-member surjection).
- `.../26-generic-member-identification-for-linear-strata.md`, §§1--6 (the two van Kampen presentations, Lemma L, `Sigma`, and the stratum-wide construction).
- `.../27-maximal-cusp-universal-group-is-Z-for-d-at-least-2.md`, §§1--6 only as a conditional universal-group input.
- `.../28-all-cusp-cells-and-ordinary-members.md`, §§1--3 (ordinary-member adapter and the fixed-(p) principle).
- `.../29-fixed-p-linear-strata-nonordinary-members.md`, §§1--5 (fixed-(p) and joint linear nonordinary strata).

FREEZE:

- Research commit: `62b4856d72efc1c272d82b0ad31f078727e33656` (parent `0d0ce025e5fc4620a8b570f103dda25dd275698f`, 2026-09-21 02:41:51 +0200).
- SHA-256 of the five frozen notes, in order 25, 26, 27, 28, 29:
  `8cd837763507fc207d702c6ca85617cbd0cf89cc42277a19eda5df7beb607d56`,
  `9291be186ca50f04385eeb2949bfb47dc570f9f7ddc386c4204bb0dc4df7eb37`,
  `ad6c806e17cc86a487267a63d12fcb5f952e8376357bfda3762f0b1968d8ce1d`,
  `1c520074c34ee133f9e66e71f152d4a41355137ab89b0a4a2991ebd91a71cab2`,
  `ce2c0b5d32ab0b7ed19dba977d85f2ccd0e95981f26cbed92871343fe6e9d256`.
- Relevant frozen script hashes: `strata_slice_certificate.sage`
  `2609e82e86d1bccfb373fc86a41811caedb7dc7138f7d5425248323f0dabf372`,
  `joint_strata_certificate.sage`
  `e7f7ca39abb46737b2c5a96d18593b168bf819cba151be9588898206a05425a2`,
  `uniform_cell_witness.sage`
  `53e88b5803de4e8a8ae35f1a0adf9ec218fecc1aab5426a4b7344fefb5f9ef66`,
  and `sigma_check.sage`
  `636d4f93b4467ec04aadc600a374fbf517908cf949f28046e9c5291085946bae`.

FIRST BAD BRIDGE:

The first literal failure in the requested adapter is torsion/28 §2(b)'s
claim that a direction `(alpha,beta) != (0,1)` gives an `s`-sheet monic
fibration and that the old presentations and Lemma L apply “verbatim” with
`F_s`.  The excluded direction is projective: `(0,2)` has the same vertical
direction as `(0,1)`, and vertical lines meet a type `(r,s)` curve in `r`, not
`s`, finite points.  The displayed tangency polynomial also has degree
`r-1` (after cancellation), not `s-1-c`, when `alpha=0`.

For the intended generic-direction theorem the exact condition is
`alpha != 0` (equivalently `[alpha:beta] != [0:1]`).  Even after this repair,
“verbatim” suppresses a load-bearing change: one must construct the affine
quotient by the chosen translation direction, prove the resultant is monic of
degree `s` in the line coordinate, identify its reduced bifurcation divisor,
and redo the normal-generation argument.  A shear
`q -> q-(beta/alpha)p`, followed by swapping the transverse and fibre
coordinates, supplies the intended coordinate model; it preserves all listed
ordinary cusp-cell and fixed-jet linear conditions.  This is an exact repair,
but it is not written in note 28.

EVIDENCE AND AUDIT:

1. **Lemma S (25 §3) is valid only with its hypotheses made explicit.**
   Over the complement of the reduced bifurcation hypersurface, the fibre is
   `C` minus `r` distinct finite punctures.  Killing the vertical-divisor
   meridians kills the base meridians, so the fibre group maps onto the
   universal complement group.  A slice containing a generic whole fibre then
   gives the stated surjection.  The connected-vertical-divisor argument is
   standard for an irreducible base component minus a proper divisor, and the
   monic resultant gives no escape in the `v` direction.  It still needs the
   birational/no-whole-line condition to factor that fibre through the *plane
   image* complement.  Coprime degrees supply it: a non-birational polynomial
   parametrization has function-field degree dividing both `r` and `s`.
   The parenthetical “for a non-birational member use the reduced image” does
   not by itself prove the same surjection for the original `r`-sheet slice.

2. **Fixed-(u) Lemma L (26 §3) has a repairable omitted degree lemma.**
   The argument is sound once `Bif` is taken reduced and one proves that every
   `u`-line has at most the generic intersection degree `N`, with equality
   exactly when there is no degree drop/root at infinity and all intersections
   are distinct and transverse.  The note defines `Sigma` only by “fewer than
   `N` distinct points” and then asserts these properties.  The needed repair
   is to write reduced equations for `Delta_r` and `Max_b`, prove their
   `u`-degree is bounded by the generic degree, and include degree-drop,
   collision, and line-contained cases in the bad locus.  Under coprimality the
   line-contained case is absent; without coprimality it is not captured by
   “fewer than `N`” (an infinite intersection can be outside that set).

   With that repair, the fibration over the complement of `Sigma` has a
   connected fibre `C` minus `N` points.  Filling the vertical pullbacks of
   the components of `Sigma` kills the base meridians because those pullbacks
   are reduced.  This yields `Gamma_ell = Gamma` for every line off the
   repaired `Sigma`, not merely for a generic line.  The two presentations in
   26 §2 are the right comparison, conditional on the stated affine van
   Kampen/conic-at-infinity input.

3. **No fixed-(b) conclusion follows just from the global `X^(r,d)` group.**
   In 26 §6, the implication “one abelian member gives
   `pi_1(X^(r,d)) = Z`” is valid for the coprime/birational scope, and the
   global line-arrangement theorem 27 can then feed the ordinary adapter.
   But the sentence that `pi_1(X_(b0)) = Z` for every `b0` needs an abelian
   member off `Sigma` for each fixed `b0`; global `X^(r,d)=Z` alone only gives
   a quotient of a fixed slice group.  Existence of such an off-`Sigma`
   member for every `b0` is not proved.  Theorem 2 does not need this stronger
   fixed-(b) claim because it works in the stratum-wide universal space.

4. **Ordinary-member transport (28 §2) is repairable but not currently a
   proof.**  For a coprime ordinary curve and `alpha != 0`, a generic direction
   avoids the finitely many lines through pairs of singular points, tangent
   lines through singular points, bitangent directions, and multiple tangent
   fibres.  The tangent count is correctly
   `deg((beta*p' - alpha*q')/gcd(p',q')) = s-1-c`; the affine genus formula
   gives `delta=(r-1)(s-1)/2` and `delta-c` ordinary nodes.  The resulting
   number of distinct singular fibres is
   `N=(delta-c)+c+(s-1-c)`.

   What is missing is the directional version of Lemma L described above,
   including the affine quotient and no-escape proof.  “Generic member of the
   cell has the same count” also requires the standard open-profile statement:
   the chosen cusp cell has a nonempty open set with exactly the stated cusps
   and otherwise nodes.  The finite checks do not prove that statement.  With
   these two lemmas supplied, Theorem 2 is valid for every coprime curve whose
   *actual* affine singularities are exactly the stated ordinary profile.  It
   does not extend to `Sigma` members or to non-coprime parametrizations.

5. **The universal-cell witness has one false parenthetical.**  In 28 §1 the
   maximal-cell sentence says the points are a conic by note 27 for every
   `d>=2`.  They are a conic only for `d=2`; for `d>=3` they have the form
   `A = const*B^d + gamma*const*B^2`.  The determinant is affine in `gamma`,
   with nonzero `B^2` (conic) coefficient, so choosing `gamma` outside a
   finite set repairs the argument.  The finite script's `gamma=3` grid is
   evidence only, not the all-`r,d` proof.  Note 27's separate generic-`c`
   argument supplies the needed existence for maximal cells.

6. **The nonordinary extension (28 §3 and 29) is narrower than its prose.**
   For a fixed `p`, fixed source parameters, and fixed derivative ratios, the
   displayed node/tacnode/triple/cusp/A4/E6 conditions are affine-linear in
   `q`, and the certificate line slices do prove the corresponding universal
   group `Z` conditional on Lemma S and the arrangement theorem.  The member
   conclusion still requires: (i) coprime degrees, (ii) exact prescribed
   singularities and otherwise ordinary nodes, (iii) the directional Lemma L,
   and (iv) a generic-profile/open-stratum argument.  It does not cover
   arbitrary nonordinary members, moving source parameters, coincidence
   strata, or all `p` without a witness family.

   The phrase in 29 §3 that this “identifies the nonabelian sector exactly” is
   false as stated: failure of the general-position certificate is only a
   candidate mechanism.  The same packet's `D_5` dimension-2 example has no
   certificate but a direct `Z` computation.  “All slices degenerate” is not
   equivalent to a nonabelian universal group.

7. **Concrete delta-budget error (29 §3).**  A coprime type `(3,5)` curve has
   affine delta
   `delta=(3-1)(5-1)/2=4`.  An `A_3` tacnode has delta `2`, and each ordinary
   node has delta `1`; therefore “one tacnode and three nodes” is impossible
   for the irreducible rational curve in the theorem.  The exact repair is
   “one tacnode and two nodes.”  This does not invalidate the fixed-p
   universal certificate or the other listed profiles: `(4,5)` with `D4` or
   `E6` leaves three nodes, `(3,5)` with `A4` leaves two, `(4,7)` with `A4`
   leaves seven, and `(5,7)` with `E6` leaves nine.

8. **Joint-modulus overclaim (29 §5).**  A certificate at each listed value of
   `mu`, `lambda`, or `x_3` proves the theorem at that value (assuming the
   adapter), not that the condition is nonempty on a dominant open subset of
   the modulus line.  One point in a fibre does not prove dominance of the
   witness locus over the modulus.  To claim “all but finitely many moduli,”
   exhibit a symbolic witness family whose relevant determinants are nonzero
   polynomials in the modulus, or prove the projection of the open witness
   locus is dominant.  Until then restrict to the explicitly certified
   moduli.  The joint E6 rows have no modulus and are unaffected.

9. **Minor normalization scope.**  29 §1 says `p` is monic, while several
   frozen certificates use non-monic `p` (e.g. `xi^4/4-xi^3/3`, `2xi^3+xi^2`,
   and the listed E6/A4 degree-five examples).  A nonzero target scaling of
   the `u` coordinate transports the group and repairs this, but the
   transport should be stated when claiming the monic theorem.

CONDITIONAL SUFFIX THAT SURVIVES:

- Lemma S and the fixed-(u) Lemma L survive at coprime/birational scope after
  the reduced-Bif degree/no-escape lemma is inserted.
- Conditional on the universal arrangement theorem, note 27's
  `pi_1(X^(r,d))=Z` line-slice result is independent of the member adapter.
- Conditional on the repaired directional Lemma L, note 28 Theorem 2 gives
  the ordinary theorem: `pi_1` is the universal cusp-cell group, hence `Z`
  off graph duals and `B_(r+1)` in the graph-dual ordinary cell.
- Conditional on the same adapter and arrangement theorem, note 29 proves
  only the fixed-`p` certificate rows in §2 (with the `(3,5)` tacnode profile
  corrected to two nodes) and the explicitly listed joint E6/A4/tacnode/triple
  modulus rows in §5.  The `(5,7)` E6-plus-cusp row is included; the `(4,5)`
  E6-plus-cusp/B5 candidate remains outside the Z conclusion.

UNNECESSARY DEPENDENCIES:

- The fixed-`b` low-degree computations in 25 §4 are not needed for the
  stratum-wide ordinary theorem once the global line-arrangement result 27 is
  accepted; they remain fixed-space data only.
- The SIROCCO samples and finite witness grids are consistency checks, not
  substitutes for the directional adapter or universal-group proof.
- The dimension heuristic in 28 §3/29 §3 is not needed for the certified
  rows and should not be used to classify all nonabelian strata.

NON-CLAIMS:

- No conclusion for members on `Sigma`, non-coprime/non-birational members,
  `m'>1`, reducible divisors, or arbitrary moving-parameter nonordinary strata.
- No conclusion that every fixed `b` space `X_b` is `Z` from the global space.
- No conclusion about a Keller source, a complete divisor, or the universal
  JC2 statement.

REOPENING CONDITION:

Promote the ordinary adapter only after a written directional Lemma L with
`alpha != 0`, reduced bifurcation divisor, full intersection-degree/no-escape
control, and explicit coprime whole-line exclusion.  Promote each nonordinary
row only with its exact singularity/open-profile hypotheses; repair the
`(3,5)` delta count; and replace the all-but-finitely-moduli sentence by a
symbolic dominant witness or by the finite certified modulus list.
