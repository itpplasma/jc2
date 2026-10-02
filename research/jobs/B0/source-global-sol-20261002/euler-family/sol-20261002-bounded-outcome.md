# All-positive rational-integrable Euler mechanism: bounded outcome

2 October 2026. No node-count, completeness, or JC2 promotion.

## Exact source question

On the whole original affine plane, assume a polynomial field E has constant
divergence c=r+s, a nonconstant rational first integral, and a finite nonempty
zero set, with every zero nondegenerate of identical positive coprime integer
eigenvalues 1<r<s. No counterexample satisfying ALL these hypotheses was found.
Neither at-most-one-zero nor analytic completeness was proved.

## Independently reconstructed reductions

Both Sol workers independently derived the intrinsic reduction

    i_E(dx wedge dy)=h dH,
    dh wedge dH=c dx wedge dy,
    E(h)=c h, E(H)=0.

Thus the generic time flow is algebraic over an exponential parameter.
This is stronger than bare rational foliation integrability and weaker than
global completeness. On a complete normalized generic leaf the time form is
theta=dh/(c h). Each retained generic local branch through a positive node
has residue +1 and ord(h)=c. Keep all b_z branches and N=sum b_z; the complete
boundary budgets are

    c N + sum_boundary ord(h)=0,
    sum_boundary ord(theta)=2g-2+N.

These equalities do not exclude finite-time exit at missing points where h
is finite and nonzero. Such exit occurs even when the point is unramified.

The lead and component worker independently reconstruct that the reduced
pencil base set equals the COMPLETE zero set. At a regular field point,
flowbox coordinates make H a one-variable meromorphic function, so it is
regular as a map to P1. At a positive node, neither H nor 1/H can be a
nonconstant regular invariant, so H must be indeterminate there.

Fresh independent Sol review accepts the primitive-pencil normalization:
for H=F/G reduced, W=(G F_y-F G_y,F G_x-G F_x), d=gcd(W), finite zeros imply
E=lambda W/d with lambda a nonzero constant. Constant divergence gives

    d div(W)-W(d)=(c/lambda)d^2.

If d is constant, J(F,G) is constant and all zeros have equal eigenvalues
c/2,c/2. Therefore d must be nonconstant. The actual Keller model already
satisfies this condition: H=Q^r/P^s has d=P^(s-1)Q^(r-1) up to units.

## Whole-member versus component multiplicity

The orbifold suffix concerns gcd multiplicities of COMPLETE fibres of a
primitive rational pencil with connected generic fibres. It concerns neither
an individual repeated factor nor an arbitrary nonprimitive first integral.

Exact all-hypothesis control: E=2x partial_x+3y partial_y has one positive
(2,3) zero and divergence 5. Put tau=y^2/x^3 and H=tau^2(tau-1). The zero
member is y^4(y^2-x^3), whose component multiplicities 4,1 have gcd 1.
The generic H fibre is disconnected. Primitive replacement tau restores
the complete special multiplicities 2,3. Thus all-node data alone do not
force component-to-whole assembly for an arbitrary chosen first integral.

Exact primitive control: H=x^7 y^2/(x-1)^3 and
E=2x(x-1) partial_x+(7-4x)y partial_y. Divergence is 5; generic fibres
are irreducible because (x-1)^3/x^7 is nonsquare. The zero member has
component multiplicities 7,2 and gcd 1; d=x^6 y(x-1)^2. Its two affine
zeros have eigenvalues (-2,7) and (2,3). It drops precisely the EVERY-zero-
positive hypothesis and is NOT an all-hypothesis counterexample.

Both controls were independently checked by the lead. The implication
primitive pencil plus ALL positive nodes => repeated components assemble
into whole multiple members remains unsupported, not disproved by these
controls. There is no synthetic merging of their different scopes.

Actual Keller H=Q^r/P^s has one generic local branch at each retained node
and globally aligned local exceptional values 0,infinity. Abstract positive
nodes can have b_z>1 or differing exceptional values. Connectedness of the
original pullback pencil and preservation of these marks under primitive
replacement are separate source adapters; neither is silently assumed.

## Surviving suffix and first gap

For a primitive pencil on the simply connected plane minus its finite base,
the complete-fibre orbifold argument constrains whole multiple fibres to at
most two, with coprime multiplicities when there are two. The exact topology
packet records its connectedness, surjectivity and nonproper-fibration scope.

The first missing producer is assembly and source-faithful primitive
replacement preserving the actual node/pencil marks. Even whole multiple-
fibre constraints do not yet supply the polynomial r/s eigenpair. Such an
eigenpair would have invariant Jacobian under E; any polynomial invariant
near a positive node is constant, giving a Keller pair. Its production and
the finite-time boundary-exit exclusion remain open.

Evidence files: all-positive-falsifier, all-positive-proof,
all-positive-review, whole-multiple-fibers and orbifold-fibers packets in
this directory. Root alone owns integration and promotion.

Base observed: d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa.
Full tracked patch SHA256 at lead final observation (git diff --binary HEAD,
including staged): 78e359c6f93550313d422d7ae0e3a5a70dbd3988cc8c59be995342d6a5d55b24.
Author/review snapshots retain their own earlier patch hashes.
