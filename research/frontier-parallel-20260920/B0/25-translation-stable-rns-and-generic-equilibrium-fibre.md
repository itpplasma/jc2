# B0 — Translation-stable RNS and a generic equilibrium fibre of length mu

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.** B0 remains OPEN.

This packet supplies a source adapter that lets the global equilibrium route use
a generic fibre without leaving the literal rectangular RNS class.

## 1. Literal RNS is stable under source translation and target recentering

Start with

    P=x^(ru)y^(rv)+U,
    Q=beta x^(su)y^(sv)+V,

with the literal closed rectangles minus their northeast corners.

For arbitrary a,b in C define the source translation

    Theta_(a,b)(x,y)=(x+a,y+b)

and recenter the target at its image:

    P_ab=P o Theta-P(a,b),
    Q_ab=Q o Theta-Q(a,b).                                (1)

Then

    J(P_ab,Q_ab)=1,

and, with the SAME integers u,v,r,s and the SAME beta,

    P_ab=x^(ru)y^(rv)+U_ab,
    Q_ab=beta x^(su)y^(sv)+V_ab,                           (2)

where U_ab and V_ab satisfy exactly the original rectangle-minus-corner
conditions.

Proof: translating a monomial x^i y^j expands only into exponents
(i',j') with i'<=i and j'<=j. Thus every translated lower monomial stays in
its rectangle. The original northeast monomial expands in the same rectangle
and retains coefficient one (or beta) at its northeast corner; all its other
terms are lower. Subtracting the target constants changes only exponent (0,0).
No genericity or nonvanishing coefficient assumption is used.

This is an explicit polynomial source automorphism plus target translation,
with inverse source translation.

## 2. Choose a genuinely generic fibre while staying in B0

Let

    K=C(P,Q), L=C(x,y), mu=[L:K].

A polynomial Keller map is etale and quasi-finite. Hence there is a nonempty
Zariski-open target set U_fin over which the map is finite etale of degree mu.
Choose a target point c in U_fin and one source point z0 over c.

Translate z0 to the source origin and c to target zero using (1). By section 1
the resulting pair is still a literal RNS pair with the same parameters.
Its target-zero fibre consists of exactly mu distinct source points.

Thus every hypothetical noninvertible RNS pair can be represented, without
leaving RNS, in a centered frame for which

    #(P=Q=0)=mu>=2.                                       (3)

The inequality uses only noninvertibility: if mu=1, the finite extension of
function fields is birational; a birational etale polynomial plane map is an
automorphism by the standard birational Keller theorem. If one does not wish
to import that theorem at this stage, retain simply the exact equality
#fibre=mu and the conditional suffix mu>1 for a non-birational survivor.

## 3. Canonical equilibrium algebra on the generic recentering

Construct the canonical potential and field from this freshly recentered pair:

    dS=rP dQ-sQ dP-(r+s)x dy,
    X=((r+s)x+S_y)partial_x-S_x partial_y.

Packets 20--22 give the algebraic identity

    (S_x,S_y+(r+s)x)=(P,Q).                               (4)

Therefore in the generic recentered RNS frame,

    dim_C C[x,y]/(S_x,S_y+(r+s)x)=mu,                     (5)

and the quotient is reduced:

    C[x,y]/(S_x,S_y+(r+s)x) isomorphic to C^mu.           (6)

At every one of these mu actual equilibria,

    charpoly(DX)=(t-r)(t-s),                              (7)

equivalently

    det Hess(S)-(r+s)S_xy-rs
       in (S_x,S_y+(r+s)x).                               (8)

This turns the formerly unknown special-fibre length in the equilibrium route
into the generic field degree while preserving all RNS support hypotheses.

## 4. Translation of the potential itself

If S_0 is a canonical potential before translating, then for
z0=(a,b), c=(P(a,b),Q(a,b)), a canonical potential after the source/target
recentring is, up to an additive constant,

    S_ab =
      S_0 o Theta
      - r P(a,b) Q o Theta
      + s Q(a,b) P o Theta
      + (r+s) a y.                                       (9)

Direct differentiation verifies (9). The last affine correction is
load-bearing: it compensates the pullback of x dy under x->x+a.

Consequently potential-specific exponents such as ell must be recomputed after
generic recentering; they are not translation invariants. By contrast the RNS
rectangle, r,s,u,v,beta and the generic fibre length mu are retained.

## 5. Reviewed B0 consumers remain applicable after recentering

The negative-face theorem B0/13--14 is stated for a centered literal RNS pair.
Therefore it applies to the generic recentering (1): the SAME canonical S_ab

- has a negative angular face;
- every strictly dominant such face has the reviewed localized rational time;
- its exact resonant ODE is the reviewed finite face test.

Likewise the reviewed finite-X-orbit endpoint B0/07--11 applies to this centered
pair. No assertion is made that its potential corner exponent agrees with the
one in another centering.

Hence a non-birational RNS survivor may be assumed simultaneously to have:

    literal original RNS rectangles;
    a canonical negative face with reviewed rational time;
    mu>=2 simple finite equilibria, all with eigenvalues r,s;
    and the same finite spectral endpoint for invertibility.              (10)

This is stronger than the earlier controls, which usually had only one good
equilibrium or a bad second equilibrium.

## 6. Exact new target

The global equilibrium/infinity route can now aim at the generic degree itself:

    local intersection algebra at infinity of
       S_x=0, S_y+(r+s)x=0
      => finite intersection length different from mu,

where mu is independently the generic degree of the SAME polynomial map.

Equivalently, if the bidegree compactification gives total intersection M_S,

    I_infinity(S)=M_S-mu.                                 (11)

For the original pair,

    I_infinity(P,Q)=M_PQ-mu.                              (12)

Any source-faithful relation between the two infinity intersection terms now
has a common known finite part mu. This is the correct object for a two-way
intersection comparison; an anonymous special fibre is no longer involved.

## 7. Limits and review obligations

Source translation preserves RNS but need not preserve the special strict-edge
normalization of another frame. Do not combine those two normalizations without
transporting all coefficients.

Fresh Luna should verify:
1. the rectangle preservation term by term;
2. the finite-etale generic open and exactly mu points;
3. formula (9), including the sign of the affine correction;
4. transport of packets 13--14 and the equilibrium ideal to the same recentered
   source;
5. any use of mu>1 separately from the exact fibre=mu theorem.

No CAS/gate/Lean or independent review is claimed.