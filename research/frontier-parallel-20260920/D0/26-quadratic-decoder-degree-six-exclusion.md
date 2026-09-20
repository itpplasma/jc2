# D0-26: the quadratic decoder has no cubic pseudo-covering; degree six is impossible

20 September 2026. **AUTHOR-PROOF using explicitly checked classical inputs;
fresh independent Luna review required.** No unrestricted JC2 conclusion is
claimed.

## 0. Statement

Let

    X_2=Spec C[u,q,r]/(q^2-u-u^2r)

with its D0 Poisson bracket, and suppose F,G in O(X_2) satisfy

    {F,G}=kappa in C*.

Put

    E=C(F,G), K=Frac(X_2), L=C(x,y),
    m=[K:E].

D0/22 gives m>=3. This packet proves:

**THEOREM D6.**

    m != 3.                                               (0.1)

Hence every bracket-one pair in R_2 has

    m>=4,

and its decoded polynomial plane Keller map has geometric degree

    [L:E]=2m >= 8.                                       (0.2)

The proof is source-specific and does not assert that arbitrary degree-six
Keller maps are impossible. It excludes the degree-six maps carrying the
quadratic pseudo-plane decoder tower.

## 1. Exact tower and the decoder missing sheet

Assume for contradiction m=3. Then

    [K:E]=3, [L:K]=2, [L:E]=6.                          (1.1)

The cubic K/E is non-Galois by D0/22, so its normal closure has block
monodromy S_3.

The decoder A2->X_2 is etale and has generic degree two. Over the multiple
fibre line

    L_0=V(u,q) subset X_2,

the retained source line x=0 maps birationally to L_0 because r=2y. In the
finite normalization of X_2 in L, degree two therefore leaves exactly one
additional missing prime

    E_0 -> L_0

with

    e(E_0/L_0)=f(E_0/L_0)=1.                            (1.2)

This is also immediate from the Galois valuation tower: the decoder quadratic
extension is unramified over every retained divisor of X_2.

D0/24 proves that the target image

    D_0=closure H(L_0)

is NOT a branch divisor of the cubic K/E and that L_0 is a residue-degree-one
retained sheet over D_0. Therefore E_0 is a missing divisor of the decoded
plane normalization with

    e(E_0/D_0)=f(E_0/D_0)=1.                            (1.3)

This is the required unramified dicritical. No abstract deck-symmetry lemma is
needed.

## 2. A cubic branch costs four decoded sheets

D0/23 proves that the cubic finite normalization has a nonempty branch divisor.
For every cubic branch component D, its generic factorization in K is exactly

    retained C: e=f=1,
    missing  B: e=2, f=1.                               (2.1)

Take all valuations of L above B. None can be retained in the original plane:
a retained L-valuation would restrict through the regular decoder to a retained
K-valuation, contradicting that B is missing.

The defect-free degree-two valuation equality for L/K gives

    sum_(A|B) e(A/B) f(A/B)=2.

Multiplying by e(B/D)f(B/D)=2 yields

    sum_(A|B) e(A/D) f(A/D)=4.                          (2.2)

Thus the decoded plane source has missing ramified dicritical weight four over
every cubic branch component.

Moreover D is distinct from D_0 by D0/24.

## 3. Orevkov's exact degree-six budget saturates

For an actual plane polynomial Keller map of geometric degree N, Orevkov
Lemma 4.2 gives, in his resolved finite model,

    sum_l [ mu_l + sum_x(mu_x-mu_l) ] = N-1.            (3.1)

The primary English text was checked directly:
S. Yu. Orevkov, *On three-sheeted polynomial mappings of C^2*,
Math. USSR-Izv. 29 (1987), 587--596, Lemma 4.2 and Corollary 4.3.

For a dicritical component with transverse generic index e and finite
polynomial map to the normalization of its target image of degree f, let ell_x
be its tangential local degree. Local multiplicity gives

    mu_x >= e ell_x.

Affine Riemann--Hurwitz gives

    sum_x(ell_x-1)=f-1.

Consequently that one component contributes at least

    e + e(f-1)=ef                                        (3.2)

to (3.1).

Here N=6. Equations (1.3) and (2.2) already contribute

    1+4=5=N-1.                                          (3.3)

Therefore equality is forced everywhere:

1. there is exactly ONE cubic branch component D;
2. E_0 is the only other decoded dicritical component;
3. there are no other missing components;
4. for every dicritical point,

       mu_x=e ell_x;                                    (3.4)

