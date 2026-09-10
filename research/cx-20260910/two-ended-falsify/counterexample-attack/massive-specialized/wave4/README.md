# Restored coefficients after the adaptive-row theorem

This wave incorporates `research/row-template-restoration-20260910` at main
`16ff0b8`. The general theorem excludes `A=D^p+R` whenever
`beta > ceil(q/p)*deg(R)`. It supersedes further fixed-template fitting as a
route to a universal statement, but it does not settle colliding first-order
rows outside that inequality.

`distinct-orders.md` sharpens the sufficient inequality to the exact condition
used in the proof: distinct first negative orders inside the tail range. It
proves that for `p<q<=2p-2`, odd `beta`, every positive approximate-root
remainder degree below `beta` is excluded. This covers all sub-`beta`
remainders for `(6,9,beta=9,11)` and `(8,12,beta=13)`. The actual
approximate-root remainder must be computed after retaining the terminal
coefficient; the visible degree of one restored monomial is not enough.

## Completed evidence

All 90 wave3 one-coefficient certificates were downloaded and replayed. Every
tested coefficient makes the old fixed minor nonconstant. This is consistent
with, and weaker than, the exact structural counterexample now on main.
`interior-replay.json` records SHA-verified results and an independent
division-free determinant replay.

All 16 heuristic proof-min jobs completed and reproduced exact certificates on
the old sparse factors. They all returned the already known fixed template,
after 594,455 total search iterations. `proof-miner-replay.json` records their
SHA and exact checker results. Because the new theorem supplies an exact
structural counterexample to universal persistence, these fits are retained as
fixed-locus evidence only.

## Constrained open-range experiment

`constrained.py` restores an original monomial, retains the affine high
coefficient and allows the terminal coefficient to vary. It computes the
entire complex preliminary locus over `QQ`, stratifies every parameter factor,
and checks every surviving linear terminal locus against all effective tail
columns. A high-parameter-zero component with free terminal coefficient is
checked by exact maximal-minor gcds rather than silently discarded.

For `(p,q)=(6,9)`, 24 initial slices in the first three restored degrees beyond
the earlier interpretation all close. Across their factors, 36 are excluded
by preliminary equations, 12 by a full-tail unit minor, and 24 free-terminal
fibers by maximal-minor gcd one. These are exact whole-line exclusions for the
specified fixed coefficient slices. They are not a simultaneous-interior
theorem.

The classification must use the full remainder degree. Since the retained
high direction is `t^(p+1)`, a restored `t^2` term still belongs to a line with
remainder degree at least `p+1`. Earlier scratch language treating its degree
as two was corrected before integration. `make_cases.py` records the corrected
degree and generates only cases outside the adaptive theorem.

`check_constrained.py` compares 3,653 coefficients against independent finite
binomial products in three sectors and includes a genuine common-power control.
`verify_constrained.py` replays all completed factor certificates. Any
unresolved larger-sector computation remains unresolved; timeout is not an
exclusion.

The first four local `(p,q,beta)=(8,12,13)` attempts reached exact algebraic
factors but timed out during lifting after 600 seconds. The original
consolidated jobs then closed all 40 `(6,9)` slices and left the 20 `(8,12)`
slices in lifting or unresolved states under the old solver. `launch.json`
records their source and manifest hashes; submission itself is not computed
coverage.

No slice has produced a surviving full tail system, so original `Q` descent,
the complete plane Jacobian identities, and noninvertibility have not been
reached. A modular rank event or a zero of one determinant is not a Keller
counterexample.

## Fast lifting replay

The original constrained solver can spend its whole budget factoring a
degree-about-630 repeated resultant before using the remaining tail minors.
`constrained_fast.py` performs two additional exact minor-resultant gcds first.
For the timed-out `(p,q,beta)=(8,12,13)` slices, this reduced the projection
degree from 628--632 to 80--87 and made the remaining factorisation and
terminal-line check finish in about 1.3 seconds per slice. All 20 corrected
`p8q12` slices, including both signed directions, returned
`ALL_COMPLEX_LINE_EXCLUDED` in a fresh `uv`/python-flint replay. The compact
SHA-recorded ledger is `fast-replay.json`. A 16-worker acluster replay with
3,600-second task budgets (job `21750309`) independently verified all 20 task
receipts and all 20 output exclusions; the raw outputs remain on the cluster.

This is an exact acceleration of the same necessary complex affine-line
calculation. It adds no new source-descent or Keller conclusion; the excluded
slices remain fixed restored-coefficient families.
