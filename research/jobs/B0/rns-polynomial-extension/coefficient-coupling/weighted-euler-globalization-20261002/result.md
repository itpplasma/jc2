# Weighted Euler globalization and finite missing ramification

2 October 2026. Controller discovery and falsification packet.
Base: 70ba71815804c3649a44be6be37e56e8fcd9eea0.
Consumer: B0_NEW_GLOBAL_INPUT. Independent Luna review accepts the repaired
normalization and the exact scoped claims. All JC2 parent claims remain open.

The reader is a mathematical reviewer checking a proposed global replacement
for the marked conductor inequality. The proposed replacement lifts weighted
target scaling to the whole source. This packet proves a conditional inverse
consumer and supplies exact controls for two weaker globalization premises.
It does not produce the missing source implication or prove JC2.

## Actual source and the conditional inverse consumer

Let P,Q in S=C[x,y] satisfy J(P,Q)=kappa!=0. Choose a target center
in a finite-etale open and translate it to zero. The fiber over zero then
has exactly mu=[C(x,y):C(P,Q)] retained points. For positive integers r,s,
put

    E=kappa^-1*((r*P*Q_y-s*Q*P_y)*partial_x
               +(s*Q*P_x-r*P*Q_x)*partial_y).

Then EP=rP, EQ=sQ, div E=r+s. The rational function Q^r/P^s is a
nonconstant first integral. E vanishes exactly where P=Q=0, and its
linearization at each zero is conjugate to diag(r,s). Indeed the
invertible Jacobian matrix sends E to (rP,sQ); at a zero, differentiation
gives the asserted conjugacy. Every zero is isolated and nondegenerate.

If E is locally finite on S, then mu=1 and the original pair has a
polynomial inverse. Here locally finite means that for each f in S the
span of E^j(f), j>=0, is finite dimensional.

Proof: fix one retained zero a. The completed source local ring at a is
C[[P,Q]], and E acts there as rP*partial_P+sQ*partial_Q. A generalized
eigenvector with eigenvalue lambda has Taylor coefficients satisfying
(ri+sj-lambda)^N*f_ij=0. Thus it is an actual eigenvector, lambda is a
nonnegative integer, and the zero eigenvectors are constants. Injectivity
of S into its completed local ring transfers these conclusions to S.
Local finiteness decomposes each f in S into finitely many eigenvectors.
Every positive eigenvector vanishes at every zero of E. The constant
component of f therefore gives the same value at all such zeros. Applying
this to x,y shows that E has at most one zero. The chosen finite-etale
fiber has mu points, so mu=1. The reviewed mu-one terminal inverse theorem
then supplies all four identities in docs/target.md.

This is a conditional consumer. For all actual Keller sources, producing
its local-finiteness premise would be a JC2-strength theorem; the consumer
does not make that premise true. In particular, eigenvectors P,Q alone
do not decompose the whole source ring into eigenvectors.

## A uniform centered rational control

For every n>=2, coprime 1<r<s, and beta!=0, use the Laurent source

    S_laur=C[x,y,1/x], P=1+x^-n, Q=-x^(n+1)*y/n.

Exactly J(P,Q)=1. The source field is a degree-n extension of C(P,Q):

    x^n=(P-1)^-1, y=-n*Q/x^(n+1).

Irreducibility follows from the simple P=1 valuation. Over P!=1 this
map is finite etale: x is a unit satisfying a monic equation with unit
derivative n*x^(n-1). Target zero has n retained preimages x^n=-1,y=0.

Its lifted weighted Euler field is nevertheless polynomial on A2:

    E=-(r/n)*(x^(n+1)+x)*partial_x
      +[r+s+(r/n)*((n+1)*x^n+1)]*y*partial_y.

It satisfies EP=rP, EQ=sQ, div E=r+s and

    E=X_H+(r+s)*x*partial_x,
    H=[-(r/n)*x^(n+1)-(r+s+r/n)*x]*y,
    X_H=H_y*partial_x-H_x*partial_y.

Even PQ=-x*(x^n+1)*y/n is polynomial and squarefree. On the Laurent
source all E zeros are the n retained target-zero preimages, each with
linearization diag(r,s). On the whole plane there is an extra zero at
x=y=0 with eigenvalues -r/n and r+s+r/n. The entire-plane node
condition cannot be transferred from this source open.

The complete cusp pullback Q^r=beta^r*P^s has affine normalization

    t^n=z^r-1, t=1/x,
    P=z^r, Q=beta*z^s, y=-n*beta*z^s*t^(n+1).

