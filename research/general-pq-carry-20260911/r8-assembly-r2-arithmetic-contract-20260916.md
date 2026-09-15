# R8-7: the exact starting-triple arithmetic contract

Hypotheses: the actual standard native pair and starting corner of S2 in r8-assembly-r2-starting-corner-20260916.md; scalar extension to an algebraic closure for root notation. The lower and upper endpoints of the native common factor R are A0'=(r,s) and A0=(u,v), its primitive normal is (rho,-q), and W=rho*r-q*s>0. Let E be normalized by [E,R]=R and put en(E)=(f1,f2). All results below are **AUTHOR PROOF**, independent review pending. These are the nine assertions used from GGV Proposition 6.4; this note does not relabel Theorem 7.11 or the later successor-power theorem 7.6 as proved.

## Theorem A1: native face and eigenform arithmetic

There are integers L>=1 and delta>=1, and polynomials p,f, such that

    R=x^r*y^s*p(w),       E=x*y*f(w),       w=x^q*y^rho,
    p(0)!=0, deg p=L,     f(0)!=0, deg f=delta.

One has

    0<=s<r<u<v,
    (u,v)=(r,s)+L*(q,rho),
    (f1,f2)=(1+q*delta,1+rho*delta),
    2<=f1<u,       (f1,f2)=eta*(u,v),
    eta=(rho-q)/W in (0,1),       u*f2=v*f1,
    gcd(u,v)>1,       rho<=u,
    delta=gcd(f1-1,f2-1).

In particular the normal is recovered exactly as

    (rho,-q)=((f2-1)/delta,(1-f1)/delta).

Proof. S2 gives the endpoint inequalities, common factor, positive W, polynomial E and positive proportionality. Primitive lattice differences on the face are multiples of (q,rho), which gives the first factorization. Every nonnegative integral solution of rho*i-q*j=rho-q is (1+q*k,1+rho*k), k>=0, giving the second. The low endpoint of E is (1,1), and E is nonmonomial by S2, so f(0)!=0 and delta>=1.

Since r>=s+1,

    W=rho*(r-s)+(rho-q)*s>=rho>rho-q.

Thus 0<eta<1, while f1>=1+q>=2. Hence f1<u. If gcd(u,v)=1, integrality of eta*u and eta*v would make eta an integer, impossible.

For the remaining bound rho<=u, note that the native vectors f1*(r,s) and (u,u) have the same weight, because f1*W=u*(rho-q). Hence

    f1*(r,s)=(u,u)-t*(q,rho)

for an integer t. Taking diagonal differences gives f1*(r-s)=t*(rho-q)>0, so t>=1. Taking y coordinates gives 0<=f1*s=u-t*rho, hence rho<=u. The formulas for delta and the normal follow from gcd(q,rho)=1. QED.

## Theorem A2: exact all-strata coefficient system and multiplicities

Direct differentiation of A1's definitions gives the polynomial identity

    (s-r)*f*p+(rho-q)*w*f*p'-W*w*f'*p=p.              (A)

In particular f(0)=1/(s-r). Write

    p(w)=c*product_i(w-lambda_i)^e_i,

where c!=0, the lambda_i are distinct and nonzero, e_i positive integers and sum e_i=L. No restriction on the other coefficients of p is imposed. Every lambda_i is a root of f. If gamma=max_i(e_i), then

    gamma>W/(rho-q)=1/eta,       gamma<=L=(v-s)/rho.   (B)

If delta=1, then p has only one distinct root and gamma=L. A root with multiplicity gamma can be chosen in the shift obstruction T7, which gives

    A1=(r+q*(gamma-s)/rho,gamma)=(a'/rho,gamma),
    a'=W+q*gamma,
    rho-a'/gamma>1 OR gcd(a',gamma)>1.                (C)

Proof. Expand the two derivatives of x*y*f(x^q*y^rho) and of x^r*y^s*p(x^q*y^rho), cancel their common monomial, and obtain (A). Evaluation at zero yields f(0). The root assertions follow from E2 applied to the full binary polynomials z^s*p(z^rho) and z*f(z^rho). Their nonzero roots split into rho-element orbits. Within each orbit the multiplicity in R is exactly e_i. E2's large-multiplicity root is nonzero since r>s; it therefore gives (B). If delta=1, f has one nonzero root and all p-roots must be that root. Finally T7 proves (C), including actual existence of the ramified next corner to which the obstruction is applied. QED.

The GGV statements require only eta*gamma>=1; (B) supplies the strict version. The latter is derived from the full eigenform equation and not inferred from numerical examples.

## Proposition inventory

The following dependencies now have written proofs on this worker, at the exact scopes consumed by R2:

- GGV Proposition 2.1(2b) / Remark 3.1: native common powers (common-power note, Lemma 2).
- Theorem 2.6: homogeneous eigenform and endpoint alternatives (eigenform note, E1), including a pole proof of its polynomial-quotient step.
- Proposition 2.11(5), needed homogeneous-centralizer exclusion: T1.
- Proposition 5.13's ramified inequality: T2, with both endpoint strata.
- Proposition 5.14's gcd obstruction: T3. Its unused additional upper bound is not claimed as part of that partial replacement.
- Proposition 5.16's multiplicity bound: E2 and A2.
- Propositions 5.17--5.19's needed same-lattice translation/next-corner obstruction: T4--T7. No general successor-chain divisibility theorem is claimed.
- Proposition 5.20's translation standardization for the actual chart hypotheses: E3.
- Proposition 6.1's nine native-standard-pair outputs: S1--S2.
- Proposition 6.4's nine starting-triple outputs: A1--A2, with item (8) supplied by T7.

These are replacements of the USED implications, not claims to have formalized every source proposition in its maximal stated generality.

## Remaining imported filters and finite tables

GGV 4.7/5.21 (existence of the B-attaining prepared representative), 6.5/6.7/6.9, 7.6, 7.8/7.9 and 7.11 are not proved in this package. The retained H6 numerical envelope uses some of these as QUOTED-CHECKED literature inputs. They are optional for defining the larger raw marked atlas but cannot simply be deleted from an existing narrower theorem's hypotheses.

In particular the d=4 triple-root classification still uses 7.11, and the reviewed (alpha,beta)=(3,5) exclusions at d=4,5 use the transformed-chart argument involving 6.9. Our checker verifies their face and chart identities, not an all-degree extension of those finite classifications.

An exact enumeration of A1--A2 at u+v<=20, using the ramified obstruction but no stronger filters, leaves the five tuples

    (u,v; rho,q; r,s; f1,f2; L,gamma)
    (4,12; 4,1; 1,0; 3,9; 3,2),
    (4,12; 4,1; 1,0; 3,9; 3,3),
    (6,10; 2,1; 1,0; 3,5; 5,4),
    (6,12; 3,1; 2,0; 2,4; 4,4),
    (8,12; 2,1; 2,0; 2,3; 6,6).

This is an important negative control: the new arithmetic assertions alone do NOT imply 7.11. The enumeration imposes the displayed necessary integer tests, not the full coefficient equation (A), and none of these tuples is asserted realizable by an actual Keller pair. Promoting this sieve to the sole exceptional triple root would be an unsupported inference.
