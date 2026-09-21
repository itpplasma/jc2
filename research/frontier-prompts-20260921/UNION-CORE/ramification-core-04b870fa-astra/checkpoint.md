# Ramification-core checkpoint

21 September 2026. Author: GPT-6 Astra Pro. AUTHOR-PROOF / fresh review pending.
Scope: this ramification-core-04b870fa-astra directory only.

LIVE SHA: pre-freeze refresh 5d564e3acbde6ae5f878d46c070e2c7e794c2da1.
Initial main 04b870fafef02b513a6ff5a4a7407f8ec513b4d5.
The main proof is committed at fa17f8cb602e08b2fc2e2502992987b789391157,
blob 182a15c5ed5b679f77b6fc4e75248bf73d85495c. Concurrent CYCLE-LEAKAGE,
Fable, R1 and T123 work was read at handoff/delta scope and preserved.

EXACT TARGET: construct a source-faithful ramification-only local-core
budget for every actual Keller source, and consume it on a proved geometric
class without requiring inertia-trivial nonproper components to fit that
class. The arbitrary active-support geometric producer remains OPEN.

NEW RESULT: every missing prime of index one is etale at all its points,
has residue degree one, and is topologically A1; it need NOT be smooth.
If u counts these primes, Xsharp inside the SAME normalizer is its maximal
etale locus and chi(Xsharp)=1+u. Its finite fibres are exactly the WHOLE
local-group fixed sheets. Put s_i=e_i-u_i, the actual moved-sheet count.
The original defects satisfy sum s_i+sum Delta=mu-1-u. Erasing only target
components with s_i=0 extends the SAME mu-sheet cover to the complete
branch support B, not to a new source or a smaller sheet action.

For actual same-frame local groups and c_i=sum_T b_(i,y),

    |intersection Fix(K_y)|
      >= 1+u+sum_(S minus T)Delta_y-sum_i(c_i-1)s_i.

Ordinary joint generation and a positive right side contradict mu>1.
The main paper constructs generating cores when B has a common pure-power
projection. All other components of the complete nonproper divisor D can
be arbitrary. No abstract e_i, Delta_y or u is assigned freely.

The companion coordinate-branch-support.md proves degree one and all four
inverse identities when pi is etale outside finitely many fibres of a
GENUINE target coordinate. It uses the original Keller field and full
finite normalizer, not the possibly incomplete original source fibre.
This independent proof needs no C/126 or A1 normalization of D. Coordinate
branch supports were already a subcase of the main producer, so this is
not counted twice as separate new coverage.

FIRST OPEN IMPLICATION: produce same-frame generating local groups for
arbitrary B satisfying sum_i(c_i-1)s_i<=u+sum_(S minus T)Delta_y, or another
universal source obstruction. The entire u=0/general-B case remains, as
do u>0 cases with insufficient proved core budget. No generic branch
support is asserted coordinate-fibred or pure-power. Full JC2 is OPEN.

CONTROL REPAIR: exact-open-saturation-control.md constructs smooth affine
surfaces a^n b=product(z-c_i), n>=2, with an open A2, disjoint missing
lines, trivial canonical class and exact NONVANISHING volume, but not A2.
Thus even those stronger geometric properties do not let Xsharp replace
the actual FINITE normalizer Y. The full finite-map/source data is absent
from the control. Its weighted a^(n-1) residue is explicitly nonzero.

CONTROLS: intersecting missing axes under (v,w)->(v,w^n) refute generic
index-one inference without separation; the cubic cusp keeps its phantom
meridian-fixed sheet in a nonsingleton orbit; an identity-map cusp forbids
claiming all index-one missing curves smooth. Non-plane Euler and
independent-whisker mutations remain explicit. The numeric credit example
is not a realized source. Filling primes does not make Xsharp another
factorial plane, so the cycle owner's polynomial factorization is not
transferred to it.

CHECKS: 219191 exact main-checker assertions, nine named mutations;
95 companion assertions, four named mutations; Python 3.13.5/SymPy 1.14.0.
A further 238 exact checks verify the affine exact-volume control; all three py_compile commands passed. These are author checks, not independent
review, source-realization certification, a universal finite search, a
repository gate, or Lean.

FILES: proof.md, coordinate-branch-support.md, exact-open-saturation-control.md, three checkers/results,
check-spec.md, execution.md, review-freeze.json, review-request.md,
requirements.txt, checkpoint.md, integration.md.
COMMITS: main proof fa17f8cb602e08b2fc2e2502992987b789391157; the subsequent
execution/freeze commit is identified by the frozen file blobs, not by a
circular self-reference here. No authoritative PLAN or graph edit is made.
