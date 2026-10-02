# Exact genus-one control for selected differential exactness

Author evidence only; fresh independent review required before promotion.
Consumer: B0_NEW_GLOBAL_INPUT. Scope: a closed smooth affine plane curve and
an entire one-parameter family, not a Keller pair or its whole linear pencil.

## Frozen inputs

Base: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
SHA-256 inputs:

- `docs/agent/mathematical-contract.md`:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- `docs/proof-graph.yaml`:
  `53e582f4119ef7240ed153dad1f661fcf05a51968b14bbfebf3cfd3b42f74411`.
- `docs/lane-queue.yaml`:
  `db113e15e84bc57aa11201bb267784fc1722792a33a46aaa972228ca3808b28a`.
- `scripts/proof_context.py`:
  `6cb9aab123c69d2b0497e1e29d06b4d7ff64e11412f41abbab439d91ce3d9f9b`.

Read contract in full; ran the authorized worker `status` command.
All calculations below are exact over C. No computation cutoff or numerical
period test is used. Before writing this worker file, the SHA-256 of
`git diff HEAD --binary` (including staged changes) was
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
This file is the sole worker output and was then untracked.

## Exact claim and proof

Set

    F = x^5(1+x^3)y^2 - 1,
    h = xy(5+2x^3)/3,
    q = -x(1+x^3)y/3.

The closed affine curve C=V(F) in A^2 is smooth and irreducible, its smooth
projective completion has genus one, and both x dy and the canonical plane
differential eta=dx/F_y are exact regular differentials on C.

Indeed, x,y,1+x^3 are units on C and F_y=2/y is a unit. Hence C is smooth.
The mutually inverse substitutions

    t=1/x,  w=-x(1+x^3)y,
    x=1/t,  y=-t^4/w

identify C with

    {w^2=t^3+1, t*w != 0}.

For clarity, the inverse y formula uses w^2=t^3+1. The smooth projective
completion E has equation W^2 Z=T^3+Z^3. Its map t:E->P^1 has degree two
and four simple ramification points: the three roots of t^3+1 and infinity.
Thus 2g(E)-2=2(-2)+4=0 and g(E)=1. The cubic is not a square in C(t),
which also proves irreducibility. The removed points are exactly

    O (the unique point at infinity),
    A_+=(0,1), A_-=(0,-1),
    B_j=(rho_j,0), rho_j^3=-1, j=1,2,3.

There are six punctures. “Closed affine” means closed in A^2; it does not
mean complete. These punctures are the actual missing points of this plane
embedding, not optional labels.

Direct differentiation in the localized ambient ring gives

    3(dh-x dy)=dF/(x^4 y).

Both sides expand as

    y(5+8x^3) dx + 2x(1+x^3) dy.

Restricting to C gives x dy=dh. In the elliptic coordinates,

    h=-5w/3+1/w,
    x dy=(-5/3-1/w^2) dw=d(-5w/3+1/w).

For the other differential, F_y=2/y and 2w dw=3t^2 dt give

    eta=(y/2) dx=t^2 dt/(2w)=dw/3=dq.

The primitive q is even the restriction of a polynomial in x,y.
Thus both selected classes are zero in algebraic de Rham H^1(C).
Their periods on every closed cycle in C vanish and all their residues
at the six punctures vanish.

The exact canonical form has divisor

    div(eta)=2 A_+ + 2 A_- - 4 O

on E: its zeros occur at removed t=0 points; w has a pole of order three
at O. Thus eta is nowhere zero on C despite being exact. The poles of
h are simple at each B_j and of order three at O; dh has zero residues.

## A surviving nonzero handle period

The form omega=dt/w extends to a nonzero holomorphic differential on E.
At B_j, use 2w dw=3t^2 dt to obtain omega=2dw/(3t^2); it has no pole.
It is also regular and nonzero at O (t,w have pole orders two and three).
If omega=df for f regular on C, then f is rational on E and df=omega
on E. A pole of f would create a pole of df. Therefore f has no poles
on E and is constant, a contradiction. Hence [omega] is nonzero in
H^1_dR(C), even though [eta]=[x dy]=0.

There is also a concrete nonzero period. Orient the real oval of E by
going from t=-1 to infinity on w=+sqrt(t^3+1), and returning on the
negative branch. Its omega period is

    2 integral_{-1}^{infinity} dt/sqrt(t^3+1) > 0.

The integral converges at both ends. Detouring the oval around the
removed B_1=(-1,0), A_+, A_-, and O produces a closed cycle in C with
the same period, since omega is holomorphic at every detoured point.
This is an independent handle-period witness, not just a genus count.
Indeed dim H^1_dR(C)=2g+6-1=7; exactness of two selected forms does not
annihilate this space.

## Entire smooth one-parameter family

For c != -1, put A=c+1 and C_c=V(F-c). It is smooth because
F_y=2A/y is a unit there. The same t,w substitution gives

    w^2=A(t^3+1), t*w != 0,
    x=1/t, y=-A*t^4/w,
    eta_c=dx/F_y=dw/(3A)=d(q/A),
    x dy=dh=d(-5w/3+A/w).

Scaling w by a square root of A identifies its completion with E.
Every such fiber has genus one and the same six puncture pattern.
At c=-1 the defining polynomial is x^5(1+x^3)y^2, a nonreduced singular
fiber; this exceptional fiber cannot be silently discarded in a Keller
source argument.

## First unsupported bridge, surviving suffix, residual

The inference “curvewise exact area implies genus zero” is false.
The stronger inference “exact area and exact nowhere-zero canonical
differential on every smooth fiber imply genus zero” is also false.
This family is a named exact falsifier of both statements.

It does not falsify a theorem with the full Keller source hypotheses.
With J(U,V)=U_x V_y-U_y V_x, direct calculation gives

    J(F,q)=-(F+1).

The Jacobian is nonconstant, vanishes on the exceptional fiber, and
the canonical primitives q/(c+1) have a denominator in the parameter.
No pair with constant nonzero ambient Jacobian has been constructed.
No assertion about all linear pencils aF+bq=c follows from this test.

For an actual J(P,Q)=kappa != 0 source, each nonzero pencil member
L=aP+bQ has a polynomial mate M=uP+vQ with av-bu=1 and
J(L,M)=kappa. On L=c, the convention eta_L=dx/L_y gives

    dM=-kappa*eta_L.

The global identity P dQ-kappa x dy=dG follows because its exterior
derivative is zero in A^2, where every closed polynomial one-form is
polynomially exact. These source identities survive intact. Their
curvewise zero periods alone cannot justify deleting genus or assigning
which source-produced infinity places carry the required pole/zero data.

The remaining obligation is a new source-global implication using the
simultaneous constant-J pair, the exceptional-fiber exclusions, and
marked infinity data of its whole pencil. The present calculation neither
constructs that implication nor replaces it by a rationality restatement.
