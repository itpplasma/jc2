# An executable exactness test on actual quadratic generic fibers

19 September 2026. **AUTHOR-PROOF / IMPLEMENTED EXACT SOLVER; fresh Luna
review pending.** This is an implementation bridge for the global decision
pipeline, not a new bounded-Q search or an unrestricted JC2 proof.
Base: 4c2564d0e566faeb1167b090329dd4f3edb8d4c5.
Executable: `quadratic_generic_mate_solver.py`.

## 1. Scope and actual source field

Let

    P=A(y)*x^2+B(y)*x+C(y), A!=0,
    Delta=B^2-4*A*(C-p), K=C(p).

Write Delta=S^2*D with S monic and D squarefree; D keeps the scalar leading
factor. Require deg_y D>=1. This is equivalent here to a geometrically
integral quadratic generic field, rather than a constant-field extension.
The actual generic source function field is

    L=K(y,z), z^2=D,
    z=(2*A*x+B)/S, x=(S*z-B)/(2*A).

No normalization algorithm is being assumed: this explicit squarefree model
already presents the quadratic function field. At zeros of A the inverse is
rational, not a global affine isomorphism. Those points cannot be discarded
when performing polynomial descent later.

The source time differential is

    eta=dy/(S*z).

Every rational function in L is uniquely a(y)+z*c(y), with a,c in K(y).
The involution z -> -z and the identity dR=eta give a'=0 and

    D*c' + (D'/2)*c = 1/S.                              (Q)

Conversely any solution of (Q) gives the actual rational source primitive
R=(2*A*x+B)*c/S after substituting p=P. Verify J(P,R)=1 in C(x,y).
This is a complete rational-time test, independent of any proposed mate degree.

## 2. A complete denominator bound in K(y)

Let alpha be a finite pole of c of order m>0.

* If D(alpha)!=0, the derivative term has pole order m+1 with nonzero
  leading coefficient. It cannot cancel with D'*c/2. If S has zero order e
  there, necessarily m<=e-1.
* If D(alpha)=0, squarefreeness makes it a simple root. The leading
  coefficient of the left side is (1/2-m)*D'(alpha)*c_lead, nonzero for
  integer m. Its pole order is m, so necessarily m<=e.

There are no other finite poles. Define

    U=(S/rad(S))*gcd(rad(S),D),

up to a nonzero scalar. Every rational solution of (Q) is c=W/U for some
W in K[y]. This formula uses squarefree decomposition and gcd only; it does
not require splitting every closed point over an algebraic closure.

## 3. Infinity fixes the numerator bound

Write s=deg S, d=deg D>=1, u=deg U. If c has leading behavior c0*y^n,
then the left side of (Q) has leading coefficient

    (n+d/2)*lc(D)*c0

at exponent n+d-1. Unless n=-d/2, equality with 1/S forces
n<=1-s-d. The cancellation n=-d/2 is possible only for even d. Thus set

    N_inf = 1-s-d                           if d is odd,
    N_inf = max(1-s-d,-d/2)                 if d is even.

Every solution has

    deg W <= u+N_inf.                                  (B)

If this bound is negative, there is no nonzero c and (Q) is impossible.
Otherwise (Q) is a FINITE K-linear system on the coefficients of W of
degree at most u+N_inf. This bound comes from the complete pole analysis,
not from a user-selected degree cap.

As a useful corollary, odd d>=3 cannot admit a rational time of this reciprocal
form: deg U<=deg S gives u+1-s-d<=1-d<0. This is an exact consequence at
this source scope, not a claim about all higher-rank generic fields.

## 4. Certificates and implementation behavior

The code works with rational-coefficient input P and exact arithmetic over
QQ(p). Rank inconsistency over QQ(p) remains inconsistency over C(p).
Squarefree D of positive degree remains nonsquare over the algebraic closure,
so there are no omitted constant-field primitives.

Substitute W=sum_j c_j*y^j and clear S*U^2. The coefficient columns are

    S*(D*((y^j)'*U-y^j*U') + D'/2*y^j*U),

and the RHS is U^2. The resulting system is M*c=b. The solver returns:

1. NO_RATIONAL_MATE_BY_POLE_BOUND if (B) is negative;
2. NO_RATIONAL_MATE_BY_EXACT_LINEAR_CERTIFICATE, with ell*M=0 and ell*b=1
   both replayed exactly; or
3. RATIONAL_MATE_FOUND_POLYNOMIAL_DESCENT_NOT_DECIDED, with a reconstructed
   R in QQ(x,y) and an exact verification J(P,R)=1.

The odd homogeneous equation has no nonzero rational solution: (z*c)'=0
would imply D*c^2 is constant, contradicting squarefreeness and deg D>=1.
Thus a successful odd solution is unique; arbitrary constants in K are the
expected invariant ambiguity in R.

Unsupported input (not quadratic in x, coefficients outside the implemented
QQ field, or squarefree degree zero) raises an error rather than being
misclassified as an exclusion. The mathematical proof is over C; the first
implementation is deliberately narrower and explicit.

## 5. Controls connecting the actual two stages

The executed suite checks six distinct sources, including coordinate examples
with reconstructed polynomial primitives, nonexact positive-genus examples,
and a rational-but-not-polynomial R28 source. It independently reconstructs
27 members of the existing P_(n,b) smooth family from their full original
polynomials, with n=1,2,3 and b=1,...,9. The solver is not supplied that
family's known ODE or answer; it recomputes Delta,S,D,U and the finite system.
Its answer agrees exactly with b=(2j+1)n. Every positive source primitive is
checked directly in the original x,y field.

This supplies the previously missing IMPLEMENTED fixed-source rational test
for a broad quadratic projection class. It does not implement the full
componentwise descent on arbitrary fibers; the P_(n,b) polynomial exclusions
remain supplied by the existing written R28/family argument. In particular
a rational-positive result must never be promoted to a polynomial mate.

Next general step: replace the quadratic involution by an integral basis of
an arbitrary finite K(y)-extension and a certified differential reduction,
then use the global pole divisor/cutoff already proved in the companion note.
That arbitrary-rank implementation and source-uniform nonvanishing remain
open. This solver is a calibration/backend for that goal, not permission to
resume arbitrary fixed-cell enumeration.

## 6. Provenance and verification

This is elementary algebraic integration, with no novelty claim. The specific
P_(n,b) family and its all-parameter classification are already in
`smooth-family-global-mate-obstruction-20260919.md`; the present contribution
is a solver receiving a general original quadratic source, proved bounds,
and explicit linear certificates. Related primary orientation: Chen--Du--Kauers,
*Lazy Hermite Reduction and Creative Telescoping for Algebraic Functions*,
arXiv:2102.06538v2, abstract inspected. No theorem from that abstract is used
instead of the pole and infinity arguments above.
https://arxiv.org/abs/2102.06538

Fresh independent Luna review and the full repository gate have not run.
The standalone exact tests have run; see the accompanying receipt. Re-review
the denominator at ramified roots and the exceptional infinity exponent
before promoting this algorithmic theorem.
