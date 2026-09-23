# Coprime-support infinity obstruction and the nine-sheet type-6a exclusion

Status: AUTHOR-PROOF, not independently reviewed. Date: 23 September 2026.
Read base: `7a64bc9b6f2e787069f13407053c52b011b05fa5`; pre-write refresh: `e47afe2a43f687b0220102fce94c47f7a5d4cc12`. The intervening Row-8c and R6 packets do not change the R7 dependencies.
Carrier: an actual polynomial parametrized plane curve and a transitive representation of its full affine complement group. No Row-8c coordinate or chart is assumed.
Target application: R7(v), sole-active r=3, mu=9, type-6a cusp; the source composition is recorded separately.
Closest prior result: SA8 section 6 leaves (6a,6a)/(6a,6b) open. This supplies a global infinity obstruction, not an all-n link-homology calculation.
New input beyond local controls: the braid at infinity of this same polynomial curve acts trivially in its affine complement group.
First remaining obligation: independent review of the infinity adapter, the geometric cusp basis, and the separate actual-source composition. No unrestricted JC2 claim.

## 1. A centralizer lemma

Let H <= Sym(Omega) be transitive on a finite set of size mu. Suppose some a in H moves exactly s points, with gcd(mu,s)=1. Then the centralizer of H in Sym(Omega) is trivial.

Proof. Let h commute with H, of order ell. If h^k fixes one point, transitivity and commutation imply that h^k fixes every point. Consequently every orbit of <h> has length ell. Thus ell divides mu. Also supp(a) is h-invariant, since h commutes with a, so ell divides s. Hence ell=1. This proves the lemma without primitivity, faithfulness of any abstract presentation, or a classification of finite groups.

## 2. The same-curve infinity adapter

Let W be a reduced irreducible plane curve whose normalization is parametrized birationally by

    t |-> (p(t),q(t)),   deg p=r, deg q=d,   gcd(r,d)=1.

Let rho: pi_1(C^2-W) -> Sym(Omega) have transitive image, and suppose a positive meridian has support s coprime to mu=|Omega|. For an oriented geometric basis of a regular vertical fibre, write its images as g_1,...,g_r and put c=g_1...g_r. Then

    c^d = 1.                                                       (INF)

We use the positive boundary word in one fixed Artin convention. A consistent opposite convention replaces that boundary word by an inverse/conjugate and leaves its order unchanged; the entries are never reversed independently.

Proof of the geometry. The projection W -> C_x is finite: p is a nonconstant polynomial on the normalization, and q is integral over C[p]. It has r distinct points over a regular x. Its equation is monic in y, after multiplication by a nonzero constant. Choose a large closed x-disc containing all critical values and a fibre basepoint at constant y outside all r moving roots over the disc. This section exists because the disc is compact and the equation is monic. Filling the special fibres gives the usual van Kampen relations. In particular the fibre group surjects onto pi_1(C^2-W), and every finite braid monodromy, hence their boundary product beta_infinity, acts trivially on that group. No projective relation c=1 is imposed.

For x=R exp(i theta), the normalization roots have uniform asymptotics

    t_j = a^(-1/r) R^(1/r) exp(i(theta+2pi j)/r)(1+o(1)),
    q(t_j) = b a^(-d/r) R^(d/r) exp(i d(theta+2pi j)/r)(1+o(1)),

where a,b are the leading coefficients. Because gcd(r,d)=1, the leading r points are distinct and have pairwise separation bounded below by a positive multiple of R^(d/r). For sufficiently large R, interpolation to the leading configuration is collision-free, uniformly in theta, and respects its endpoint permutation. Thus beta_infinity is conjugate to the standard rotation braid (sigma_1...sigma_(r-1))^d. Equivalently, its r-th power is the d-th power of the full twist z. This latter equality also follows directly by following the leading configuration through r complete turns of x.

Proof of the group implication. The full twist acts on the fibre free group by simultaneous conjugation by its boundary word c (or c^-1 in the opposite convention). For completeness, use the Hurwitz convention

    (g_i,g_(i+1)) |-> (g_(i+1), g_(i+1)^-1 g_i g_(i+1)).

