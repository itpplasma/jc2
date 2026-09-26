# Conditional periodic-curve rigidity, including the Jacobian constant

Status: worker proof candidate; fresh independent Luna review required.
Consumer: VALUATIVE_DYNAMICS. Capsule: periodic-source-curve.
Initial base: `ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3`.
No mathematical status or parent is promoted by this artifact.

## Claim and candidate dependencies

Let F:A²_C→A²_C be an entire polynomial Keller map with constant
Jacobian determinant κ∈C*. Let C be an irreducible reduced closed plane
curve with normalization ν:A¹→C. Assume, as an additional hypothesis,
that F^m(C)=C for an integer m≥1. All images here are reduced closed
images; the candidate normalization theorem ensures they are actual images.
Set C_i=F^i(C), H=F^m, and Σ=ν⁻¹(Sing C), including every finite
normalization parameter above every singular point. Then:

1. Every F:C_i→C_(i+1) is an isomorphism of affine curves. In particular
   H|C is an automorphism, lifted to h(t)=at+b on A¹, with a≠0.
2. This h preserves the entire coordinate subalgebra O(C)⊂C[t], its
   conductor, the full finite local algebras, the point-identification
   relation, and all branch contacts. In particular h(Σ)=Σ.
3. If k=|Σ|≥2, h has finite order r≤k and F^(mr)|C=id. More precisely,
   for nonidentity h, its unique fixed point c has ε=1 if c∈Σ and ε=0
   otherwise, and r divides k−ε.
4. If Σ is empty, C≅A¹ and the return h can have infinite order. If
   Σ={s}, then h(t)=s+a(t−s). Without a restriction on κ, a can have
   infinite multiplicative order, even for an entire Keller map.
5. The Jacobian sharpens the singular case. If κ is a root of unity,
   every singular periodic C has a finite-order return restriction,
   including |Σ|=1. If κ is not a root of unity, a singular periodic C
   must have |Σ|=1 and infinite-order h. After u=t−s, necessarily

       O(C)=C[u^p,u^q],   p,q≥2,   gcd(p,q)=1,
       κ^m=a^(p+q).

   This is an equality of the actual normalized coordinate subalgebra;
   it does not claim an ambient polynomial change of coordinates.
6. Whenever C is singular and F^N|C=id for N≥1, necessarily κ^N=1.
   No ambient identity, finite order, or invertibility follows here.

The author candidates used are sibling artifacts
`normalization-basechange-proof/astra-ultra-wave-20260926/result.md` (A)
and `conductor-cocycle-proof/astra-ultra-wave-20260926/result.md` (B).
Their fresh Luna review is still pending. The exact premises used are:

- A: for each whole closed A¹-normalized curve, the actual induced
  normalization map under F is an isomorphism and the image is closed.
- B, Section 1 only: in a common normalization T=C[t], the actual curve
  map gives B_next⊂B_current⊂T, finite quotient lengths, and
  δ_aff(C_next)−δ_aff(C_current)=dim_C(B_current/B_next).

I independently checked A's finiteness argument, normalization after
the full étale base change, component selection only after normalization,
one-point-at-infinity argument, and characteristic-zero degree-one step.
No gap was found in those dependencies. B's needed assertion is the
elementary exact sequence proved again below. Neither the cross-branch
formula nor B's explicit conductor-exponent formula is needed here.
These checks are worker evidence, not the required fresh Luna admission.

## 1. Periodicity eliminates every affine conductor increment

Use the actual parametrizations γ_i=F^i∘ν:A¹→C_i. Candidate A says
that each is a normalization parametrization. Pulling coordinate rings
back by γ_i puts all of them inside the same T=C[t]:

    B_i=γ_i*O(C_i),             B_(i+1)⊂B_i⊂T.

The inclusions follow because F is polynomial. All T/B_i have finite
C-dimension, equal to δ_aff(C_i), since normalization of an affine
curve is finite and its discrepancy is supported at finitely many
singular points. The exact sequence

    0 → B_i/B_(i+1) → T/B_(i+1) → T/B_i → 0

proves the claimed increment, including equality iff B_i=B_(i+1).
Equal coordinate algebras under the actual pullback mean the curve
map is an isomorphism; this is stronger than point injectivity and
does not use the false general inference that finite bijective maps
of singular curves are isomorphisms.

