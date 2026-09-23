# K1 thimble check: exact scope and open bridge

**Status: EXACT-COMPUTATION-SCOPED; full-group conclusion OPEN.**

The local `C1.g` is the curve `p=t^3, q=t^5+t^4` (the `(3,5)` L9 curve,
with an `E6` cusp and a node). It is a different curve from the already
recorded `existential-generation/C1.g`, whose parameterization is
`p=t^3+t^2, q=t^4-2t^3+3t^2`.

The bounded audit in `logs/audit-20260924.log` reproduces three scoped facts:

- GAP simplifies the recorded L9 presentation to three generators and three
  relators, with abelianization `Z`. Its index scan through degree 9 finds
  seven transitive actions and no action satisfying the node disjoint-support
  rule `(*)`.
- GAP's low-index coset actions through degree 8 have cyclic images `C_n`.
- Sage's separate `fundamental_group` calculation on the exact resultant also
  returns a three-generator, three-relator presentation with abelianization
  `Z`.

These finite calculations do not prove that the full complement group is
cyclic. The existing L9 review is narrower still: it excludes the specified
degree-10 meridian cycle type, and explicitly leaves `pi_1 = Z` unproved.

**First gap.** Prove a full-group statement for this exact complement, or
control every transitive node-rule action at unbounded degree using its global
thimble relations. The neighbourhood-group `F_s` models are not shown to
descend to this complement group. No actual Keller source or JC2 conclusion
follows from this packet.
