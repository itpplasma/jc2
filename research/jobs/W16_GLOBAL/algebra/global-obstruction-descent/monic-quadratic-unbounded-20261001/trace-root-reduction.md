# Odd power Jacobian forces one leading-coefficient root

Let A=alpha(c)u^2+a(c)u+b(c), alpha!=0, B in C[u,c],
and J_(u,c)(A,B)=k u^(2r+1), k!=0, r>=0. Then alpha is
constant or alpha=C(c-c0)^d, C!=0, d>=1. In the latter case
d(r+1)>=2. No degree bound or noncollapse assumption is used.
This removes every multi-root quadratic leading coefficient for odd
power-Jacobian exponents; it is a necessary condition, not finiteness.

## Trace differential

Over the independent variable t, let u_+,u_- be the roots of A=t
in the quadratic algebra over C(t,c). Its discriminant is nonzero as
a polynomial in t. Put F(t,c)=B(u_+,c)+B(u_-,c), in C(c)[t].
Differentiation at fixed t gives
 F_c=k (u_+^(2r+1)-u_-^(2r+1))/(alpha*(u_+-u_-)).
For roots with sum s=-a/alpha and product p=(b-t)/alpha, the difference
quotient H_n=(u_+^(n+1)-u_-^(n+1))/(u_+-u_-) satisfies
 H_0=1, H_1=s, H_n=s H_(n-1)-p H_(n-2).
Therefore H_(2r) has t-degree r and t^r coefficient alpha^-r.
Taking the coefficient of t^r in F proves that a rational function
f(c) has derivative f'=k/alpha^(r+1). Higher t coefficients, if any,
have derivative zero and do not affect this coefficient equation.

## Rational primitive root count

More generally, if a nonconstant polynomial alpha of degree d has
n distinct roots and 1/alpha^K has a rational primitive f, K>=1,
then n=1 and Kd>=2. At a root of multiplicity d_i, 1/alpha^K
has pole order K d_i. If K d_i=1, a rational derivative cannot
have this simple pole. Otherwise f has pole order K d_i-1.
There are no other finite poles of f. Since its derivative decays
at infinity with order -Kd, f has no polynomial part except a
constant. Subtract that constant. It then has a zero at infinity
of order Kd-1, but its total finite pole order is Kd-n.
The divisor of a nonzero rational function on P1 has degree zero,
so Kd-1<=Kd-n, hence n<=1. Nonconstancy gives n=1.
Apply K=r+1 to the trace differential.

## Scope and next missing input

This is independent of discriminant resonance and applies before
any localization or field descent. For an odd-exponent actual chart
with a quadratic output, all multiple distinct leading-coefficient
roots are excluded by the full Jacobian equation itself. The existing
nonresonant finite producer, if independently accepted, would leave
only alpha=C(c-c0)^d with deg(a^2-4alpha b)<=d, and the separately
explicit higher-normal-degree and even-exponent residuals.
There is no source-wide selector, no complete residual exclusion,
and no JC2 conclusion. The rational trace is taken only in the generic
quadratic A-fiber algebra; it is not a trace from the original Keller
source field or from an unrelated normalizer.
