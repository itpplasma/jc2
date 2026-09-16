# C0 exact native and surface validators

Current replay: Python 3.13.5, SymPy 1.14.0. Run, from this directory:

    python3 check_contract.py
    python3 check_returned_lanes.py
    python3 check_native_chains.py
    python3 check_surface_constructor.py

Actual current exit statuses are all 0; assertion counts are 58, 59, 4332, 57. These are finite tests, not a universal proof. The arbitrary-Q sparse-family proof is in ../review-native-chain-extension.md. Current hashes and the repaired zero-input failure are in current-replay-execution.json. Earlier execution manifests describe the earlier commit snapshots; validate.py was subsequently repaired to use symbolic zero for an empty polynomial.

`python3 validate.py candidate.json` checks native polynomial lists and an exact collision. Top-level fields: field, P, Q, kappa, witness. Each polynomial term has powers [i,j] with nonnegative integers and an exact coefficient; duplicate monomials, floats and expression strings are rejected. QQ uses {"type":"QQ"}; a number field uses, for example, {"type":"number_field","minimal_polynomial":["-2","0","1"]}. Its monic defining polynomial must be irreducible. Rational integers/strings or ascending coefficient vectors specify exact field elements. A witness is {"type":"collision","points":[[x0,y0],[x1,y1]]}.

Evaluator one uses manual Fraction field reduction, sparse native Jacobian convolution and term evaluation. Evaluator two uses symbolic differentiation/substitution and independent QQ-polynomial remainders. Both must agree, the Jacobian must be the specified NONZERO CONSTANT polynomial, and the two points must be distinct with identical images. Exit 0 is reserved for a verified terminal collision. A generic-degree claim returns UNVERIFIED (exit 2): that admissible mathematical certificate route is not implemented and requires separate exact elimination review.

`python3 surface_validator.py surface-pair.json` accepts {field,F,G}. Terms use powers [q,w,r] with w exponent at most one, the canonical monic normal form in B4. The script computes every coefficient of the full bracket residual, then decodes native P=F(phi4)/4, Q=G(phi4) and checks the fixed points (1,0),(-1,-2) through BOTH native evaluators. Both bracket one and the native terminal witness must pass. No actual pair has passed; a sum of brackets or a Jacobian checked only at the two points is insufficient.

`bounded_coefficient_system` in surface_validator.py exports the full finite normal-form bracket equations for any supplied supports; the included 16-variable/19-equation calibration is NOT solved. This is an independent sufficient search route, not complete H6 coverage. No derivative/endpoint/source generator may be dropped from a separate H6 compiler on its account.

No full checkout, repository-wide gate, upstream full-suite run or Lean build is claimed by these scripts. The two exact X1 source imports in check_returned_lanes.py are pinned by Git blob hash; changing them requires a new review, not bypassing the hash check.
