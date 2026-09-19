# Luna Max review — q=3 actual-rectangle fixed-cell consumer inventory

19 September 2026. **PASS WITH SCOPE.** This independent review audits note
102 and its exact inventory checker. It does not edit `PLAN.md`,
`docs/proof-graph.yaml`, the candidate, or the checker.

## Frozen packet

Review base:

```text
ef4956d60b7dec34c8260ced4239edd66886a0a4
```

The supplied hashes were reproduced under the candidate's actual filenames:

```text
5a99d93defbca4ab4baabb58a4f73dfb9614e8a66c02bfaf5c51dbadacb3f62a  102-q3-actual-rectangle-fixed-cell-consumer-inventory.md
455799c77d717478b19391fc3f5466eeb41023f92fdbbe1c9fac0b334a112642  check_q3_actual_rectangle_fixed_cell_inventory.py
```

The cited synthesis and review hashes for notes 56/57 also match. Recomputing
the ordered 37-path manifest digest gives

```text
6279cb9d09506ad2dc1d343e13f19c926762bca2b3b4831ffa19e22376a4f058
```

The current graph hash is

```text
563e805330f6e8f146a0c3865d8bc1f2aeb1ea7d5623d1ea64ce2c8add995561  docs/proof-graph.yaml
```

and the graph is unchanged from the frozen base.

## Checker and representative replays

Command:

```text
python3 research/r30-general-polar-rules/check_q3_actual_rectangle_fixed_cell_inventory.py
```

Output:

```text
PASS all eleven partitions of six are enumerated exactly
PASS odd actual rectangle arithmetic and gcd boundary
PASS conditional squarefree/delta rows remain conditional
scope: inventory arithmetic only; no source bridge or partition proof
```

The five representative fixed-cell controls named in note 102 also exit
successfully: the squarefree 27/30/24 budget, sixfold exclusion, translated
`[5,1]` Hensel saturation, the `[4,2]` linear-`B` degree-drop chart, and the
`[2,1,1,1,1]` fiber/delta filter. Their outputs agree with the recorded
receipts and their graph boundaries.

## H1 and the actual rectangle

H1 is an explicit package hypothesis, not a source conclusion:

\[
J(P,Q)=1,\qquad \operatorname{supp}(P)\subset[0,4]\times[0,6],
\qquad [x^4y^6]P=1.
\]

Under H1, note 100/101's extreme-row argument applies. It forces the actual
degrees of the same polynomial (Q) to be (\deg_xQ=2s) and
\(\deg_yQ=3s\), with a nonzero actual northeast coefficient. Polynomial
support then lies in `[0,2s]x[0,3s]`; no advertised rectangle is needed for
that conclusion. The checker correctly treats the arithmetic and odd-gcd
gate as bounded controls rather than pretending to prove the row lemma.

The odd representative in H2 is a target-side choice supplied by the legal
even-scale shears of notes 100/101. Those shears preserve (P), (J), the
generated subalgebra, and the actual support bounds. They do not, by
themselves, preserve or manufacture the packet face, `lambda`, prefix,
root-separation, fiber, contact, or budget hypotheses in H3. Therefore H2 and
H3 must be read as simultaneous hypotheses for the selected representative,
or H3 must be re-established after a shear. Note 102 states this boundary and
does not consume the shear as a passport theorem.

## H3 and the eleven-row inventory

H3 explicitly supplies the literal normalized packet-13 cell
\(q=3,\ell=0,r=2\), maximal degree-six opposite face, finite-face
normalization/prefix data, nonzero direct residual, separated finite roots,
submersion and reduced fibers, finite smooth contacts, no common polar
component, and inherited opposite-infinity budget 24. These are precisely the
fixed-cell premises used by the cited partition nodes. They are not derived
from H1 or H2.

The checker generates the integer partitions of six exactly. The table has
the eleven rows