5. the finite branch locus of the degree-six normalization is exactly D.

In particular all residual point defect beyond tangential Riemann--Hurwitz
vanishes.

## 4. Natural six-sheet monodromy and the three 2-blocks

Let M/E be the Galois closure of L/E and

    G=Gal(M/E)

in its transitive action on the six E-embeddings of L.

The intermediate field K gives three blocks of size two. The action on the
three blocks is S_3. Hence G embeds in

    W=(C_2)^3 semidirect S_3.                            (4.1)

Write an element as (v,sigma), v=(v_1,v_2,v_3) in F_2^3, and let

    p(v)=v_1+v_2+v_3 mod 2.                              (4.2)

Let V=G intersect (C_2)^3. It is S_3-invariant. The only possibilities are

    0, Delta=<111>, V_even=ker p, F_2^3.                (4.3)

The case V=0 would make |G|=6. A transitive degree-six action of a group of
order six is regular, hence L/E itself would be Galois, excluded by the
Galois Keller theorem and the decoder collision.

Every divisorial inertia subgroup fixes one whole decoder block pointwise:
almost-surjectivity supplies a retained cubic sheet, H is etale there, and the
quadratic decoder extension is unramified above it.

If V=Delta, consider a nontrivial inertia element projecting to a block
transposition sigma. Conjugate so the fixed block is block 3. Pointwise
fixing it gives v_3=0. Since the square lies in Delta and still fixes block 3,
the square is the identity, hence v_1=v_2 and p(v)=0. Therefore all such
inertia lies in the proper subgroup G intersect ker p, which cannot normally
generate the central Delta. Branch meridians must normally generate G, so
V!=Delta.

Thus only

    |G|=24 or 48.                                       (4.4)

This rederives the load-bearing part of D0/25 without assuming a split
extension.

## 5. The order-48 case is impossible

Suppose G=W has order 48. The unique branch curve D has one generic meridian
class, and that class must normally generate G.

A meridian projects to a transposition sigma in S_3 and fixes the retained
2-block pointwise. Again take sigma=(12), fixed block 3, so v_3=0.

If p(v)=0, the meridian lies in the normal index-two subgroup

    ker p.

If p(v)=1, then sign(sigma)=1 and it lies in the other normal index-two
subgroup

    ker(p+sign).

Therefore the normal closure of ANY one allowed meridian class has order at
most 24. It cannot normally generate W.

This contradicts the uniqueness of the branch curve from section 3. Hence

    |G| != 48.                                          (5.1)

## 6. The two order-24 embeddings

Now |G|=24 and V=V_even.

The homomorphism p restricted to G is trivial on V_even, so it factors through
the quotient S_3. There are exactly two possibilities:

    p=0 on G,                                           (6.1)
or
    p=sign composed with the block action.              (6.2)

Because both kernels in W have order 24, (6.1) identifies G with ker p and
(6.2) with ker(p+sign).

For a branch meridian projecting to sigma=(12) and fixing block 3 pointwise:

- in case (6.1), p(v)=0 and v_3=0, so v_1=v_2; its natural cycle type is

      (2,2,1,1);                                        (6.3)

- in case (6.2), p(v)=1, so v_1!=v_2; its natural cycle type is

      (4,1,1).                                          (6.4)

These are the only two remaining monodromy cases.

## 7. Exclude the 4-cycle case

Cycle type (4,1,1) means the ramified missing weight four in section 2 is one
dicritical component with

    e=4, f=1.                                           (7.1)

By saturation (3.4), mu_x=4 at every finite point of its affine A1
normalization.

Orevkov Lemma 5.2, checked in the primary text, says that equality of local
and generic multiplicity makes the composed branch parametrization a
nonsingular local embedding at that point. Hence the target branch D is
immersed everywhere.

The degree-one map to D^nu is an isomorphism. If two distinct normalization
points mapped to one point of D, their local multiplicities would contribute

    4+4>6,

contradicting constant total multiplicity six. Therefore the normalization is
injective as well.

Thus D is a smooth embedded affine line A1. The classical no-A1-component
theorem for the nonproper value set of a noninvertible plane Keller map rules
this out.

So (6.4) is impossible.

## 8. Exclude the double-transposition case: two degree-one components

