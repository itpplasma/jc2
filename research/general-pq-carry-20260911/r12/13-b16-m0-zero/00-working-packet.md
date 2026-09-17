# R12-13 actual B16 m0=0 working packet

Base: main@4e547206fa4cb54efb3dbe521851959da1bd8575.
Branch: worker/r12-13-b16-m0-zero-20260916.
Status: OPEN. Worker evidence only; independent review and controller promotion required.

TERMINAL CLAIM. For every integer d>=5 and both theta with theta^2=d/3, set n=2d-1, xi=(d+theta)/(2n), b=xi^2, lambda=1/(4(2theta+1)). Exclude the complete actual source with monic deg(q)=d, q(0)=q'(0)=0, A(0)=0, A'(0)=b, [y^2]A=-3b, deg(A)=2d, lc(A)=lambda. The invariant fibre is exactly psi=(-3)^n*xi^2. No arbitrary-source strengthening or converse to a plane Keller pair is assumed.

ESTABLISHED INPUTS TO RECONSTRUCT. R9-07 source dictionary and corrected residual; R10-06 notes 02,04,05,08. The R10 reduction is U=A/(by), s=q/(2xi*y), V=(4U'-2(U-1)/y+12s^2)/6, with
  U V=y s^4+s^2-1,
  3yV=2yU'-U+1+6ys^2.
Marks: U(0)=1, U'(0)=-3, s(0)=0; deg U=n, deg s=d-1; lc U=lambda/b, lc s=1/(2xi). Both repeated and ramified strata are retained.

FIRST GAP. Norm/endpoint products are compatible. A contradiction must exploit the differential row together with the square s^2 and the fixed leading/source marks.

FALSIFIER. Any legal solution; loss of a zero-coefficient or collision stratum; dividing by a discriminant or derivative; a residue identity that is only a reformulation with no further consequence.

FORBIDDEN INFERENCES. No reality or squarefreeness assertion for unknown polynomials. No extension of source-free origin moments beyond their justified window. No finite-degree extrapolation. No promotion to PROVED HERE on this worker branch.

CHECK AND PREDICTIONS. Re-expand the original source residual independently. Transport the differential row through the exact quartic companion y=z^4-z^2, not through a generic separated-root model. Seek degree bounds on the ramification/collision locus and a root-allocation or polynomial divisibility obstruction. Every claimed polynomial identity must be checked symbolically; computations are controls, not substitutes for the uniform argument.

All GitHub reads/writes use the connector. Writes are confined to the requested worker branch. Repository-wide gates are not claimed unless actually executed.
