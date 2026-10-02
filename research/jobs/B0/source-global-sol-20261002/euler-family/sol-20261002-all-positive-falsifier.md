# Whole-plane all-positive rationally integrable Euler falsifier audit

2 October 2026. Bounded exact investigation; no counterexample found.
Outcome: universal rational constant-J companion and algebraic generic
time-flow narrowing, plus an exact primitive-pencil certificate. The
all-positive global claim is neither proved nor refuted.

## Freeze and exact requested scope

HEAD: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
Full tracked `git diff --binary HEAD` SHA-256, including staged changes:
`fa21f772b41c87bb15d3643193397d8190f1b8d7fa83fb3ba06130df3af46825`.
This worker artifact is untracked evidence, not controller promotion.
The mathematical contract and B0 path were read earlier in this thread.

The proposed whole-plane hypotheses are all retained here:

    E=A partial_x+B partial_y, A,B in C[x,y],
    div E=c=r+s, coprime integers 1<r<s,
    H in C(x,y)\C with E(H)=0,
    Z(E) finite and nonempty,
    every zero nondegenerate with eigenvalues exactly r,s.

The proposed conclusion is at most one zero or completeness. No deleted
source divisor is allowed in an alleged counterexample. Neither the named
constant-J Laurent control nor the entire-flow field G is a falsifier:
the former has an extra affine saddle; the latter has no rational first
integral. The projective-chart control in the previous worker note also
drops constant divergence and positive whole-plane nodes.

## 1. Rational first integral plus constant divergence gives more than a foliation

Put Omega=dx wedge dy and omega=i_E Omega=A dy-B dx. Since omega and
dH both annihilate E over L=C(x,y), there is a nonzero R in L with

    omega=R dH.

This follows directly from E(H)=0 and dH!=0; on the open H_y!=0,
R=A/H_y, with the equivalent formula R=-B/H_x where applicable.
Taking exterior derivatives yields the exact whole-field identity

    dR wedge dH=c dx wedge dy,
    J(R,H)=c!=0.                                      (RC)

Thus R,H are an actual same-source rational Keller pair, not an arbitrary
imported control. Moreover

    E(R)=cR, E(H)=0,
    E=cR D_R,
    D_R=(H_y partial_x-H_x partial_y)/c.

In particular K0=C(R,H) has finite extension L/K0. This construction
does not use the node or zero-count assumptions, and does not require
R,H to be regular on the whole plane.

Let z be a formal multiplicative parameter near 1. At the generic source
point there is a unique formal branch (x_z,y_z) satisfying

    R(x_z,y_z)=z R(x,y), H(x_z,y_z)=H(x,y),
    (x_z,y_z)=(x,y) modulo (z-1).

The constant Jacobian in (RC) proves formal uniqueness. Its coordinates
are algebraic over L(z), with branch degree at most [L:K0], by generic
finite base change. Substituting z=exp(ct) gives the actual generic formal
time flow of E. Thus the stated whole-plane hypotheses automatically
give an algebraic time flow in exp(ct), not merely algebraic leaves.

This is an exact narrowing, independently also obtained by the proof
worker in the same campaign. It is not an algebraic C* action theorem:
the algebraic branch can have finite-parameter branching or poles.

## 2. Positive nodes do not make the companion pair polynomial

At any zero, formal linearization of E is valid without resonance.
Indeed no combination i r+j s with i+j>=2 equals r or s: positivity
excludes r, and equality to s would require s to be a multiple of r,
contrary to coprimality and r>1. Degree-by-degree elimination therefore
gives formal coordinates u,v with

    E=r u partial_u+s v partial_v.

Write Omega=rho(u,v) du wedge dv, rho a formal unit. The constant
divergence identity gives E(rho)=0, because c=r+s. Positive weights
force rho to be a nonzero constant. Thus this formal linearization also
has constant volume density, a consequence of the actual divergence row.

Every holomorphic or formal-power-series invariant at this node is
constant: its positive-weight Taylor coefficients vanish. A nonconstant
rational first integral H consequently cannot be regular at the node.
In particular, (RC) cannot be transferred to a whole-plane polynomial
Keller pair by claiming that its invariant output H is already regular.

