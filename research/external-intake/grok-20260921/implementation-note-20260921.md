# Theorem 34 repair implementation note

Date: 21 September 2026. Scope: the reviewed constant-leading `(3,4)` chart
only. No PLAN, proof graph, route ledger, promotion record, or nonconstant-
leading argument was changed.

The author proof now keeps the quartic coefficient `gamma(u)` after the
triangular cubic depression. Before using the five displayed Jacobian rows it
computes `[Z^5]J = 3 gamma'(u)`, so the hypothesis `J ∈ C[u]` proves
`gamma ∈ C`. The author checker and receipt now expose this row. The `Z^1`
checker label and residual were also corrected to test
`c1 + (2/3) d/du(2fg + kappa g + (mu/2)f) = 0`.

The proof now names the triangular chart automorphism `sigma` and applies
`sigma^(-1)` to the monic resultant equation before transferring integrality
from the normalized pair to the original literal pullbacks. Only after this
transfer does the consequence invoke the reviewed RL normality argument. The
constant-leading hypotheses and the residual with nonconstant `h(u)` remain
unchanged.

Validation from the packet root:

    python3 check_theorem34.py
    exit 0; normalization Z^5 residual 0; corrected Z^1 residual 0;
    resultant degree 6 with leading coefficient 2/729

    python3 review-theorem34-20260921/independent_oracle.py
    PASS: independent exact Theorem 34 controls
    assertions=26; python=3.14.6; sympy=1.14.0

No commit or promotion was performed.
