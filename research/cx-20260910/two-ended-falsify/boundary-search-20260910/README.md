# First changed carry boundary search

This packet searches the next two scalar sectors after the nonzero-carry
classification: `(beta,deg R)=(9,14)` and `(11,17)`, corresponding to
`(beta,s)=(9,5)` and `(11,6)` where `deg R=beta+s` and `2s>beta`.

For each sampled monic `D` and `L`, and arbitrary `E` of degree below `beta`,
the search forms `A=D^6+LD+E` and solves every tail equation
`T_1,...,T_(6 beta-2)` for constant Magnus coefficients with `a_9=1`.
The first pass solves the linear system over a good finite field as a fast
filter. A finite-field inconsistency is recorded as search evidence only,
since a rational solution can have a denominator divisible by the search
prime; a consistent sample is only a lead and is never called a survivor.

The initial run uses both dense and one-monomial sparse samples. Its compact
ledger and deterministic record digest are in `evidence.json`.
The exhaustive one-lower-monomial family, with both signs for every nonzero
coefficient, was then replayed over exact `QQ`: 9,492 cases across both
sectors, with zero consistent tail systems. Its compact ledger and replay
digest are in `evidence-exact.json`; the enumerator regenerates the individual
cases. This is computational evidence only. The
changed regime still requires a new polynomial-part/carry proof retaining the
terms that become polynomial when `2s>=beta`.

## Reproduction

    python boundary_search.py --samples 1000 --prime 1009 --output evidence.json
    python exact_exhaustive.py --workers 8 --output evidence-exact.json
    python check_exact.py

The implementation uses only the standard library. `check_exact.py` compares
an independent `Fraction` recurrence and QQ elimination against the modular
compiler on four controls. These are computational checks, not a proof or an
independent mathematical review.
