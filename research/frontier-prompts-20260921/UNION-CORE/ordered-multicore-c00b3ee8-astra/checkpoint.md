# Ordered multicore and source-capacity checkpoint

21 September 2026. AUTHOR-PROOF; independent reconstruction pending.
Owner: UNION-CORE/ordered-multicore-c00b3ee8-astra only.
Initial main c00b3ee87ca731c3283ab6dac544fc3e75a7a97d.
Last dependency refresh 747cd6aeb3c4f46217f034389c14bf2288bcea81.

EXACT TARGET: close arbitrary intersecting nongraph complete nonproper
support for an actual Keller source. That universal target stays OPEN.
This checkpoint contains two proved author candidates at the scopes below.

RESULT A: proof.md constructs ordinary jointly generating full local
groups, using one section path and one core per component, for arbitrary
h>=2, coprime r>k>=1, and distinct nonnegative real centres a_i in
(a_i+t^r,t^k*(t^r+(1+k/r)*a_i)). Matching infinity roots have equal
nonnegative Puiseux polynomial parts. Actual node commutators remove
crossing conjugations; collapse corrections belong to the newly acquired
local group. Simultaneous nodes AND a simultaneous node/collapse are
handled in disjoint fibre disks. The actual C/287--288 budget excludes
all original field degrees mu>1. Common complex affine/shear images are
included; arbitrary complex centres are not silently realified.

RESULT B: source-capacity.md gives a different source obstruction with no
joint-generation hypothesis. Let I_i be the sum of analytic branch
multiplicities minus one. Actual rational nonnegative weights satisfying
sum_y lambda_y*b_(y,i)>=1+I_i for every component and L=sum lambda<=1
force (1-L)*mu<=1-sum I_i. Hence sum I_i>=2 is impossible, as is sum I_i=1
with L<1. The base local-capacity lemma is credited to BP21 and the existing
R1 source-index paper, not rebranded as new. The new dual certificate is
consumed on the SAME family with arbitrary distinct NONZERO COMPLEX centres:
k>=2 and h*k<=r; or k=1 and r>=h+1. Opposite-centre infinity walls and
cusp/multiple-point coincidences are included without deformation.

FIRST OPEN IMPLICATION: arbitrary complete divisors need not admit the
ordered family, and need not have a source-capacity certificate. Within
the complex-centre family the numerical argument leaves k>=2,h*k>r and
k=1,r<=h; zero-centre cases only enter the separate ordered theorem.
No universal acquisition, realification, JC2 closure, or unrestricted four
inverse identities are established. Keep the universal parent OPEN.

CHECKS: check_ordered.py passed 5604 assertions with 12 mutations;
check_capacity.py passed 4895 assertions with 9 mutations. Python 3.13.5,
SymPy 1.14.0. Both final replays matched the committed result bytes; both
byte-compilation checks passed. These are author tests of finite algebra,
Sturm counts, meridian formulas and exact numerical certificates, not
independent topology review or universal computational coverage.

REPAIR: the first proof checkpoint omitted the possibility that a crossing
of other components occurs at a selected collapse value. The current proof
explicitly factors the bypass into disjoint central and outer node motions.
The new exact algebraic-centre control detects the omitted case. The first
5600-test receipt and its frozen hashes are superseded by the current
5604-test run, not silently certified as the same artifact.

COMMITS: first proof 8f3094a606c4183f4eb13fb7deb2a18b49722d64, integrated
by a non-force update. The subsequent repaired proof/capacity/checker commit
is identified by review-freeze.json rather than a circular self-hash.
No coordinator-owned PLAN/graph or other author's files were modified.
An independent review of the FIRST proof arrived at 747cd6ae and was read
in full: PASS-WITH-SCOPE. It does not cover the new proof bytes or capacity
paper; review-addendum.md requests the simultaneous-event recheck. No
independent reviewer was invoked by this worker; no gate or Lean run is claimed.
