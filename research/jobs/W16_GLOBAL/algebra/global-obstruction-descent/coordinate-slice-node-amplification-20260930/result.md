# Coordinate-fibre conductor amplification at unchanged field degree

30 September 2026. AUTHOR PROOF; scope repaired after independent Luna MAX review.
Final acceptance of the repaired input is pending.
Read base: 9cb2c96276ba387c380de5693222082adaa5a142.
Consumer: W16_SCOPE_ASSEMBLY. Universal target: U3.
Existing owner: W16_GLOBAL/algebra/global-obstruction-descent.

The primitive-projection construction gives a complete conductor, but its
size on a coordinate fibre depends on the coordinate. The following theorem
tests a proposed bound using only the original map's field degree. It keeps
the same map and target subring throughout; it changes the source frame.

## 1. Exact statement

Let F=(P,Q):A2_C -> A2_C be a polynomial Keller map, J(P,Q)=kappa in C*.
Put S=C[x0,y0], R=C[P,Q], and mu=[Frac(S):Frac(R)]. Suppose mu>1.
For every integer N>=1 there are polynomial source coordinates (t,s) such
that, for B_proj=R[t]:

1. S is finite over B_proj, Frac(B_proj)=Frac(S), and S is its normalization.
2. The polynomial parametrization F|_{t=0}:A1_s -> C_N is finite and
   birational onto its reduced image. Its image has at least N distinct
   affine ordinary nodes, each with exactly two normalization preimages.
3. If H(T,U,V) is the relation of t,P,Q, chosen monic in V after a harmless
   scalar normalization of P, and Delta=H_T(t,P,Q), then

       (B_proj:S)=Delta*S,
       conductor(C[P(0,s),Q(0,s)] : C[s])=Delta(0,s)*C[s],
       deg_s Delta(0,s)>=2N.

The same F and literal R are retained as functions on the original source.
The field degree remains mu, rather than mu^2 or mu^n. No bound on source
polynomial degree or the degree of the chosen source coordinate is asserted.
No Keller counterexample is constructed or assumed known numerically.

