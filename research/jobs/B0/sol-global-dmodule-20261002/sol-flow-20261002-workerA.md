# Flow worker A: formal node rigidity and invariant-curve exactness

MODE / RESULT: DISCOVER / two exact source implications; global producer blocked.
Frozen base: 1c31b4fefc97e258b4545d3ac71fca91ccdaab61.
Controller-supplied tracked worktree patch SHA-256:
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855.
Observed HEAD agrees. No degree cutoff, host work, integration, or promotion.

## Packet

Let E=A(x,y)partial_x+B(x,y)partial_y be polynomial on the entire A2.
Its divergence is c=r+s, where 1<r<s are positive coprime integers.
Its finite zero set is nonempty and finite; every zero is nondegenerate
with eigenvalues exactly r,s. Rational functions h,H satisfy

J(h,H)=c,  E(h)=c h,  E(H)=0.

Thus E=h X_H, with X_H=H_y partial_x-H_x partial_y. The rational
semiconjugacy produces flow algebraic over t=exp(c tau), but no completeness
or source-ring local finiteness is inferred.

Question: do all-positive finite zeros force the complete flow correspondence
to be unramified over C*, or even exclude all finite-parameter escape?

## 1. Exact formal volume-preserving linearization at every finite zero

There are no nonlinear resonances. For the smaller eigenvalue, r=a r+b s
with a+b>=2 is impossible. For the larger, s=a r+b s with a+b>=2 forces
b=0 and r|s, contrary to coprimality and r>1.

The standard homogeneous-degree recursion therefore constructs a formal
coordinate change (u,v) with invertible linear part such that

E=r u partial_u+s v partial_v.

No analytic convergence theorem is needed for the following branch orders.
Write the original volume form in these coordinates as

dx wedge dy=rho(u,v) du wedge dv,

where rho is a formal unit. Comparing Lie derivatives, original constant
divergence c and r+s=c imply E(rho)=0. Every nonconstant formal monomial
has strictly positive weight, so rho is constant. Therefore the formal
linearizing coordinates have a constant nonzero Jacobian k=J_xy(u,v).
This is stronger than unrestricted formal linearization.

## 2. Local rational first integral and companion are rigid

In the fraction field of C[[u,v]], every meromorphic germ killed by E is
a rational function of W=v^r/u^s. To see this, represent it as N/D with
formal power series, and substitute (lambda^r u,lambda^s v). Invariance
makes this quotient independent of lambda. Taking its lowest lambda weight
shows it equals N_m/D_m, a ratio of weighted homogeneous polynomials of
the same weight. Such ratios form C(v^r/u^s), since gcd(r,s)=1.

Consequently H=phi(W) for a nonconstant rational phi. Nonconstancy follows
from J(h,H)=c. Put h0=u^(s+1)v^(1-r). Direct differentiation gives

E(h0)=c h0,   J_uv(h0,W)=c.

Since E=h X_H and J_xy(u,v)=k, the actual companion is exactly

h=k^(-1) h0/phi'(W).

There is no free additive function of H compatible with the eigenidentity:
E(h)=c h excludes such an additive term. These are identities of actual
formal meromorphic germs, not unrelated local controls.

For a generic value H=a, every root W=w of phi(W)=a is nonzero, finite,
and noncritical. Its local branch is the irreducible cusp

v^r=w u^s,

with normalization u=a0 z^r, v=b0 z^s, b0^r=w a0^s. Coprimality gives
one branch for each w. On that normalized branch,

E=z partial_z,   ord_z(h)=r(s+1)+s(1-r)=c.

The time differential eta=dh/(c h) therefore has residue +1 at each
finite zero, on each generic local leaf branch. The positive source
zeros produce zero marks of h, never pole marks of h.

At a finite source point where E is nonzero, a generic leaf cannot have
an isolated zero or pole of h: its local nonvanishing tangent field and
E(h)=c h force the order to be zero. Thus any other zeros or poles on
a generic leaf normalization are at source infinity. This last statement
requires choosing H away from the finitely many exceptional H-values of
components of div(h); it does not discard any generic branch.

## 3. New global invariant-curve exactness constraint

Set alpha=i_E(dx wedge dy)=A dy-B dx. Then d alpha=c dx wedge dy.
Polynomial closed-form exactness gives a polynomial F with

alpha=c x dy+dF.

For every E-invariant affine algebraic curve C, pullback of alpha to its
normalization is zero: at a smooth point both E and the curve tangent lie
in the same one-dimensional line. The identity extends across the dense
smooth locus. Hence on the normalization

x dy=-(1/c)d(F|C).

Thus x dy is an EXACT regular differential on every invariant affine
curve. In particular, an invariant curve xy=1 is impossible: on its
normalization x=z, y=z^(-1), xdy=-dz/z is not exact.

This constrains possible pole-divisor curves of h,H and all exceptional
pencil components. It supplies no proof that every invariant curve meets
a finite zero. Exactness alone admits affine curves disjoint from a node.

A declared relaxation control illustrates this. Take

C: x^2 y-x^4-1=0,  E0=-c x partial_x+(2c y-4c x^2)partial_y.

Then C is invariant and isomorphic to C*, with x=z, y=z^2+z^(-2).
The form xdy=d((2/3)z^3+2/z) is exact. C avoids the unique finite zero
(0,0). The divergence is c, but that zero has eigenvalues -c,2c.
The control therefore FAILS the all-positive zero hypothesis explicitly;
it is not a counterexample to the full candidate. It prevents promoting
invariant-curve exactness by itself to the desired curve-meets-node claim.

## 4. First unsupported bridge remains at infinity

On a compact normalized generic leaf, h is a rational map. The finite
source zeros above contribute the controlled zero marks of order c.
A missing infinity point may nevertheless satisfy h=h1 in C*, with

h-h1=a z^e+...,  a!=0.

Then the actual field has normalized expression

E=(c h1/(e a)) z^(1-e)partial_z+... .

For e>1 this is a pole and gives finite-time branching; e=1 gives regular
nonzero traversal of an omitted point and still allows finite-time escape.
The formal finite-zero identities do not constrain e or eliminate h1.
Invariant-curve exactness constrains affine curve periods, not these
infinity branches of the complete same-source flow correspondence.

No argument here turns constant divergence into a boundary upper bound,
uses absence of finite saddles to remove infinity critical points, or
exchanges source properness with regularity of the formal action.

FIRST GAP: a source-global theorem relating the all-positive COMPLETE
finite zero set to the critical/omitted infinity marks over h in C*.
Without that theorem, unramified correspondence and completeness remain
unproved. Even unramifiedness alone would leave unramified omitted escape.

NEXT DISTINCT ACTION: test whether all-positive zeros strengthen the exact
invariant-curve condition to force every exceptional rational-pencil
component to meet a finite zero; if so, preserve the actual component
markings and determine whether that excludes finite nonzero h infinity
marks. The curve-meets-zero implication is presently unsupported.
