# Quadratic outputs and the retained source valuation

1 October 2026. AUTHOR uniform obstruction, pending independent review.
The input is T=C[U,c], A=alpha(c)U^2+a(c)U+b(c), B in T,
J_(U,c)(A,B)=kappa*U^m, kappa nonzero and m>=1. Degrees are unrestricted.
Let v be a discrete valuation of Frac(T), trivial on C, with

    v(U)=-h<0, v(c)=k>0, v(A)>=0, v(B)>=0.

Two claims: (I) if d=ord_0(alpha), s=ord_0(a) and 2s<d, these hypotheses
are inconsistent for every m>=1; (II) if m is odd and the line U=0 has
nonconstant image, they are inconsistent with no further condition on d,s.
The valuation is actual input, not inferred from a generic nonproper arc.

## I. Unbalanced root, every exponent

Source regularity forces alpha(0)=0: otherwise alpha(c)U^2 has valuation
-2h while the other terms have valuation at least -h and zero. Thus d>=1.
Use the independently reviewed weighted-root theorem. Write alpha0 and
a_s for the nonzero leading coefficients at c=0, and A0 for

    alpha0*c^d*U^2+a_s*c^s*U.

Subtract b(0) from A. Give c weight 1 and U weight s-d. Subtraction of
polynomials in the full A replaces B by a polynomial C=B-f(A) whose
least weight is Wstar=m(s-d)-s+1 and whose component H at that weight
satisfies J(A0,H)=kappa*U^m. All higher components have larger weight.
This preserves v(C)>=0 because v(A)>=0. The weighted-root theorem
leaves only s=0,d=1,m>=2; s=0,d=2; and s=1,d>=4 even.

The two terms of A0 have valuations dk-2h and sk-h. Every higher term
of alpha(c)U^2 or a(c)U has strictly larger valuation than its respective
lowest term, and b(c) has nonnegative valuation. Therefore either h<=sk,
or these two negative leading valuations must coincide:

    h=(d-s)k.

In the coincident case, T0=c^(d-s)U has valuation zero and its nonzero
initial value tau satisfies alpha0*tau+a_s=0, because the negative
leading part of A must cancel. Every homogeneous polynomial of weight W
then has valuation at least kW; nonzero initial evaluation gives equality.

For s=0 the alternative h<=sk is impossible. In the coincident case,
the necessary H and its core differential equations are as follows.

* d=1: H=U^(m-1) F(T0), T0=cU. Direct differentiation gives

      J(A0,H)/U^m=(alpha0*T0+a0)*F'-alpha0*(m-1)*F=kappa.

  Hence F(-a0/alpha0)=-kappa/[alpha0*(m-1)] is nonzero. H has retained
  valuation k*(1-m)<0, and higher-weight terms cannot cancel it.

* d=2: H=cU^m F(T0), T0=c^2 U. Direct differentiation gives

      J(A0,H)/U^m=[a0-2alpha0*(m-1)*T0]*F
                   +2*T0*(alpha0*T0+a0)*F'=kappa.

  Hence F(-a0/alpha0)=kappa/[(2m-1)*a0] is nonzero. The retained
  valuation is k*(1-2m)<0, again without cancellation by higher weights.

For s=1 the coincident case has T0=c^(d-1)U and H=U^m F(T0), with

    J(A0,H)/U^m=(d-2)*T0*(alpha0*T0+a1)*F'
                -m*(d*alpha0*T0+a1)*F=kappa.

Thus F(-a1/alpha0)=kappa/[m*(d-1)*a1] is nonzero. Its retained valuation
is -mh<0. This handles the cancellation in A rather than assuming it
cannot happen.

It remains to handle s=1,h<=k. At c=0 the exact Jacobian equation gives

    -(a1 U+b'(0))*partial_U C(U,0)=kappa*U^m.

Divisibility forces b'(0)=0 and C(U,0)=-kappa*U^m/(m*a1)+constant.
Every monomial c^j U^i of C satisfies j-(d-1)i>=-m*(d-1), and hence

    v(c^j U^i)>=-mh+j*(k-h/(d-1)).

For j>0 this is strictly greater than -mh, since d>=4 and k>=h.
For j=0,i<m it is also greater. The unique nonzero U^m term therefore
has valuation -mh, contrary to v(C)>=0. This proves claim I.

## II. Odd exponent, all quadratic coefficients

The reviewed trace-root theorem forces alpha constant or
alpha=alpha0*(c-c0)^d. Regularity at the retained valuation already
forced alpha(0)=0, so c0=0. Rescale A to make alpha=c^d. Noncollapse
forces b nonconstant: for constant b and a nonzero, the u=0 Jacobian
gives a*(B(0,c))'=0; for a=0 its u coefficient is 2alpha*(B(0,c))',
which either vanishes (m>1) or would equal kappa with a polynomial
derivative (m=1), impossible for nonconstant alpha.

Put D=a^2-4c^d b. If deg D>d, the reviewed nonresonant quadratic producer
makes U integral over C[A,B]. A monic equation with coefficients of
nonnegative valuation is incompatible with v(U)<0. Thus deg D<=d.
If 2s<d, claim I applies. If 2s>=d, D=D0*c^d, and

    A+D0/4=c^d*(U+a/(2c^d))^2.

For d=2l this is V^2, V=c^l U+a/(2c^l) polynomial. For d=2l+1 it is
cV^2, V=c^l U+a/(2c^(l+1)) polynomial. Both derivatives of A are
divisible by V, so V divides kappa*U^m. A linear-U polynomial with
coefficient c^l can be a divisor of U^m only if l=0 and V is a scalar
multiple of U. The even case has l>=1. The odd case would give d=1,
a=0 and b constant, contradicting noncollapse. This proves claim II.

## Same-source application and exact residual

In an admitted chart x=u^-q, y=u^(q+e)*(c-beta(1/u)), beta in w*C[w],
the retained cover coordinate w=1/u gives c=w^(q+e)y+beta(w).
Its valuation has v(c)>=1 and v(u)=-1, while actual P,Q are regular.
If an exact normal-parameter descent gives U=u^h and A,B in C[U,c],
the same actual retained valuation has v(U)=-h and still v(c)>0.
No equality of source and cover fields is needed; only u^q=1/x lies
in the original source field. The proof above works for every h>=1.

Consequently every noncollapsed quadratic output in an original or
lawfully descended admitted chart is excluded when its descended
Jacobian exponent m is odd. An even exponent with 2 ord_0(a)<ord_0(alpha)
is also excluded. No unrestricted quadratic-selector, even balanced-root
exclusion, or higher-normal-degree theorem is supplied. The primitive
higher-degree complement and the m=0 sector remain open; JC2 is open.
The nonfinite resonant pair in `odd-source-quadratic.md` shows why the
actual retained valuation cannot be removed from this theorem.
