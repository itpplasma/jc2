# First exact execution record

2026-09-15. AUTHOR execution record, not independent review or project promotion.

Command actually executed locally, without repository networking:

    python3 check_integral_marked_complex.py

The local executable was byte-verified against the connector-returned Git blob:

    commit: 0cf11fcb46ebeb4b356d054528f0d275331d99ea
    blob: bde4a69739bcb105d4b8acba2b97c94f62005eb7
    bytes: 15242
    sha256: 47d0cee4543314999cff11d782189ee544ae6aac7035f4cafd1aba1f696b1d15
    SymPy: 1.14.0

The first mathematical execution completed successfully:

    PASS: 500
    FAIL: 0
    literal_chart: 323
    integral_descent: 79
    H5: 25
    bottom_moment: 25
    B16: 38
    positive_contact: 10

There was no failed mathematical run preceding this result. A syntax-only
check was performed before committing; before execution the contact leading
coefficient comparison was explicitly placed in its quadratic coefficient
ring, rather than incorrectly compared as a free polynomial in beta.

The checks reconstruct the literal Jacobian columns independently by
symbolic differentiation; verify the full chart multiplier and inverse
binomial dictionary; retain a zero source row on coefficient specialization;
accept actual automorphisms and zero-source compositions; detect forbidden
polynomial descent in the P_b controls; test all five requested calibration
interfaces and the delayed-column/nilpotent/square-character falsifiers.

The family nonvanishing theorem for P_b, its exact annihilator and the
component-principal-part theorem are written proofs in 02--03, not claims
inferred from the finite b=1,...,6 tests. H5's complete global polar-image
assertion remains an inherited, independently unreviewed input at the scope
stated in 05. The B16 checks verify the corrected polynomial identity and
both origin-sector marks, not all-d residual emptiness. The H9 control checks
reject that particular completed pair, not every coupled correction.

The reusable literal_complex compiler keeps all finite monomial rows from
a frozen support envelope, all affine mark rows, and the source slot. It
performs no coefficient fraction-field rank reduction. Its only rank tests
are over rational numbers on the two explicitly fixed P_b examples.

No full repository gate, Lean verification, controller registration or
independent referee review was executed by this worker. Universal H9,
universal H10 and unrestricted JC2 have NOT been proved by this execution.
