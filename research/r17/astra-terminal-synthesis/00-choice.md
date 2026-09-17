# R17 independent terminal attack: route choice

Base: current main `8176093bf1f9687b69b1d4e2d674e2fcad58d0c3` (17 September 2026). Branch: `worker/r17-astra-terminal-synthesis-20260917`. Terminal target: unrestricted JC2 over C, with four inverse identities, or an exact polynomial Keller counterexample. Current terminal status: OPEN.

## Three candidate arrows

1. **Rectangular nonlinear system (RNS).** Given H=x^u y^v, u,v>0 unequal, 1<r<s coprime and beta!=0, exclude J(H^r+U,beta H^s+V)=kappa!=0 with U,V in their closed exponent rectangles minus the northeast corner. Missing assertion: no such finite-support solution exists. This consumes only the scoped U5/C0 preparation, not arbitrary-degree denominator removal.
2. **Original-fibre arbitrary-rank termination.** For an actual polynomial Keller mate, prove the U2 connection/trace-dual coefficient system has no obstruction remaining after legal polynomial reductions. Missing assertion: simultaneous denominator removal and highest-row termination for arbitrary rank, or a legal invariant-decreasing rank reduction. Local different enlargement alone is explicitly insufficient (D1 control).
3. **Native Poisson construction.** Find a bracket-one pair in B_2=C[q,w,r]/(q^2r-w(w-1)) in the two-sided composite-depth, high-chart-degree survivor. Missing assertion: a complete finite polynomial solution of every bracket row, not just endpoint exactness. Such a pair can be fed directly to the integrated collision decoder.

## Choice

Choose RNS first: it is an exact finite polynomial identity in the original plane, retains the nonlinear mixed bracket, and admits independent coefficient and differential computations. First attack: corner-adapted Laurent integration with the literal two-variable support, retaining the full resonance kernel; then compare the resulting obstruction with U2 last-row data. A failed obstruction will trigger composition/pivot, not an unsupported no-solution claim.

## Working packet before computations

TERMINAL CLAIM: exclude every RNS solution, or construct one and verify its original Jacobian and noninvertibility.
ESTABLISHED: only the current integrated U3/U5/C0 reductions at their stated scope; exact monomial identity J(H,x^i y^j)=(u*j-v*i)x^(u+i-1)y^(v+j-1).
FIRST GAP: polynomial finite support has not been shown incompatible with the full nonlinear equation.
FALSIFIERS: triangular/composed automorphisms; rational/formal constant-Jacobian controls; Jacobian-zero common-power controls with multiple lower rows; any resonance parameter or zero-coefficient stratum lost by a proposed recurrence.
FORBIDDEN: dropping J(U,V); treating a formal/Laurent primitive as a polynomial mate; extrapolating a finite parameter exclusion; inferring local principal parts from the different alone; assuming a common root is a legal source coordinate.
CHECK: derive an all-index recurrence and independently check with exact polynomial differentiation. Before larger computations record their hypothesis, expected outcome and both decision branches in the mathematical note.

The startup read uses only current-main files, not deleted worker branches. GitHub connector writes are used because direct git transport has no network DNS in this environment. No repository-wide gate or independent promotion is claimed.
