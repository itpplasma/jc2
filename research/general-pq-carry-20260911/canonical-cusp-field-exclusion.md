# Canonical cusp fields cannot contain an actual triple-source Keller pair

13 September 2026. PROVED HERE at the complete-field scopes below;
independent Astra/max audit PASS. Frozen mathematical input:
`1f414a95d157b598a5f718825de0e6132bea8f3e`; see
`source-reduction-wave-independent-review.md`. This is a family contradiction,
not a global normal-form theorem for arbitrary cusps or unrestricted JC2.

## Working packet

TERMINAL CLAIM: exclude actual original polynomial Keller pairs whose target
field is contained in any of the complete canonical cusp fields defined
below, uniformly in the component degrees and the cusp multiplicity.

ESTABLISHED: the actual triple chart is

    r=x*y^3-c*y, w=1/y, x=w^2*(c+r*w), c!=0.

Its source intersection is

    A=C[x,y] intersection C[r,w]
     =C[r,r*w,w*(c+r*w),w^2*(c+r*w)].

The actual components belong to A and satisfy J_xy(P,Q)=kappa!=0.

FIRST GAP ADDRESSED: a local cusp normal form does not give a complete
polynomial or rational factor. This theorem tests a complete factor IF it
exists; it does not manufacture that factor from local cusp data.

FALSIFIER: a polynomial in the canonical target coordinates with a negative
minimal source weight but no source pole; a chart-polynomial field element
that fails polynomial descent despite the proved finite extension; or a
constant Jacobian pair in the computed source intersection.

FORBIDDEN INFERENCES: local analytic/formal normal form => global field
containment; fraction-field finiteness => plane polynomial descent without
the explicit normal-ring argument; finite escaping jets => full source
membership; finite checks => universal theorem.

CHECK: a complete polynomial-ring proof and direct original-coordinate
Jacobian and Laurent-pole controls, independently reconstructed in review.

## 1. Exact theorem, including the rational-factor version

Fix an integer n>=2, a in C, and lambda,c in C*. Put

    t=r-a,
    U=t^n+lambda*w,
    V=t*w+n*t^(n+1)/((n+1)*lambda),
    M=C(U,V) subset L=C(r,w)=C(x,y).

There are no P,Q in A with J_xy(P,Q) in C* and

    C(P,Q) subset M.                                      (1)

In particular no polynomial Keller postcomposition of this complete cusp
map yields an original polynomial Keller pair. The stronger hypothesis
P,Q in C[U,V] is unnecessary: (1), together with actual chart polynomiality,
already forces that membership.

All a strata, including a=0, and every nonzero lambda,c are retained.
There is no degree bound, degree-coprimality assumption, global minimality
assumption, or restriction on a possible polynomial postcomposition.

The map (r,w)->(U,V) has J_rw(U,V)=-lambda*w. On w=0 its parametrization is

    (t^n, n*t^(n+1)/((n+1)*lambda)),

whose derivative gcd is t^(n-1), up to a nonzero constant. Thus n=2 covers
the complete ordinary cusp factor, and arbitrary n covers every canonical
consecutive-exponent cusp multiplicity. The theorem does NOT say that an
arbitrary pair with that derivative gcd has this complete factor.

## 2. Finite chart descent makes a rational factor polynomial

The functions U,V are algebraically independent because their Jacobian is
nonzero. Eliminating w gives the exact identity

    t^(n+1)-(n+1)*U*t+(n+1)*lambda*V=0,                    (2)
    w=(U-t^n)/lambda.

Consequently C[r,w]=C[U,V][t] is a finite integral extension of C[U,V].
More precisely it is free of rank n+1, with basis 1,t,...,t^n: after
regarding U as an independent coordinate, V is a degree-(n+1) polynomial
in t over C(U). Freeness/rank are not needed for the exclusion, only
integrality is.

If H belongs to C[r,w] intersection C(U,V), then H is integral over
C[U,V]. This target-coordinate polynomial ring is integrally closed in
C(U,V), so H belongs to C[U,V]. Hence

    C[r,w] intersection C(U,V)=C[U,V].                   (3)

This is an explicit use of BOTH the finite extension and normality in
the same field. It does not assert normality or finiteness of the original
target ring C[P,Q], and does not identify an arbitrary coefficient cover
with the original plane.

## 3. Compute the complete original-source intersection

Define

    K_a(T)=n*T^(n+1)/(n+1)+a*T^n,
    Z=V+(a/lambda)*U+c-K_a(-a)/lambda.                    (4)

This is an invertible affine change of the second canonical target
coordinate. Since t+a=r and r*w=x*y^2-c, its ORIGINAL expression is

    U=(x*y^3-c*y-a)^n+lambda/y,
    Z=x*y^2+(K_a(r-a)-K_a(-a))/lambda.                   (5)

The identity

    K_a'(T)=n*T^(n-1)*(T+a)

shows K_a'(-a)=0. Thus K_a(r-a)-K_a(-a) is divisible by r^2 in C[r].
Since r=y*(x*y^2-c), Z is divisible by y^2 in C[x,y]. Its exact first
coefficient is

    [y^2]Z=x+b,
    b=n*c^2*(-a)^(n-1)/(2*lambda).                     (6)

In particular the coefficient of x in [y^2]Z is one on EVERY a,lambda,c
stratum, even when b=0. Equations (5)-(6) give

    U=lambda*y^-1+O(1),
    Z=y^2*(x+b+O(y)).                                   (7)

Let H(u,z)=sum h_ij*u^i*z^j be a nonzero polynomial in independent u,z,
and put k=min{2*j-i : h_ij!=0}. After substitution (U,Z), the coefficient
of y^k is

    sum_(2*j-i=k) h_ij*lambda^i*(x+b)^j.                 (8)

