# A0-16 — Where the source-trivial determinant defect actually survives

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review pending.**
Historical novelty: **NOVELTY-UNRESOLVED**.

Initial main in this continuation: `0b29f37d47a931aa0812acb6a8a42151d15ba253`.
Pre-write main: `6af40f797b0395fc7311c488ad5b07e242c0dce2`.
This integrates the previously delivered, unpushed normalized-correspondence
attachment. It is not a claim that the earlier local artifact commit was on
main. The incoming A0-13/14 reviews were read. The finite-free argument below
uses the explicit codimension-two repair now inserted in A0-13 Section 2.
No shared dashboard or review file is changed.

## 0. Exact test and result

A missing ideal becomes the unit ideal on the entire original source. It is
also a finite free TARGET module whose inclusion determinant vanishes on the
nonproper curve. The proposed determinant annihilator treated these facts as
incompatible. The error is a change of base ring between the two operations.

Here the actual polynomial trace-dual frame identifies the precise module
carrying the nonunit determinant: it is supported wholly on the complementary
factor of the NORMALIZED same-map correspondence, not on its diagonal source
section. This is a same-source calculation with both base changes explicit.
It does not prove that the complementary module is impossible. No A0, C0 or
JC2 closure follows.

## 1. Literal source, modules and theorem

Fix ANY P,Q in B=C[x,y] with J(P,Q)=1. Set

    A=C[P,Q], K=Frac(A), L=Frac(B), mu=[L:K],
    S=integral closure of A in L,
    X=Spec(S), Y=Spec(A), U_source=Spec(B) open in X.

Choose an ACTUAL missing height-one prime E of X, with prime ideal I=p_E,
image equation h in A and residue degree f=[C(E):C(V(h))]. The modules S,I
are finite free over A of rank mu. To justify freeness including closed
points, S is a normal Cohen--Macaulay surface and I is a rank-one reflexive
maximal Cohen--Macaulay module. The two target parameters are regular on its
localizations above each maximal target point. Depth over the regular
A_m is two; Auslander--Buchsbaum gives local freeness and Quillen--Suslin gives
global freeness. See the repaired A0-13 Section 2 for the full adapter.

Let C_E be the matrix of I->S in A-bases. Define the finite algebra and
module on the ORIGINAL source by

    C=S tensor_A B, N_E=(S/I) tensor_A B,
    m:C->B, s tensor b |-> sb.

The first factor is the FULL finite normalization. It is not B and must not
be replaced by B. All these tensor products are over the TARGET A.

**Theorem NC.** There is a canonical idempotent e in C such that

    C=eC direct_product (1-e)C,
    eC ~= B via m,
    C_perp=(1-e)C is finite projective over B of rank mu-1.   (NC1)

The SAME missing ideal and module satisfy

    I tensor_S B ~= B, (S/I) tensor_S B=0,                   (NC2)
    e N_E=0, N_E=(1-e)N_E,                                  (NC3)
    N_E=coker(C_E(P,Q):B^mu->B^mu),
    det C_E(P,Q)=c h(P,Q)^f, c in C*.                       (NC4)

At every source irreducible divisor g dividing h(P,Q),

    length_(B_(g)) (N_E)_(g)=f>0.                           (NC5)

Choosing B-bases respecting the idempotent summands reduces C_E(P,Q) to
1 direct_sum C'_E. The complementary block has size mu-1 and determinant
c' h(P,Q)^f. Freeness of its underlying module does NOT make that determinant
a unit or make the complementary finite algebra etale.

No anonymous sheet labeling, finite-node assumption, source-coordinate
valuation sign or missing-curve smoothness is used. The statement is
conditional on the chosen actual missing E, including e_E=1.

## 2. Two distinct base changes of one source ideal

Since E is disjoint from U_source, I restricts to the unit ideal on that
open subset of X. The open immersion is flat. Thus multiplication gives
I tensor_S B=B, and the exact sequence over S gives (NC2). If p_a are finite
A-generators of I, there exist actual polynomials b_a in B with

    sum_a p_a b_a=1.                                        (2.1)

