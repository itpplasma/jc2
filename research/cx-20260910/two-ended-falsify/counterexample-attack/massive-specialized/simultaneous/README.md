# Shared-parameter necessary test

`sieve.py` accepts a JSON object with `alpha`, `beta`, `a`, `b`, twelve
`coefficients` (integers or rational strings), and nonzero rational `points`
in the original Laurent parameter z. It stacks every high-tail row through
n-2 with the same twelve effective Magnus constants. An exclusion contains
an exact rational dual functional, replayed before it is returned.

This is an early necessary test for a fixed first component. A surviving
sample system is unresolved: the scalar row with nonzero eta, all Laurent
identities, Q descent, original Jacobian and noninvertibility still require
their existing checks. No interpolation completion claim is made for this
partial system or for an arbitrary number of z samples. The separately
reviewed m+n bound concerns the scaled polynomials and samples in x.

Run `python3 simultaneous/check.py` from the parent directory. Its 419
checks compare against independently expanded binomial products at two
rational samples, including negative Magnus powers, and a separately
solvable pair of fibers with inconsistent shared parameters. These are
behavioral controls, not an independent replay of future search results.

This implementation uses only Python's standard library and existing local
algebra. It introduces no external theorem or code dependency.
