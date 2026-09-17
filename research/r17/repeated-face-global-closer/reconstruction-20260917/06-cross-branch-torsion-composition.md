# Entire rational descent obstruction = native fibre torsion

17 September 2026. AUTHOR-PROOF; independent review pending. No novelty claim.
Predictions: note 05. Checker: `verify_cross_branch.py`, supplemented by the
already-pushed native checker. Terminal verdict: OPEN.

## 1. The new C0 packet was consumed at its actual current head

C0 at 9f9f0ba34bd31e0245e363965366ad1e9b75ccc1, two commits ahead of current
main b0a2a84, contains
`research/general-pq-carry-20260911/r16/c0-terminal-referee/execution-20260917/01-native-moments-and-fibre-torsion.md`.
The full 398-line proof was read. Its section 4 independently proves the same
irreducible-fibre primitive removal as our note 03; neither branch had read a
completed proof from the other when writing its registered target. This is
parallel derivation, not two independent novelty claims and not project
promotion. C0 also supplies an exact fibre-torsion sequence, weighted moving-
input law, and a scalar Faber high-channel adapter. Those contributions are
retained at AUTHOR-PROOF, not silently promoted.

The following composition identifies the ENTIRE rational-primitive descent
obstruction and explicitly explains which part Kaliman normalization removes.
It adds no finite-generation or original-degree-one conclusion.

## 2. Universal original-field quotient identity

Let A=C[x,y], K=C(x,y), P nonconstant, B=C[P], and delta=J(P,-). Define

    V={q in K:delta q in A},
    C_delta=ker(delta:K->K), M=A/delta(A).

Then the map q -> [delta q] induces an isomorphism of B-modules

    V/(A+C_delta)  ~=  Tor_B(M).                         (1)

There is no reduced-fibre or submersion hypothesis in (1). The constant field
is the ACTUAL C_delta, not an unproved substitution C(P).

### Every rational denominator can be cleared by a polynomial in P

The prime-pole calculation of note 03 applies without the irreducible-fibre
hypothesis up to its last step: if q has a pole at an irreducible prime h and
delta q is polynomial, then h divides J(P,h). On the generic smooth point of
h=0, the differential of P along the curve vanishes. Hence P is constant
there, say c, and h divides P-c. This conclusion also covers a critical
component: vanishing of both original partials implies the same vanishing
restricted differential. No nonzero induced derivation is assumed at this
step.

Factoring the finitely many denominator primes of q, choose a sufficiently
large power of P-c for each encountered value c. Their product is a nonzero
b(P) with b(P)q=G in A. Multiplicities in P-c cause no difficulty: choose the
power large enough, without declaring a fibre reduced. Thus

    V is contained in A tensor_B C(P).                    (2)

### Exactness

For q=G/b(P) as in (2), b(P)delta q=delta G. Therefore [delta q] is torsion.
If its class is zero, delta q=delta a for some a in A, so q-a lies in C_delta.
The kernel is exactly A+C_delta. Conversely, if b(P)[f]=0 in M, choose G with
b(P)f=delta G. Then q=G/b(P) belongs to V and maps to [f]. This proves (1),
including surjectivity and all higher torsion layers. It is an actual native
module isomorphism, not only equality after passing to fraction fields.

## 3. Irreducible fibres are exactly the descent condition in the smooth closed frame

Now suppose P has no affine critical point and ker(delta:A->A)=C[P]. The latter
is an explicit premise; C0 proves it for Keller components using the already
recorded polynomial common-generator lemma. It is not assumed for arbitrary P.
From (2), the same premise also gives C_delta=C(P): for an invariant rational
q, clear its denominator to G/b(P); then delta G=0 and G belongs to C[P].

For a fixed c, put F=P-c. C0's exact sequence, independently reconstructed
from lifting modulo F, is

    0 -> ker(delta)/F ker(delta)
      -> ker(delta_bar:A/(F)->A/(F))
      -> M[F] -> 0.                                    (3)

The final map sends the residue of G to [delta G/F]. Changing G by F H changes
this image by delta H. Surjectivity says exactly F f=delta G; its kernel says
G=F H+K with delta K=0. The first map is injective because delta(F)=0 and A is
a domain.

Submersion makes the fibre reduced and its distinct irreducible components
disjoint. If their number is n_c, the coordinate ring is their direct product.
The induced nonzero curve derivations have constants C on each component, so

    ker(delta_bar)=C^(n_c),
    M[P-c] ~= C^(n_c)/C_diagonal.                        (4)

A nonzero B-torsion element always produces a nonzero first linear-factor
torsion element, by factorizing a minimal annihilating polynomial. Equations
(1) and (4) therefore prove the equivalences

    all fibres of P irreducible
       <=> M is torsion-free over C[P]
       <=> every original rational primitive with polynomial derivative
           becomes polynomial after subtracting a function of P.          (5)

