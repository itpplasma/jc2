# Executed checks (author receipt, not independent review)

Date: 2026-09-21. Python 3.13.5; SymPy 1.14.0.
Execution directory: /mnt/data/jc2-coverage (scratch, not a repository clone).

Final commands and observed results:

    python check_coverage.py > checks.json                         EXIT 0
    python check_coverage.py --mutate full-local > ... 2>&1         EXIT 1
    python check_coverage.py --mutate resultant > ... 2>&1          EXIT 1
    python -m py_compile check_coverage.py                         EXIT 0

The named negative executions stop at the intended assertions: full-local
loss 6 versus Delta 1, and altered resultant -67 versus -68. The positive
execution has embedded catches for the remaining stated mutations. The exact
receipt is checks.json; freeze.json pins its bytes and the executed checker.

Results include the three-node exhaustion and canonical rigidity of the
explicit (4,5) multibranch curve, 66,792 finite-set instances (5,482 meeting
the positive-capacity premise), 6,720 external-defect instances, and four
separate inverse identities for the displayed known automorphism. These
numbers describe regression tests, not an exhaustion of polynomial sources.

The prior initial checker revision had SHA-256
f6b8183b4079dc8ce4441a624118dae10df6e5ef80221428ccfbf28d6391a811.
Its positive receipt and both mutations ran before the rigid-profile extension.
The extension first failed an assertion because SymPy compared factored and
expanded expressions syntactically. Replacing that comparison by expansion
of their difference repaired the test. The final complete revision is
5be9dd0a13d973ed5fc44e8907c7bb8a7824ca19f90bd2ac50a88952e1f4e8ba.

No repository-wide gate, Lean, external CAS, floating-point root finder,
independent reviewer, or background agent job was run. No tool result is
being converted into independent proof status.
