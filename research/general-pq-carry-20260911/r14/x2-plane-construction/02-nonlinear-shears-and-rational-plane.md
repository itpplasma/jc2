# Nonlinear shears and a collision-preserving rational plane model

Status: AUTHOR-PROOF / EXACT-CHECKED MODEL; independent review pending.
This does not construct a native polynomial Keller map. The affine H case is
already covered by the AS/DC2-FE replay. The arbitrary-degree shear calculation
is supplied with its own proof; novelty outside the bounded packet is unclaimed.

## 1. All levels of an unbounded nonlinear target-coordinate family

Let H in C[T] be arbitrary. The target polynomial k(v1,v2,v3)=v2+H(v3) is a
coordinate, with explicit coordinate system (v1,k,v3) and inverse
(v1,v2,v3)=(a,b-H(c),c). Set h=f2+H(f3).

THEOREM. No fibre S_lambda={h=lambda} is A2. More precisely, put

    Delta_lambda(C)=16-12 lambda C+12 C H(C),
    N_lambda=# distinct complex zeros of Delta_lambda.

Unless H is constant and lambda=H(0),

    chi_c(S_lambda)=1+N_lambda >= 2.                 (2)

For the exceptional constant case the fibre has a nonconstant unit. Thus h is
not a source polynomial coordinate, and no level in this target-coordinate
family gives the required A2 slice.

PROOF. In the checked (t,v,C) chart from 01,

    v=(lambda-H(C)-4t+3Ct^2)/2.

Consequently S_lambda intersect {x!=0} is ISOMORPHIC to A2_(t,C) minus the curve

    D_lambda: 3Ct^2-4t+lambda-H(C)=0.                 (3)

Both directions of this isomorphism are the displayed formulas in 01, with
v!=0. The omitted x=0 part is exactly the affine line y=lambda-H(0), with z
free, because f3=0 and f2=y there. Hence chi_c(S_lambda)=2-chi_c(D_lambda).

Project D_lambda to the C-line. Over C!=0 and Delta!=0 it is a finite etale
cover of degree two. Over each distinct zero of Delta there is exactly one
point, irrespective of its multiplicity. Over C=0 there is exactly the point
t=(lambda-H(0))/4. Since Delta(0)=16, zero is never a discriminant root.
Additivity and multiplicativity of compactly supported Euler characteristic give

    chi_c(D_lambda)=2*chi_c(C* minus N_lambda points)+N_lambda+1
                  =1-N_lambda.

This handles repeated roots and reducible D as well as the generic case; it is
not an inference from the generic stratum to all strata. Nonconstant H makes
Delta nonconstant for every lambda. Constant H gives one root except at
lambda=H(0). In that exception S={f2=0}; u=1+xy has no zero there, since on
u=0 one has f2=-2y and xy=-1. Thus u is a nonconstant unit on S, ruling out A2.
QED.

For nonconstant H of degree d, generic N_lambda=d+1, so generic chi_c=d+2.
The possible repeated-root levels satisfy the exact equations

    C^2 H'(C)=4/3, lambda=H(C)+C H'(C).

They form a finite set, but (2) did not discard them.

## 2. Rational symplectic coordinates on f2=lambda

Choose X=1/x, Y=1/(1+xy). On X Y!=0 the inverse native coordinates are

    t=X/Y, v=X,
    C=[2XY(Y+2)-lambda Y^2]/(3X^2),
    x=1/X, y=t-X, z=5X^2-3tX-CX^3.

They map into f2=lambda and are inverse to (1/x,1/(1+xy)) there. The induced
map (f1,f3) is the RATIONAL pair

    P_lambda = X*((X+lambda)*Y-X)/(3Y^2),
    Q_lambda = [2XY(Y+2)-lambda Y^2]/(3X^2),
    J_XY(P_lambda,Q_lambda)=2/3.                     (4)

This is the relative-volume identity, not a claim that the whole source fibre
is A2. In native graph coordinates the restricted determinant is
2/[3x(1+xy)^2]; J_xy(X,Y)=1/[x(1+xy)^2], giving the same 2/3.

Take lambda=0:

    P=X^2(Y-1)/(3Y^2), Q=2Y(Y+2)/(3X).               (5)

Three exact points, all avoiding X=0,Y=0,Y=-2, are

    (-30/49,-9/7), (48/49,-18/7), (80/49,6/7).

All map to (P,Q)=(-1600/9261,1). They lie in the same f2=0 fibre after native
lifting, and they survive every denominator in the transformations below.
Unlike the supplied collision at f3=0, these points have f3=1 and lie in the
nondegenerate sweep chart. Formula (5) is still NOT polynomial: its pole
orders are recorded in 03. Multiplying P by 3/2 normalizes J to 1 legally,
but does not remove these poles.

### Exact field-degree certificate

Since Q!=0 rationally,

    X=2Y(Y+2)/(3Q),
    27 P Q^2=4(Y-1)(Y+2)^2.

Thus C(X,Y)=C(Q,Y), and over C(Q) the coordinate P is a polynomial of degree
three in Y. A nonconstant degree-three polynomial gives a degree-three extension
of one-variable rational function fields (its pole at infinity has order three).
Therefore [C(X,Y):C(P,Q)]=3, not merely polynomial degree >1.

## 3. A legal polynomialisation that FAILS the Jacobian test

Make the birational source modification X=T Y, with inverse T=X/Y. Then apply
the birational target change

    (P,Q) -> (A,B)=(P Q^2,P Q),
    (P,Q)=(B^2/A,A/B).

Both changes are defined and invertible at the three chosen collisions. The
final components are genuine polynomials

    A=4(Y-1)(Y+2)^2/27,
    B=2T(Y-1)(Y+2)/9,

but

    J_TY(A,B)=-8Y(Y-1)(Y+2)^2/81,                   (6)

NOT a nonzero constant. The determinant chain is
J_source=Y, J_target=-P Q^2=-A, giving -2YA/3, equal to (6).
The transformed colliding points are (10/21,-9/7), (-8/21,-18/7),
(40/21,6/7), with image (-1600/9261,-1600/9261).
This is an exact failed candidate: polynomiality and degree three survive,
Kellerness does not. It is not counted as a new near-counterexample theorem.

## 4. A second chart exposes the actual covering mechanism

Instead apply the symplectic target map

    (P,Q)->(U,V)=(P Q^2,-1/Q),
    (P,Q)=(U V^2,-1/V), J=1.

Then

    U=f(Y)=4(Y^3+3Y^2-4)/27,
    V=-3X/[2Y(Y+2)].

Reorder the source as (Y,X) and set W=-3V/2. The result is

    (U,W)=(f(Y), X/f'(Y)), J_YX(U,W)=1,
    f'(Y)=4Y(Y+2)/9.

This is the SAME degree-three rational cover in another chart, not a newly
constructed independent example or a rational involution. The points above
map to (U,W)=(-1600/9261,3/2), and none meets either critical divisor.
Section 03 tests polynomialisation without silently forgetting those divisors.

## Scope and executable data

`candidates.json` contains exact rational sparse coefficients, collision points,
and denominator constraints for (5) and (6), plus a polynomial automorphism
control. `validate_candidate.py` tests native polynomiality, exact Jacobian,
and distinct defined collision points separately. It does not accept a rational
map as terminal success, or a failed inverse search as a degree certificate.
`check_construction.py` verifies the formulas, the two chart chains, and the
field-degree elimination identity. The all-degree shear theorem is proved above,
not inferred from the checker examples.
