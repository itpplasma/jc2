# Control: the local torus-knot group alone admits the counting profile

Fable/Claude, 21 September 2026 (exact GAP control, author scope).

Theorem 1.1 of `02-result.md` (PASS-WITH-SCOPE) and the reviewed reduction
(`R1-TUBE/review-global-line-51b82ecf`) force, for one `A_(2h)` point with
`N>=1` nodes, `mu=2h+2`, `e=h+1`, and a local action of
`T(2,2h+1)=<a,b | (ab)^h a = b (ab)^h>` on the `2h+1` sheets of the missing
point's orbit with both meridians `(h+1)`-cycles. Question: is this local
datum already contradictory, so that (B1) could be settled by the local group
alone?

Answer: NO. `control_torus_local_action.g` enumerates, for `h=1..5`, all
`(h+1)`-cycles `b` (with `a=(1..h+1)` fixed) satisfying the torus relation
and generating a transitive group on `2h+1` points:

    h=1: 2 solutions (S3); h=2: 6 (A5); h=3: 24 (S7); h=4: 120 (A9); h=5: 720 (S11)

(receipt `control_torus_local_action.receipt.txt`). The examples have `a`
and `b` fixing disjoint `h`-sets and sharing no fixed point inside the orbit
(the common fixed sheet `omega_0` lies outside the orbit), exactly the
profile of Theorem 1.1. Hence any exclusion of the one-bad sector must use
global data (the node meridians, the ledger, the actual complement group or
the source embedding), never the cusp local group by itself. Consumer:
PLAN Q2/CR (one-bad sector), `02-result.md` residual (B1).