We remain in case (6.3). The ramified missing weight four can first be supplied
by two dicriticals

    E_1,E_2, each e=2,f=1.                              (8.1)

They must dominate the same branch curve D, since D is the unique branch
component and its meridian is one double transposition.

Saturation gives mu_x=2 everywhere on each E_i. Orevkov Lemma 5.2 makes both
degree-one parametrizations local embeddings.

If D had a normalization collision, two normalization points would lift to two
points on EACH E_i. Their local multiplicity contribution would be at least

    2+2+2+2=8>6.

Therefore D has injective normalization and is a smooth embedded A1, again
forbidden.

So (8.1) is impossible.

## 9. Exclude the double-transposition case: one quadratic component

The only remaining realization of the two transpositions is one dicritical

    E ~= A1 -> D^nu ~= A1

with

    e=2, f=2.                                           (9.1)

The degree-two polynomial map E->D^nu has a unique finite critical point c,
of tangential local degree two. Saturation (3.4) gives

    mu_c=4.                                             (9.2)

At every other point mu=2.

Let y be the image of c in D. The branch germ of D at y is unibranch. Indeed,
if a second normalization point t' of D mapped to y, its two regular preimages
on E would contribute 2+2 in addition to mu_c=4, again exceeding six.

Take a sufficiently small ball about y and the connected component of the
finite normalization lying over it and containing c. Its degree is mu_c=4.
Hence its local monodromy group J has an orbit of size four on the six global
sheets.

The local branch is irreducible, so its knot group is normally generated by a
meridian. Thus J is normally generated by J-conjugates of the global branch
meridian.

In the remaining order-24 group, identify G with S_4 acting on the six
two-element subsets (edges) of {1,2,3,4}. The normally generating
double-transposition permutation in S_6 corresponds to an ordinary vertex
transposition in S_4.

Any subgroup J generated by conjugates of an ordinary transposition is
generated by transpositions. Draw the graph on four vertices whose edges are
these generating transpositions. Its connected-component sizes determine J:

    2+1+1 -> S_2,
    3+1   -> S_3,
    4     -> S_4.

On the six edges of the tetrahedron the corresponding orbit sizes are

    2,2,1,1;
    3,3;
    6,

respectively. NONE contains an orbit of size four.

This contradicts the local degree-four component forced by (9.2). Hence
(9.1) is impossible.

## 10. Conclusion

All possible normal-closure groups and all possible ramified weight-four
realizations have been excluded. Therefore m=3 is impossible, proving
Theorem D6.

For the quadratic decoder n=2 the first possible pseudo-covering degree is now

    m>=4,

and the first possible decoded plane geometric degree is

    N=2m>=8.                                            (10.1)

This is a genuine enlargement of the rigorously excluded D0 range. It is not
a proof that m>=4 exists, and it does not address n>=3 directly.

## 11. Literature and novelty boundary

Load-bearing imported statements:

1. Orevkov 1987, Lemma 4.2 / Corollary 4.3: exact N-1 multiplicity budget.
2. Orevkov 1987, Lemma 5.2: local embedding when local multiplicity equals
   generic multiplicity.
3. The classical no-A1-component theorem for a noninvertible plane Keller
   map's nonproper set.
4. Purity / normal generation of branch meridians in the finite normalization.

The Orevkov PDF pages containing Lemmas 4.2 and 5.2 were checked directly in
this run. A contemporary public research repository contains a broader
degree-six primitivity program; it is NOT used as a premise here. Historical
novelty of the specialized combination above is unresolved.

## 12. Fresh-Luna obligations

1. Rebuild the decoder missing divisor (1.2)--(1.3) and the cubic lift cost
   (2.2) in one valuation tower.
2. Replay Orevkov's budget and the refinement (3.2), including tangential
   Riemann--Hurwitz and all equality cases.
3. Check the wreath-product argument (4)--(6) without GAP.
4. Verify that saturation really leaves one branch component and no residual
   point defects.
5. Rebuild the e=4 and two-e=2 line exclusions using Lemma 5.2.
6. In the e=2,f=2 case, verify the unibranch claim, local degree four, normal
   generation by the local meridian, and the transposition-graph orbit
   classification.
7. Keep this D0 tower theorem distinct from a universal degree-six plane
   theorem.

Executed: live GitHub synchronization, primary Orevkov PDF text and rendered
page inspection, and exact algebraic/group reasoning.
Not executed: GAP/CAS, Lean, repository gate, or independent review.
