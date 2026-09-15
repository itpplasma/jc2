# R8-7: the ramified corner obstruction, proved from the bracket

Hypotheses: characteristic zero; l is a positive integer; L_l=K[x^(1/l),x^(-1/l),y]; P,Q in L_l have [P,Q]=kappa in K^*; m,n>1 are coprime. A marked upper endpoint is A=(a/l,b), a,b positive integers, a/l<b. At a direction (rho,-q), with 0<=q<rho and gcd(rho,q)=1, the two highest-y face endpoints are mA,nA, and W=rho*a/l-q*b>0. Both faces are nonmonomial. Scalars may be extended to an algebraic closure. Status: **AUTHOR PROOF**, independent review pending. All intermediate coordinate changes are retained as source markings. This note proves the corner obstruction used in GGV 6.4(8), not the later global successor-divisibility theorem 7.6.

The common-power and eigenform lemmas referred to below are the author proofs in r8-assembly-r2-common-power-20260916.md and r8-assembly-r2-eigenform-20260916.md. No GGV proposition is an unproved premise of this note.

## Lemma T1: no homogeneous centralizer at the eigenform weight

Let R have positive weight W and at least two distinct roots in its full binary polynomial p(z), including a possible root zero. Suppose [E,R]=R and v(E)=h=rho-q>0. Then there is no nonzero homogeneous H in L_l with v(H)=h and [H,R]=0.

Proof. Write R=x^(W/rho)p(z), E=x^(h/rho)f(z), and H=x^(h/rho)g(z). The two equations are

    h f p'-W f' p=rho p,
    h g p'-W g' p=0.

If N=deg p, E2 proves deg f=h*N/W and deg f>=2. Comparing the highest coefficient in the second equation gives deg g=h*N/W as well. Subtract a scalar multiple of H from E to cancel that leading coefficient. The new eigenform still satisfies the first equation, but has strictly smaller binary degree, contradicting the same E2 identity. QED.

This is the precise part of GGV Proposition 2.11(5) needed in the ramified obstruction.

## Lemma T2: a noncommuting corner forces l-a/b>1

Under the first paragraph's hypotheses, suppose the two faces do not commute. Then their bracket equals kappa and

    l-a/b>1.

Proof. Nonzero leading bracket implies (m+n)W=rho-q.

First suppose the lowest-y endpoints are parallel. Their weights mW,nW force those endpoints to be mA',nA'; coprimality makes A'=(a'/l,b') native, with b'>=0. If b'>0, both faces are divisible by y and so is their bracket, impossible. Hence b'=0. Positivity gives a'>=1. If l-a/b<=a', then

    v(1-a'/l,1)<=W/b,       v(a'/l,0)=W,

and therefore

    (m+n)W=rho-q<=W*(1+1/b)<=2W,

contradicting m+n>2. Thus l-a/b>a'>=1.

If the lowest endpoints are not parallel, the lowest term of their bracket is nonzero and constant. Their sum is (1,1), so, in one of the two orders, they are

    (k/l,0), (1-k/l,1),       k in Z.

The first weight is positive, hence k>=1. When the second endpoint belongs to Q, weight equality gives

    k=l-na-(q*l/rho)*(1-b*n).

Since W>0, a/b-q*l/rho>0. Multiplying by b*n-1>0 gives k<l-a/b. Interchanging m and n gives the other order. Hence l-a/b>1 in both cases. QED.

This proves exactly the obstruction from GGV Proposition 5.13 used here, including both low-endpoint strata.

## Lemma T3: a commuting multi-root corner forces gcd(a,b)>1

Under the first paragraph's hypotheses, suppose the faces commute and their common factor R has at least two distinct binary roots. Then gcd(a,b)>1.

Proof. The native common-power lemma gives faces lambda R^m, mu R^n with en(R)=A. Rescale the eigenform of the P-face by m so [E,R]=R. E2 gives binary degree at least two; thus en(E)!=(1,1). The endpoint theorem forces en(E) to be positively proportional to A. Put d=gcd(a,b) and write

    en(E)=v*(a/(d*l),b/d).

Native integrality and gcd(a/d,b/d)=1 imply v is a positive integer. If d divides v, R^(v/d) is a nonzero native homogeneous centralizer of weight rho-q, contradicting T1. Thus d does not divide v, and d>1. QED.

This supplies the part of GGV Proposition 5.14(4) needed in this note; the additional upper bound on v is not needed or claimed.

