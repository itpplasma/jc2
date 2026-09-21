# Balanced trigonal cusps: a uniform normal form and real corridor

21 September 2026. AUTHOR-PROOF; independent review pending.
Novelty unresolved. This is a target-geometry theorem, not unrestricted JC2.

## Statement

Fix an integer k >= 1. Suppose a polynomial parametrization (p0,q0)
has degrees (3,3k+1) and its image has two distinct finite unibranch
singularities of analytic type A_(2k). Then an affine change of the
normalization parameter and a polynomial automorphism of the target take
the parametrization to (p,F_k), where

    p(t) = t^3/3 - t^2/2,
    F_0(t) = t,
    F_(j+1)(t) = integral from 0 to t of p'(z) F_j(z) dz.

For every real u in (-1/6,0), write the three roots of p(t)=u as
t_- < 0 < t_m < 1 < t_+. The value F_k(t_m) differs from both outer
values. In particular no collision has a normalization preimage in (0,1).

The statement makes no claim that every trigonal curve has these two
singularities. Its consumer is the real-trigonal-corridor source theorem.
The separate iterated-cubic ODE packet supplies the assertion that all
remaining singularities are ordinary nodes.

## 1. Normalization and critical points

The map to the image is finite: t is integral over C[p0]. Its generic
degree divides both deg p0 and deg q0, by the tower formula for the
function fields C(p0) and C(q0). These degrees are coprime, so it is
birational and A1 is the normalization of the image.

At each specified unibranch singularity the normalization differential
vanishes. Thus its parameter is a zero of p0'. There are two distinct
such parameters and deg p0'=2, so both roots are simple and exhaust it.
An affine parameter change sends them to 0,1. Scaling and translating the
first target coordinate then gives the displayed p. These are invertible
changes, and the degree of the second coordinate remains 3k+1.

Write q for the transformed second coordinate and set

    D f = f'/p'.

This initially denotes a rational function operator; polynomiality below
is proved, not assumed.

## 2. Repeated division is polynomial

At c=0 or 1 choose a local analytic coordinate w with p-p(c)=w^2.
Such w exists because p' has a simple zero. The A_(2k) type implies

    q(w) = E(w^2) + w^(2k+1) U(w^2),  U(0) != 0,

where E and U are analytic. Indeed p-p(c) has order two and is a
transverse multiplicity-two projection of this branch; the first odd
characteristic exponent is 2k+1. An earlier odd exponent would give a
different A type. An arbitrary analytic even part is allowed.

In this coordinate D = (1/(2w)) d/dw. After j applications the first
odd exponent is 2(k-j)+1, with nonzero coefficient, for 0 <= j <= k.
For j<k it is at least three, so the derivative of D^j q vanishes at
both c=0,1. Inductively, if D^j q is polynomial, its derivative is
divisible by the squarefree polynomial p'=t(t-1). Consequently
D^(j+1)q is polynomial. This proves polynomiality through j=k.

Every application reduces degree by exactly three: the leading derivative
is nonzero and division is by a degree-two polynomial. Hence

    D^k q = a t + b,  a != 0.

The recurrence gives D F_j = F_(j-1), and deg F_j=3j+1 with leading
coefficient 1/product_(h=1)^j(3h+1). Therefore D^k(q-aF_k)=b.
Successive integration with respect to p, starting from this constant,
shows

    q = a F_k + A(p),  deg A <= k.

For completeness, D f=g means f'=p'g. If g is a polynomial in p,
its polynomial antiderivative with respect to p gives f up to a constant.
Iterating this observation k times proves the displayed assertion without
assuming any rational-function kernel statement.

The triangular target automorphism (u,v) -> (u,(v-A(u))/a) has inverse
(u,v) -> (u,av+A(u)). This proves the normal form. In particular it is
a lawful target transport for a Keller map; its Jacobian is the nonzero
constant 1/a. No fixed original degree convention is retained after this
transport except the explicitly proved parametrization degrees.

## 3. Exact integral difference

For any a,b with p(a)=p(b)=u, polynomial integration gives

    F_k(b)-F_k(a) = (-1)^k/k! * integral_a^b (p(t)-u)^k dt.       (1)

The path is immaterial over C since the integrand is polynomial. To see
(1), first integrate F_k'=p'F_(k-1) by parts with antiderivative p-u.
The endpoint term vanishes. Repeat, using F_j'=p'F_(j-1), and finally
F_0'=1. All endpoint terms contain a positive power of p-u.

For real u in (-1/6,0), the cubic has the three ordered roots in the
statement. It is positive relative to u on (t_-,t_m), and negative
relative to u on (t_m,t_+). Thus (1) gives the strict signs

    sign(F_k(t_m)-F_k(t_-)) = (-1)^k,
    sign(F_k(t_+)-F_k(t_m)) = +1.

The middle value never collides with another value in this interval.
Every t in (0,1) is the middle root at u=p(t), proving the corridor claim.
When k is even all three values are ordered; when k is odd the middle
value lies below both outer values. Outer-outer collisions are permitted.

At u=0 the other root is 3/2, and p(t)<0 on (0,3/2). Formula (1) gives
F_k(3/2)-F_k(0)>0. At u=-1/6 the other root is -1/2 and
p(t)+1/6>0 on (-1/2,1), giving a nonzero endpoint difference of sign
(-1)^k. Neither endpoint image has an extra normalization preimage.

## Scope boundary

This proves one normal form for the entire balanced two-cusp family,
with unbounded k. It does not classify asymmetric cusp orders, nontrigonal
curves, nonprimitive infinity, or reducible nongraph unions. No finite
enumeration is used. Application to actual Keller sources additionally
requires the separately reviewed residual-node and marked-corridor
source adapters, with their original-source dependencies.
