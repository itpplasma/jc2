# Polynomialized root charts, actual boundary points, and cyclic restrictions

20 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Initial base `0b9e4ce609b20cc5c39275f0c05c3e05b3d21e6c`; concurrent
`3a81d972` and `6f1c0496` were read and preserved. Note 156 independently
contains the nonpositive-jet contraction argument. It is not rediscovered
here as a second claimed result or promoted beyond its current review.

The new subject is the passage from a GENERIC local normal form to an
algebraic finite-cover chart of the ACTUAL normalizer, including special
points. No source-polynomial coordinate root is assumed. The conclusions
remain conditional on the boundary packet's author normal-form theorem
until that theorem and this note receive independent review.

## 1. Fixed source, fixed valuation, and notation

Let F=(P,Q):X=A2->T=A2 be a polynomial Keller map with J(P,Q)=1.
Let A=C[P,Q], B=C[x,y], L=Frac(B), K=Frac(A), and N=[L:K].
Let S be the integral closure of A in L, with the actual factorization

    X=Spec B --j--> Y=Spec S --pi--> T.

Here j is an open immersion, pi is finite, and S is contained in B.
Let E be an actual missing prime divisor dominating an affine target
curve. Its normalized valuation has value group Z. Assume the generic
normal form of the boundary packet, with its original functions retained:

    x=z^(-m),
    y=phi(z)+z^M w,
    M=m+e,
    phi(z)=sum_(r<M) c_r z^r,                             (1)

where m,e>=1, only finitely many c_r are nonzero, and c_m=0.
The exact source volume is -m z^(e-1) dz wedge dw.
All generic-to-special conclusions below are DERIVED, not built into (1).

Let J={r:c_r!=0}. Define

    g=gcd(m,J),       d=gcd(g,M)=gcd(m,e,J),               (2)

with gcd(m,empty)=m. Zero exponents cause no difficulty in these gcds.
The letters m,e,N,g,d denote different integers.

## 2. The root extension and its exact valuation arithmetic

Regard (1) as the injective field embedding

    L=C(x,y) -> L'=C(z,w).

**Theorem 1.** L'/L is cyclic of degree m. For the z-adic valuation v'
of L', the decomposition group has order g and inertia group has order d.
The restriction v'|L has value group d Z and residue field

    C(w^(g/d)).                                          (3)

In particular an ACTUAL normalized chart (1), in which z is a local
uniformizer along E, necessarily satisfies

    gcd(m,e,J)=1.                                        (4)

In that case k(E)=C(eta), where eta=w^g.

**Proof.** One has L'=L(z), since w=(y-phi(z))/z^M, and z^m=1/x.
The polynomial T^m-1/x is irreducible over C(x,y) (for example by the
x-adic valuation). Its automorphisms, indexed by zeta^m=1, are

    sigma_zeta(z)=zeta z,
    sigma_zeta(w)=zeta^(-M)[w+(phi(z)-phi(zeta z))/z^M].    (5)

If phi(zeta z)!=phi(z), the additive term has strictly negative z-order,
because every exponent of phi is <M. It cannot cancel the term w of
order zero. Thus this automorphism does not preserve v'. Conversely if
phi(zeta z)=phi(z), (5) is linear in z,w and preserves v'. The decomposition
group is exactly mu_g. Its residue action is w -> zeta^(-M)w, with kernel
mu_d. Characteristic-zero DVR decomposition/inertia theory gives (3) and
the value-group index d. Since the actual normalized E-valuation in (1)
is the restriction of ord_z with no rescaling, d=1. QED.

**Scope of valuation realizability.** Conversely every finite jet (1)
defines a discrete rank-one valuation on L with residue transcendence degree
one, hence a divisorial valuation. With d=1 it is normalized. It is centered
at infinity of the original plane because v'(x)=-m<0. Thus bare
polynomial-plane divisorial realizability does NOT exclude primitive
essential jets. It does not assert existence of P,Q, a finite target map,
retained endpoints, or any Keller pair for such data.

One can see divisoriality without a compactification assumption: choose an
element of positive minimal value and a value-zero element with
transcendental residue in L. They are algebraically independent; L is a
finite extension of the field they generate. Normalizing the corresponding
localized two-variable algebra produces the required height-one center.
A common resolution then realizes it on a model of the original plane.

## 3. Polynomiality eliminates the generic-chart extension ambiguity

Define the rational chart

    R_phi(z,w)=(z^(-m),phi(z)+z^M w).

For every b in B, b composed with R_phi is a finite Laurent polynomial in
z with coefficients in C[w]. Therefore

    v_E(b)>=0  iff  b composed with R_phi belongs to C[z,w]. (6)

