# Retained-line collision equations in the common source frame

2026-09-25. First-pass author derivation for W16_SCOPE_ASSEMBLY.
Disposition: exact reduction and precise block; independent review pending.
Reader: the W16 controller and an independent mathematical reviewer.

## Source and chart hypotheses

Keep the unchanged source pair in its reviewed common linear frame:
S=C[x,y], R=C[P,Q], K=Frac(R), L=Frac(S), and J_(x,y)(P,Q)=kappa in C*.
The constant kappa is the Jacobian in this frame. Write A for the integral
closure of R in L. Every chart below belongs to an actual missing prime of
this same source and its finite normalizer Spec(A); arbitrary labelled
formal charts are not substitutes.

For each actual prime i the reviewed transition is

    x=w_i^q_i, c_i=w_i^n_i*y+beta_i(w_i), u_i=1/w_i,
    n_i=q_i+e_i, beta_i in w_i*C[w_i].

Write A_i(u_i,c_i)=P and B_i(u_i,c_i)=Q after substitution. These are
polynomials in the admitted chart, with
J_(u_i,c_i)(A_i,B_i)=-q_i*kappa*u_i^(e_i-1).
All q_i and all beta_i are retained. With N=lcm_i(q_i), E=L(z), z^N=x,
we may take w_i=z^(N/q_i). The retained source line is x=0, or z=0
upstairs. It is outside every missing-prime chart; it is not u_i=0.
The lifted map restricted to z=0 is the same parametrized curve as below.
Its transverse Jacobian vanishes there if N>1; we use the original source
Jacobian, never the cover Jacobian as an etaleness assertion.

## Exact recovery of the line polynomials

Put a(y)=P(0,y), b(y)=Q(0,y). Expand either chart output G_i corresponding
to F=P or Q as G_i(u,c)=sum_j p_ij(u)c^j. Define Laurent polynomials

    H_i,ell(w)=w^(n_i*ell) * sum_(j>=ell) binom(j,ell)
                           p_ij(1/w)*beta_i(w)^(j-ell).

If F(x,y)=sum_ell f_ell(x)y^ell, the binomial theorem gives the exact
identity

    H_i,ell(w)=f_ell(w^q_i).

Thus H_i,ell lies in C[w^q_i], not merely C[w]. Set

    f_ell(0)=[w^0]H_i,ell(w).

Here [w^0] means Laurent coefficient extraction after all cancellations;
it is not evaluation of G_i at w=0. More generally the coefficient of x^m
in f_ell is [w^(q_i*m)]H_i,ell. These statements include all source rows.
They apply to q_i=1 and q_i>1 with no beta normalization.

For h(y)=sum_ell h_ell y^ell set

    D_h(s,t)=(h(s)-h(t))/(s-t)
            =sum_(ell>=1) h_ell sum_(k=0)^(ell-1) s^(ell-1-k)t^k.

Consequently each chart recovers the same explicit collision equations

    D_a(s,t)=sum_(ell>=1) [w^0]H_i,ell,P(w)
                            sum_(k=0)^(ell-1) s^(ell-1-k)t^k =0,
    D_b(s,t)=sum_(ell>=1) [w^0]H_i,ell,Q(w)
                            sum_(k=0)^(ell-1) s^(ell-1-k)t^k =0,
    s != t.                                                     (1)

These are finite polynomial equations for the unchanged pair. There is no
specialization at the missing boundary in their derivation.

## Collision criterion with the exact diagonal removed

Let r(y)=P_x(0,y), v(y)=Q_x(0,y). Restricting the source Jacobian yields

    r(y)b'(y)-a'(y)v(y)=kappa.                                    (2)

Thus a' and b' have no common zero. On s=t the two divided differences
are a'(s), b'(s), so their common zero set has no diagonal point.
Over C the following statements are therefore equivalent:

1. The source map restricted to x=0 is injective on C-points.
2. D_a and D_b have no common zero in C^2.
3. (D_a,D_b)=C[s,t].
4. There are U,V in C[s,t] with U D_a+V D_b=1.

Proof: off the diagonal their zeros are exactly collisions by (1);
(2) excludes every diagonal zero. The weak Nullstellensatz gives the
unit-ideal criterion and its Bezout certificate. This also handles a
constant a or b: (2) still excludes simultaneous derivative vanishing.
No degree assumption or generic-fiber argument occurs.