Compute the inclusion determinant over A instead. Over A_(h), I has DVR
exponent one at E and zero at every other normalization prime. The quotient
has R-length f, the dimension of its ONE residue layer. Every other target
height-one localization contributes zero. Smith form therefore gives
ord_h det C_E=f, with all other valuations zero. Unique factorization in A
proves det C_E=c h^f. The exponent is f, not the full field dimension e_E f.

Since the Keller source is etale over A, B is A-flat. Tensoring I->S over A
therefore gives the injective finite free presentation in (NC4). This is
NOT the operation I tensor_S B in (NC2). Both assertions refer to the same I,
but the normalized base change retains the other normalization points over
the target value.

## 3. The polynomial trace-dual diagonal projector

Choose an A-basis g_1,...,g_mu of S and its trace dual k_1,...,k_mu.
The dual lies in S^vee subset B: retained source divisors are unramified,
so the trace dual is regular at every source height-one divisor, and B is
normal. Thus the literal element

    e=sum_i g_i tensor k_i                                  (3.1)

belongs to C, with NO target denominator adjoined.

At the generic point of Spec(B), C becomes L tensor_K L. In a common
separable closure, field embeddings identify this tensor with functions on
ordered pairs of embeddings. The trace-dual tensor is the delta function
which is one on equal pairs and zero on unequal pairs. Hence it satisfies

    e^2=e, m(e)=1,
    (s tensor 1)e=(1 tensor s)e for every s in S.             (3.2)

These identities descend and hold in C: C is finite free over the domain B,
so injects into its generic localization. No completed formal idempotent is
being silently made into a polynomial.

Every element e sum s_i tensor b_i equals e(1 tensor sum s_i b_i) by (3.2).
Multiplication therefore identifies eC with B, inverse b |->e(1 tensor b).
The complementary idempotent summand is finite projective of rank mu-1.
This proves (NC1). The idempotent is basis-independent because its generic
separability projector is and C is torsion-free. It selects the ACTUAL source
section, not a freely chosen sheet.

## 4. The determinant remains entirely on the complementary factor

The ideal I tensor_A B is a C-submodule. Use (2.1) and (3.2) modulo that
ideal to obtain

    e=sum_a e(1 tensor p_a b_a)
      =sum_a e(p_a tensor b_a)=0 in N_E.

This proves (NC3). The diagonal summand of the inclusion is an isomorphism:
it is precisely I tensor_S B->B from (NC2). The complementary summands of
both finite free B-modules are projective of rank mu-1, hence free over B by
Quillen--Suslin. In bases respecting the summands the map is
1 direct_sum C'_E, as claimed. A B-basis change has constant nonzero determinant,
so the whole factor h(P,Q)^f remains in det C'_E.

At any source prime g above h, the retained source DVR is unramified over
A_(h). Thus ord_g h(P,Q)=1. Localize the free presentation at B_(g). Its Smith
length is exactly ord_g det C_E(P,Q)=f, proving (NC5). Such a g exists:
h(P,Q) is nonconstant by algebraic independence, and the original polynomial
ring has no nonconstant units. Therefore N_E is genuinely nonzero.

All source components over h are retained in this calculation. A repeated
branch index at the missing FIRST-factor point does not change the index-one
property of the retained SECOND-factor source DVR.

## 5. Exact scope of the failed annihilator

The false implication is

    I tensor_S B=B
       => det(I tensor_A B -> S tensor_A B) is a unit.

Its failure is the NONZERO N_E on the complementary factor just computed.
No argument that H^2(B)=0 or Pic(B)=0 removes that module. In particular,
a free B-module can have a nonzero torsion quotient with nonunit determinant.

The complementary algebra need not be a product of copies of B, etale over
B, or a polynomial plane. Do not use those properties. If mu=1, its rank is
zero and (NC3) would contradict (NC5); this recovers only the degree-one
missing-branch exclusion. It does not establish mu=1 in general.

Passing instead to B tensor_A B deletes first-factor missing points, so the
corresponding missing module becomes zero. That is a DIFFERENT open
correspondence, not a proof that N_E was zero in the normalized one. This
also distinguishes this packet from C0's off-diagonal open-source cohomology.

