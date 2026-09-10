# Independent review of the bounded target two-lower search

VERDICT: PASS, for the exact finite family and Q rectangle specified below.

Integration base supplied by the controller:
`182b2401e6e5dcfd9b9847d394920fa721e2d1b1`.

Frozen inputs:

- `sparse/two_lower_target.py`, SHA256
  `7cf1d39868cd9eb3b3c5956c59a92d6522b5e7c8b9412d81d36debaa3c92648f`.
- `sparse/search.py`, SHA256
  `0119d5c8b7179339dd18d949d0a3bd622ae85bcd2e0c0a7bbb67e7dcb8f63607`.
- `sparse/two-lower-target-certificates.json.gz`, SHA256
  `e49fc6855e950fa9f5f5275f8e549dfbc533c961bf71e8ab75fa58faa593d880`.

The independent verifier imports no search code and performs no Gaussian
elimination. It checks the exact dual identities directly. For a functional
weight at output monomial x^e*y^f and a source term c*x^r*y^s, the only
possible contributing Q monomial is x^i*y^j with i=e-r+1,j=f-s+1.
Its bracket coefficient is c*(r*j-s*i). Summing these contributions
within the Q rectangle gives the functional applied to every bracket.
All sums are exact rational numbers.

Every one of the 15,664 certificates takes value one on 1 and annihilates
all 2,989 Q monomials with 0<=i<=48,0<=j<=60, including the constant.
Thus 46,819,696 monomial identities hold, with absent sparse entries
identically zero. By complex linearity these certificates exclude every
complex-coefficient Q in the rectangle with Jacobian one. Rescaling Q
also excludes any nonzero constant Jacobian in the same rectangle.

Independent enumeration verifies exact coverage: P=x+x^32*y^40 plus two
distinct monomials chosen from the 89 exponents in [0,6] by [0,12] except
(0,0),(1,0), each with coefficient independently +1 or -1. The count is
4*binom(89,2)=15,664. No duplicate or missing case was found. Coverage
checking is separate from certificate verification.

To test the inverse-lookup algorithm against an independent behavioral
oracle, SymPy directly differentiates the full P and every Q monomial
for six deterministic cases. Each resulting bracket is paired both with
its actual certificate and a synthetic functional having nonzero outputs.
All 35,868 direct pairings agree with the sparse adjoint calculation.
The positive case P=x,Q=y confirms that a true mate is not excluded.
Changing a certificate's weight at x^31*y^40 while preserving its value
on 1 produces the predicted nonzero pairing 32 with Q=y and is rejected.

`two-lower-verification.json` records exact input hashes, verifier hash,
counts, sample indices and successful sanity controls. Inputs were checked
for stability throughout execution.

FIRST BAD BRIDGE: none at this bounded scope.

NON-CLAIMS: This does not quantify over arbitrary lower coefficients,
other lower supports, or Q beyond the fixed rectangle. Unlike the separate
one-lower theorem, no argument here removes these restrictions. No result
about the subsequent larger distributed search is included in this audit.

REOPENING CONDITION: Additional cases need their own certificates and
independent verification. A claim at all mate degrees requires a new
mathematical degree bound or obstruction.
