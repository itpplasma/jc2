# Cubic critical equations: exact degree-25 discriminant reduction

AUTHOR NARROWING; independent review required. No promotion is asserted.
Consumer: `POISSON_CANDIDATE_ADMISSION`.
Base: `fee96b67c543684cac7a329bba8dca8c3d714fb7`.

## Claim and boundary

Over C, put

```
H = lambda w^3(w-1), A = w-v, B = aw+b,
C = c2 w^2+c1 w+c0, E = e3 w^3+e2 w^2+e1 w+e0,
F = H/q^2 + q^3 A^3 + q^2 A^2 B + q A C + E.
```

Assume `lambda*v*c0 != 0`. The constant B,C,E corner can be excluded as
requested; the calculation below does not need that exclusion. This note
gives an exact necessary-and-sufficient finite union of coefficient systems
for F to have **no native critical point**. It does not solve those systems
or assert that their union is empty. A critical point excludes a native
bracket-one mate; critical-free does not imply a mate.

All roots and multiplicities below are complex. No degree cutoff on a mate,
numerical roots, prior author exclusion, or decoder theorem is used.

## Literal equations and saturation chart

On q != 0, the two native critical equations are

```
calE = q^3 F_q = -2H + 3q^5 A^3 + 2q^4 A^2 B + q^3 A C,
calN = q^2 F_w = H' + 3q^5 A^2 + q^4(2AB+aA^2)
                         + q^3(C+AC') + q^2 E'.
```

On the additional chart A != 0, set x=qA and J=HA^2. This is a chart
isomorphism, not an asserted native automorphism. Then

```
f(x,w) = x^3+B x^2+C x+E+J/x^2,
P = x^3 f_x = 3x^5+2B x^4+C x^3-2J,
Q = x^2 f_w = a x^4+C' x^3+E' x^2+J'.
```

Direct substitution gives `P=A^2 calE` and `Q=A(A calN-calE)`.
Thus `P=Q=0`, saturated by `x(w-v)`, is exactly the native critical
locus with qA != 0. The missing A=0 chart is reconstructed below.

## A norm with no degree-drop exception

Let M be multiplication by x on the free rank-five C[w]-algebra

```
L = C[w][x]/(P/3),  basis (1,x,x^2,x^3,x^4).
R(w) = det(a M^4+C' M^3+E' M^2+J' I).
```

This definition retains zero leading coefficients of Q automatically.
For every specialization under consideration,

```
deg_w R = 25,        leading coefficient R = (6 lambda)^5.       (1)
```

Proof: set w=t^-5 and x=t^-6 y. Then `t^30 P=3y^5-2lambda+O(t)`.
The five nonzero roots of its constant term are simple, so each lifts by
recursive coefficient solving to a formal power series y_i(t). Also
`t^25 Q(t^-6 y_i(t),t^-5)=6lambda+O(t)`. The determinant defining R is the
product of Q over those five roots; hence
`R(t^-5)=(6lambda)^5 t^-125(1+O(t))`. Since R is a polynomial, (1) follows.
This proves (1) without a generic-parameter qualification.

At a fixed w, R(w)=0 iff P and Q have a common x-root: multiplication by Q
in the finite algebra L specialized at w is singular precisely when Q is
not a unit, equivalently when it vanishes at one of the roots of P.
In particular the affine critical scheme P=Q=0 is finite. Its length is
25: the cokernel of this multiplication matrix is C[x,w]/(P,Q), and Smith
normal form over C[w] gives length equal to the degree of its determinant.

## Every excluded root is retained explicitly

If x=0, then P=Q=0 iff J=J'=0. Since v != 0, these w are exactly 0 and v
(including their collision with 1 when v=1). Thus every root of R outside
{0,v} yields a native critical point with q=x/(w-v) != 0 and w != 0.

At w=0, all nonzero x-solutions are exactly the common roots of

```
U0 = 3x^2+2b x+c0,       V0 = a x^2+c1 x+e1.
D0 = a^2 c0^2+4ab^2 e1-2ab c0 c1-6a c0 e1
                         -6b c1 e1+3c0 c1^2+9e1^2.             (2)
```

Because c0 != 0, all roots of U0 are nonzero. The scalar D0 is nine times
the norm of V0 in C[x]/(U0/3), so `D0=0` is equivalent to a native critical
point at w=0, even if V0 drops degree or vanishes identically. It is a
padded quadratic resultant; no actual-degree normalization is needed.

At w=v, use the original q chart, not x=qA:

* If v != 1, `F_q=-2lambda v^3(v-1)/q^3 != 0`; there is no critical point.
* If v=1, `F_q=0` and `q^2 F_w=lambda+C(1)q^3+E'(1)q^2`.
  There is a nonzero q-root iff `(C(1),E'(1)) != (0,0)`. The nonzero
  constant lambda retains all degree-two and degree-three cases.

