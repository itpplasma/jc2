# Independent review: E6 collar/common-meridian repair

Date: 2026-09-21.  Scope: application of the nodal-collar repair to the
actual quartic pencil, including orientation and the geometric input to the
remaining beta-face word table.  Abstract ADE classification and the algebraic
support theorem are imported only conditionally.  No repository or Git state
was changed.

## Frozen inputs

* Repair addon `codex-node-collar-common-meridian.md`, SHA-256
  `2913682e7c1b2198bac09be2c12d768df73b6f825fa097ef828eae222294b5d8`.
* E6 producer `astra-e6-quartic-marked-producer.md`, SHA-256
  `f55c4a0d946444db1c2e549d233309a8e70bdfdbd835c79d47de1ca54f306306`.
* Prior geometry audit (the common-meridian gap),
  `luna-review-e6-quartic-GEOMETRY-v2.md`, SHA-256
  `d44ff9e0613b611a977656c70c0662a505e8cf07cb3b23cc8bd273ef965166d1`.
* Independent algebra/source audit,
  `luna-review-e6-quartic-ALGEBRA.md`, SHA-256
  `dfbce14c69975ae55698c8b8865f9641cc92b698eecb797d5c0d02c5bcd6864c`.
  Its support theorem is consumed only after the geometric pair input below
  is established.

## Verdict

**VERDICT: PASS (repair discharges the prior geometric gap).**  The prior
first gap was the unsupported replacement of three independently conjugate
first meridians on each exceptional fibre by one literal stable letter `s`
or `t`.  The proper-family collar construction supplies explicit whiskers
and proves literal equality.  The actual beta-face tails and their signs fit
the construction, so the six pairs used by the producer's based word table
are now genuine positive node meridian pairs.

No abstract E6 incidence graph is used to obtain this conclusion.

## Collar lemma: the relevant topological point

Near each ordinary node, after a holomorphic base rescaling, use

    uv=epsilon.

Delete the infinity collar and small node polydisks.  The remaining compact
surface family, with smoothed corners, is a proper submersion over the whole
critical disk, including `epsilon=0`: at the two local ends the projection
has differential `v du` or `u dv`, and the chosen boundary radius is nonzero.
Ehresmann plus contractibility gives a bundle trivialization relative to the
marked section `b` and the selected endpoint collars.

For an endpoint on the `|v|=rho` end choose

    e(epsilon)=(epsilon/v0,v0).

As `epsilon` makes a positive circle, `u=epsilon/v0` makes one positive
normal turn about the central `u=0` branch while `v` is fixed.  Extend the
chosen path from `b(epsilon)` to `e(epsilon)` through the proper submersion.
The resulting annulus over the punctured base circle identifies the loop of
`b` with the endpoint normal loop when the latter is based by that exact
path.  This is literal equality of based elements, not merely irreducible-
component conjugacy.  The homotopy is taken over the punctured circle; the
central fibre is used only to extend the bundle/trivialization, so no
homotopy is incorrectly made through the deleted divisor.

With `q` the positively oriented local `u`-circle, the local boundary
relation is

    q=m_u m_v^(-1),       m_u=s,       m_v=q^(-1)s,

and analogously with `t`.  Holomorphic base rescaling preserves positive
winding.  Thus the local relation has the producer's positive sign.

## Application to the actual quartic

The producer's projective equation has one smooth infinity section for every
finite parameter and exactly three nondegenerate nodes over each of `-c,+c`.
The section

    v(tau)=sqrt(3(-R-3/2)+sqrt(tau-G(-R-3)))

is single-valued on small disks about both critical values for sufficiently
large `R`; its finite point is disjoint from all node collars and from a
sufficiently thin infinity collar.  It supplies the common section `b` and
the producer's stable positive meridians `s,t`.

At the reference fibre `tau=0`, the six selected beta-face tails start at
this outer-face basepoint, avoid every core collar, and end at midpoints away
from crossings.  Shrink the node collars so only the final approach of each
tail enters its selected collar end.  Transport these exact tails along the
distinguished paths from `0` to `-c` and `+c`; the collar-bundle trivialization
can be adjusted in the endpoint collars to keep their endpoints and the
section fixed.  Therefore the repair applies to the same tails used to define
the beta loops, not to new unspecified whiskers.

The producer orients each loop so its tail lies on the left.  In the complex
oriented annulus, a positive `u`-circle has the `u`-small side on its left;
the selected tail consequently chooses the `|v|=rho` endpoint used above.
The local node chart and this orientation give, simultaneously,

    (s,Z^(-1)s), (s,A^(-1)s), (s,D^(-1)s),
    (t,P^(-1)t), (t,B^(-1)t), (t,C^(-1)t).

The exceptional fibres are irreducible, so each pair is also a pair of
conjugate positive branch meridians, as required by the source interface.

## Remaining beta-face word table

The common face is the annular complement of the regular neighbourhood of
the actual five-curve ribbon spine.  The beta cycle, midpoint positions, and
opposite-edge loop convention in producer section 4 therefore define actual
based loops in that one reference fibre.  Removing the node collars makes the
proper family the identity outside the local Milnor collars, so positive
critical-value transport is the product of the corresponding positive Dehn
twists.  With the just-established literal first meridians, the producer's
inverse-transport insertion rule has exactly the input assumed by table
(4.2); no extra branchwise conjugators remain.

The prior geometry audit checked the real double, actual disjoint saddle
arcs, collar signs, and ribbon interface conditional on this meridian input.
The independent algebra audit checked the raw insertion words and table
relations.  Hence the table is geometrically applicable after the addon;
this conclusion does not infer it from an abstract ADE graph or from the
free-group certificate alone.

## Conditional suffix and boundary

Once these six actual pairs and table relations are supplied, the triangular
support theorem and original-source Euler contradiction in the algebra audit
apply to the actual Keller cover, conditional on C31/C126.  The addon does
not itself prove the real double, residual source theorem, or degree-one case.

**FIRST BAD BRIDGE:** none after the collar repair.  Reopen only if an actual
beta tail cannot be kept in the collar-complement bundle, if the selected
left-tail orientation does not match the positive `u`-end, or if the proper
projective family/marked section used above is removed from the producer.