The degree-one case supplies the word "noninverse": if mu=1, the Keller
map is birational, etale, separated and quasi-finite. Zariski Main factors
it through a finite birational target; taking the integral closure of its
image gives an open immersion into the normal plane. It is injective, so
Ax's theorem makes it surjective and hence an isomorphism. Thus every
noninverse has mu>1. The inputs are [Zariski Main, Stacks Tag 05K0](https://stacks.math.columbia.edu/tag/05K0)
and [Ax, Corollary 1, printed p. 1](https://msp.org/pjm/1969/31-1/pjm-v31-n1-p01-p.pdf);
only their stated conclusions, not their published proofs, are used.

Globality accounting:
- kind: theorem
- claim: Every hypothetical plane Keller noninverse admits finite primitive
  coordinate projections with unbounded coordinate-fibre conductor degree
  at its unchanged field degree.
- quantifiers: Every such F, every N>=1, the entire original affine source,
  complete target fibres at every selected value, and the whole conductor.
- gain: Construct unbounded conductor slices for each hypothetical
  noninverse at unchanged mu. A bound uniform over these projections and
  depending only on mu would itself imply JC2; it is not disproved here.
- failure: A lost point in a selected target fibre, unproved finiteness or
  birationality, failed tangent interpolation, or conflation of this auxiliary
  conductor with the missing boundary of the finite normalization defeats it.

## 2. Complete fibres and one linear source frame

The standard finite-normalization construction supplies a nonempty target
open over which F is finite etale of degree mu. Choose N distinct points
a_i in this open. Every complete source fibre F^{-1}(a_i) contains precisely
mu points. Select two p_i^+,p_i^- in each fibre. All N*mu source points are
distinct. For desired target tangent directions take v_i^+=JF(p_i^+)^{-1}e_1
and v_i^-=JF(p_i^-)^{-1}e_2, with e_1,e_2 the target coordinate vectors.

Choose a linear source coordinate x whose values on all these points are
distinct and dx(v_i^+),dx(v_i^-) are nonzero. Each prohibited equality or
zero is a proper linear condition on the coefficients of x, so a choice
exists. Complete x by a linear coordinate y. The transformed Jacobian
constant remains nonzero. All points and tangent vectors remain actual
points and vectors of the same F.

## 3. A coordinate graph with the specified values and slopes

Write M=N*mu, list the complete fibre points as p_j=(xi_j,eta_j), and set

    f_0(xi_j)=-eta_j             at p_i^+,p_i^-,
    f_0(xi_j)=1-eta_j            at every other fibre point,
    f_0'(xi_j)=-dy(v_i^+/-)/dx(v_i^+/-) at the selected points.

Prescribe arbitrary derivatives at the other points. Ordinary Hermite
interpolation gives a polynomial f_0 of degree <=2M-1. With
h(X)=product_j(X-xi_j), put f(X)=f_0(X)+c*h(X)^2. The added term changes
neither prescribed values nor first derivatives. Choose c!=0 below, and use

    t=y+f(x), s=x,          x=s, y=t-f(s).                 (1)

This is a polynomial coordinate change with determinant -1 in this frame.
The line t=0 meets each COMPLETE fibre F^{-1}(a_i) at precisely its two
selected points. Its tangent vector, parametrized by s, is (1,-f'(xi_j)).
At p_i^+ its F-image is e_1/dx(v_i^+); at p_i^- it is e_2/dx(v_i^-).
The two target tangents are therefore independent.

## 4. Finiteness on the entire source

Let L=2M. Then f has degree L and leading coefficient c. Expand the unchanged
P in the linear source frame as sum p_ab*x^a*y^b, and set D=max(a+L*b).
In P(s,t-f(s)), the coefficient of s^D is

    gamma(c)=sum_{a+L*b=D} p_ab*(-c)^b.                   (2)

It is independent of t and all lower coefficients of f. Distinct b in this
sum give distinct powers of c and determine a, so gamma is a nonzero
polynomial. Avoid its finitely many roots. Since P is nonconstant, D>=1.
The equation P(s,t-f(s))-P=0 is then monic in s after division by gamma.
Consequently S is finite free over T0=C[t,P] of rank D, with basis
1,s,...,s^{D-1}, and finite over its intermediate ring B_proj=R[t].

Polynomial Luroth over C(t) gives C(t)(P,Q)=C(t)(h) for a polynomial
h in C(t)[s]. Both P_s and Q_s are multiples of h_s. The full identity
P_t*Q_s-P_s*Q_t=kappa_new!=0 makes their gcd one. Therefore h_s is a
nonzero scalar in C(t), and h has degree one. Thus Frac(B_proj)=Frac(S).
Normality of S makes it the finite normalization of B_proj.

For completeness, the polynomial form of Luroth used here follows by
choosing its rational parameter's pole at the unique place below s=infinity.
The nonconstant polynomial P has no finite pole, so that place has no finite
preimage. The resulting parameter is polynomial in s, as are P,Q in it.

## 5. Every coordinate-fibre parametrization is primitive

For any z in C let p_z(s)=P(z,s), q_z(s)=Q(z,s). The polynomial p_z has
the same degree D and constant leading coefficient as P in (2). Restricting
the Keller identity gives

    P_t(z,s)*q_z'(s)-p_z'(s)*Q_t(z,s)=kappa_new.

Thus p_z',q_z' are relatively prime. The same polynomial-Luroth argument
over C writes C(p_z,q_z)=C(h_z), with h_z' dividing both derivatives.
It follows that h_z has degree one, hence C(p_z,q_z)=C(s).
Since p_z is nonconstant, s is integral over C[p_z]; therefore the map
A1_s -> Spec C[p_z,q_z] is finite, and C[s] is its normalization.
This proof works at EVERY z, including z=0; no generic specialization is
being extended without a proof.

At a_i the normalization of C_N has exactly the two selected preimages:
section 3 excluded every other point of the complete F-fibre, and finite
normalization excludes extra branches arriving from infinity. The original
F is etale at both points, so both image branches are smooth. Their tangents
are independent by section 3. Hence a_i is an ordinary node of C_N.

## 6. The full conductor and its specialization

Let H(T,U,V) be the monic-V minimal relation of Q over T0. Its V-degree is
D by section 4, and B_proj=T0[Q]. Both S=T0[s] and B_proj=T0[Q] are free
monogenic T0-lattices of rank D in the same separable field. The monogenic
trace-dual identity O^vee=h'(a)^{-1}O gives

    (B_proj:S)=(H_V(t,P,Q)/P_s)*S.

Differentiating H(t,P,Q)=0 in t,s and using the full Keller identity gives
H_V(t,P,Q)=H_T(t,P,Q)*P_s/kappa_new. Thus the conductor is Delta*S.
This is equality of full lattices, with no deleted P_s-zero locus.

By section 5, H(z,U,V) has minimal V-degree D at every z: it is monic of
degree D and annihilates q_z over C[p_z], whose field degree is D. Hence
B_proj/(t-z) injects into C[s] as C[p_z,q_z]. The same monogenic trace-dual
calculation over C[p_z] proves its conductor is Delta(z,s)*C[s].
This establishes the particular conductor base change directly, rather
than assuming a general base-change theorem for conductors.

At an ordinary node the completed local ring is C[[u,v]]/(uv), whose
normalization is C[[u]] direct-sum C[[v]]. Its conductor consists of pairs
with zero constant coefficients, so it has order one at each preimage.
The 2N selected normalization points are distinct. Therefore Delta(0,s)
has at least 2N distinct roots, proving the degree bound.

## 7. The remaining source obstruction

This theorem tests an upper bound for conductor degree on a freely chosen
finite coordinate projection using only mu. If such a uniform bound b(mu)
were independently proved for all these projections, N>b(mu)/2 would
exclude every noninverse. Conversely, if JC2 holds then R=S, R[t]=S and
the conductor is the unit ideal for every source coordinate; the bound
zero works. The uniform-bound assertion is therefore equivalent to JC2,
not unconditionally refuted by this construction. The normalization
identities supply no such bound. Bounds for a canonical coordinate, or
depending on source degree or further geometry, are outside this claim.

The nodes are on the image of a RETAINED source coordinate line. They are
not claimed to be nodes of a missing-boundary image. No U2 missing-boundary
node bound is retired by this U3 result. The existing U2 construction has
different markings and changes the hypothetical map's field degree to mu^2.

The regular-coordinate U1 terminal cannot be fed into section 4 without its
finiteness hypothesis: if a missing valuation nu_M satisfies nu_M(t)>=0,
then R[t] is in its valuation ring. Integrality of S over R[t] would put S
in that integrally closed valuation ring, impossible for a source coordinate
with a pole at M. Thus every finite projection coordinate in this proof has
a pole at every actual missing prime. One-prime regularity supplies no
automatic finite-projection or complete-normalization membership theorem.

The remaining positive task is an original-plane restriction on the complete
conductor gluing or on the full U1 terminal pair, with all missing valuations
retained. No terminal is excluded by the present construction.

## 8. Evidence and provenance

The proof reconstructs its finiteness, interpolation, curve normalization,
and conductor calculations. Its classical ingredients are Hermite
interpolation, polynomial Luroth and the monogenic trace-dual formula. No
priority or novelty claim is made. The existing source packet is
full-source-conductor-20260927/result.md; the earlier fixed-degree node
construction is W16_GLOBAL/boundary/same-source-image-capacity/
fixed-degree-node-amplification-20260926.md. Neither author packet is used
as a substitute for the arguments above or classified as reviewed here.

verify.py uses exact non-Keller complete-fibre controls, polynomial
automorphism controls, tangent tests and an independent linear-system
interpolation oracle. Finite checks corroborate these constructions; they
are not a universal proof or a plane Keller noninverse.