This equivalence uses the ACTUAL polynomial ring B; it is false if arbitrary
rational expressions are allowed as source elements.

Since P,Q have nonnegative E-valuation, put

    G=(Ptilde,Qtilde)=(P,Q) composed with R_phi in C[z,w]^2.

The chain rule gives the exact POLYNOMIAL identity

    J_(z,w)(Ptilde,Qtilde)=-m z^(e-1).                    (7)

Since every s in S is both in B and regular at E, (6) embeds S into
C[z,w]. It supplies an algebraic morphism

    h:A2_(z,w) -> Y,       pi h=G.                        (8)

For z!=0, h=j R_phi, and R_phi is the finite etale m-th-root cover of the
source open {x!=0}. The line z=0 maps into E. This does NOT identify the
auxiliary plane with the original polynomial source.

**Theorem 2.** The normalization of E is A1_eta, eta=w^g, and the entire
map of the auxiliary axis is the finite surjection

    A1_w -> A1_eta=E^nu -> E.                             (9)

In particular EVERY finite point q in E, including a reviewed Y2 endpoint,
has a preimage (0,w0) under (8). Moreover h and G are quasi-finite.

**Proof.** Reduction modulo z maps C[E] into C[w], and invariance under
the decomposition group places its image in C[w^g]. Its fraction field is
k(E)=C(w^g) by Theorem 1. Because E dominates an affine target curve, at
least one of Ptilde(0,w), Qtilde(0,w) is nonconstant, hence supplies a
nonconstant polynomial in eta in C[E]. Therefore C[eta] is integral and
finite over C[E]: eta is integral over the subring generated by that
nonconstant polynomial, and its usual finitely many powers generate.
C[eta] is integrally closed with the same fraction field, so it is the
normalization of C[E]. This proves (9).

Off z=0 the Jacobian (7) is nonzero. No positive-dimensional fiber of G
can meet that open set. Nor can the line z=0 be a fiber, since its image
is a curve. Thus G is quasi-finite, and h is quasi-finite as well. QED.

This is the source-to-special-point adapter supplied here: an algebraic
finite-cover chart, not the assertion that the original analytic root and
normal coordinate extend as an isomorphism at q.

## 4. Boundary disjointness and the special cyclic quotient

Let Z be the integral closure of S in L'. It is finite over S. Since
C[z,w] is normal and contains S, it contains Z. Zariski's Main Theorem
applied to (8) identifies A2_(z,w) with an open subset of Spec Z.
The group mu_m of (5) acts on Spec Z, whose quotient is Y.
Within the auxiliary plane the inverse image of Y minus X is EXACTLY z=0.

**Theorem 3.** Under the hypotheses above:

(a) E meets no other missing prime divisor in Y.

(b) Every point of E except possibly eta=0 is smooth in Y. At eta=0 the
completed local germ is the cyclic quotient

    C[[z,w]]^(mu_g),
    (z,w) -> (zeta z,zeta^(-e)w),    zeta^g=1.             (10)

(c) E itself is smooth and E=E^nu=A1_eta. If g>1, the point eta=0 is a
singular cyclic quotient point of Y; if g=1, it is smooth too.

**Proof of (a).** For q in E use (9) to lift it to a point a=(0,w0) in
the open auxiliary plane in Spec Z. If another missing prime E' passed
through q, going-down for the finite extension of normal domains S subset Z
would supply a height-one prime over E' passing through a. Its intersection
with the auxiliary plane would lie in the inverse image of Y minus X,
hence in z=0. That line maps dominantly to E, not E', a contradiction.
This argument concerns missing prime divisors. It makes no assertion about
an unrelated isolated boundary component away from E.

**Proof of (b).** If sigma_zeta with zeta not in mu_g mapped one point of
the auxiliary axis to another point of that axis, pulling back the regular
coordinate w near the latter point would give a function regular near the
former. Formula (5) instead has a pole along z=0, impossible. For zeta in
mu_g, the action on the whole auxiliary plane is linear. At w0!=0 its
stabilizer is the inertia kernel mu_d={1}; at w0=0 the stabilizer is mu_g.
The open auxiliary plane need not be globally mu_m-invariant: a root
automorphism outside mu_g may send a point of it outside the open chart.
It cannot send (0,w0) to another point of the chart, by the pole argument
above. This is harmless for the local quotient. For a finite
characteristic-zero Galois quotient, the completed local ring of the
quotient at h(0,w0) is the invariant ring of the completed local ring at
the chosen preimage under its stabilizer. The auxiliary local ring is
regular, so this gives smoothness away from zero and exactly (10) at zero.

