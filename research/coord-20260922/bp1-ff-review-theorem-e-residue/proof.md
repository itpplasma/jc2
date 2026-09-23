# Theorem E residue: neighbourhood-group controls

**Status: EXACT-COMPUTATION-SCOPED no-go for local data; FF(C) remains OPEN.**

The mathematical contract is the reviewed theorem-E reduction in
`research/coord-20260922/existential-generation/`: E1 gives `D<=0` for a
transitive genuine common-tube generated action, while the actual Keller
source has `D=1+u>0`. The independent review does not certify the present
neighbourhood-group models or their braid input.

`timeout 120 python3 check_ng.py` verifies the explicit N1 model at `mu=4`
and the E6 block models `F_s` for `s=1..4` (`mu=5,9,13,17`), each with one
through three node letters. The actions satisfy their local relators and the
node rule, are transitive, and have `D=1`. A separate GAP check of the exact
N1 and E6 relators, supports, commutation, and transitivity for `s=1..4` is
replayable from `logs/gap-crosscheck-20260924.in.g`; its output is in the
adjacent log. For `s>=2`, the full image order was not enumerated; the
transitivity check is by orbit computation.

These are actions of the neighbourhood group built from local singularity
groups and node letters. They are not counterexamples to FF(C), which
quantifies over actions of the full complement group. The first gap is the
global thimble relations: determine whether they kill these actions, or
construct actual full-complement actions with `D>0`. No source is constructed.