These equivalences are at the smooth/closed frame just specified. They do not
say that a Keller map is invertible, nor that arbitrary RNS can be moved into
this frame while preserving its minimal support geometry.

### Explicit first-layer witnesses

Since the fibre components are disjoint, the Chinese remainder theorem
constructs polynomial selectors G_i with values one on component i and zero
on the others. Then

    f_i=delta G_i/(P-c) in A,
    q_i=G_i/(P-c) in K, delta q_i=f_i.                    (6)

Their classes identify exactly the non-diagonal vectors in (4). A non-diagonal
selector cannot be removed by one fibre-constant correction. This supplies
an actual original-field witness for the necessity direction, rather than
merely counting dimensions.

## 4. Exact calibrated composition with the existing controls

For every e>=1,

    P=x+x^(e+1)y, G=1+x^e y,
    delta G/P=x^(e-1), G/P=1/x.                          (7)

P is a submersion: P_y=0 requires x=0, where P_x=1. The selector G has values
(1,0) on the two zero-fibre components. Equation (7) is the explicit first
layer. The already-known deeper class [1] satisfies

    delta( ((1+x^e y)^e-1)/e )=P^e.

C0's exact weighted native residue is

    Lambda(P^(e-1))
       =e integral_0^1 v^(e-1)(1-v^e)^(e-1) dv=1/e.

The substitution w=v^e proves the last equality for every e. Hence the
annihilator of [1] is exactly (P^e), not merely (P). Our supplementary checker
replays both original Jacobian oracles, selectors, and the polynomial integral.
This is consumption of the known D1 family, not a new counterexample.

The actual constant-field guard is P=x^2. Then delta(y/(2x))=1, and the pole
clears by multiplication by P. But ker(delta) contains x, not merely C[P].
Using C_delta in (1) retains this nonreduced, nonprimitive stratum. It is not
an input to (5).

## 5. The higher moments add a real native witness, but not a universal producer

C0's functional is

    Lambda_gamma(F)=Res_gamma((integral_0^x F(u,y)du)dy),
    Lambda_(gamma,h)(F)=Lambda_gamma(h(P)F).

Every Lambda_(gamma,h) annihilates J(P,Q) for every polynomial Q. It is NOT
C[P]-linear as a scalar-valued functional. The entire h-family retains the
weighted information. At P=x^4 y^6+x-y and the actual branch
x=tau^5 X(tau^9), y=tau^-4, X(z)^4+z X(z)-1=0, X(0)=1, the independent
monomial-residue and integral calculations agree:

    Lambda(1)=...=Lambda(P^6)=0, Lambda(P^7)=-7.

Thus the unweighted slope-one residue test does not exhaust native residues
at steeper branches. This is a calibration in an already excluded parameter
sector, not a universal repeated-face theorem. Our 92-check initial replay
was enlarged to 97 checks by adding the actual-constant-field guard above.

C0 also supplies the stronger actual Keller control

    H=x+y^2, P=H^3+y, Q=H, J(P,Q)=-1,
    D=square approximate root of P=y^3+(3/2)xy,
    P-D^2=(3/4)x^2y^2+x^3+y.

The remainder has y-degree two but total degree four. All four inverse
identities are independently checked with

    B(U,V)=U-V^3, A(U,V)=V-(U-V^3)^2.

The root order TWO is not the reduced component-degree exponent THREE of
this automorphism. This strengthens the control on an unqualified
Keller/approximate-root bound; it does not refute a correctly guarded RNS
bound tied to its own r,s. The distinction is preserved in our integration
recommendation.

## 6. Prior-art and terminal boundaries

C0 identified the relevant classical context. This worker subsequently read
Philippe Bonnet, *Relative exactness modulo a polynomial map and algebraic
(C^p,+)-actions*, Bull. SMF 131 (2003), 373-398, DOI 10.24033/bsmf.2447;
primary arXiv:math/0602223, including a successfully rendered printed page 2.
That page credits Gavrilov for connected/reduced-fibre relative exactness,
states the torsion property in Proposition 1.2, and gives Theorem 1.5. Bonnet's
differential-form module is not silently identified with M above. Our exact
maps (1)-(6) provide their own original-derivation proof. No priority or new
unrestricted theorem is inferred from this classical context.

The result separates two genuine obstructions: finite-fibre torsion versus
the class remaining after localization to C(P). Kaliman's irreducible-fibre
hypothesis removes the former. It does not supply a rational primitive or
remove the latter, and torsion-free does not imply finite generation. For an
already-given polynomial Keller mate, [1]=0 from the outset; these quotient
identities are not a contradiction to that input.

To exclude arbitrary RNS, the native reconstruction or global geometric
argument must still PRODUCE a nonzero obstruction for its actual first
component, with all mate coefficients and supports accounted for. C0's scalar
Faber high-channel formula is a precise new interface for that production,
not proof that the channels vanish. The class isolated in RF note 02 remains
unresolved by either packet.

OPEN
