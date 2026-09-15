# R8-7: a self-contained eigenform and multiplicity theorem

Hypotheses: characteristic zero; rho,sigma are integers, rho>0, h=rho+sigma>0; L_l=K[x^(1/l),x^(-1/l),y]; P,Q in L_l have [P,Q]=kappa in K^*, and a=v_(rho,sigma)(P)>0. The bracket is A_x B_y-A_y B_x. Roots may be taken over an algebraic closure. Status: **AUTHOR PROOF**, independent review pending. Base main 5d318ba7f4a2e9122596464bc1573449ae78a9a3. The conclusions below are proved under these hypotheses, with no appeal to the external eigenform divisibility lemma used in GGV Theorem 2.6. Selection of the actual starting corner remains a separate obligation.

This note uses Lemma 2 of r8-assembly-r2-common-power-20260916.md only for its elementary Euler calculation. Its arguments below also prove the same-weight centralizer fact needed here directly.

## Theorem E1: existence, native-ring membership, and endpoints

Put A=ell_(rho,sigma)(P). There exist B=ell_(rho,sigma)(G) for some G in K[P,Q], C=[B,A]!=0, and F in L_l such that

    [C,A]=0,       C F=B A,       [F,A]=A,       v(F)=h.

If P,Q are in K[x,y], then F is in K[x,y]. Each endpoint of A is either parallel to the corresponding endpoint of F, or the endpoint of F is (1,1). Neither endpoint of A is parallel to (1,1).

### Proof, step 1: producing a noncommuting initial form

For a fixed weight b, the vector space of homogeneous H of weight b satisfying [H,A]=0 has dimension at most one. Indeed Euler gives

    rho x [A,H]=a A H_y-b A_y H.

For two nonzero such H1,H2 the quotient H1/H2 has zero y-derivative and weight zero. It is therefore a rational function of x^(1/l) annihilated by (rho/l)x^(1/l) d/d(x^(1/l)), hence a scalar. This includes b=0.

P,Q are algebraically independent. Otherwise choose a nonzero polynomial relation of least total degree; bracketing it with P and with Q makes its two partial derivatives into lower-degree relations. Characteristic zero forces the relation to be constant, a contradiction.

For an integer t>=0 set M_t=span_K{P^i Q^j:0<=i,j<=t}. Thus dim M_t=(t+1)^2. There are constants L,U, depending only on the finite supports of P,Q, such that all monomial weights in every member of M_t lie in [Lt,Ut] intersect (1/l)Z. For example use the sums of the negative minima and of the positive maxima of the two supports. If every initial form of K[P,Q] commuted with A, each associated graded piece of M_t would have dimension at most one. Its dimension would then be at most l(U-L)t+1. This contradicts (t+1)^2 for large t. Consequently some H in K[P,Q] satisfies [ell(H),A]!=0.

### Proof, step 2: a double-bracket-zero initial form

D=[-,P] is locally nilpotent on K[P,Q], since it is -kappa partial_Q in the algebraically independent coordinates P,Q. Among the finite chain H,DH,D^2H,... choose the last index j for which [ell(D^j H),A]!=0. Put G=D^j H and B=ell(G). Then

    C=[B,A]=ell(DG)!=0,
    [C,A]=[ell(DG),A]=0.

The second equality follows from the choice of j; it also covers DG being the last nonzero element of the chain.

### Proof, step 3: the rational candidate has no poles

In the fraction field set F=B A/C. The quotient rule and [C,A]=0 give [F,A]=A. Weight additivity gives v(F)=h. We prove that F belongs to the native Laurent ring, rather than assuming the quotient is polynomial.

Temporarily extend K to its algebraic closure; membership descends because divisibility of the original numerator by its denominator is unchanged under a field extension. Write u=x^(1/l). At a potential irreducible pole pi(u,y) having positive y-degree, let ord_pi(A)=r>=0 and ord_pi(F)=-k<0. The rational Euler identity is

    rho x [F,A]=h F A_y-a F_y A.

Since pi does not divide pi_y in characteristic zero, the right side has valuation r-k-1, with nonzero leading factor (h*r+a*k) pi_y. Positivity of a,h and k rules out cancellation, including r=0. The left side has valuation r, since x is a unit and [F,A]=A. This is impossible.

There is also no pole at an irreducible polynomial depending on u alone except possibly u=0. To see this, homogeneity gives the scaling action u->s^rho u, y->s^(l*sigma)y, F->s^(l*h)F. A pole u=c!=0 would then have infinitely many distinct translates u=s^rho c, whereas a rational function has only finitely many irreducible denominator factors. The divisor u=0 is allowed in L_l. Thus F is in L_l.

For polynomial P,Q there is no ramification in B A/C, and the only additional possible pole is x=0. When sigma!=0 use

    sigma y [F,A]=a A F_x-h F A_x.

