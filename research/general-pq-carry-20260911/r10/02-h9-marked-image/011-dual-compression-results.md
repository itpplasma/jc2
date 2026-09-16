# Verified dual compression of the full finite source ideal

Evidence: exact finite computation; independent mathematical review pending.
Decision: FOLLOW THROUGH with the newly exposed linear constraints, retaining the complete quadratic ideal.

## Proven computation

The ORIGINAL 1012 nonzero source coefficient equations in the 197-coordinate marked contact fibre have been reduced by constant-coefficient Gaussian row operations over

    E=Q[beta]/(54 beta^2-36 beta+5).

The exact result is:

    row rank: 372;
    dependent input rows: 640;
    echelon generators: 24 linear, 348 quadratic;
    total nonzero terms in echelon generators: 118709;
    constant row: none.

Every one of the 1012 echelon/dependency derivations was reconstructed from the original source rows and checked exactly. Conversely EVERY original source row was reduced to zero by the retained echelon rows. Thus the two generating sets have equal E-linear span and equal polynomial ideal. This is not a necessary-condition relaxation and has not increased polynomial degree.

The original field of constants was not specialized to one beta root. All divisions were by nonzero constant elements with verified norm inverses; no free coefficient, rank-drop stratum or root-zero stratum was localized away.

The absence of a constant row proves that there is NO constant-multiplier certificate of 1 using the ORIGINAL 1012 source rows in this fixed normalized family. It does not prove that the ideal is proper: polynomial multipliers and subsequent nonlinear consequences can still produce 1. It does not construct a Keller point.

## Persistence and next exact move

`dual_source_rows.py` saves exact source provenance for every row and performs the reverse inclusion check. Reproduce after generating the full source equations with

    python dual_source_rows.py --batch 200 --restart
    python dual_source_rows.py --batch 200
    # Repeat until all 1012 rows are processed.
    python dual_source_rows.py --batch 0 --verify

Only trusted locally generated serialized states are accepted as inputs. The scripts do not access GitHub or the network. The proof-producing source code and this verified report are committed; large local coefficient caches are reproducible, not claimed to be committed artifacts.

The next computation solves the 24 exposed linear rows and substitutes into all 348 quadratic rows. Constant-row compression can then be repeated. Each stage must retain exact quotient equivalence and both beta embeddings. This is preferable to uncontrolled nonlinear degree growth, but it is not yet a uniform H9 mechanism.

## Sibling refresh

Main remains 2eee20e8262c66033c8242ba76061f175d71436d. R9-02 remains 7faefa21ac7f823ac82b38911da2a33fc925cd85; R9-03 remains a9400014f73d18326f96d9732910dd9bc56013e8. R10-01 was read at b3cb17332b2afc149b41d2ab7ad94670fbe1da2f, specifically 011-zero-flux-execution-and-resume.md. Its one-defect scheme also explicitly retains GD-EMPTY as OPEN. Newly discovered R10-07/R10-03/R10-08 branches are being inspected before any attempted final composition; their existence is not proof acceptance.

## Universal boundary

The arbitrary-corner positive-contact exclusion is still unproved. The exact-image theorems 001 and 003 and regular-centre exclusion 005 keep their stated scopes. This finite computation does not supply UniversalCollapse.
