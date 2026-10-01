# A weighted obstruction at every root of the quadratic coefficient

1 October 2026. AUTHOR theorem, pending fresh independent Luna review.
This is a necessary condition on an arbitrary polynomial mate, not a
bounded search or a source-subclass selector. JC2 remains open.

## Statement

Let A=alpha(c)u^2+a(c)u+b(c) and B belong to C[u,c], with alpha nonzero,
J_(u,c)(A,B)=kappa*u^m, kappa nonzero and integer m>=1. At any root c0 of
alpha let d=ord_(c0)(alpha)>=1 and s=ord_(c0)(a), with ord(0)=infinity.
If 2s<d, the only permitted cases are:

- s=0, d=1 and m>=2;
- s=0, d=2;
- s=1, d even, and 2m/(d-2) a positive odd integer.

In particular no root of alpha of multiplicity at least three can have
a(c0) nonzero. A root satisfying 2<=s<d/2 is impossible. When s=1 and
m is odd, d is divisible by four and d<=2m+2.

There is no restriction on the degrees of B, alpha, a or b, or on the
other roots of alpha. No discriminant-degree assumption is used.

## Leading derivation and its kernel

Translate c0 to zero. Write alpha=alpha0*c^d+higher powers and
a=a_s*c^s+higher powers, with alpha0*a_s nonzero. Subtract b(0) from A.
Give c weight 1 and u weight s-d. These weights may be negative, but
each polynomial has finitely many homogeneous components and a least
weight. Since q=d-2s>0, the least-weight part of A is

    A0=alpha0*c^d*u^2+a_s*c^s*u,   weight(A0)=-q.

All other terms of A have strictly greater weight. For
delta=J(A,-)=A_u*partial_c-A_c*partial_u the least-weight derivation
delta0=J(A0,-) raises weight by s-1. Its exact monomial action is

    delta0(c^j*u^k)
      =a_s*(j-s*k)*c^(j+s-1)*u^k
       +alpha0*(2j-d*k)*c^(j+d-1)*u^(k+1).

Terms with a zero coefficient are omitted (including apparent negative
exponents when s=0,j=0).

The homogeneous kernel of delta0 is precisely the powers of A0. To see
this, take a nonzero homogeneous kernel polynomial H of weight W. Let
its smallest and largest u exponents be K,N. Homogeneity makes their
c exponents j=W+(d-s)k. At k=K the first displayed term cannot be
cancelled by any lower u term, so j=s*K and W=-q*K. At k=N the last term
cannot be cancelled by a higher u term, so 2j=d*N, hence N=2K. Between
K and 2K the first coefficient is

    a_s*((d-2s)*k-q*K)=a_s*q*(k-K),

which is nonzero. Thus all coefficients are forced by the lowest one.
A0^K is a kernel polynomial with this support and weight, so H is its
scalar multiple. Constants are the case K=0.

## Removing invariant leading terms

The required right side u^m has weight m(s-d). Set
Wstar=m(s-d)-s+1. If the least-weight component B_W has W<Wstar, the
equation delta B=kappa*u^m forces delta0 B_W=0, since every higher part
of A contributes larger weight. By the preceding kernel result,
B_W=gamma*A0^K. Subtract gamma*A^K from B. This preserves delta B and
strictly increases its least weight. There are only finitely many integer
weights below Wstar starting from the original least weight. Thus after
finitely many such subtractions the first nonzero derivation term must
occur at Wstar, and its homogeneous polynomial H satisfies

    delta0 H=kappa*u^m,   weight(H)=Wstar.

If a kernel component occurs at Wstar, remove it too. A least weight above
Wstar cannot produce the required right side. This argument makes no
assumption that the original B has bounded normal degree.

## Solving the necessary homogeneous equation

If s>=2, every monomial in delta0 H is divisible by c^(s-1). It cannot
equal kappa*u^m. Hence this case is impossible.

For s=0 and d>=2, monomials of H have j=d*(k-m)+1, so k>=m. The lowest
coefficient must be nonzero. If N is the greatest u exponent, its next
term must vanish; this gives d*N-2d*m+2=0. Thus
N=2m-2/d is an integer, forcing d=2. When d=1,m=1, Wstar=0 and the
same highest-term argument forces N=0, a constant whose derivation is
zero. For d=1,m>=2 a primitive of the core equation does exist:
H=-kappa*u^(m-1)/(alpha0*(m-1)).

For s=1, necessarily d>=3. Monomials have j=(d-1)*(k-m), so k>=m.
The first coefficient is -a_s*m and is nonzero. Cancellation of the
highest term gives

    N=2n,   n=m*(d-1)/(d-2).

If N is not an integer there is no polynomial primitive. If n is an
integer, the first coefficient vanishes at k=n, while the preceding
second coefficient is nonzero and all preceding coefficients of H are
nonzero. The recurrence is then incompatible. Thus n must be a strict
half-integer, equivalently 2m/(d-2) is an odd integer. This also forces
d even. The condition is necessary for the full equation; existence of
a core primitive does not produce a mate for the higher terms of A.

## Remaining obligation and source transfer

For odd m, combine this theorem with the reviewed trace lemma: alpha is
constant or has one root. In the latter case the above alternatives hold
when 2 ord(a)<deg(alpha); the regime 2 ord(a)>=deg(alpha) remains open.
The allowed low-order cases also remain open unless an existing finiteness
producer applies. A producer for all these residual cases, or a lawful
reduction to it, is still required. No claim about higher primitive normal
degrees, m=0, or an unrestricted Keller inverse follows from this theorem.