For the primitive local model tau=v^r/u^s, with constant density rho0,
the exact companion is

    H=tau,
    R=rho0 u^(s+1) v^(1-r).

For a local reparametrization H=phi(tau), its companion changes to

    R=rho0 u^(s+1) v^(1-r)/phi'(tau).

The primitive displayed model is not silently asserted for an arbitrary
chosen global H. Along a generic scaling orbit (u,v)=(u0 t^r,v0 t^s),
R has order c. Across the separatrices, the rational companion has
different pole/zero behavior. These markings cannot be discarded.

## 3. Exact global primitive-pencil reduction for any candidate

Write H=F/G with coprime F,G in C[x,y]. Define

    W=(G F_y-F G_y)partial_x+(F G_x-G F_x)partial_y,
    d=gcd(G F_y-F G_y, F G_x-G F_x),
    V=W/d.

Then V is a primitive polynomial vector field with the same rational
foliation. Since E(H)=0, E=h V for some rational h. Primitivity and
polynomiality of E force h to be polynomial: a denominator would divide
both coprime coefficients of V. Finiteness of Z(E) forces h to be a
nonzero constant lambda, since a nonconstant polynomial factor would
give an entire curve of zeros. Therefore every valid candidate satisfies

    E=lambda W/d,
    div W=-2J(F,G),
    d div W-W(d)=(c/lambda)d^2.                      (PC)

All gcds and derivatives in (PC) are in the one actual polynomial source
ring. This is a concrete global certificate retaining the saturated
pencil, rather than selected leaves or a local Laurent replacement.
The polynomial d records precisely the removed divisorial zeros of the
unsaturated pencil field. Treating W itself as E would lose this datum.

The case d constant is impossible under the requested unequal eigenvalues.
Indeed (PC) forces J(F,G) to be a nonzero constant. Direct differentiation
gives W(F)=-J(F,G) F and W(G)=-J(F,G) G. Every zero of E is therefore
over F=G=0, where the invertible Jacobian conjugates the linearization
to diag(c/2,c/2). This contradicts r<s. Consequently every valid
whole-plane candidate necessarily has nonconstant saturation divisor d
and must satisfy all of (PC), together with the prescribed eigenvalues
at every residual finite zero. This exclusion is universal and does not
assume the polynomial Keller pair is globally invertible.

For an actual centered Keller pair P,Q, this nonconstant d is natural,
not an exceptional escape to be discarded. Take F=Q^r and G=P^s,
so H=Q^r/P^s. Constant nonzero J(P,Q) implies gcd(P,Q)=1, and the
complete weighted field has only isolated zeros. Direct differentiation
then gives

    W=P^(s-1)Q^(r-1) kappa E,
    d=P^(s-1)Q^(r-1) up to a nonzero constant.

The factors come from the actual multiple special pencil fibers, with
their multiplicities retained. The remaining producer would have to
classify or control such saturation divisors and all the other pencil
fibers at the same time; simply forbidding nonconstant d would exclude
the actual Keller weighted fields, including the invertible examples.

## 4. Precise stopping point and surviving suffix

No whole-plane counterexample retaining all listed hypotheses was found
in this bounded investigation. This is not an impossibility proof, and
no finite pencil search or triangular obstruction was universalized.

The exact remaining gap is whether the finite algebraic time-flow branch
from (RC) can escape or branch at a finite parameter through points at
infinity while every affine zero still has the prescribed positive
type. The local nodes control the branch only near those nodes. They
do not yet control all branches over every finite parameter or every
infinity point of the generic invariant curve.

An exact counterexample must retain (PC), constant divergence, and the
complete finite zero set, including any extra zeros introduced on a
source divisor. An impossibility theorem must instead exclude every
such finite-parameter boundary escape using the whole-plane hypotheses.
Neither task is discharged by rational foliation regularity, algebraic
formal integration, or the absence of a saddle on a deleted source open.

If completeness is independently proved for the actual Keller weighted
field, the reviewed complete-flow/local-finiteness inverse consumer remains
available. The original B0 full-support marked-conductor consumer also
survives. This note supplies neither prerequisite and promotes no graph
status.