To identify the normalization, first write the actual pullback over C(t)
as Y^r=c*(1+t^n)^s, where Y=y/t^(n+1) and c=(-n)^r*beta^r!=0.
At a simple root of 1+t^n, a valuation in any root field satisfies
r*w(Y)=s*w(1+t^n). Since gcd(r,s)=1, its ramification index is divisible
by r. The root field therefore has degree at least r, proving that the
degree-r equation is irreducible. The Laurent pullback is reduced and
irreducible. Put q0=Q/beta and choose integers A0,B0 with A0*r+B0*s=1.
In this function field, z=P^A0*q0^B0 satisfies z^r=P and z^s=q0.
Adjoining z is consequently birational as well as finite. Its ring is
C[t,t^-1,z]/(z^r-1-t^n), whose fraction field is the source cusp field.
The curve t^n=z^r-1 is smooth: its two derivatives cannot vanish
simultaneously on it. It is irreducible by Eisenstein at any simple root
of z^r-1. Thus its t!=0 open is the actual cusp normalization and the
displayed affine curve is its completion across t=0.
The finite missing marks are exactly
the r points t=0,z=z0 with z0^r=1. The n points above z=0 are retained.
Any further points in the smooth projective completion lie over z=infinity.

At a finite missing mark, t is a local parameter and

    z=z0*(1+t^n)^(1/r), ord_t(z-z0)=n.

Hence the complete finite ramification sum is r*(n-1)>0. It is unbounded
in n and retains every cusp component and finite missing mark.

In the honest birational boundary chart v=x^(n+1)*y, the field and its
logarithmic first-integral form become

    E=(r/n)*(t^(1-n)+t)*partial_t+s*v*partial_v,
    eta=r*dQ/Q-s*dP/P
        =r*dv/v-s*n*t^(n-1)/(1+t^n)*dt.

At the cusp marks v=-n*beta*z0^s!=0, eta is regular and has zero residue
along t=0. The saturated foliation t^(n-1)*E is regular and transverse
to that boundary. The time-parametrized field itself has a pole of order
n-1 there; its restriction satisfies E(z)=z. Thus regularity of the
foliation or of eta does not remove positive finite missing ramification.

The precise dropped source hypothesis is nu_(x=0)(P)=-n. Q, E, H and
PQ are already polynomial on the whole plane. This is a uniform scoped
no-go for replacing separate full P,Q polynomiality by these weaker data.
It is not an RNS realization or a polynomial Keller counterexample.

## Positive finite nodes do not supply an algebraic flow

On the actual plane, consider

    G=x*(1+xy)*partial_x+y*(1-xy)*partial_y.

It has divergence 2, unique zero (0,0), and DG(0)=I. With u=xy,
G(u)=2u and G^j(x)=x*f_j(u), where

    f_0=1, f_(j+1)=(1+u)*f_j+2u*f_j'.

Thus deg f_j=j with leading coefficient 1, so G is not locally finite.
Its analytic flow is entire in complex time:

    x(t)=x0*exp[t+u0*(exp(2t)-1)/2],
    y(t)=y0*exp[t-u0*(exp(2t)-1)/2].

It has no nonconstant rational first integral. Expand a rational invariant
in C(u)((x)). Each coefficient a_m(u) in C(u) obeys

    2u*a_m'+m*(1+u)*a_m=0.

For m!=0, a nonzero rational coefficient would have logarithmic derivative
-m/2-m/(2u), whose nonzero constant limit at infinity is impossible for
a rational logarithmic derivative. The m=0 coefficient is constant.
The Laurent expansion is injective, proving the assertion.

This control excludes the inference from positive finite-node type and
constant divergence to local finiteness, even with analytic completeness.
It drops rational integrability and the actual full-J eigenpolynomial pair.
No stronger claim retaining those premises is refuted here.

## First gap and next distinct implication

The actual source supplies polynomiality of both eigenoutputs, rational
integrability, constant divergence, and uniform positive finite-node type.
A global theorem using this conjunction to control the unsaturated field
at every missing boundary prime is still absent. The first unsupported
bridge is extension of local/eigenpolynomial structure to the whole source
flow or to the finite target normalization. An invariant affine line is
already a reviewed inverse consumer and supplies no fresh selector.

Use the rational control's exact failed affine row P at x=0 to test a
source-polynomial repair. Preserve all g>=3 RNS sources, q=1/resonant
cases, and canonical N>1. No graph parent or terminal theorem is closed.
