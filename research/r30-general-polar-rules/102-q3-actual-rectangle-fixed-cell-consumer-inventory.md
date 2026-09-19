# q=3 actual-rectangle consumer synthesis: fixed-cell partition inventory

19 September 2026. AUTHOR DISCOVERY / BOUNDED CONSUMER SYNTHESIS. This note
adds no new partition calculation. It records exactly what the reviewed
actual-rectangle/shear lemma 100/101 permits a fixed-cell q=3 consumer to
use, and what remains a source/passport obligation. It does not edit
PLAN.md or docs/proof-graph.yaml.

## Frozen consumer hypotheses

The consumer statement is conditional on the following package.

~~~text
H1  P,Q in C[x,y], J(P,Q)=1, supp(P) subset [0,4]x[0,6],
    [x^4 y^6]P=1.

H2  For an integer s>=1, the actual Q degrees are n=2s and e=3s, Q is
    supported in [0,2s]x[0,3s], and [x^(2s)y^(3s)]Q=beta!=0.  The selected
    representative has odd s.  The even-scale target descent of 100/101 is
    legal, but it is not a passport theorem.

H3  The literal normalized packet-13 source/face hypotheses hold:
    q=3, ell=0, r=2; maximal degree-six opposite face; normalized finite
    face root and removable constant prefix; direct residual lambda!=0;
    pairwise-separated finite roots; affine submersion
    (P_x,P_y)=C[x,y]; reduced compactified fibers; finite smooth contacts;
    no common polar component; and the inherited opposite-infinity budget
    24.
~~~

H1 is the attained-corner hypothesis of 100/101. H2 is its actual-degree
output plus the explicitly requested odd representative. H3 is not derived
by 100/101: it is the literal fixed-cell packet consumed by the reviewed
partition nodes. The actual rectangle/shear result preserves P, J, the
target subalgebra, and the actual support rectangle under its legal even
shears; it does not manufacture H3 or identify s with an advertised
passport scale.

## What is consumed under H1--H3

The table uses the graph evidence classes exactly. “Excluded under H” means
the reviewed fixed-cell implication can be consumed after all of H1--H3 are
assumed. It does not relabel a CONDITIONAL graph node as an
INDEPENDENT-PASS node.

| opposite-face partition | reviewed node/status | fixed-cell consumer conclusion |
|---|---|---|
| [1^6] | R27_Q3_SMALLEST_POLAR_BUDGET / CONDITIONAL | excluded by the 27/30/24 squarefree polar budget, conditional on H3 |
| [6] | R27_Q3_SIXFOLD_OPPOSITE_FACE_EXCLUSION / INDEPENDENT-PASS | excluded for lambda!=0 at the position-honest fixed cell |
| [5,1] | R27_Q3_FULL_FIVE_ONE_EXCLUSION / INDEPENDENT-PASS | excluded, including the translated root position |
| [4,2] | R30_Q3_FOUR_TWO_COMPLETENESS_SYNTHESIS / INDEPENDENT-PASS | excluded after the reviewed degree-<=2 B0 and projective linear-B allocation split |
| [4,1,1] | R30_Q3_FOURFOLD_ALLOCATION_SYNTHESIS / INDEPENDENT-PASS | excluded after the position-honest fourfold allocation split |
| [3,3] | R29_Q3_TRIPLE_PARTITION_SYNTHESIS / INDEPENDENT-PASS | excluded; reviewed fixed-cell maximum 22 |
| [3,2,1] | R29_Q3_TRIPLE_PARTITION_SYNTHESIS / INDEPENDENT-PASS | excluded; reviewed maximum 17 and fiber/delta suffix |
| [3,1,1,1] | R29_Q3_TRIPLE_PARTITION_SYNTHESIS / INDEPENDENT-PASS | excluded; reviewed maximum 14 |
| [2,2,2] | R30_Q3_TWO_TWO_TWO_COMPLETENESS_SYNTHESIS / INDEPENDENT-PASS | excluded after the exhaustive B0 zero-pattern split |
| [2,2,1,1] | R30_Q3_TWO_TWO_ONE_ONE_COMPLETENESS_SYNTHESIS / INDEPENDENT-PASS | excluded after same-fiber, generic g5/g6/g7, and rank-drop/delta splits |
| [2,1,1,1,1] | R30_Q3_TWO_ONE_ONE_ONE_ONE_DELTA_FILTER / CONDITIONAL | excluded by the reviewed fiber/delta capacity, conditional on H3 |

Thus all eleven degree-six partitions have a conditional consumer conclusion
under the full H package. Nine partitions are backed by
INDEPENDENT-PASS synthesis nodes; the squarefree [1^6] row and the
[2,1,1,1,1] row remain CONDITIONAL evidence even when their stated
hypotheses are supplied. Their conditional status must remain visible.

No fixed-cell row is strengthened merely because H2 supplies an actual Q
rectangle or an odd scale. Those degree/shear facts prevent an advertised
box from being confused with the actual one; the partition calculations
still consume the literal packet-13 source hypotheses and the imported
24-unit budget.

## Exact open source/passport implications

The first unsupported bridge remains

~~~text
arbitrary literal q=3 RNS passport/source
  => H1 attained normalized P corner
  => H2 advertised scale equals actual scale and supplies the odd
     representative
  => H3 packet-13 face, lambda, prefix, separation, submersion/fibers,
     finite contacts, and budget 24.
~~~

In particular:

* 100/101 does not prove that a passport source attains the [0,4]x[0,6]
  P-corner. It proves the actual-degree arithmetic only after H1.
