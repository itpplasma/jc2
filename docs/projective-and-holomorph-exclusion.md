# Uniform projective, holomorph and product-action exclusions

9 September 2026. PROVED HERE; complete author arguments, independent review pending. These are all-degree consequences of Theorem HS at a648e798e80971648125c38a9e0b790132b4bb6a, not claims that every monodromy group belongs to these classes. Historical priority is not certified. The base field of every Keller map is C; finite fields below describe PERMUTATION ACTIONS only.

## 1. The geometric theorem used

For any noninvertible original plane Keller map of generic field degree mu, Theorem HS proves that a nonidentity GENERIC BRANCH INERTIA element moves at most floor(mu/2) sheets. Therefore any specified permutation action in which every nonidentity element moves more than half the points is impossible for its monodromy. This does not assume the normal closure is contained in the original source field.

All arguments below establish that strict support bound in actual natural actions, without a classification of transitive groups or a degree search. Polynomial degree is unrestricted.

## 2. Natural projective linear actions, in every rank

Put n=(q^d-1)/(q-1), the number of points of PG(d-1,F_q), with d>=2. For every nonidentity element of PGL_d(F_q), a fixed projective point is an eigenline of a representing invertible matrix. Distinct eigenvalues in F_q have disjoint eigenspaces with dimensions d_1,...,d_r, sum d_i<=d. Set f_q(a)=1+q+...+q^(a-1), f_q(0)=0.

If there is only one nonzero eigenspace, it has dimension at most d-1, since a full eigenspace would make the projective transformation the identity. If there are at least two, the number of eigenlines is at most

    sum_i f_q(d_i) <= f_q(d-1)+1.                         (PJ1)

For completeness the latter optimization is elementary. Combining two positive parts a>=b>=2 into (a+1,b-1) changes their sum by q^a-q^(b-1)>=0. Repeating leaves one part d-r+1 and r-1 parts equal to one. Combining a part one with the large part while retaining at least two parts changes the count by q^a-1>=0. Adding unused dimensions cannot decrease it. The maximum is therefore the partition (d-1,1).

For q>2 this gives

    #supp(g)>=n-f_q(d-1)-1=q^(d-1)-1.                    (PJ2)

This is greater than n/2 unless (d,q)=(2,3): after multiplication by q-1, strictness is equivalent to

    (q-2) q^(d-1)>2q-3.

For q>=4 it already holds at d=2, and for q=3 it holds at d>=3. When q=2 there is only one possible nonzero eigenvalue; use the stronger one-eigenspace bound instead. The fixed set has at most 2^(d-1)-1 points, so the support has at least 2^(d-1)>(2^d-1)/2.

**Theorem PJ.** No noninvertible original plane Keller map has its sheet action permutation-isomorphic to a transitive subgroup of the natural PGL_d(F_q) action, except possibly when (d,q)=(2,3). In that exception the natural degree is four and PGL_2(F_3)=S_4 in its four-point action; PJ does not exclude it. The statement does not assert a new four-sheeted counterexample or supersede literature exclusions in that degree.

In particular the projective-line actions of PGL_2(F_q), q>=4, and ALL their transitive subgroups are excluded. An abstract group can have several nonisomorphic transitive actions; only the displayed action is covered.

## 3. Semilinear transformations: fixed-point count without a descent assumption

Let g be a projective semilinear transformation with nontrivial associated field automorphism sigma of F_q. Let F_(q0) be its fixed field; q>=q0^2. We prove directly

    #Fix(g)<=f_(q0)(d).                                   (PJ3)

There is no need to assume a linear power of g is scalar, or to invoke a normal-basis or Hilbert-90 identification of the entire semilinear operator.

Let W be the F_q-linear span of representatives of ALL fixed projective points. Choose a basis v_1,...,v_r of W from such representatives, so a semilinear lift satisfies g(v_i)=a_i v_i with a_i!=0 and r<=d. Every fixed projective point has a unique representative whose first nonzero coordinate in this basis is one, say in position j. If its coordinates are c_i, projective fixedness says a_i sigma(c_i)=lambda c_i. The j-th coordinate makes lambda=a_j. For each i>j the equation

    sigma(c_i)=(a_j/a_i)c_i

has at most q0 solutions: two nonzero solutions have ratio fixed by sigma, and the zero solution is included. Thus at most q0^(r-j) fixed points have first nonzero coordinate in position j. Summing over j proves (PJ3). If there are no fixed points the bound is immediate.

Except when (d,q)=(2,4), this is strictly less than n/2. For d=2 and q0>=3, q>=q0^2 gives q+1>2(q0+1). For q0=2, the only failure is q=4; every larger possible q has q+1>6. For d>=3, compare sum_(i=0)^(d-1) q0^(2i) with twice sum_(i=0)^(d-1) q0^i. The i=0 difference is -1, i=1 is nonnegative, and i=2 is at least 8; all later differences are positive. This proves the strict inequality even at q=q0^2, and hence for larger q.

**Theorem PSG.** A noninvertible original plane Keller map cannot have its actual sheet action inside the natural PΓL_d(F_q) action on projective points, apart from the two possible actions (d,q)=(2,3) and (2,4).