## Lemma T4: existence of the next corner from one marked vertex

Suppose, on a nonempty interval immediately to the right of t0 in the weight family (1,-t), the two unique winning vertices are mA,nA, with A=(a/l,b) above the diagonal and of positive weight at t0. Then a next supporting edge occurs at some rational

    t0<t1<a/(l*b)<1,

with the same upper endpoints mA,nA, positive weights in ratio m/n, and nonmonomial faces for both components.

Proof. Until the first breakpoint of either support, the weights are m*(a/l-t*b), n*(a/l-t*b). If no breakpoint occurred before a/(l*b), at that value the Jacobian weight bound would read 0>=1-a/(l*b)>0, impossible. Thus the first breakpoint exists earlier, and its face endpoints and positive weight ratio are as asserted. If its faces commute, the native common-power lemma forces both to be nonmonomial. If only one were nonmonomial and they did not commute, the other face would be a monomial with y-exponent either m*b or n*b, at least two. Its bracket with any element of L_l would be divisible by y, not kappa. This is impossible. QED.

The argument uses the full bracket bound, not an assumption that arbitrary Newton polygons have a next edge in the desired sector.

## Lemma T5: single-root continuation terminates in the same native ring

At a corner satisfying the first paragraph, if the common binary factor has only one root, that root is nonzero (a pure power of z would be a monomial face). Write it as c*(z-lambda)^b. Consecutive y coefficients are nonzero in characteristic zero. Their x exponents differ by q/rho, so native membership implies rho divides l. Consequently

    y -> y+lambda*x^(-q/rho)

is an automorphism of L_l, with Jacobian one and the recorded inverse. It replaces both current faces by monomials at the SAME endpoints mA,nA. Every previously lower-weight term remains lower at this direction, because the substitution is homogeneous. The two marked vertices therefore win on a right neighborhood, and T4 gives the next corner with the same A.

Repeat only when this next corner is again single-root. The slopes q/rho strictly increase. Every such single-root slope has rho dividing the FIXED l and 0<=q<rho. There are only finitely many of them (at most 1+sum_(rho|l)(rho-1)). Hence the process terminates at a noncommuting or multi-root corner, still with the same marked A and native l. No infinite-descent conjecture is used. QED.

## Theorem T6: universal native ramified obstruction

For every corner satisfying the first paragraph,

    l-a/b>1       OR       gcd(a,b)>1.                 (T)

Proof. If the faces do not commute, use T2. If they commute with multiple binary roots, use T3. In the remaining single-root case, apply the finite procedure T5; it preserves a,b,l and terminates in one of the preceding two cases. QED.

This is the regular-corner implication needed from GGV Proposition 5.19. It is not a criterion for realizing a corner by a Keller pair.

## Corollary T7: the multiplicity-shift obstruction at the native starting corner

Take the starting corner of S2, normal (rho,-q), lower endpoint (r,s), weight W=rho*r-q*s. E2 supplies a nonzero binary root of the common face R, of integer multiplicity gamma>W/(rho-q). Translate it to zero in L_rho. The lowest endpoint of the translated R is

    A1=((W+q*gamma)/rho,gamma)
       =(r+q*(gamma-s)/rho,gamma).

It is strictly above the diagonal, because W-(rho-q)*gamma<0. The transformed face is still nonmonomial: the native starting binary polynomial has at least two distinct roots, and translation does not change that fact. Its low endpoints therefore win just to the right of the current slope. T4 gives a regular corner with upper endpoint A1. Applying T6 with l=rho, a'=W+q*gamma and b'=gamma gives

    rho-a'/gamma>1       OR       gcd(a',gamma)>1.

This proves GGV Proposition 6.4(8) as used in the H6 arithmetic envelope. The same conclusion holds for any chosen root satisfying the strict multiplicity bound; the maximal nonzero root multiplicity is one such choice. The formula also shows directly that no zero-root or zero-coefficient stratum was discarded.

## Scope and controls

All native ramified root translations are invertible in the stated Laurent ring, not necessarily on the source affine plane. Their inverses are part of the marking. No conclusion about polynomial automorphy follows from Laurent automorphy alone. T2 retains both low-endpoint cases, and T3 explicitly separates the single-root stratum handled by T5. The zero-Jacobian composition controls do not satisfy kappa!=0; nonconstant-Jacobian controls do not satisfy the leading-bracket equalities used by T2 and T4.
