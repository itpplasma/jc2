# The I=2 source-counting gate does not produce SP1/SP3

23 September 2026. AUTHOR-PROOF of a scoped route obstruction; no R6 closure.
Base and input hashes: freeze.json. Owner: r6-i2-sp-producer-low.

## Target, carrier, and first checkpoint

The assigned residual is FA12 R6(a'), earliest I=2 special (4,6),
within the broader protected-rigid nonprimitive R6(c) problem. The desired
consumer is the reviewed CAP-SI contract: SP1 is a smooth finite normalizer
Y containing the original plane X with exactly one missing M=A1; SP3
requires that prime's residue degree one and normal index at least two.
The full source and end, not a cyclic chart or a permutation passport,
must produce those hypotheses.

We test the cheapest proposed producer: extend the I=1 counting proof
in `research/coord-20260922/bb1-r6-sp-producers/proof.md` to I=2.
That proof invokes sections 1--3 of
`research/frontier-prompts-20260921/R1-TUBE/slack-one-445e31a3-astra/01-source-extension.md`.
Its exact reviewed inputs are quoted below. This test fails before any
child-boundary Euler calculation is warranted. The failure is a logical
counterexample to the numerical inference, NOT a counterexample to the
actual-source SP1/SP3 statement or to JC2.

## Exact source ledger and its I=2 consequences

For an actual Keller pair F:X=A2->T=A2, let Y be the integral closure
of C[P,Q] in C(x,y). Let C be its complete irreducible nonproper divisor,
normalized by A1. In the notation of the reviewed producer let

    e=sum_j a_j f_j, J=sum_j(a_j-1)f_j, c=sum_j f_j=e-J.

Here e is the TOTAL missing generic degree, not a selected prime's
normal index a_j. The f_j are residue degrees. At a finite target point
y with b_y branches, the same source interface gives

    mu-1=e+I*J-L,
    n_y=mu-b_y*e-Delta_y,
    Delta_y=sum_(beta at y)((m_beta-1)*J-L_beta),
    L=sum L_beta, 0<=L_beta<=(m_beta-1)*J.

Smooth branches have L_beta=0. These identities include chi(X)=1 and
all actual retained labels. They are necessary, not sufficient, source
conditions. No coprime degree or generic-infinity hypothesis is used.

For I=2 they become

    mu=1+3e-2c-L.                                      (1)

Since c>=1 and L>=0, mu<3e; hence every finite multibranch point has
exactly two branches. At a two-smooth-branch point its source count is

    n_y=1+e-2c-L>=0, so 2c+L<=e+1.                     (2)

If a multiplicity-three branch shares its point with another branch, or
the two multiplicity-two branches share one point, then all I=2 is there
and n_y=1-e<0: these profiles are excluded. If one multiplicity-two
branch shares a point with a smooth branch, write L_other for the loss
on the other multiplicity-two branch. Then

    n_y=1-c-L_other.

Consequently that particular incidence forces c=1, L_other=0 and n_y=0.
It does NOT by itself prove smooth Y at the other singular point.
This is a limited actual-source consequence; it does not cover two
isolated cusps with smooth double points elsewhere.

At I=1 the corresponding squeeze was mu<=2e, and any multibranch
point forced equality, c=1 and L=0. At I=2, (2) cannot force c=1.
That is the first failed inference. The older I2-boundary-conductor
packet already analyzes the conditional c=1,L=0 equality face and its
finite incidence counts. No novelty is claimed for that face.

## Exact falsifier to the numerical inference

Take the following numerical and local data:

    I=2, (a_1,f_1)=(a_2,f_2)=(2,1),
    e=4, c=2, J=2, L=0, mu=9, d=mu-e=5.

Take two isolated ordinary cusps, and only smooth double points otherwise.
Each cusp has Delta=2 and n_y=9-4-2=3. Every smooth double point has
Delta=0 and n_y=9-8=1. Smooth generic points have retained count5.
The global equation is exactly 9-1=4+2*2. Thus (1), (2), every local
nonnegative source count, residue integrality, and the generic meridian
index all hold with c=2. SP1's one-prime conclusion is false for these
data, while every listed f_j is already one.

The local cusp data are realizable, not just numerical. On disjoint
three-sheet sets use the finite cubic germ

    (u,z) -> (U,V)=(u,z^3-3uz).

Its critical curve u=z^2 maps to (U,V)=(z^2,-2z^3), an ordinary cusp;
its generic ramification index is2. It is finite since z satisfies a
monic cubic. At its critical curve the Jacobian has simple vanishing;
the germ and reduced critical curve are smooth. Two copies and three
identity germs give precisely the two missing cusp orbits of size3 and
three retained singletons. At an ordinary node take four disjoint
two-sheet Kummer germs, two over each selected branch, and one identity
germ. Generic branch meridians then have cycle type 2^2 1^5 in degree9.

These germs are deliberately NOT glued into a global covering. Their
common actual plane, complete monodromy, protected-rigid direction
space, end marking, and source compactification have not been supplied.
The example disproves only the inference from the displayed scalar
ledger and individual finite germs to c=1. It does not establish a
surviving actual Keller source.

## Special (4,6), I=2 target calibration

A target curve with exactly the required intrinsic excess and special
infinity is parametrized by

    p=t^4-2t^2,
    q=t^6-3t^4+3t^2+t^3-3t.

The derivative gcd is t^2-1. The two critical parameters t=+1,-1
map to distinct points (-1,-1),(-1,3); the determinants of second and
third derivatives are respectively288 and-480, so both are ordinary
cusps. There are no other singular analytic branches. Birationality
follows from the nonzero divided-difference resultant displayed by the
checker: generic p,q values have no second parameter preimage.

There is an ordinary node from the pair t=+sqrt(3),-sqrt(3): both have
(p,q)=(3,9), and the two tangent directions are distinct. Thus the
target is not node-free. The first two high terms of q agree with
the polynomial part of p^(3/2), and deg(q^2-p^3)=9, rather than the
generic11: this is a special (4,6) end. No claim of protected-rigid
membership is made; the point is to calibrate the source-counting
relaxation in the precise degree and intrinsic-excess cell before
attempting a protected-rigid producer.

The checker further verifies that all off-diagonal coincidences have
two smooth transverse branches. Hence this target has two cusps and
four nodes, compatible with the above local ledger. This does NOT prove
that the degree-nine local permutations extend over its complement.
Its complement may supply a decisive obstruction which the ledger misses.

## Chart-tail contribution and child-boundary limits

The chart-tail dictionary applies prime by prime: alpha_j=g_j and
beta_j*a_j=-1 modulo g_j. In the above local models a_j=2 forces g_j=1,
so every tail is empty and the congruence is vacuous. It does not count
global missing primes, force f_j=1, or identify a full special-infinity
Seifert fibre. It therefore cannot repair the c=1 producer here.

Likewise the exact per-side Euler identity, for a constructible target
region W, is

    chi_c(F^-1(W))=mu*chi_c(W-C)
                   +d*chi_c((C-Sing C) intersect W)
                   +sum_(y in W intersect Sing C) n_y.

On a radial JSJ child collar every stratum has a [R,infinity) factor,
whose compactly supported Euler characteristic is0. The identity is
0=0. This is already retired at its precise scope in the route ledger
and `w11r1-row8c-per-side-euler/proof.md`; it is not a new route kill.
A ball-level child region would introduce the unknown
chi_c(F^-1(W)) and the allocation of its finite cusp/node counts.
Neither its value nor a free central deck action over it follows from
the boundary tree. No invented child-boundary correction is supplied.

The C3 normalization control has a surface nonproper locus and a
five-dimensional end, not plane branches and a three-dimensional JSJ
tree. It does not satisfy this surface ledger's hypotheses. In particular
smooth normalization or the chart-tail congruence alone is not used as
an invertibility criterion.

## Verdict and next meaningful input

SCOPED ROUTE KILL: the reviewed I=1 scalar squeeze, even augmented with
individual finite cusp/Kummer realizability and the chart-tail dictionary,
cannot produce one missing prime at I=2. Full SP1/SP3 at the protected-
rigid special (4,6) source remains OPEN, not refuted. A useful next
checkpoint is a complete, same-frame global monodromy or ball-level
source obstruction eliminating the displayed c=2 relaxation (or forcing
the cusp-plus-smooth incidence). Mere re-enumeration of the ledger adds
no information. No authority files, cap surgery, commits or pushes occur.
