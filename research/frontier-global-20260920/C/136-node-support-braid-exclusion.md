# One actual node excludes a source-faithful braid action

21 September 2026. AUTHOR THEOREM, conditional on the T123 branch-separation
lemma currently under independent review. This minimizes dependencies of
the graph-dual source contradiction; it does not construct a root factorization.

## Exact input and conclusion

Let F:C2->C2 be a polynomial Keller map of generic degree mu>1. Let D be
its complete nonproper divisor, G=pi1(C2 minus D), and rho the actual
transitive action on its mu complement sheets. Suppose n>=4 and:

1. There is an epimorphism nu:G->B_n carrying every positive component
   meridian to a conjugate of a standard positive half twist.
2. The ACTUAL source action factors as rho=bar_rho composed with nu.
3. At one finite ordinary node of D, in actual common local paths, nu sends
   its two branch meridians to a simultaneously conjugate pair of standard
   disjoint half twists, e.g. (sigma_1,sigma_3).

These hypotheses are incompatible. In particular, a literal marked root
isomorphism G~=B_n plus one such node suffices. A root epimorphism alone
does not supply hypothesis 2.

No full peripheral-centralizer theorem, equality of retained sets under
arbitrary conjugators, local cusp Euler calculation, or block Euler descent
is assumed.

## Actual-source separation at the node

Use the finite normalization Y over C2 containing the actual plane X=C2
as an open etale source, with the full omitted divisor M. The actual SNC
completion has rational-homology-sphere boundary (indeed the plane end).
The T123 higher-singularities/01 lemma supplies: at any missing finite
point of Y there is exactly one missing analytic branch; all other target
branch-normal subgroups act trivially on its local sheet orbit.

Let u,v be the two actual meridians at the ordinary target node. On a
retained local orbit both fix its single sheet. On a missing local orbit,
at most one of the two branch-normal subgroups acts nontrivially. Hence

    Supp(rho(u)) intersect Supp(rho(v)) = empty.             (1)

This is a statement about the literal source action in a common local
frame. It is not inferred merely from commuting permutations, since
commuting permutations can have overlapping support.

## Transport requires only the marked group action

By hypotheses 2 and 3, (1) gives disjoint moved supports for
bar_rho(sigma_1),bar_rho(sigma_3), after one simultaneous conjugation.
Every pair of standard disjoint half twists is simultaneously conjugate
to that pair in B_n. Conjugation transports moved supports without any
retained-label choice. Therefore

    Supp(bar_rho(sigma_i)) intersect Supp(bar_rho(sigma_j)) = empty
    whenever |i-j|>=2.                                    (2)

For x in Omega let t(x) count standard generators moving x. Equation (2)
says their indices form a clique in the path graph on 1,...,n-1.
Consequently t(x)<=2. Since the B_n action is transitive and mu>1, no
sheet is fixed by all generators, so t(x)>=1. The support weight is zero:

    W=sum_x (t(x)-1)(t(x)-2)/2 = 0.                         (3)

## C4 forces the contradictory pure-braid transitivity

Let H=rho^(-1)(Stab(x)) inside G and let
H_B=bar_rho^(-1)(Stab(x)) inside B_n. Surjectivity of nu and the actual
factorization imply nu(H)=H_B. The plane-source C4 theorem normally
generates H by its actual retained meridian lifts. Their images normally
generate H_B, and hypothesis 1 makes them ambient conjugates of positive
half twists. Thus C/22--23's strand-image obstruction applies to H_B;
bar_rho(P_n) is transitive.

The independently reviewed finite braid-support theorem C/60--61 states
that such a nontrivial transitive B_n action with transitive P_n image
has W>=2. This contradicts (3). Equivalently its zero-weight block theorem
already contradicts pure-braid transitivity. This proves the conclusion.

## Consumers and limits

An ordinary graph dual of degree n>=4 has an actual node, and its reviewed
literal root isomorphism sends the two node branches to disjoint half
twists. A first-E6 graph dual of degree n>=5 with only ordinary remaining
singularities has binom(n-2,2)-1>=2 nodes. Once its actual root isomorphism
is supplied, this theorem gives a shorter source contradiction than the
peripheral/Euler route. It does not repair a missing root isomorphism.

For reducible mixed-braid quotients, hypothesis 2 is still the unresolved
source-factorization problem; it cannot be dropped. For other singular
curves an appropriate node/root pair may be absent. The theorem therefore
does not close universal source-labelled incompatibility or JC2.

Dependencies: actual finite-normalization/plane-end interface C/03;
T123/higher-singularities/01 sections 1--3 (AUTHOR, review pending);
reviewed plane C4; C/22--23 strand obstruction; C/60--61 support theorem.
The classical disjoint-arc simultaneous conjugacy concerns disk-supported
standard half twists, not arbitrary commuting elements of a braid group.
