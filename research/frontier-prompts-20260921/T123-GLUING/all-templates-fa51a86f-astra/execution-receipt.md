# Execution receipt

Session date: 21 September 2026. All commands below were actually executed
in the local tool container, not on a checkout of itpplasma/jc2.

Environment: Python 3.13.5 (GCC 14.2.0); SymPy 1.14.0.

## Commands

From this lane directory:

    python check_all_templates.py --output arithmetic-certificate.json > check_all_templates.log
    python check_germs.py --output germ-certificate.json > check_germs.log

Both commands exited 0. The arithmetic receipt reports
PASS_EXACT_ARITHMETIC_ONLY; the germ receipt reports
PASS_EXACT_POLYNOMIAL_IDENTITIES.

Additional exploratory commands actually run: exact positive-divisor
calculations for ab(10-a-b); symbolic expansion of the planar cap equation;
Jacobian and cusp-pullback calculations for the degree-four quotient control;
triangular elimination to its monic quartic; A4 and E6 Jacobians. Final
script receipts supersede the exploratory output and pin script hashes.

## Exhaustion and mutation specification

No loop scans mu to a selected maximum. The finite divisor list follows
from the proved nonzero integer ab(10-a-b). The profile bounds follow from
total intrinsic delta <=5. The cap equation is solved exactly for c9 with
arbitrary rational value, then tested for an admissible nonnegative integer.
The nonempty-tail linear equation is solved for every binary pair (A,B).

Mutation controls: erase the filling determinant (three numerical records
survive); confuse integral degree with weighted finiteness (E8 record
survives the weak checks but vanishes on the second axis); omit the quotient
order (the genuine degree-four control is miscomputed as 9/2); impose
retained normalization degree one (contradicted by the fixed-cusp k=2
instance and its symbolic all-k derivation). The same fixed cusp refutes a
fixed local Milnor defect bound.

## What did not run

No full repository build or Lean verification. No independent reviewer.
No finite-cover realization of the numerical degree-609 record. No proof
of the source-to-pair/cap adapters by the checker. No external-source
classification computation. No remote Git commit or push.

GitHub connector reads were made on pinned commits and main was re-resolved
and compared repeatedly. The exposed GitHub actions were read-only; plugin
discovery did not expose a write action. No credential search, forced update,
reset, or unrelated remote edit was attempted.

Patch validation results are recorded in the delivery-level
PATCH-VALIDATION.json. Applying that patch in empty temporary directories
tests new-file patch syntax and round-trip bytes, not applicability of the
mathematical proof or a full repository build.