Finally, q=0 forces w=0 or 1 in B2. In local coordinates (q,r), the q
derivative at the first line is `-v c0`, and the r derivative at the second
line is lambda. Both boundary lines are regular for F.

## Exact finite discriminant criterion

F has no native critical point if and only if all the following hold:

1. D0 != 0.
2. If v=1, then C(1)=E'(1)=0.
3. For an integer k in the ranges below, the following polynomial identity
   holds exactly:

```
R(w) = (6lambda)^5 w^k (w-v)^(25-k).                           (3)
```

The proof is just the exhausted root list: (3) excludes every root outside
{0,v}; (2) excludes every nonzero x-root at 0; the original q chart decides
all points at v; the two q=0 lines are regular. Conversely a critical-free
F leaves only the two excluded root values for R, so (1) forces (3).

The allowable integers can be restricted uniformly to

```
v != 1:   6 <= k <= 22,
v = 1:    6 <= k <= 17.                                      (4)
```

To prove the lower bound, put kappa=-lambda v^2. At (x,w)=(0,0), the
initial cubic of P is `c0 x^3-2kappa w^3`. It has three distinct branches
`x=w z_i(w)` with `z_i(0)^3=2kappa/c0`. Along each branch Q has order at
least two. The local intersection multiplicity is therefore at least six.

For v != 1, write s=w-v. Here `J=kappa_v s^2+O(s^3)`, kappa_v != 0,
and Q has nonzero linear s-term. Solving Q=0 gives s=O(x^2), and P on this
branch is O(x^3). This supplies multiplicity at least three at (0,v).

For v=1 under condition 2, Q has leading terms
`3lambda s^2+C'(1)x^3+E''(1)s x^2+a x^4` and higher terms. Its two
Puiseux branches have ord_x(s) >= 3/2. Along either branch every term of
P has order at least four, since C(1)=0 and J has an s^3 factor. Their
sum gives multiplicity at least eight at (0,1), proving the second range.
If B(1) != 0 this local multiplicity is exactly eight; if B(1)=0 it is at
least nine, further restricting k <= 16.

There is also an exact split at the first endpoint. Define

```
Delta0 = 4 e1^3-27lambda v^2 c0^2.
```

On the three branches at zero the leading coefficient of Q/w^2 is
`e1 z_i(0)^2+3kappa`. It vanishes for one branch iff Delta0=0, and cannot
vanish for two branches. Therefore, when D0 != 0,

```
k=6 iff Delta0 != 0;    Delta0=0 implies k >= 7.               (5)
```

Equations (2)--(5), together with the 25 coefficient equalities of (3),
are an explicit finite union of parameter systems equivalent to the full
critical-free locus. The leading coefficient equality is automatic.
No exceptional resultant root or lower-degree Q case is discarded.

## An open stratum is already excluded

For v != 1 define Dv by the same quadratic expression as D0, substituting
`b=B(v), c0=C(v), c1=C'(v), e1=E'(v)` and retaining a.
If `Delta0*C(v)*Dv != 0`, F has a native critical point. Indeed D0=0
already supplies one. Otherwise R has order exactly six at zero, while
C(v) != 0 gives order exactly three at (x,w)=(0,v), and Dv != 0 excludes
the other x-roots at v. The remaining degree sixteen of R must occur away
from {0,v}. Thus a critical-free v != 1 parameter must lie in the explicit
hypersurface union `Delta0*C(v)*Dv=0`.

## Evidence, first gap, and conditional suffix

`certificate.py` checks the literal source derivatives, matrix norm against
an independent resultant, degree and endpoint orders in four exact
specializations, and an explicit native critical point. A lambda=0 mutation
destroys the fixed-degree invariant, as required. These computations check
identities and controls; the universal proof is above.

First gap for a uniform critical-point theorem: prove the coefficient
systems (3)--(5) inconsistent, or exhibit a solution. The length 25 alone
does not bound absorption at the excluded chart points tightly enough.
The initial weighted-count attempt is retained through the exact
discriminant repair, not promoted into emptiness.

Surviving conditional suffix: any parameter for which (3) fails, D0=0, or
the stated v=1 endpoint test succeeds has a native critical point and hence
no native bracket-one mate. No decoder lift is asserted here, including for
critical points at w=0. No claim about unrestricted JC2 follows.

Optional next distinct critical-geometry test: solve the finite coefficient
systems, beginning with v != 1 and k=6 (Delta0 != 0), or prove a sharper
local intersection bound at the exceptional points. This is not an admission
priority: the controller is separately reviewing a reported bottom-row
obstruction, which is neither assumed nor audited here. Do not replace this
critical-geometry question by a larger mate search.