Now telescope from i=0 to m−1. The geometric equality C_m=C_0 gives
δ_aff(C_m)=δ_aff(C_0), so the sum of nonnegative quotient dimensions
is zero. Every inclusion is equality and every restriction is an
isomorphism. The finite orbit then repeats, proving the assertion at
every index. Importantly, C_m=C_0 did not initially identify B_m with
B_0: the moving parametrization gives B_m=h*B_0. Equality of those
subalgebras is a conclusion of the length argument, not an assumption.

The normalization lift of H is an automorphism of A¹, hence affine
linear. Isomorphy of H|C gives h*B_0=B_0 and h(Σ)=Σ. It also preserves
the conductor ideal c={v∈T:vT⊂B_0} and the full subalgebra B_0/c⊂T/c.
Thus it preserves more than the total length or conductor exponents.
For s,t∈A¹ the equivalence ν(s)=ν(t) holds iff ν(h(s))=ν(h(t)). At a
point p∈C, the entire map H is étale and gives an isomorphism of the
completed ambient plane local rings at p and H(p). Its induced curve
map is an isomorphism, so every branch germ and every pairwise contact
is transported, including all branches based at the same singular point.

## 2. Exact affine action on the complete singular parameter set

If Σ is nonempty, a nontrivial translation is impossible: it has no
finite orbit over C. If h is nonidentity with a≠1, shift its unique
fixed point c=b/(1−a) to zero, so h(u)=au. When |Σ|≥2 at least one
parameter is not c. Its finite orbit forces a to be a root of unity,
say of exact order r. All nonfixed orbits then have size r. Thus
|Σ|=ε+rq for q≥1, proving the sharper bound and divisibility assertion.
Equivalently, one can take an iterate fixing the finite set pointwise;
an affine map fixing two distinct parameters is the identity.

If |Σ|=1, its parameter s is fixed, but scaling about s need not have
finite order. If |Σ|=0, ν is an isomorphism C≅A¹ and there is no finite
singularity constraint at all. In this case h is the identity, an
infinite-order nontrivial translation, or conjugate to multiplication
by a; the last has finite order exactly when a is a root of unity.
The cardinality used throughout is |ν⁻¹(Sing C)|, not |Sing C|.

## 3. One singular parameter, infinite scaling, and determinant rigidity

Suppose Σ={s}, put u=t−s, and suppose a has infinite multiplicative
order. Write B=ν*O(C)⊂C[u]. The return makes B stable under the algebra
automorphism σ:f(u)↦f(au). If f=Σ_(j=1)^d c_j u^(n_j)∈B has distinct
exponents n_j and nonzero c_j, apply σ^i for 0≤i<d. The resulting
Vandermonde matrix in the distinct numbers a^(n_j) is invertible.
Consequently every u^(n_j) belongs to B. This holds for every f, so

    B=C[u^S],  S={n≥0:u^n∈B},

where S is an additive submonoid containing 0. Since C[u]/B has finite
dimension, only finitely many exponents are missing from S. Thus S is
a numerical semigroup, and its positive indecomposable elements are
its unique minimal generating set.

The sole singular point is ν(0). Its maximal ideal in B is the span
of all positive monomials u^n, n∈S. Modulo its square, the monomials
whose exponents are positive indecomposables form a basis: its square
is exactly the span of the other positive monomials. A singular reduced
plane curve has cotangent dimension two at its singular point, since
its reduced local equation has no linear term. Thus there are exactly
two minimal semigroup generators p,q. They are ≥2, since a generator
1 would give B=C[u] and a smooth point, and gcd(p,q)=1 by cofiniteness.
This proves B=C[u^p,u^q] as the actual embedded normalization algebra.

On its singular cotangent space, H* has eigenvalues a^p and a^q.
The map from the ambient cotangent to the curve cotangent is an
isomorphism, again because the curve equation has no linear term.
Therefore det DH at this fixed singular point is a^(p+q). The chain
rule for the entire Keller map gives det DH=κ^m everywhere, proving

    κ^m=a^(p+q).

In particular a root-of-unity κ rules out this infinite-order case.
Together with Section 2 this proves finite return order for every
singular periodic curve whenever κ is a root of unity, especially κ=1.

For completeness, let G=F^N fix any irreducible singular C pointwise,
and write C=V(g) for its reduced irreducible equation. The vanishing
ideal is (g), so G−Id=(gA,gB) for polynomials A,B. At a singular point
p, g(p)=0 and dg(p)=0, hence DG(p)=I and κ^N=1. This proves item 6.
If κ is not a root of unity, a finite return restriction is therefore
impossible for singular C. Section 2 forces |Σ|=1 and infinite a, to
which the monomial and determinant argument applies. This proves the
complete dichotomy in item 5 without any ambient inverse theorem.

