# h_N=19: three twig data and a nodal source-line residual

Status: AUTHOR-PROOF; independent review required. No exclusion of h=19 is claimed. Owner: row8c_h19_first_survivor_low.

The exact carrier is the original plane C[f,u] in reviewed NQ/TD, without the E2 degree identity. The consumer is the first residual h_N=19 after the source-line floor. The new information is the full simultaneous N/E3 support and the classification of the entire retained source line. This packet also retires a precise weaker route: those support bounds plus any finite Jacobian jet cannot force line injectivity. It does not retire using full polynomiality and the exact Jacobian.

## Proposition H19

A noninvertible realization at h_N=19 has precisely one of the following twig triples m (where z=2m,z'=3m):

    (0,4,0), (1,2,1), (2,0,2).

All have (p3,q3)=(10,15), and the complete allowed monomial supports are

    P: f^i u^j with i,j>=0 and i>=5j-10;
    Q: f^i u^j with i,j>=0 and i>=5j-15.

The coefficients of u² in P and u³ in Q are nonzero constants at f=0; their N-initial forms are respectively a u² and b u³. No other N-initial monomials are possible. The E3-initial supports are respectively f^(5j-10)u^j (j>=2) and f^(5j-15)u^j (j>=3). These describe allowed supports, not arbitrary realizable coefficients.

Up to affine change of u on the line and an affine target automorphism, its restriction is

    u |-> (u²,u³+eta*u), eta!=0.

Consequently the line image is an immersed nodal cubic, and the line restriction has exactly one unordered pair of distinct points with common image.

### Proof

NQ/TD gives h=3+7m1+4m2+m3 and p3=2+4m1+2m2, q3=3p3/2. Thus every arithmetic candidate is

    (0,0,16),(0,1,12),(0,2,8),(0,3,4),(0,4,0),
    (1,0,9),(1,1,5),(1,2,1),(2,0,2).

Their p3 values in this order are 2,4,6,8,10,6,8,10,10. If p3<10, E3 monomiality forces deg P(0,u)<=1. The source-line floor proof then makes F an automorphism (the constant restriction case uses the Keller identity). This leaves exactly the displayed three triples. No E2 valuation was used.

For P the two support inequalities are 4i-19j>=-38 and i-5j>=-10. For 0<=j<=2 both follow from i>=0 except for the stated E3 bound, and for j>=2 the E3 bound implies the N bound because 4(5j-10)-19j=j-40>=-38. Hence the support is exactly the stated region. Equality in the N bound requires j<=2 by subtracting four times E3, and 4i=19j-38 then leaves only (i,j)=(0,2). Since the N pole is exactly 38, its coefficient is nonzero. The Q argument is identical with (38,10,2) replaced by (57,15,3). Equality in E3 gives the displayed infinite rays. In particular every coefficient of f^k for 0<=k<=4 has u-degree at most two in P and at most three in Q.

The line restriction therefore has degrees exactly (2,3). Complete the square in P(0,u), rescale, and subtract a multiple of P and a constant from Q to obtain (u²,u³+eta*u). These are invertible affine operations on the target and line. If eta=0 both derivatives vanish at u=0, contradicting the nonzero Jacobian of F there. Thus eta!=0. Equality of first coordinates at distinct parameters forces parameters u,-u with u!=0; equality of second coordinates is u²=-eta. This gives exactly one unordered collision pair. Their tangent vectors (2u,-2eta) and (-2u,-2eta) are independent, proving the node assertion. QED.

## Exact formal control: no finite-jet obstruction from these supports

In C[[f]][u], choose the unique series c with

    c(0)=-2/3, c(f)²=4/9+4f/3,

and set

    P=u²+c(f), Q=u³+(3/2)c(f)u.

Direct differentiation gives

    J(P,Q)=c'(3u²+(3/2)c)-2u*(3/2)c'*u=(3/2)c*c'=1.

Both supports satisfy H19, have N poles (38,57) and E3 poles (10,15). Their line restriction is (u²-2/3,u³-u), which identifies u=1 and u=-1 and is everywhere immersed. This is an exact formal control; it is not in C[f,u], has no admitted twig compactification, and is not a Keller counterexample.

For every K>=0, truncate c through f^(K+1). The resulting polynomial pair obeys the same full support bounds, has the same nodal restriction and exact N/E3 poles, and has J=1 modulo f^(K+1). This follows since the omitted series is divisible by f^(K+2), so its derivative is divisible by f^(K+1). These polynomial controls realize every finite order of the joint Jacobian condition simultaneously with the complete support regions. None is asserted to have globally constant Jacobian. Thus a contradiction using only these support regions, the line restriction, and finitely many f-adic Jacobian equations is impossible. The formal solution itself covers all jets consistently.

The scalar twig recurrence is compatible with each of the three triples but does not construct their geometry. No formal or truncated control is claimed to satisfy the full NQ/TD geometric contract, regularity along M, or E1 anchor. An actual-source argument using those remaining conditions is still available.

## Provenance, controls, and next blocker

Dependencies: NQ proof and scoped Opus reconstruction at research/coord-20260922/bb3-r8c-keller-leading-forms/{proof.md,review-opus/review.md}; TD proof and scoped Opus review at research/coord-20260922/bl1-r8c-b1-valuative-adjacency/{proof.md,review-opus/review.md}; source-line floor at research/autonomous-20260923/row8c-line-injectivity-floor-low/proof.md (coordinator reports fresh Luna pass). The packet freezes their hashes. Its own proof needs a fresh independent reviewer.

The graded C x C* control lacks the complete source line and nonnegative u exponents. Morrow has zero Jacobian. The three-dimensional control in docs/control-normalization.md lacks the surface twig arithmetic; the source-line theorem is specifically dimension two. None is ruled out by an illicit dimension-free step here.

The first useful remaining checkpoint is a global polynomial-mate obstruction for the H19 support region that also retains the actual E1/M conditions. Increasing the finite f-adic jet order alone cannot supply it. A surviving immersed nodal line cannot be treated as an embedded line by Gwozdziewicz. Escalation to Astra Max is appropriate for a new global mechanism; this Low attempt does not exclude h=19.