For a fixed k, each j determines i. The nonzero summands in (8) have
distinct polynomial degrees in x, so (8) cannot vanish. Therefore

    ord_(y=0) H(U,Z)=min_(h_ij!=0)(2*j-i).               (9)

Every substituted expression is a Laurent polynomial in y with
coefficients in C[x]. Thus having no pole along y=0 is equivalent to
belonging to the ORIGINAL polynomial ring C[x,y]. Equation (9) proves
the exact intersection

    C[U,V] intersection C[x,y]
       =C[Z,U*Z,U^2*Z].                                (10)

Indeed the surviving monomials are exactly u^i*z^j with i<=2*j. They
are generated by z,uz,u^2z: write i=2h+epsilon, epsilon in {0,1}, and
factor u^i*z^j=(u^2*z)^h*(u*z)^epsilon*z^(j-h-epsilon).
Every exponent in this factorization is nonnegative. Conversely each
generator in (10) is an original polynomial by (7), and the absence of
any other finite denominator is explicit in (5).

Combining (3) and (10) gives the stronger same-field intersection

    A intersection C(U,V)=C[Z,U*Z,U^2*Z].                (11)

## 4. The intersection cannot contain a Keller postcomposition

Every element of C[z,uz,u^2z] has the form constant+z times a polynomial
in u,z. Thus for any two of its elements A_0(u,z),B_0(u,z),

    J_uz(A_0,B_0) is divisible by z.                    (12)

For completeness write A_0=a_0+z*A_1 and B_0=b_0+z*B_1. Their Jacobian is

    z*(A_1,u*B_1-A_1*B_1,u)
      +z^2*(A_1,u*B_1,z-A_1,z*B_1,u),

where commas denote derivatives. Therefore (12) cannot be a nonzero
constant. Geometrically every such polynomial pair contracts the entire
line z=0; this observation is not needed in the algebraic proof.

Now assume (1). By (11), P=A_0(U,Z), Q=B_0(U,Z) for such A_0,B_0.
Direct differentiation gives

    J_xy(r,w)=-1/w,
    J_rw(U,Z)=-lambda*w,
    J_xy(U,Z)=lambda.                                  (13)

The chain rule and algebraic independence imply

    J_uz(A_0,B_0)=kappa/lambda in C*,

contradicting (12). This proves the theorem.

## 5. Abstract finite-factor obstruction used by this proof

The mechanism is not restricted to the displayed cusp formulas. Suppose
U,Z in C[r,w] are algebraically independent, C[r,w] is integral over
B=C[U,Z], and J_rw(U,Z)=-lambda*w with lambda!=0. Suppose their original
Laurent expressions satisfy

    v_y(U)=-a_0<0, v_y(Z)=b_0>0,

with a_0,b_0 positive integers. Write g=gcd(a_0,b_0). If the residue

    res_(y=0)(U^(b_0/g)*Z^(a_0/g))

is a nonconstant rational function of x, then A intersection Frac(B)
contains no original polynomial Keller pair.

Proof: integrality and normality first give C[r,w] intersection Frac(B)=B.
Among monomials of equal weight -a_0*i+b_0*j, their leading coefficients
differ by powers of the displayed nonconstant residue. That residue is
transcendental over C, so no nonzero polynomial combination of those
powers vanishes. Hence original regularity holds exactly for monomials
with -a_0*i+b_0*j>=0. Every nonconstant surviving monomial is divisible
by z. Equation (12), followed by the constant original Jacobian in (13),
gives the contradiction.

For the canonical cusp factor the numbers are a_0=1,b_0=2 and the residue
is lambda^2*(x+b), which is nonconstant uniformly in all parameters.

## 6. Scope and remaining first gap

PROVED BY THE ARGUMENT ABOVE: a complete canonical cusp field cannot
contain the target field of an actual triple-source polynomial Keller
pair; polynomial postcomposition is not an additional assumption.
The abstract finite-factor pole/zero criterion is proved at its displayed
hypotheses. No external geometric theorem is needed for either proof.

OPEN: a general actual cuspidal model need not be known to admit any
such complete finite intermediate polynomial ring. In particular a local
ordinary cusp normal form, a repeated-root derivative gcd, or a truncated
escaping expansion does not provide field containment (1). Arbitrary
polynomial or rational source changes inside a proposed cusp normal form
are not silently covered by (1).

The exact finite extension cannot be omitted from the rational descent
step. For example B=C[r,r*w] has Frac(B)=C(r,w), but the chart polynomial
w^2 is not in B. This is a control to the rational-to-polynomial bridge,
not an original Keller counterexample.

This result therefore removes an entire possible complete-factor family
and supplies a broader exact factor test. It does not yet exclude all
ordinary cusps, all triple-root models, or any g*Delta>2 family.

## 7. Frozen predictions and behavioral checks

Predictions BEFORE the checker is run:

1. The rational pair U,Z has J_xy=lambda for every tested multiplicity
   and parameter specialization, but U has a nonzero simple source pole.
2. Z/y^2 is an original polynomial with specialization x+b from (6).
3. Direct original Laurent expansion gives the weight in (9), including
   sums with multiple terms at the same minimal weight and the a=0 stratum.
4. The original polynomial generators Z,UZ,U^2Z obey (UZ)^2=Z*(U^2Z).
   Polynomial pairs built from them have a nonconstant Jacobian unless
   it is zero; their canonical-coordinate Jacobians contain the factor z.
5. The finite monic identity (2) holds, while the stated nonfinite control
   has a genuine denominator in its canonical coordinates.

The companion checker differentiates and expands in the original x,y
coordinates rather than checking repository state. Its finite range is
an identity/behavioral control; sections 2-5 carry the universal proof.
