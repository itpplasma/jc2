# Quadratic normal degrees: a complete finiteness certificate

30 September 2026. Controller discovery; independent review pending.
This extends the frozen affine producer in result.md; it does not change it.
Existing job W16_GLOBAL/algebra/global-obstruction-descent; U3.

## Exact theorem

Let A,B in C[u,c] have J_(u,c)(A,B)=k*u^m, k!=0, m>=0,
and deg_u A,deg_u B<=2. If c -> (A(0,c),B(0,c)) is nonconstant,
then C[u,c] is finite over the literal R=C[A,B]. Coefficient degrees,
coefficients, and m are unrestricted. Use the reviewed affine theorem
whenever either degree is <=1. No localization occurs in the conclusion.

After monomial descent with degree n, this excludes every admitted actual
source chart whose two component u-degrees are <=2n. Consequently, after
ANY polynomial target automorphism, an admitted hypothetical counterexample
must have min(degrees)>=2n and max(degrees)>=3n. This is a class exclusion;
no theorem bounds the degrees of all admitted charts by 2n.

Globality: kind theorem; quantifiers all polynomial coefficient degrees,
all full power-Jacobian pairs in the named quadratic-normal class; gain
literal-R integrality from an explicit constant-leading elimination
polynomial; failure collapsed boundary permits nonfinite maps, and higher
normal degrees are not covered. The method being tested is a uniform
leading-coefficient integrality certificate, not finite profile enumeration.

## Reduction to the maximal Jacobian exponent

Assume both degrees equal two, and write their leading coefficients
alpha(c), beta(c). The Jacobian has u-degree at most three. If m<3,
its cubic coefficient 2*(alpha*beta'-alpha'*beta) vanishes. Thus
beta=C*alpha with C a nonzero constant. The target replacement B-C*A
has degree at most one, keeps R and J, and the affine theorem applies.
The case m>3 is impossible. It remains to handle m=3.

Now alpha*beta'-alpha'*beta=k/2. A constant nonzero polynomial
Wronskian forces span(alpha,beta)=span(1,c): if their degrees agree,
subtract a constant multiple to cancel the leading term. Unequal
remaining degrees a,b have leading Wronskian degree a+b-1; constancy
requires a+b=1. A constant invertible target linear change therefore
normalizes the pair to

  A=c*u^2+a(c)*u+b(c), B=u^2+d(c)*u+f(c), J=-2*u^3.

The change preserves the literal R. No change of the critical source line
is needed. The lower coefficients of the Jacobian give exactly

  a'=c*d'-d/2,
  b'=c*f'+(a*d'-d*a')/2,
  a*f'-d*b'=0.                                      (1)

## A single polynomial controls the lower coefficients

Put h=a-c*d. The first relation gives h'=-3*d/2, hence

  d=-2*h'/3, a=h-2*c*h'/3.

Substituting in the other two relations yields

  h*f'=(2/9)*h*h'*h''-(2/27)*(h')^3.                (2)

If h=0, then d=a=0. The pair belongs to C[u^2,c]; with v=u^2,
B=v+f(c) and J_(v,c)=-v. Apply the affine producer and lift integrality
through the monic polynomial u^2-v. Nonconstancy on v=0 is unchanged.
If h is a nonzero constant, d=0 and a=h; (1) forces f,b constant.
Then u=0 maps to a point, excluded by the hypothesis.

Assume h is nonconstant. Equation (2) implies h divides (h')^3.
At a root of multiplicity r, this requires r<=3(r-1), so r>=2.
In particular N=deg h>=2. Let H!=0 be its leading coefficient.
Straight leading-coefficient comparison in (1),(2) gives

  deg d=N-1, leading d=-(2*N/3)*H;
  deg f=2*N-2, leading f=F*H^2,
    F=N^2*(2*N-3)/(27*(N-1));
  deg b=2*N-1, leading b=D*H^2,
    D=N*(2*N-3)^2/(27*(2*N-1)).

All listed degrees are exact since N>=2. Integration constants do not
change these leading terms. Put g=b-c*f. Then deg g=2*N-1 and

  leading g=G*H^2,
  G=-N*(2*N-3)*(4*N-3)/(27*(N-1)*(2*N-1)).

## Eliminate u without discarding a zero of h

In the source ring A-c*B=h*u+g. With formal target variables X,Y define

  E(X,Y,c)=(X-c*Y-g)^2+d*h*(X-c*Y-g)+(f-Y)*h^2.

Substitution X=A,Y=B gives identically zero, because B=u^2+d*u+f.
This identity uses multiplication only; it is valid also where h=0.
As a polynomial in c with coefficients in C[X,Y], E has degree 4*N-2.
Its leading coefficient is the nonzero CONSTANT

  H^4*(G^2+(2*N/3)*G+F)
   = -H^4*N^3*(2*N-3)^3/(729*(N-1)^2*(2*N-1)^2).

All terms involving X,Y have smaller c-degree: their largest possible
one is 2*N, strictly below 4*N-2 for N>=2. The displayed nonzero constant
therefore makes E(A,B,c), divided by it, a monic equation over R.
Thus c is integral over R. Finally

  u^2+d(c)*u+f(c)-B=0

is monic over the integral extension R[c]; transitivity makes u integral
over R as well. Hence the COMPLETE C[u,c] is a finite R-module.

## Actual-source transfer and limits

Use precisely the source adapter in result.md: in E=C(u,c) retain the
unchanged R=C[P,Q] and S=C[x,y], with u^q=1/x and noncollapsed critical
line from the actual missing prime. Quadratic finiteness would make 1/x
integral over S and contradict its normality. The generic parametrization
n, chart exponent e_chart, and actual prime ramification remain distinct.
Both-degrees-at-most-2n is not asserted for every chart. The unrestricted
primitive residual now has both degrees >=2 and at least one >=3 after
every target automorphism. Neither that residual nor JC2 is proved here.
