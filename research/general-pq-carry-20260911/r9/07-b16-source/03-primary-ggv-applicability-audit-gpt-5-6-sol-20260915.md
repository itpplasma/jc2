# R9-07 primary GGV applicability audit

Status: literature/source audit; no new terminal theorem.
Primary source checked directly: C. Valqui, J. A. Guccione, J. J. Guccione, *A differential equation for polynomials related to the Jacobian conjecture*, arXiv:1310.8249v3 (14 Feb 2014), especially Theorems 1-2 and Section 3.

## What the primary source does support

The primary source states that if `B=16` then one reaches polynomials of the form

    P=x^3 y+x^2 p2(y)+x p1(y)+p0(y),
    Q=x^2 y+x q1(y)+q0(y),

with

    [P,Q]=x^4 y+mu0+mu1 x+mu2 x^2+mu3 x^3,
    mu0!=0,

and gives the four coefficient ODEs in Section 3. It derives

    q1(0)=mu3,
    q1'(0)=0,

and the Abel-type equation (3.8)

    6(A-q1^2/4+mu3*q1/4-mu2*y/6)^2
      =4yAA' +6(mu3*q1/4-mu2*y/6)^2
       -mu2*y*q1^2+3mu1*y^2*q1-6mu0*y^3.

The source also states its intended equivalence: existence of a B=16 counterexample is tied to a polynomial solution of this differential system with `mu0!=0`, followed by the explicit reverse construction in Section 2.

## The printed initial-condition defect is real

The primary source prints in (3.9)

    mu3*A''(0) = -6mu1 - 2mu3*q1''(0).

That printed formula is NOT the corrected condition used in the current repository. The reviewed repository audit `ggv-b16-ode-opus-20260914.md`, derived from the four ODEs rather than from the transcription of (3.9), obtains instead

    mu3*A''(0) = -6mu1.

The same audit reports that the printed condition is stronger and would force an extra `q1''(0)=0` when `mu3!=0`; it therefore cannot be imported verbatim into the corrected B16 system.

Consequently every downstream use in R9-07 follows this evidence order:

1. primary GGV source for the B=16 construction, the four ODEs, `q1(0)=mu3`, `q1'(0)=0`, and equation (3.8);
2. the independently reviewed repository derivation for the corrected polynomiality condition and corrected low-jet identities;
3. the reviewed family/source dictionary for the additional actual-source values `mu2=xi^2`, `mu1=mu3 xi^2`, `mu0=-xi^4` at the B16 family image.

No argument below will quote the printed third condition as though it were the corrected one.

## Additional scope warning

The primary paper's Theorem 2 is phrased as an equivalence using its printed initial conditions. Because one of those printed conditions is defective, R9-07 does not use the printed theorem as a black-box equivalence for the corrected system. Plane-counterexample coverage is taken only through the repository's audited/reviewed bridge statements and the reconstructed four-ODE correction.

This matters for the fixed-source target: a relaxed solution of (3.8), or even a solution of a subset of the corrected low jets, is not by itself a plane Keller counterexample.

## PERSISTENCE DECISION

FOLLOW THROUGH. The primary source supports the structural reduction but not the corrected third initial condition verbatim. Next executable step remains the fixed-fibre split `m0=0` versus `m0!=0`, with all corrected source equations imposed.
