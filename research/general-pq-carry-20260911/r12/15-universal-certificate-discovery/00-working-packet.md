# R12-15 exact universal certificate discovery

Base main: 4e547206fa4cb54efb3dbe521851959da1bd8575.
Branch: worker/r12-15-universal-certificate-discovery-20260916.
Scope: computation support for R12-01/02/03/10/12, not independent promotion of H9/H10.

## Frozen working packet (before computation)

TERMINAL CLAIM: Find coefficient-ring identities and certificate generators valid at every contact degree and row depth. The proposed first object is the exact change of the R10 canonical source at row j when the degree-<d part of the same global defect row is varied. Retain all later nonlinear source terms and all original marked descent equations.

ESTABLISHED INPUT: R10-01 notes 001,003,004,005 provide the row equations e=B'U+MBV and sigma=C(U'+(S-j)V)+R, a prescribed-unit Bezout inverse for B' modulo B, and canonical remainders of degree <d-1. R10-04 notes 01,03,05 specify the full raw H10 map, source block and existing minor cover. R11 key note 02 is structural, not a closure theorem. PLAN, proof graph and R11 integration were read at the pinned base.

FIRST GAP: No certificate currently shown here annihilates the COMPLETE marked raw H10 map or excludes every full H9 source fibre. A source-response subblock certificate may be transported only with a proved full-system elimination identity.

PREDICTION P1: For any degree-d polynomial B with unit leading coefficient, put theta=d(S-j)/M and H_j(U)=U'-(theta/d)quo(B'U,B), on U of degree <d modulo constants. In bases z,...,z^(d-1) and 1,...,z^(d-2), H_j is upper triangular with diagonal k-theta. Its determinant is product_(k=1)^(d-1)(k-theta), regardless of interior coefficients, collisions or nilpotents.

PREDICTION P2: Because differences of diagonal entries are nonzero integers, H_j admits a unipotent triangular similarity to that diagonal matrix over the literal Q-coefficient algebra, without inverting any k-theta. Its cokernel is cyclic with annihilator/Fitting generator the displayed product, using Chinese-remainder idempotents. This should retain a nilpotent perturbation theta=k+epsilon, epsilon^2=0, rather than silently specialize epsilon to zero.

PREDICTION P3: At theta=k in {1,...,d-1}, a normalized left separator is coefficient_(z^-1) of r(z)*(B/lc(B))^(-k/d). This means only a finite binomial expansion at infinity, NOT a rational-globalization claim. The right kernel is the nonconstant polynomial part of (B/lc(B))^(k/d).

PREDICTION P4: At successive rows the source map is polynomial and triangular in these defect coordinates. Its block Jacobian determinant factors at ALL depths. Nonresonant row coordinates may be eliminated by unit pivots with every nonlinear later term and every global mark substituted, not discarded. Possible source-response resonances occur only for 1<=j<S, at M | d(S-j). The source row j=S must retain its constant and is not a singularity of this response block.

FALSIFIERS: Direct polynomial division disagrees with the matrix recurrence; the finite residue fails to annihilate a column; a repeated-root or dual-number test invalidates an allegedly all-ring identity; a required inverse is not a prescribed unit; response coordinates are mistaken for freely variable globally marked coefficients.

CONTROLS: B=z^d and translated repeated-root B are valid OPERATOR controls but not actual unit-source contact fibres when B' fails to be a unit modulo B. The R10 calibration B=-3*z^2/4-1, m=2,n=3,D=E=1 must recover row-2 response resonance and retain the exact quadratic source obstruction (lambda^2). Automorphism, completion, fixed-row and invalid naive-place controls remain mandatory scope restrictions.

FORBIDDEN INFERENCES: no generic rank promotion, fraction field of coefficients, reduction of nilpotents, arbitrary low-row truncation, independent endpoint germs, fixed-V termination, or naive place balance. A universal response determinant is not a universal H9/H10 exclusion certificate.

CHECK: independent exact matrix/long-division/binomial oracles; symbolic parameters and all-degree proofs; small-degree cases only regression calibrations. Status before execution: DISCOVER, all predictions unverified computationally.