Without (2) one must instead test
(D_a,D_b, h(s-t)-1)=C[s,t,h]. For the actual Keller pair, (2) explains
why the simpler unsaturated two-generator ideal is exact.

## Several actual primes

For two actual primes i,j the coefficient identities include

    [w_i^(q_i*m)]H_i,ell,F = [w_j^(q_j*m)]H_j,ell,F
                          = [x^m]f_ell(x)                       (3)

for every m,ell and each F=P,Q, with all forbidden powers zero.
If one introduces independent chart coefficient arrays, (3) is necessary
same-source compatibility. Once the arrays are defined by the unchanged
P,Q, (3) is an identity, including its m=0 collision rows. Adding a second
or further copy of (1) leaves precisely the same collision ideal.
The transformed exact-J identities are likewise pullbacks of the same
source identity; their different q_i,e_i do not create independent
Jacobian equations on this source pair.

This does not show that the full simultaneous membership constraints
cannot force injectivity. They constrain the allowed global polynomial
P,Q and can be restrictive. The reviewed all-chart theorem identifies
their source-polynomial intersection exactly with A. It does not give a
Bezout certificate for D_a,D_b. In particular membership of P,Q in A is
already part of the actual normalizer construction.

The precise remaining assertion for this task is:

    For every globally polynomial exact Keller pair satisfying the actual
    simultaneous chart memberships and same-source identities (3),
    prove (D_(P(0,y)), D_(Q(0,y)))=C[s,t].                         (4)

A useful new cross-prime relation must yield (4), or exclude its off-diagonal
zero scheme, using the shared full coefficient arrays. Equality of the
recovered restrictions and the pulled-back Jacobian rows does not do this:
those operations only reproduce (1) and (2). No general impossibility of
proving (4) from the full hypotheses is claimed here.

## A control for the local and formal shortcut

The following control separates (2), and even a formal exact Jacobian,
from (4). It is not an actual missing-prime source or a polynomial Keller
counterexample. Over C put

    a(y)=y^2-1, b(y)=y^3-y,
    P0(X,y)=y^2-1-X,
    Q0(X,y)=y^3-y-(3/2)X*y.

Direct differentiation gives J_(X,y)(P0,Q0)=1+(3/2)X. It is nonzero on
the whole line X=0 and gives (2) with r=-1,v=-(3/2)y,kappa=1.
Nevertheless a(1)=a(-1)=b(1)=b(-1)=0. Indeed

    D_a=s+t, D_b=s^2+s*t+t^2-1,

so the collision ideal is proper, with points (1,-1),(-1,1).
The map is etale on the open X != -2/3, containing the entire line.
This verifies directly why etaleness of a neighborhood cannot prove line
injectivity.

There is also a formal exact-J version. Let h(x) in x*C[[x]] be the
unique solution h+(3/4)h^2=x; explicitly
h=(2/3)(sqrt(1+3x)-1), choosing the root with constant term 1.
Define P=P0(h(x),y), Q=Q0(h(x),y) in C[y][[x]]. Differentiation gives

    J_(x,y)(P,Q)=h'(x)*(1+(3/2)h(x))=1.

Their restrictions are still a,b and still collide. These formal series
are not source polynomials: a nonconstant polynomial h of degree d would
make h+(3/4)h^2 have degree 2d, which cannot equal x. No admitted chart
membership is asserted for them. The example blocks a formal-local
completion of the missing step; it leaves the global polynomial and
actual-prime constraints in (4) essential.

## Return and verification

Return: exact source restriction and collision equations, the equivalent
unit-ideal certificate, and the precise global same-source block (4).
This is a narrowing of the requested test, not a proof of line injectivity
or a no-go for all possible cross-prime arguments. W16 remains open.

The binomial identity, chain rule, diagonal Bezout identity, and control
are proved explicitly above. An exact symbolic check independently
confirmed the control determinant, both divided differences, both
collisions, and the formal chain-rule identity after differentiating
h+(3/4)h^2=x. Inputs and candidate patch are frozen in freeze.json.
No graph, queue, PLAN, or promotion was changed.