## 6. Polynomial non-Keller control: all source trivializations are literal

For F_2=(x,y+xy^2), put u=x, v=y+xy^2, z=xy. Its actual finite normalizer is

    S=C[u,v,z]/(z^2+z-uv), E=(u,z+1), I=(u,z+1).

It has A-basis g=(1,z), while q=(u,z+1) is an A-basis of I. The latter is
S-stable: z*u=u(z+1)-u and z(z+1)=uv. It generates the ideal, so

    q=g [[u,1],[0,1]], det=u.

On the original plane, IB=(x,1+xy)=B, with (1+xy)-yx=1, yet the pulled-back
determinant is x, not a unit. The missing module is B/(x), since S/I=C[v].
This is an actual polynomial-plane finite-normalizer/open-source control.
It already refutes the base-change confusion globally.

Its Jacobian is 1+2xy, not constant. The trace-dual frame has this denominator,
so the global polynomial projector premise of Section 3 cannot be applied
across the retained critical curve. After inverting 1+2xy the first-factor
quadratic splits into (z'-xy)(z'+xy+1); the missing module is on the second
factor. This is a compatibility check, not a polynomial Keller counterexample.

## 7. Literal localized exact-Jacobian-one control

Use source coordinates x,y and

    U=(1-x)/x^2, V=x^3 y/(x-2),
    B_*=C[x,x^-1,(x-2)^-1,y].

Directly U_x=(x-2)/x^3 and V_y=x^3/(x-2), so J=1. With t=1/x,

    B_*=C[t,t^-1,(2t-1)^-1,V], U=t^2-t,
    S=C[t,V], I=tS.

The source deletes t=0 and t=1/2; t=1 is retained. The ideal I is a unit
ideal on B_*, while its inclusion matrix in the bases (1,t) and (t,t^2) is

    [[0,U],[1,1]], determinant -U.

The determinant is not a unit because U=t(t-1) and t=1 remains in the source.
The normalized base change is exactly

    C=B_*[t']/((t'-t)(t'+t-1)).

The factors are comaximal because 2t-1 is a unit. The diagonal projector is

    e=(t'+t-1)/(2t-1).

The missing quotient t'=0 is zero on the diagonal (where t is a unit), but
on the complementary factor t'=1-t it is

    N_E=B_*/(1-t),

which is nonzero. This explicitly verifies the determinant transfer on an
exact-J=1 source; the hypothesis it lacks is the WHOLE polynomial plane.
All inverse generators are named. No nonconstant-unit or source-H1 property
of B_* is imported into B=C[x,y].

Automorphisms have no E and give no such module. P=x+x^2y alone has no
supplied Keller mate and cannot enter the two-coordinate theorem.

## 8. Finite Luna obligations and terminal boundary

NC-L1 check finite-freeness INCLUDING codimension two, both base rings, and
all source identifications; do not infer rank-mu triviality from rank-one
source triviality.
NC-L2 verify the polynomial trace-dual projector in S tensor_A B, its generic
identity and torsion-free descent.
NC-L3 check eN_E=0, the compatible free block decomposition and the determinant.
NC-L4 verify length f at every source divisor, not e*f, and preserve the
distinction between normalized and open-source fiber products.
NC-L5 independently replay both matrices, the exact J=1 calculation, the
localized factorization and the nonzero complementary quotient.
NC-L6 reject the mutation which replaces S tensor_A B by B tensor_A B before
measuring the first-factor missing ideal.

The next positive implication would have to prohibit this particular
complementary finite module on a whole polynomial Keller source, or produce
the independently required restricted primitive by another operation.
Source triviality, finite free frames, the diagonal projector and Pic(B)=0
do not establish that implication. No red A0 parent is removed here.

Classical trace-pairing terminology is Stacks 0BVH; the separability tensor
identity is proved by embeddings in Section 3. The finite source-frame
hypotheses are proved in repaired A0-13 and reviewed A0-05/09/10. This note
imports no intersection-complex, global monodromy or E theorem.

No CAS, repository gate, Lean or independent review was executed by this
author. Controls are written exact proofs. The earlier attachment was not
previously pushed; this contents-API commit is its scoped remote integration.
