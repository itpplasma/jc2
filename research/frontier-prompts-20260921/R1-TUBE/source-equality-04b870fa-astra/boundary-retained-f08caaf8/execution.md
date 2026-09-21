# Author execution receipt

21 September 2026. Executed in the current container, not copied from the
previous session. This is an author regression receipt, not independent
mathematical review.

Commands executed:

    python check_boundary_retained.py --output checks.json
    python -m py_compile check_boundary_retained.py

Final result: PASS-EXACT-COMPUTATION-SCOPED; 7,767 assertions passed and
12 deliberately false/mutation claims were rejected. Python 3.13.5,
SymPy 1.14.0. The detailed group census is all 720 permutations of six
letters, including all 36 block exchanges, 18 even and 18 odd.

Scope of checks: rational polynomial identities for 2<=e<=12 and selected
odd v; residual squarefreeness; local intersection and point-blowdown
controls; incidence invariants during chain deletion; finite connector
sign algebra; opposite-node product/genus ledgers; exact positive and
negative cyclic cover equations; odd-index class controls. The many chain
checks count incidence assertions, not proofs that arbitrary weighted
chains can be contracted to a smooth point.

NOT executed: actual source geometry, global normalizer topology,
independent review, whole-repository gate, proof_context.py, Lean, any
successful clone, any GitHub write or push. No local copy of the full
repository is present. The independent source/connector verification must
come from a fresh reviewer, not a relabelled execution of this checker.

Remote reads were synchronized at f08caaf8, be4b467a and a13ab3ab; compare
results were inspected and the concurrent global-line-reduction.md was
read. The publication-tool discovery and direct Git failure are recorded
in integration.md. Packaging and patch-replay validation are recorded in
the separate packaging receipt accompanying the delivered archive.