* An even actual scale can be lowered by a legal target shear, but this is a
  target-side descent, not a source-to-packet or advertised-scale theorem.
  The s=1 reverse shear drops the P corner and is outside this fixed-cell
  consumer unless a separate global minimality argument is supplied.
* The maximal face, direct nonzero lambda, removable constant prefix,
  pairwise root separation, affine submersion/reduced fibers, and inherited
  24-unit budget remain hypotheses. The aggregate
  R27_Q3_SOURCE_TO_CHART_BRIDGE and R27_Q3_SUBMERSION_COUPLED implications
  remain OPEN.
* Root collisions, lambda=0, r>2, ell=1, the immersed g=1 endpoint, other
  source/passport cells, and unrestricted JC2 are outside this inventory.

Therefore the consumer synthesis is not an arbitrary-source q=3 theorem.
If any H3 premise is missing, the relevant fixed-cell conclusion cannot be
transported to that source.

## Dependency and hash manifest

Frozen base:

~~~text
ef4956d60b7dec34c8260ced4239edd66886a0a4
~~~

Reviewed actual-rectangle/shear dependency:

~~~text
8754314b08e46f34b3cdd9c84c0f3a7648752eac7b6b762fc2132c4e2b39d0c3  100-q3-extreme-degree-shear-descent.md
e34bf2de9a9b4b549aa1825f2e5e7cd8b151072a13989af00f6bf1a26c940d76  101-q3-extreme-degree-shear-descent-luna-review.md
0b2ce539f459423549f004f1446db4490fe11353642ed466ac8df61e7e114c76  check_q3_extreme_degree_shear_descent.py
~~~

Reviewed fixed-cell reconciliation:

~~~text
689c90dd7f1c74263e5010165b6c9bcd08aa816664754750f6163b04bf705d84  56-q3-all-partition-fixed-cell-synthesis.md
6c6e9df21cac92f3ceed26e5a61d108d17e1432fe6dd843a2455a78742b6a84a  57-q3-all-partition-fixed-cell-synthesis-luna-review.md
6279cb9d09506ad2dc1d343e13f19c926762bca2b3b4831ffa19e22376a4f058  ordered 37-path transitive fixed-cell manifest
563e805330f6e8f146a0c3865d8bc1f2aeb1ea7d5623d1ea64ce2c8add995561  docs/proof-graph.yaml
~~~

Representative fixed-cell note/review pairs, all byte-hash matched at this
base, are:

~~~text
[1^6]       1a969cc39a047430d1649a533f6774cde43f5b34105a2d813d23a9fd235240c4 / 457a9960daec57538fd73defe606d627d9efbb96cba81d727b300688448877f9
[6]         404be980c7bb3def5fe0ccb464d048c25e2fb134e84281c2e4272df5c8f1b8f5 / c022e5cfecba0c97c64d33b9f87a442b7efd505fa26738eb134155fa1566da10
[5,1]       246d55363c28c01685b9d1fce307628da5417922c8b3abf9b2217d5fd7a39b99 / c022e5cfecba0c97c64d33b9f87a442b7efd505fa26738eb134155fa1566da10
[4,2]       dfa8657df1dfc2d49dc7c9d9b9735124ad93e2a8d1de2b92e687e7ad7e649636 / 0dc30ba8de0ab8862b58b697e92bc1b9c7e1fbd4cf93637a7485c1be3aec69f5
[4,1,1]     a802df7f03a90d1420e9dfb890283f7e6f04be703c39c91370b48bfa98589d9a / fcd6e58d34bd0e30100ebd096067d4c51e96a25779f4523fcdcd50fd997cc267
[triple]    be64092ecf900f64f6d597ae74fd0f839dd590fbe5a23feec1afe8034f27f2da / 0237d8c7b48c84d7e2a50624a58ac599fde3491e625865a346dc2255f62037c8
[2,2,2]     77760b3a45443f318e7cb87d42f6a44bf69f290be610994dddcebc0dbcb07900 / e2eaeb2f8c96c0d0e2bbd5bc23c7a58af1c23b33574c463b77bb777ba2ae04a6
[2,2,1,1]   b5a6effc3c0a301c62dfd7549413044412de5473670849a5d11308736da7a9d0 / 6338a5b6122a3b3882d9cc0ab58bbe08603bbe7f2c2e64922d8293f6897e405e
[2,1,1,1,1] 960ff90f1d8a1ce5cd5ae7ccccbf781fcd1a56be7a0be037fb0f727684a02f5a / e2c3288e686fa7f9a04b51557a08fe169d088b972e5b5999e94c415a3b137079
~~~

## Replay receipt

The actual-degree checker and representative fixed-cell commands were run
from the frozen base:

~~~text
check_q3_extreme_degree_shear_descent.py                         PASS (6 checks)
check_q3_smallest_polar_budget.py                                PASS
check_q3_sixfold_opposite_face.py                                PASS
check_q3_full_five_one_hensel.py                                 PASS
check_four_two_linear_b_degree_drop.py                           PASS
check_q3_two-one-one-one-one_fiber_delta.py                      PASS
~~~

The remaining fixed-cell replays and the complete 37-path dependency list
are frozen by note 57's reviewed receipts and transitive manifest; this
candidate adds no new elimination.

## Result

MODE / RESULT: bounded consumer synthesis / PASS WITH SCOPE.

Under H1--H3, the reviewed inventory excludes all eleven degree-six
opposite-face partitions, with nine INDEPENDENT-PASS rows and two
CONDITIONAL rows. The first open implication is the arbitrary
source/passport to H1--H3 bridge, not a missing partition row. No
unrestricted q=3 theorem, source normalization theorem, or JC2 claim is
made.