At an x-pole of order k, with r=ord_x(A)>=0, its right side has valuation r-k-1 and nonzero leading factor -(a*k+h*r), contradicting its left-side valuation r. When sigma=0, homogeneity forces F=x*f(y), which cannot have an x-pole. Hence F is polynomial.

### Proof, step 4: endpoints

For homogeneous finite Laurent forms, the lowest-y term of a bracket comes from the two lowest-y terms unless their exponent determinant vanishes; the same holds for the highest-y terms. If the determinant is nonzero, equality [F,A]=A forces the corresponding endpoint of F to be (1,1). Otherwise the endpoint vectors are parallel. If an endpoint of A were parallel to (1,1), this alternative and v(F)=h would force the endpoint of F to be exactly (1,1); but the extreme bracket coefficient would then vanish, contradicting the nonzero extreme coefficient of A. QED.

These arguments replace GGV Lemma 2.2 and the portion of Theorem 2.6 used here, including its imported polynomial-quotient assertion. The elementary finite-support endpoint argument is supplied, not quoted.

## Theorem E2: exact binary equation and all root strata

Write z=x^(-sigma/rho)y and, after a common ramification extension,

    A=x^(a/rho) p(z),       F=x^(h/rho) f(z).

Then direct differentiation gives

    h f p' - a f' p = rho p.                         (E)

Every root of p is a root of f. Every root of f is simple. If xi is any root of f, put r_xi=ord_xi(p), allowing r_xi=0. Then

    (h*r_xi-a) f'(xi)=rho.                            (E-root)

In particular h*r_xi!=a. These assertions include xi=0 and roots of f that are not roots of p.

Proof. At a root of p not shared by f, the first term in (E) has order ord(p)-1 with nonzero leading coefficient, impossible. If a root of f had order s>1, both terms on the left of (E) would have order at least ord(p)+s-1>ord(p), also impossible. With s=1, comparing the first nonzero coefficient yields (E-root). QED.

If p has at least two distinct roots, N=deg p and M=deg f satisfy

    M>=2,       h*N=a*M.

Indeed every p-root occurs among the f-roots, and the coefficient of degree N+M-1 in (E) must vanish. Since all M roots of f are simple, sum_xi r_xi=N. None equals a/h by (E-root). Therefore at least one has r_xi>a/h (and at least one has r_xi<a/h).

Suppose additionally that the lowest-y endpoint of A is (u0,v0) with u0>v0. Then

    a/h-v0 = rho*(u0-v0)/h > 0.

The large-multiplicity root just obtained is consequently nonzero. It has multiplicity strictly greater than a/h, proving in particular the weak bound required by GGV Proposition 5.16. Applied to ell(P) of weight a=m*(rho*u+sigma*v), this is exactly the corner's claimed multiplicity lower bound, with no omitted zero root or repeated-root stratum.

## Theorem E3: translation standardization in the needed chart scope

Suppose P,Q in L_1 form an actual Keller pair, deg_x(P)=r>0, deg_x(Q)=s>0, r/s=m/n with coprime m,n>1, and the highest-y endpoint of the rightmost face of P is (r,N), N>r. If its lowest-y endpoint already has y-coordinate >r, no translation is needed. Otherwise there exists nu in the algebraic closure such that y->y+nu makes the lowest-y endpoints of BOTH rightmost faces lie strictly above the diagonal.

Proof. Here r+s>1, so the rightmost faces commute and are lambda R^m, mu R^n by the common-power lemma. Apply E1 at (rho,sigma)=(1,0), a=r, h=1. E1 excludes equality of the lowest endpoint with the diagonal. Thus in the nonstandard case the lowest endpoint is strictly to its right. If p has at least two roots, E2 supplies a nonzero root of multiplicity >r. If it has only one root, that root is nonzero and its multiplicity N>r, because a zero root alone would make the lowest endpoint equal to the already-above-diagonal highest endpoint. Translation puts the selected root at zero. Its multiplicity in Q is n/m times that in P, hence is >s. Both components are therefore standard at the rightmost face.

The translation preserves the highest-y rightmost endpoint, both total degrees, and every leading form in a direction with positive second component: new terms obtained by lowering y have strictly smaller such weight. In particular it preserves strict upper successors. Polynomial inputs stay polynomial. QED.

This proves the translation part of GGV Proposition 5.20 under exactly the (m,n)-pair endpoint/ratio conditions used by the repository; it does not assert that an arbitrary nonminimal counterexample can first be put in this chart without the separate front-end theorem.

## Boundary

E1--E3 are not the unique-II.b-corner selection theorem, the all-corner transition theorem, the terminal divisibility criterion of GGV 7.6, or the small-corner exclusion in 7.11. The source-free compositions and the full-shape non-Keller control satisfy some face identities and remain admissible controls. None is excluded without its full Jacobian and the hypotheses above.

Primary mathematical comparison: GGV arXiv:1401.1784v3, Lemma 2.2, Theorem 2.6, Proposition 5.16, and Proposition 5.20. The proof above is written out independently; no external statement is used as an unproved implication within E1--E3.
