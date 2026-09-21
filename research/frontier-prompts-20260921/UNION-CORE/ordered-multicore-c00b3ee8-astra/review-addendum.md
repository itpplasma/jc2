# Incoming review and simultaneous node/collapse addendum

21 September 2026. AUTHOR REPAIR; focused independent review requested.

The independent review at
research/frontier-prompts-20260921/UNION-CORE/review-ordered-multicore-663c97d4/review.md
(blob d8c804d4a8236f55c5e8d093b405a60eb349472d) was read in full at
747cd6aeb3c4f46217f034389c14bf2288bcea81. It gives PASS-WITH-SCOPE to
our first proof at 8f3094a606c4183f4eb13fb7deb2a18b49722d64, including
its same-frame ordinary generation and source composition. It does NOT
review the new source-capacity paper or the changed proof bytes.

## Exact event absent from the first collapse paragraph

For r=3, k=2, take centres 1, theta, 3, where theta is the unique root
in (1,3) of

    90*u^3 + 65*u^2 - 400*u - 484 = 0.

The difference between f_1 and f_3 is exactly 4/27 times this polynomial.
At u=theta the outer components meet at three nonzero v-values, while
the middle component collapses at v=0. The three outer nodes are transverse;
the exact Sturm and squarefree checks are in check_ordered.py.
Thus the sentence that all outer trajectories extend collision-free over
every collapse disk needs this additional case. The review's collapse
reconstruction repeats that sentence; its simultaneous-node discussion
alone does not explicitly reconstruct a node occurring at a collapse value.
This is not a counterexample to the claimed source exclusion.

## Relative correction, without perturbing the input

At a simultaneous event, choose one small central fibre disk Delta about
v=0 and disjoint outer disks Delta_j about all nonzero node values. The
collapsing component has every puncture in Delta and participates in none
of the outer nodes. Section 2 of proof.md excludes triple outer collisions.
Shrink the base disk so all moving punctures stay in their respective
disks during the upper bypass, with an empty annulus at every disk boundary.

For all noncolliding punctures choose the isotopy over the whole base disk.
For the colliding sets choose their prescribed isotopies separately inside
Delta and the Delta_j, each fixed on its disk boundary. Their disjoint
supports give a simultaneous ambient isotopy of the complete punctured
fibre; its restriction to the upper base semicircle is exactly the actual
local root motion, not an arbitrary braid with the same labels. The section
point 0 stays fixed and the outside isotopy may be kept fixed on the
central boundary.

Every outer disk contributes the node half twist in its common stem.
In the actual global complement the based node commutator removes that
conjugation after matching travelling labels, as independently reviewed.
This step does not assume that its two meridians were already acquired.
The remaining central-disk motion has the same correction words in K_i
as in the original collapse proof. Since the supported outer moves and
central move commute before passing to the global quotient, applying the
outer node rules followed by the central rule loses no mixed correction.
Both the local group and source fixed set use the same original section
prefix. No node event is moved to another base value or charged as an
additional selected source point.

This supplies the explicit repair now inserted into proof.md sections 2--4.
The original proof remains reconstructible at its first commit; the review
file is preserved unchanged. The no-genericity simultaneous-event extension
is AUTHOR-PROOF pending this focused recheck. Do not automatically transfer
a review of the first blob to the repaired blob or the new capacity theorem.
