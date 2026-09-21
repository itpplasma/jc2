# Exact regression checkpoint

2026-09-21. AUTHOR-TESTED; no independent model review; unrestricted JC2 OPEN.
Theorem checkpoint: 6574359f1c0789d08c91a542dfc6e8eced9b7503.
Integration base refreshed to 1b2703f9d467f5631c5b22b824ea952789432ea6.
The intervening T123 source-forcing/02 packet is preserved and not edited.

Executed locally with Python 3, standard library only:

    python3 check_parity_spectral.py --binary-max 4 --weighted-max 3

Result: PASS, all 85,833 matrix records checked (overlapping alphabets are
counted as separate test records). Binary n=1,2,3,4 counts: 2,16,512,65536;
odd determinants: 1,6,168,20160; accepted: 1,6,114,3480. Entries in {0,1,2},
n=1,2,3 counts: 3,81,19683; odd determinants: 1,16,3048; accepted: 1,6,114.
Recorded execution time in this environment: 1.271 seconds, not a benchmark.

The specification is rho([0 C;C^t 0])<=2 and odd determinant. The checker
uses exact rational positive-semidefiniteness of 4I-C^t C and bit-row Gaussian
elimination over F_2. A separate graph-shape recognizer checks the conclusion;
it never calls either spectral or determinant tests. Bareiss elimination
checks integral determinant +-1 on accepted records and the named controls.
No floating-point eigenvalue threshold or graph census is used as a proof.

Positive controls: A2, E6, E8, disjoint A2+A2. Negative controls: double edge,
triple edge, four-cycle, D4, affine E6/E7/E8 and the just-supercritical E10
spider with arms (1,2,6). E10 has determinant 1 but fails the EXACT spectral
bound; rounding near two is not allowed.

Mutation guards:

* det!=0 over Q instead of odd determinant wrongly keeps the double edge;
* dropping the spectral bound wrongly keeps E10;
* asserting connectedness wrongly discards the valid matrix I_2;
* using signed M=I_2 instead of geometric C=[1 2;0 1] passes the wrong spectrum
  test. These matrices obey parity and |M|<=C, but are a MATRIX-ONLY control,
  not an asserted surface realization or Keller map;
* the PSD code explicitly tests singular zero pivots, distinguishing
  diag(0,1) from [0 1;1 0].

The author's proof remains in 01. This finite run is not the all-size proof,
not an independent review, and not source production. Repository-wide
verification scripts were not executed: this session has API access and a
standalone local scratch directory, not the shared researcher checkout.

Next mathematical work: separate the true polynomial-infinity hypotheses
from mere homological quasi-unipotence, and seek an actual-source adapter
without taking over the active specific E6 marking proof.
