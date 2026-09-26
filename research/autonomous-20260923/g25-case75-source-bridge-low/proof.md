# G25: compatible gamma root and Laurent-map scope

Author result, 23 September 2026. **AUTHOR-PROOF**, not independently reviewed.
Mode: REPAIR. Consumer: the case-75 source bridge; no numerical floor is promoted.

## Exact scope and sources

Start with an already standard complex polynomial Keller pair whose complete
chain has row F2 with (m,n)=(2,3), or F3 with (m,n)=(3,2), in
arXiv:1708.07936v1, §5. Its initial normalized corners are A0=(5,20),
A0'=(1,0). The table gives A1=(7/5,2) or (8/5,3), respectively.
Table completeness is an imported premise, not recomputed here.

Read primary scope: 1708.07936v1 Theorem 2.20 and its construction, §5 F2/F3;
1401.1784v3 Proposition 5.16, the starting-triple discussion before 6.4,
and the entrance to §8; 1406.0886v3 §5, printed pp.21–22, through (a1)–(b6).
PDF paths and SHA-256 values are in freeze.json. This note does not audit
the coefficient-elimination calculations following those systems.

## Proposition G: an admissible gamma root exists in the original frame

The starting triple is ((5,20),(1,0),(5,-1)). There is a nonzero root
lambda of the original (5,-1)-face polynomial whose normalized multiplicity
m_lambda/m equals 2 in F2 and 3 in F3. This root satisfies the multiplicity
bound used by 1401.1784v3 Proposition 5.16 and can be used in its
Proposition 5.18 cut. Exchanging the two outputs preserves this normalized
multiplicity. The assertion concerns existence of this compatible root,
not every root of the face polynomial.

Proof. The direction orthogonal to A0-A0'=(4,20) is (5,-1).
The F2/F3 next corner has denominator five. Theorem 2.20(7) could only
give A1=A0' at a type-II.a step; hence the first step is type II.b.
Part (8) gives l1=5. Monotonicity of l_i and part (13) therefore give
t=0: the first corner is the unique original-frame type-II.b corner and
A0' is its last lower corner. Thus this is precisely the starting triple
of 1401.1784v3 Definition 6.2, rather than a corner on a later carrier.

Write the face as x^m p(z), z=x^(1/5)y. The constant term of p is
nonzero because its lower endpoint is (m,0). Part (8) supplies a root
lambda with m dividing m_lambda and

    A1 = (1,0) + (m_lambda/m)(1/5,1).

Reading the second coordinate gives the two claimed gamma values.
Proposition 5.16's lower bound divided by m is

    (5*5-20)/(5-1) = 5/4.

Both 2 and 3 satisfy it. Since original exponents are integral, p is a
polynomial in z^5; its nonzero root has five distinct fifth-root-of-unity
translates. Thus the more-than-one-factor hypothesis also holds. The root
is nonzero, and the translated face and
corner in Theorem 2.20(8) are the cut of Proposition 5.18. The latter cut
does not require choosing a root of maximal multiplicity.

For output exchange, the common-power face theorem gives face(P)=a R^m,
face(Q)=b R^n. A root of R of multiplicity gamma consequently occurs
with multiplicities m gamma and n gamma. Normalizing by the exchanged
ratio component preserves gamma. In particular, an F3 pair can be
ordered by degrees (50,75) without changing gamma=3. QED.

Root-choice limitation: this proves compatibility with the published
starting-triple cut. The omitted case-75 reduction does not specify all
of its root choices or intermediate hypotheses. Consequently this note
does not prove that every extra choice that reduction might need can be
made using this root. That assertion cannot be inferred from the table.

## Proposition L: the printed Laurent maps are forward embeddings

Let B=C[x,y,y^-1] and define T_(a,b) by x -> x y^a, y -> y^-b,
where b>0. It is injective; its image has monomial exponent lattice

    (i,j) -> (i, ai-bj),   i>=0, j in Z.

Equivalently, its image consists of sums of monomials x^i y^k with
k congruent to ai modulo b. The map is not surjective when b>1:
y is absent. The exponent determinant is -b and the induced function
field inclusion has degree b (adjoining y, with y^b in the image).

Its ordinary Jacobian is -b y^(a-b-1), so the chain rule gives

    [T(P1),T(Q1)] = -b y^(a-b-1) T([P1,Q1]).

If [P1,Q1]=x^2, the result is -b x^2 y^(3a-b-1). Thus (a,b)=(3,2)
gives -2 x^2 y^6 and (2,3) gives -3 x^2 y^2, exactly the powers in
(a2)/(b2). Following by x -> x-G(y) gives the printed (x-G)^2.
This shear is an automorphism of B, even though T is not.

These statements follow directly from distinct exponent images, the
displayed congruence, and differentiation. They are exact identities for
arbitrary Laurent polynomials, not finite-search evidence.

For a polynomial input, T(P1) is always in B. Conversely, polynomial
descent would require, monomial by monomial, i>=0 and

    j=(ai-k)/b in Z_{≥0}.

The congruence and this inequality are additional descent requirements.
The correct forward implication uses no inverse and loses no pair:
if every transformed pair satisfying the acquired conditions is
contradictory, every original producer is contradictory. Hence the word
"automorphism" in the paper is wrong for these two maps but is not by
itself a refutation of a forward contradiction argument.

## First missing source implication

The precise unproved step remaining after Proposition G is:

    original standard F2/F3 Keller pair, with this admissible root
      -> polynomial P1,Q1 of degrees (10,15), [P1,Q1]=x^2,
         plus enough support/face data to yield all of (a1)-(a6)
         or all of (b1)-(b6) after the forward map and shear.

The paragraph immediately before (a1) in 1406.0886v3 §5 says its first
part is not proved, asserts gamma in {2,3}, then asserts this polynomial
pair by analogy with §8 of the earlier shape paper. The analogue in
1401.1784v3 §8 starts from B=16, A0=(4,12), and two explicitly prescribed
opposite faces, including R0=y(x^4 y-lambda0)^3 and
R1=x(x^2 y-lambda1). These are not the F2/F3 hypotheses. Its operations
cannot simply be imported as a theorem for (5,20).

The gamma part of this paragraph is repaired at the precise table-row
scope above. The polynomial/support part is still OPEN. Neither the
root multiplicity nor the exact bracket transformation proves absence of
negative exponents at an earlier intermediate step. No Laurent control
satisfying the full original Keller-source hypotheses is claimed here.

Surviving conditional suffix: once the polynomial/support producer is
proved, both displayed Laurent transformations are lawful forward maps;
the later algebraic exclusion can then be audited on its own hypotheses.
No inverse image is needed in that direction. No exclusion of G0=25,
no universal counterexample, and no JC2 conclusion follows here.

Next distinct action: construct the missing original-plane-to-polynomial
map and prove its full support bounds before any large coefficient solve.
Repeated checking of the index-2/3 maps cannot settle that producer.
