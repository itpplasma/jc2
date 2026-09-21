# Exact-check specification

The paper proof is `proof.md`; the independent executable control is
`check_branchwise.py`. It does not call a topology prover or an external
service. Python >=3.11 and SymPy 1.14.0 are sufficient.

## Reproduce

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python check_branchwise.py
```

Run these commands in this packet directory. The last command recomputes all
79 assertions and matches the deterministic `certificate.json`. Use `--write`
only to regenerate a certificate intentionally; review the resulting diff.
Python and SymPy version strings are provenance, not mathematical fields.

## What is certified

The Laurent coefficient routine uses formal residue identity (6) and the
coefficient recurrence for P(w)^alpha. The scan bound (5) is proved from the
trace-index formula; negative exponents are retained. The matrix tests give
entire nullspaces, not a search among candidate directions.

The infinity matrices use every monomial in the actual coordinate SERIES
below a separately supplied conductor. Cutoffs 6, 14, 24 and 30 are justified
in the paper. The deliberately short cutoff 7 is a falsification control,
not an accepted conductor. Degree-s directions raise ValueError rather
than being silently truncated to a fixed-degree matrix.

The two degree-(6,9) examples are certified by complete divided-difference
resultants, their exceptional factors, unique rational partners over the
squarefree residual quotient, equality of p/q values, non-diagonal partners,
and transversality. The exceptional cusp/smooth collision is separately
checked; the cancelled penultimate subresultant is NOT valid there.

The degree-(6,15) control uses the exact two-branch conductor exponents
(4,2), the full six-dimensional normalization jet space and its local-algebra
columns. The result is V=span(1,p,p^2), although the individual branch ring
allows H. A single factor fails finite membership; its square succeeds but
has prohibited degree s and cancels the top term at parameter -1.

Finite controls also test loss of primitivity, a=0, noncoprime d/k,
non-module behavior, wrong-frame local subgroup generation, a transitive
cyclic action without a retained fixed sheet, an exact nonmonomial example
of G, and persistent tangency when G1 is removed.

## Not certified by computation

The 79 assertions are NOT a proof of all parameter values, generic-profile
coverage, the marked product, relative collar extension, van Kampen action
transport, or Theorem G. Those require the paper argument and independent
review. Neither supplied curve is a Keller map or counterexample.