The first exception comes from a LINEAR transformation and the second from a FIELD automorphism. They cannot be dropped: PGL_2(F_3) has order 24 and acts faithfully on four points, hence is S_4; PΓL_2(F_4) has order 60*2=120 and acts faithfully on five points, hence is S_5. The Frobenius field automorphism on PG(1,F_4) fixes the three F_2-points and interchanges the other two, moving less than half. The linear subgroup PGL_2(F_4) is nevertheless excluded by PJ.

These exceptions are to this proof, not affirmative examples of Keller monodromy. No blanket lower bound mu>=6 is inferred or imported.

## 4. All natural holomorph actions with no index-two subgroup

Let N be a finite group of order n>1, and let Hol(N)=N semidirect Aut(N) act on its underlying set by

    x |-> a phi(x).

If such a permutation fixes x0, conjugating by left translation x |-> x0 x identifies its fixed set with Fix(phi). For a nonidentity permutation with a fixed point, phi is nonidentity, so Fix(phi) is a PROPER subgroup of N. If N has no subgroup of index two, this subgroup has index at least three. Hence every nonidentity permutation in this natural holomorph action moves at least 2n/3 points, or all n if it has no fixed point.

**Theorem HO.** A noninvertible original plane Keller map has no monodromy action inside the natural Hol(N) action whenever N has no index-two subgroup. This includes every finite group of odd order and every finite perfect group, not just elementary abelian groups or solvable groups.

For a perfect group, an index-two subgroup would be normal and would give a nontrivial abelian quotient of order two, impossible. For a finite odd-order group, Lagrange's theorem excludes index two. The odd-characteristic affine theorem in uniform-small-support-monodromy.md is recovered by N=(F_p^d,+).

For arbitrary N, a proper fixed subgroup always has index at least two, so all nonidentity supports are at least n/2. The geometric budget then forces exactly ONE branch curve and a generic inertia with exactly n/2 fixed points. Its fixed subgroup, after translation, has index two. The same argument as HS7 gives two normalization points at every collision of that sole branch curve, an omitted target value there, and no removed unramified sheets over that branch component. It does not exclude this residual in general.

A valid additional exclusion is available when N has a UNIQUE index-two subgroup H. Such an H is characteristic. The generic inertia just described, after translation, is an automorphism fixing H pointwise; it preserves both H-cosets. Before translation it still acts trivially on N/H: if a phi(x0)=x0, then phi acts trivially on N/H and a lies in H. Every conjugate inside Hol(N) acts trivially on the two cosets too. The plane branch-complement fundamental group is normally generated by its generic meridians: contract any loop in simply connected C^2 and perturb its bounding disk transverse to the smooth branch locus, avoiding its finite singular set; the disk punctures supply those meridians. Consequently G is normally generated by the sole branch inertia. It too would act trivially on N/H, contradicting transitivity on N.

**Theorem HO2.** The natural Hol(N) action is also impossible when N has exactly one index-two subgroup. For example this excludes the natural holomorph action of S_3 on its six-element underlying set; it does not confuse that action with S_3 on three points.

If N has more than one index-two subgroup, the preceding characteristic-subgroup argument is unavailable. A block quotient does not automatically have an affine-plane source, so this is not a proof that every holomorph action is excluded.

## 5. Product-action closure of the strict half-support obstruction

Let H act on a set Omega of size q>=3 and suppose every nonidentity element moves more than q/2 points. In the product action of H wr S_k on Omega^k, a nonidentity element with trivial coordinate permutation fixes fewer than half of all tuples: at least one coordinate has fewer than q/2 fixed choices.

If the coordinate permutation is nontrivial, let c<=k-1 be its number of cycles. For each cycle, choosing one coordinate determines all other entries of a fixed tuple by its twisted coordinate equations; the final consistency equation can only reduce the number of choices. There are at most q^c<=q^(k-1) fixed tuples, less than q^k/2. This proof allows arbitrary base-group factors on the permuted coordinates.

**Theorem PA.** All transitive subgroups of these product actions are excluded as monodromy actions of noninvertible original plane Keller maps. Thus the strict affine, projective-semilinear, and holomorph classes above remain excluded under arbitrary finite product-action wreath constructions.

For a two-point base the strict inequality in the nontrivial coordinate-permutation case fails; for example swapping two binary coordinates fixes exactly half the tuples. That case is deliberately not included.

## 6. Scope, dimension failure and the remaining producer

The arguments after HS are elementary finite-group counts and are dimension-independent. The plane-specific input is HS itself, whose finite-boundary Euler budget and no-total-ramification theorem fail on the ORIGINAL three-variable control. Its natural S_3=AGL_1(F_3) action moves two of three sheets in generic inertia and is not excluded in dimension three. Thus neither a group count nor a finite normalization alone is being misrepresented as a dimension gate.

No classification of arbitrary primitive monodromy, no assumption of solvability or primitivity, and no intermediate-plane descent is used. The symmetric and alternating actions in sufficiently large degrees, binary-affine actions, and many other small-support actions remain. To reach JC2 one still needs an original-plane geometric mechanism excluding their actual ramification/gluing data, or a different producer of mu=1. A numerical permutation realization is not a polynomial Keller map.

All positive conclusions concern the original map: exclusion of its possible nontrivial degree leaves mu=1, and proof.md then gives all four polynomial inverse identities. Theorems HS/PJ/PSG/HO/HO2/PA do not prove arbitrary DC2 or unrestricted no-pivot HC4. No independent reviewer or formal kernel ran. Finite exact permutation checks support only the printed fixed-point formulas; they do not replace the all-parameter proofs above.