## 4. Entire Keller controls and an exact failure of automatic periodicity

All controls below are entire polynomial maps over C. Every displayed
Jacobian is its actual determinant, not a normalization suppressed by
a coordinate rescaling. The executable certificate checks the polynomial
identities over Q or Q(a). The proofs above, not these examples, establish
the uniform conclusions.

- **Identity:** F=(x,y) fixes every curve. On the cusp y²=x³ with
  ν(t)=(t²,t³), Σ={0}, h=t, δ_aff=1, and κ=1. Thus singularity alone
  does not force a collision or a positive increment.
- **Zero parameters, translation:** on the line y=0, F=(x+1,y) has
  κ=1 and h=t+1 of infinite order. Also F=(2x,y/2) has κ=1 and h=2t
  on this line. Thus determinant one gives no finite-order assertion
  in the smooth case. No line injectivity theorem is used here.
- **One parameter, infinite diagonal action:** on the cusp y²=x³,
  F_a=(a²x,a³y), a≠0, induces h=at and has κ=a^5. In particular
  a=2 gives F=(4x,8y), κ=32, and infinite return order with m=1.
  Requiring κ=1 instead forces a^5=1 in this family; a primitive
  fifth root gives a nonidentity restriction of order five. The same
  calculation on y^p=x^q with ν=(t^p,t^q) gives κ=a^(p+q).
- **One singular point but two singular parameters:** the node
  C:y²=x²(x+1) has normalization ν(t)=(t²−1,t(t²−1)), sole singular
  point (0,0), and Σ={−1,1}. The map F=(x,−y) has κ=−1 and induces
  h=−t, of order two. Both parameters must be retained. The rational
  inverse t=y/x away from the node, and the monic equation t²=x+1,
  verify that this is the full A¹ normalization.
- **Missing-periodicity control:** let F=(x+1,y), κ=1, and let C be
  the cusp y²=x³. Then C_n:y²=(x−n)³ are pairwise distinct, since
  their unique singular points are (n,0). Each has A¹ normalization,
  δ_aff=1, and every step is an isomorphism. Hence all candidate
  normalization and conductor conclusions can hold indefinitely
  without a finite orbit. This control has no nonproper-value locus;
  it refutes only automatic periodicity for an arbitrary admitted
  curve, not a proposed producer using actual nonproperness data.

The node and the diagonal cusp deliberately test the two common wrong
mutations: counting singular curve points instead of normalization
parameters, and silently replacing a nonzero constant determinant by 1.
The translating cusp removes only the periodicity hypothesis from the
geometric setup and shows that its conclusion cannot be recovered from
constant affine conductor alone. Identity on a singular curve supplies
the zero-increment positive control.

## Return contract and first remaining bridge

Claim: under candidate A and the re-proved global algebra part of B,
the periodic-curve theorem above is proved, including singular-curve
isomorphy, the complete parameter-set case distinction, and the exact
Jacobian refinement. Fresh independent Luna review remains the admission
gate. Exact input/output hashes and the frozen base-relative review
patch are recorded in `evidence-freeze.json`.

First mathematical gap outside this conditional theorem: there is no
producer of a positive integer m with F^m(C)=C for a specified actual
Keller source curve. In particular, if C is selected from an actual
nonproper-value locus, its membership in that locus does not by itself
supply closure of the finite component set under F. Such a closure
statement would require proof; it is not supplied by A, B, or this packet.

Next distinct test: for one source-admitted nonproper component, either
prove its entire forward orbit lies in an explicitly finite collection
of actual curves, with the F-action on that collection proved, or find
the exact first failure of that proposed invariance. Finite containment
alone gives eventual periodicity: use the eventual periodic curve, or
prove return to the original C separately. No source curve, invariant
collection, or recurrence is manufactured from local singularity data.

Nonclaims: no periodicity is assumed without being stated; no collision,
conductor upper bound, ambient identity, ambient finite order, ambient
inverse, Jacobian-conjecture obstruction, or novelty claim is obtained.
Even a successful periodicity producer still needs a separate source-wide
consumer of the resulting curve restriction before an inverse could follow.
An arbitrary singular curve is never substituted for an affine line in
an injectivity-on-a-line theorem. No project status or shared state was
changed. This packet preserves the VALUATIVE_DYNAMICS source gate.