```text
[1^6], [6], [5,1], [4,2], [4,1,1], [3,3], [3,2,1],
[3,1,1,1], [2,2,2], [2,2,1,1], [2,1,1,1,1].
```

The graph status audit agrees with the candidate:

* `[1^6]` is `CONDITIONAL` through the smallest-polar-budget node.
* `[6]` and `[5,1]` are `INDEPENDENT-PASS` through the two R27 exclusion
  nodes.
* `[4,2]` and `[4,1,1]` are `INDEPENDENT-PASS` through the two R30 synthesis
  nodes.
* `[3,3]`, `[3,2,1]`, and `[3,1,1,1]` are `INDEPENDENT-PASS` through one
  triple-partition synthesis node. This is one node covering three rows, not
  a duplicate count.
* `[2,2,2]` and `[2,2,1,1]` are `INDEPENDENT-PASS` through their R30
  completeness syntheses.
* `[2,1,1,1,1]` is `CONDITIONAL` through the fiber/delta filter.

Thus nine rows have independent-pass node status and two remain conditional.
The independent status of a repeated-root synthesis does not erase its
conditional packet dependencies, especially the inherited 24-unit budget and
the source-to-chart placement. The candidate keeps those evidence classes
visible instead of promoting the two conditional leaves.

The row conclusions are correctly stated as fixed-cell consumer conclusions:
the squarefree row uses the 27+30 polar budget and affine length 24; the
repeated-root rows use their reviewed position-honest allocations, degree or
rank-drop charts, and fiber/delta controls. The actual odd Q rectangle adds
no new exclusion and is not used to fill a missing partition calculation.

## Source and passport boundaries

The candidate's first unsupported implication is correctly identified. It is
not justified that an arbitrary literal q=3 RNS passport/source can be put,
by the allowed operations, into the H1--H3 packet with its maximal face,
actual scale, direct nonzero residual, removable prefix, separated roots,
submersion/reduced fibers, finite contacts, and inherited 24-unit budget.
The graph's `R27_Q3_SOURCE_TO_CHART_BRIDGE` and
`R27_Q3_SUBMERSION_COUPLED` remain open. A conditional diagonal-normalization
lemma is not this source bridge.

The listed exclusions of `lambda=0`, collisions, other cells/passports,
`r>2`, `ell=1`, the immersed endpoint, and unrestricted JC2 are accurate.
In particular, an odd actual (s) is not identified with the packet's
advertised scale or with the source parameter (r=2). The s=1 reverse shear
also leaves the normalized P-corner and therefore cannot be silently fed back
into this consumer.

## Verdict and first unsupported bridge

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: H1--H3 quantifiers; actual odd Q rectangle and target-side
  shear boundary; complete eleven-partition inventory; nine independent-pass
  rows versus two conditional rows; cited manifest/status/hash reconciliation;
  and all source/passport nonclaims.
FIRST UNSUPPORTED IMPLICATION: transporting an arbitrary q=3 RNS
  passport/source into the simultaneous H1--H3 packet, including the attained
  normalized P-corner, any advertised-to-actual scale identification, and the
  packet face/residual/prefix/submersion/budget hypotheses.
CONDITIONAL SUFFIX THAT SURVIVES: for one and the same representative satisfying
  H1--H3, the table is a faithful fixed-cell consumer inventory with nine
  independent-pass rows and two rows retaining CONDITIONAL status.
NON-CLAIMS: no source-to-chart theorem, no arbitrary-passport or
  advertised-scale result, no collision or lambda=0 closure, no r>2/ell=1 or
  immersed-endpoint result, no end-to-end q=3 theorem, and no JC2 conclusion.
REPAIR: none required. The only scope-sensitive reading is that H3 must hold
  for the odd representative actually consumed; the candidate already states
  that shears do not manufacture H3.
REOPENING CONDITION: prove the source/passport-to-H1--H3 bridge, or separately
  re-establish every H3 premise after choosing an odd target representative.
```

No `PLAN.md` or `docs/proof-graph.yaml` edit was made by this review.
