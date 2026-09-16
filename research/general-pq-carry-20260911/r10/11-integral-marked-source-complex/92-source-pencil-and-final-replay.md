# Source-pencil execution and final four-checker replay

2026-09-15. AUTHOR execution record; not an independent review.

## Source-pencil first execution

The actually executed command was

    python3 check_affine_source_pencil.py

It returned PASS 25, FAIL 0, SymPy 1.14.0. The executable identity is

    commit: fe2eebcebb87ad80422c3257329bc9d1df8e904a
    blob: ff1a18d3d00d13c0557deac68d40fc2f079a6624
    bytes: 3571
    sha256: b309703a58d39c65115a9f9e4a929a5d9280951a95762b880a932c718809ef29

The local bytes were checked against the connector-returned Git blob by
SHA1('blob '+decimal length+NUL+bytes). Its dependency is the already
verified literal compiler, blob bde4a69739bcb105d4b8acba2b97c94f62005eb7.

The controls verify the nonzero constant mark class on smooth coprime
corner examples, the two-column source presentation, the necessary
kappa-proportional quotient class, and survival of the P_b integral source
obstruction. They also verify BOTH lost-normalization falsifiers:
P=x with [y]Q=1 (one allowed kappa) and P=x with [y^2]Q=1 (none).
No quotient-source vanishing is misreported as a fixed normalized mate.

## Final replay after the mathematical notes were committed

All four programs were executed again locally from their unchanged,
connector-verified bytes:

    python3 check_integral_marked_complex.py
    python3 check_horizontal_idempotents.py
    python3 check_complete_kernel.py
    python3 check_affine_source_pencil.py

The final results were

| Program | Exact checks | Failures |
|---|---:|---:|
| check_integral_marked_complex.py | 500 | 0 |
| check_horizontal_idempotents.py | 129 | 0 |
| check_complete_kernel.py | 48 | 0 |
| check_affine_source_pencil.py | 25 | 0 |
| TOTAL | 702 | 0 |

The counts refer to distinct checks across the programs, not the number
of repeated runs. All first mathematical runs and the final replay passed.
The hashes and first executions of the other three programs are recorded
in 90-first-check-results.md and 91-extended-check-results.md.

## Evidence boundary

These programs test concrete algebraic constructions, source calibration
identities, exact polynomial divisibility, and fixed rational matrix controls.
They do not supply a universal H9/H10 nonvanishing proof. All general
statements rely on the written proofs in 01--09, which remain AUTHOR PROOF
pending independent review. The H5 full polar-image transfer retains its
explicit inherited scope, and B16/full-contact tests are not universal
emptiness claims.

No repository-wide validation gate, Lean run, independent referee acceptance,
controller registration or shared proof-status promotion was performed.
All GitHub operations used the connector; computation and hashing were local
and made no GitHub network requests. Main, max and sibling branches were not
modified by this worker.