**Proof of (c).** Taking the quotient of z=0 in (10) gives C[[w^g]];
invariants are exact in characteristic zero. At other points the map is
locally an isomorphism. Thus E is smooth, and (9) identifies it with A1.
If g>1, put r0=e mod g, with 1<=r0<g by (4). The invariant monomials
z^g, w^g, z^r0 w are three distinct indecomposable monomials in the maximal
ideal of the invariant ring. Their classes are independent modulo its
square, so its embedding dimension is at least three, whereas its Krull
dimension is two. Hence the surface germ is singular. QED.

**How this uses the actual source.** The crucial fact is (6) for EVERY
normalizer function S subset B, and that R_phi(z!=0) lies in X, not merely
in some larger rational surface. A localized Jacobian-one example does not
supply either assertion for the whole auxiliary plane. A local coframe or
formal root alone would not prove Theorems 2--3.

## 5. A cyclic-order obstruction from the global polynomial Jacobian

**Theorem 4.** If g>1, then

    g<e.                                                  (11)

Consequently e=1 or e=2 forces g=1. More generally (4), (11) restrict the
possible quotient singularities of (10).

**Proof.** The polynomial functions Ptilde,Qtilde are invariant under
(z,w)->(zeta z,zeta^(-e)w), zeta^g=1. A monomial z^i w^j in either therefore
satisfies i-e j=0 modulo g. At w=0, each z-derivative has z-order at least
g-1, and each w-derivative has z-order at least r0=e mod g in {1,...,g-1}.
A zero derivative may be assigned infinite order. Hence the determinant
has order at least g+r0-1. But (7) says its exact order is e-1. Thus

    e>=g+r0,

which is equivalent to g<e since r0 is the positive remainder of e modulo g.
No valuation cancellation estimate was assumed: this is a monomial
restriction on TWO GLOBAL POLYNOMIALS in the auxiliary plane. QED.

**Endpoint consequence.** The reviewed ordinary-node theorem says Y is
smooth over an ordinary node of the actual nonproper target divisor.
Therefore, when g>1, the distinguished value pi(eta=0) cannot be such a
node. It must be a different target stratum. This uses the exact scope of
review133; no analogous assertion is made for arbitrary multibranch germs.

## 6. What is now left after the nonpositive contraction

Concurrent SG note156 gives the additional necessary condition

    some c_r!=0 with 1<=r<m+e and r!=m.                   (12)

For reference, its argument works already for a quasi-finite polynomial
pair: if phi has no positive exponent, G(z,0) lies simultaneously in
C[z] and C[z^-1], hence is constant. The nonconstant original polynomial
curve t -> (t^m,phi(t^-1)) is contracted, impossible. The root need not be
a global source coordinate for that curve to be genuinely polynomial.

Combine (4), (11), (12) with the actual missing-boundary cover (8)--(10).
This is a sharper survivor class, NOT an exclusion of all positive tails.
The next note gives an additional finite-field symmetry restriction and
spells out controls and the remaining realization problem.

## 7. Prior art and exact imports

The rational polynomialization shape R_phi and G=F composed with R_phi
is closely related to the geometric-basis/double-asymptotic-identity
construction in Ronen Peretz, *Picard theorems for Keller mappings in
dimension two and the phantom curve*, arXiv:1208.6108v3, sections 2 and 3.1.
That primary HTML text was read. No novelty is claimed for the basic
rational chart. Its special phantom-curve exclusion statements are NOT
used as hypotheses here; the present proofs give their own source adapters.
https://arxiv.org/html/1208.6108v3

The characteristic-zero decomposition/inertia facts used in Theorem 1
were checked in Stacks, tags 09E3 and 09EE: the decomposition group accounts
for residue degree and ramification, and tame inertia has order equal to
the ramification index. All extensions here are separable in characteristic
zero; no imperfect-residue-field version is needed.
https://stacks.math.columbia.edu/tag/09E3
https://stacks.math.columbia.edu/tag/09EE

The remaining standard inputs are finite normalization for complex affine
algebras, going-down over an integrally closed domain, birational
quasi-finite morphisms to a normal variety being open immersions, and
characteristic-zero finite-group invariant completions. Their applications
are explicitly stated above and are part of the fresh review obligation.

## 8. Evidence and nonclaims

This is a written author proof, NOT an independent review or a CAS report.
No global gate was executed in this connector-based run. Existing normal-
form and SG reviews keep their recorded scopes. In particular, Theorem 3
must receive a fresh check of the root-chart open immersion, going-down,
and the stabilizer calculation before it is used as certified boundary
classification.

No proof that the remaining positive primitive jets cannot carry a Keller
pair has been obtained. The theorem is not a construction of such a pair.