One rotation moves g_1 to the end, conjugated by g_2...g_r; after r rotations each g_i is c^-1 g_i c. Since beta_infinity acts trivially on the quotient and beta_infinity^r=z^d, c^d commutes with every g_i. These g_i generate the transitive image. Section 1 gives c^d=1.

This proof is independent of the singularities at finite points. It uses the same complete curve W for the local factors and infinity; separate local knot data are insufficient.

## 3. Nine-sheet cycle splicing

Let a,b,c be 4-cycles in S_9 generating a transitive group. Suppose

    |supp(a) union supp(b)|=6,   ord(ab)=3.                         (6a)

Then abc has cycle type (6,3).

Proof. The intersection of the supports of a and b has size two. A point in their union fixed by ab must belong to this intersection: outside supp(b) only a acts, and outside supp(a) the equation ab(x)=x implies b(x)=x. An order-three permutation of six points has type (3,3) or (3,1,1,1), unless trivial. The latter has three fixed points, which is impossible. Hence ab has two 3-cycles on that union and fixes the remaining three points.

Transitivity forces c to move all three points outside the union; otherwise one is fixed by all three generators. As c is a 4-cycle, it contains those three points and exactly one point of the union. Multiplication by c splices the 3-cycle containing that point with the three outside fixed points into a 6-cycle; the other 3-cycle remains unchanged. This proves the assertion for every such triple, without enumerating permutations.

## 4. Type-6a exclusion, arbitrary polynomial degree

Suppose W has a polynomial normalization of x-degree three. A triangular target automorphism (x,y) |-> (x,y-H(x)) repeatedly removes the leading term of q whenever deg q is divisible by three. For a nonconstant remaining q its degree d is not divisible by three. A constant remainder would put W in a smooth graph and cannot realize a type-6a cusp. The automorphism preserves the x-projection, the complement representation, and the local cusp type.

Assume rho is transitive of degree nine, all three generic fibre meridians are 4-cycles, and some transverse (2,n) cusp has type 6a: its two local positive meridians have union support six and product order three. Take a nearby regular fibre. The two points tending to that cusp lie in a small disc avoiding the third point; extending its meridians to a geometric basis makes them the first two entries (a,b,c). Moving the fibre to a common base is an actual braid transport, not an arbitrary rewhiskering of one entry. The generated image is transitive by the monic-fibre surjection in section 2.

Section 3 makes the boundary product have order six. Section 2 applies with gcd(9,4)=1 and gives (abc)^d=1. Therefore 6 divides d, contradicting 3 not dividing d. No such representation exists.

## 5. Controls and scope

- Without transitivity, repeat a single 4-cycle three times in S_9. Every Hurwitz move fixes the triple, but c^d need not be one. Section 1 correctly fails.
- Without coprime support, the same triple on its four moved points is transitive and fixed by every braid, but has nontrivial boundary product. Section 1 again correctly fails.
- A transitive nine-sheet type-6a triple exists abstractly and is fixed by the 18-th power of the rotation braid. It fails only at the polynomial infinity requirement 3 not dividing d. Thus the local cusp is not being declared impossible in isolation.
- The fold map's degree-three cusp action has transposition meridians and boundary product of order three for the (2,3) cusp. INF allows it: three divides d=3. The nine-sheet and 4-cycle hypotheses fail.
- Punctured-plane sources, Danielewski targets, and three-dimensional controls cannot supply the separate R7 plane-source budget and link-lattice hypotheses. INF itself is a complement-representation theorem, not a Keller theorem.
- Nothing here proves global fixed-sheet generation, arbitrary Row-8c admission, or exclusion of larger R7 degrees. No canonical tube basis is assumed.

Dependency provenance: `research/coord-20260922/bm2-r7v-sole-active-r3-mu7/proof.md` section 2(Z) supplies the already used monic-fibre convention. SA8's type labels and open cases are in `research/coord-20260922/bm3-r7v-sole-active-r3-mu8-4cycle/proof.md` sections 2 and 6; its scoped independent review is in `research/coord-20260922/bm3-bm3-r7v-sole-active-r3-mu8-4cycle/review-opus/review.md`. The new arguments above are not covered by those reviews.
