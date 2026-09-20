# D0-20: unit-power fibres force global degree divisibility and cyclic local monodromy

2026-09-20. **AUTHOR-PROOF; fresh independent Luna review required.**
No unrestricted JC2 conclusion is claimed.

## 1. Setup

Let F=(P,Q):A2->A2 be a polynomial Keller map over C with

    J(P,Q)=kappa in C*,

and let

    N=[C(x,y):C(P,Q)].

Assume the closed fibre

    C=P^{-1}(0)

is irreducible. This is the intended Kaliman-reduced source situation; the
reduction itself is an upstream input and is not reproved here.

Suppose further that in the affine coordinate ring O(C) there is a nonconstant
unit z and an integer d>=2 such that

    Q|_C = z^d.                                         (1)

This is exactly the surviving divisible-depth conclusion of D0/18.

## 2. The restriction degree is the full geometric degree

Let q=Q|_C. The map q:C->A1 is quasi-finite and etale, because F is etale.

Claim:

    [C(C):C(q)] = N.                                    (2)

Proof. Let f denote the left side. Since C is the only affine irreducible
component of P=0, a generic target point (0,c) has exactly f preimages in the
source unless the entire target line {P=0} lies in the nonproper-value set D_F.

Outside D_F, F is finite etale of degree N, so if f<N then the generic point of
the line {P=0} lies in D_F. Because D_F is an algebraic curve, that forces the
whole affine line {P=0} to be an irreducible component of D_F.

The classical Chau/Jelonek no-line-component theorem for a noninvertible plane
Keller map excludes an A1 component of the nonproper set. Hence f=N.

For an automorphism N=1 and (1) with d>=2 is already impossible by degree, so
the argument is relevant exactly to the noninvertible case.

## 3. Divisibility and the intermediate fibre field

Because z is nonconstant,

    C(q)=C(z^d) subset C(z) subset C(C).

In characteristic zero,

    [C(z):C(z^d)] = d.

Combining with (2) gives

    N = d*m,  m=[C(C):C(z)] >=1.                       (3)

Therefore every surviving divisible-depth constructor forces

    d | N.                                              (4)

This is the full plane geometric degree, not an auxiliary surface degree.

If m>1, the function-field cover q:C->A1 has the proper intermediate field
C(z), hence its transitive generic monodromy action is imprimitive. If m=1,
the smooth projective completion of C is rational, with z as a rational
parameter.

No global intermediate field C(P,Q,z) inside C(x,y) is asserted: z is an
element of the fibre ring. The imprimitive statement is for the restricted
cover of the actual P-fibre.

## 4. Exact omitted-value monodromy

Since z is a unit on C, q=z^d never vanishes on the affine fibre. Thus

    (0,0) is not in F(A2).                              (5)

Let Cbar be the smooth projective completion of C. All zeros and poles of z
lie in Cbar\C. If a zero of z has order k_j>0, then q has zero order d*k_j.
Likewise a pole of z of order l_j gives pole order d*l_j.

Because deg(q)=N, one has

    sum_j d*k_j = N = sum_j d*l_j.                     (6)

The local monodromy permutation of the degree-N cover q around 0 has cycle
lengths

    d*k_1, ..., d*k_r,

and the local monodromy around infinity has cycle lengths

    d*l_1, ..., d*l_s.                                 (7)

Every cycle in these two permutations therefore has length divisible by d.
In particular neither permutation has a fixed point.

Equation (7) is a source-labelled local monodromy restriction. It must not be
identified with a deck group of the whole plane extension or with the finite
cycle in the target nonproper-curve identification graph.

## 5. Noninjectivity and the exact collision certificate

The unit-power condition automatically gives a full-map collision.

The image z(C) is constructible and dense in A1, hence contains a nonempty
Zariski-open subset of C*. Choose a nontrivial d-th root of unity epsilon.
Then

    z(C) intersection epsilon*z(C)

is nonempty. Pick a in that intersection and points p1,p2 in C with

    z(p1)=a,   z(p2)=epsilon*a.

The points are distinct because their z-values differ, but

    P(p1)=P(p2)=0,
    Q(p1)=a^d=(epsilon*a)^d=Q(p2).                     (8)

Thus any actual Keller pair realizing (1) is automatically noninjective and
already carries the noninvertibility certificate required by the D0 contract.

The hard part is therefore only existence of the global constant-Jacobian
pair, not certification that such a pair would fail to be an automorphism.

## 6. Boundary in the finite normalization

Let Y be the finite normalization of A2_target in C(x,y), with the original
source embedded as the Zariski-Main open subset.

The generic point of the target divisor {P=0} has one retained source prime
because C is irreducible. By (2), its residue degree is already N and its
ramification index is one. Therefore the fundamental degree equality leaves
no additional height-one prime over the generic point of {P=0}.

So the omitted value (0,0) in (5) is a codimension-two boundary phenomenon
on the closure of the retained P-fibre, not a missing height-one component
over the whole target line. Every point of the finite fibre over (0,0) lies
outside the affine source, and (6) measures its total intersection length
along the retained fibre.

This distinction is essential: no-line-component results are compatible with
an isolated omitted value on a retained divisor.

## 7. Relation to the pseudo-plane constructor

For the D0 ring

    R_n=C[u,q,r]/(q^n-u-u^2r),

a bracket-one pair would give a plane Keller map after the exact decoder.
The surface is the exceptional affine pseudo-plane of canonical type r=2,
where Miyanishi's standard canonical-divisor obstruction to an etale morphism
to A2 is silent. The literature therefore does not supply a missing theorem
that would close this producer automatically.

The present theorem supplies a necessary condition on any outer construction
that reaches the D0/18 unit-power fibre, but it does not prove such a fibre
cannot exist.

## 8. Fresh-Luna obligations

1. Rebuild (2) from generic properness and the no-A1-component theorem, keeping
   the irreducibility of C explicit.
2. Verify the tower degree (3) and distinguish fibre-field imprimitivity from
   global plane monodromy.
3. Reconstruct (6)--(7) on the smooth projective completion with multiplicities.
4. Check the collision argument (8) using constructibility of z(C).
5. Verify the retained-prime degree argument in the finite normalization and
   keep codimension-one and codimension-two missing data separate.
6. Audit the precise pseudo-plane type correspondence before adding a shared
   literature entry.

Executed: exact written algebra, live GitHub synchronization and literature
checks. Not executed: CAS, Lean, repository gate, or independent review.
