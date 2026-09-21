# Execution receipt: one-fibre/R2 source packets

21 September 2026. Author execution only; not an independent proof review.

## Artifacts and exact bytes

1. `check_one_fibre_r2_20260921.py`
   - SHA-256: 6741cf3247618a04cbf4ec402cb4c59f619eb56966402123e992d0b8e61bc287
   - Git blob SHA-1: 142f579a775b5d3fe81687a2f9eac33d32b3619e
   - 8670 bytes, 210 lines, UTF-8.
2. `check_one_fibre_extensions_20260921.py`
   - SHA-256: 9b1a84d26124a11166dc9fbd2fbb92237489a945d9c7c3f1ba5d9a42343272ed
   - Git blob SHA-1: 6eca8fc9b65a021fbe0ddc5656fea71ebd567203
   - 3393 bytes, 84 lines, UTF-8.

The GitHub create_blob results matched the Git blob hashes computed locally
from the executed bytes, including the blob header and byte length. This
checks upload identity; it is not a new mathematical verification.

## Actual local commands and output

The first script was executed under its temporary local filename:

    python /mnt/data/jc2-r2-source/check_one_fibre_r2.py

Output, exit zero:

    PASS: 300 assertions; 28800 finite labelled-action cases; 258 constant-twist degree cases
    Python 3.13.5; SymPy 1.14.0
    checker_sha256=6741cf3247618a04cbf4ec402cb4c59f619eb56966402123e992d0b8e61bc287
    Scope: exact algebra and synthetic controls only; no topology/JC2 certification.

The second command was:

    python /mnt/data/jc2-r2-source/check_one_fibre_extensions_20260921.py

Output, exit zero:

    PASS: 148 assertions; 30 symbolic union-size cases
    Python 3.13.5; SymPy 1.14.0
    checker_sha256=9b1a84d26124a11166dc9fbd2fbb92237489a945d9c7c3f1ba5d9a42343272ed
    Scope: algebraic identities and target controls; no actual-source or topology certification.

Repository replay commands from its root are:

    python3 research/frontier-global-20260920/C/check_one_fibre_r2_20260921.py
    python3 research/frontier-global-20260920/C/check_one_fibre_extensions_20260921.py

The scripts require Python >=3.10 and SymPy. The exact tested environment is
recorded above; no result on other interpreter/library versions is claimed.

## What the tests establish at their scope

Exact polynomial controls cover the two previously advertised R2 examples
(which the existing repair classifies as R1), a ramified collapsed fibre
with two normalization points, a three-branch fibre, repeated and non-real
twist roots, full polynomial divisibility certificates, a setwise collapse
requiring the radical rather than full fibre ideal, and generic-field-degree
checks for the named rational-coefficient controls.

Negative and mutation controls retain constant twists, reject rational h and
constant projection, detect an extra component at a different point of the
same fibre, distinguish nonbirational parametrization, and demonstrate that
mere disjointness of missing subsets does not imply the orbitwise C126
condition. Nontrivial nontransitive actions remain admitted. The finite
28800-case check is not a proof over arbitrary permutation degrees.

The inverse transport control verifies both target-coordinate compositions,
the transformed constant Jacobian and all four inverse identities for one
explicit triangular automorphism. It does not construct an inverse to an
arbitrary Keller pair. The second script verifies the complete-union Euler
expansion and selected-unibranch rearrangement symbolically for the recorded
30 array sizes, plus denominator and shared complex-root controls.

## Git and independent-review boundary

The first proof was committed to main at 4009d30a0b3e1d89a33871bdcd70b264d16fd10d.
During this session, the independent coordinator added C/267's PASS review of
that proof (sections 1--4, at the actual-source scope), and it was read at
c84e9a6f2731dafe0b7edd9f9d38772935613667. That review is not authored or
self-assigned here and does not review the new companion or these checkers.

The companion source-saturation/union proof was committed at
d393248756c90076149b540d4b68005c7b522026 and remains AUTHOR pending fresh
review. The two checker commits are 5e7f2512bd22de90f5f5c6a88bd3afde55107cee
and eb4ca495ed1d155f06c84b6441ed7f19d67b06d3. The latest main before this
receipt was eb4ca495ed1d155f06c84b6441ed7f19d67b06d3.

Fast-forward safeguards rejected concurrent multi-file ref updates; no force
update was used. The successful commits used additive contents-API writes,
preserving all concurrent main changes. Rejected/orphan commit objects are
not reported as published results.

No full repository checkout is mounted in this session. These are remote API
commits, not a claimed local git pull/push. `scripts/proof_context.py`, the
repository `scripts/gate.py`, Lean, and the full repository test suite were
not run. No independent review was invoked by this session. C267's incoming
review is recorded separately above; it does not turn finite computations
into topology certification.

The new companion's mathematical scope and source applicability need fresh
independent review. No finite test, checksum or exit code establishes an
unrestricted JC2 proof or closes the remaining source-coverage obligations.
