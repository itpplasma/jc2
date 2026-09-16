# Canonical-source checker execution

Status: exact finite regression only; not independent review and not a
universal H9 proof.

The prediction record was committed first at
`cd487d9de1964a5140bcd11ced0b8e10b3a2e7e1`. The checker was then committed
at `7c1f3480a5736b89510300dc156d9885a64999d5` and executed with Python/SymPy
using exact arithmetic.

Result:

    TOTAL 76 PASS, 0 FAIL; 0.827 seconds

All frozen predictions P1--P5 held. In particular:

- the canonical division operator had the predicted direct-complement degree
  behavior at every tested row, including the source resonance and later rows;
- arbitrary prescribed defect rows were reconstructed exactly and their source
  coefficients agreed with the canonical low-degree remainders;
- the homogeneous contact was correctly ACCEPTED as a zero-source-class
  hostile control;
- the angular-rescaling control reproduced the exact Taylor rows and exposed
  the predicted nonzero first source coefficient;
- both algebraic roots of the R9-02 contact were kept together modulo
  `54 beta^2-36 beta+5`; its defect degree is 16 and its complete chart source
  retains both extra rows.

No mathematical prediction failed. The universal theorem remains the exact
all-marked emptiness statement in `013-finite-marked-defect-consumer.md`.
