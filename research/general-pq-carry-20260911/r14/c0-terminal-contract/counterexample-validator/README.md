# Exact C0 witness validator

Run the regressions with `python3 check_contract.py` (tested with Python 3.13.5 and SymPy 1.14.0). Actual result: 58 PASS, 0 FAIL. This is a bounded checker of the stated controls, NOT a proof of universal JC2. Source/mark/cap arguments are in ../contract.md and ../review-source-compiler-and-caps.md.

Run a submitted witness with `python3 validate.py candidate.json`. Exit 0 is reserved for an actually verified polynomial Keller collision. REJECTED or UNVERIFIED returns exit 2. No submitted candidate has passed.

Input has exactly five fields: field, P, Q, kappa, witness. A polynomial is a list of objects with `powers: [i,j]` (nonnegative integers) and `coefficient`. Rational coefficients are integers or strings such as `"3/2"`; floats and expression strings are forbidden. Duplicate monomials must be combined by the submitter.

For QQ, use `"field": {"type":"QQ"}`. For Q[a]/(f), use `"field": {"type":"number_field","minimal_polynomial":["-2","0","1"]}` for f=a^2-2. The polynomial must be monic and irreducible over QQ. Coefficients may be rational vectors in ascending powers of a; `["0","1"]` denotes a. The same field contains the coefficients, kappa and both points. No numerical root approximation is used or needed.

A collision witness is `{"type":"collision","points":[[x0,y0],[x1,y1]]}`. The two points must be distinct in the exact field and both coordinate images must coincide. First evaluator: manual rational-vector field reduction, sparse coefficient convolution and termwise evaluation. Second evaluator: symbolic differentiation/substitution and independent polynomial remainder over QQ. Both must agree, and the Jacobian must be the specified nonzero constant.

A generic-degree certificate is an admissible mathematical alternative but is NOT implemented in this executable. It returns UNVERIFIED and must receive a separate exact elimination/field-degree review. A bare degree integer or failed inverse search is never accepted. Unsupported fields, rational rather than polynomial terms, modular data and inexact numbers cannot be terminal witnesses.
