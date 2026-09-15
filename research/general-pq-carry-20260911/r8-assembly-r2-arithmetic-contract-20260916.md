# R8-7: the exact starting-triple arithmetic contract

Hypotheses: the actual standard native pair and starting corner of S2 in r8-assembly-r2-starting-corner-20260916.md; scalar extension to an algebraic closure for root notation. The lower and upper endpoints of the native common factor R are A0'=(r,s) and A0=(u,v), its primitive normal is (rho,-q), and W=rho*r-q*s>0. Let E be normalized by [E,R]=R and put en(E)=(f1,f2). All results below are **AUTHOR PROOF**, independent review pending. These are the nine assertions used from GGV Proposition 6.4. The small-corner implication of GGV 7.11 is now proved in the continuation r8-assembly-r2-small-corner-theorem-20260916.md; the later global successor-power theorem 7.6 is not claimed.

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

The following dependencies have written proofs on this worker, at the exact scopes consumed by R2:

- GGV Proposition 2.1(2b) / Remark 3.1: native common powers (common-power note, Lemma 2).
- Theorem 2.6: homogeneous eigenform and endpoint alternatives (eigenform note, E1), including a pole proof of its polynomial-quotient step.
- Proposition 2.11(5), needed homogeneous-centralizer exclusion: T1.
- Proposition 5.13's ramified inequality: T2, with both endpoint strata.
- Proposition 5.14's gcd obstruction: T3. Its unused additional upper bound is not claimed as part of that partial replacement; the small-corner continuation derives its needed finite normals directly from native spacing instead.
- Proposition 5.16's multiplicity bound: E2 and A2.
- Propositions 5.17--5.19's needed same-lattice translation/next-corner obstruction: T4--T7. No general successor-chain divisibility theorem is claimed.
- Proposition 5.20's translation standardization for the actual chart hypotheses: E3.
- Proposition 6.1's nine native-standard-pair outputs: S1--S2.
- Proposition 6.4's nine starting-triple outputs: A1--A2, with item (8) supplied by T7.
- Theorem 7.11 at the standard POLYNOMIAL pair scope consumed by the front end: V2 in r8-assembly-r2-small-corner-theorem-20260916.md, using the two new ramified endpoint exclusions and the explicit symplectic reflection. No GGV Section 7 result is a premise of V2.

These are replacements of the USED implications, not claims to have formalized every source proposition in its maximal stated generality. All are AUTHOR PROOF until independent review.

## The necessary five-row sieve and its now-proved continuation

An exact enumeration of A1--A2 at u+v<=20, using the ramified obstruction but no stronger filters, leaves the five tuples

    (u,v; rho,q; r,s; f1,f2; L,gamma)
    (4,12; 4,1; 1,0; 3,9; 3,2),
    (4,12; 4,1; 1,0; 3,9; 3,3),
    (6,10; 2,1; 1,0; 3,5; 5,4),
    (6,12; 3,1; 2,0; 2,4; 4,4),
    (8,12; 2,1; 2,0; 2,3; 6,6).

The original checkpoint correctly recorded that this sieve ALONE does not imply 7.11. The continuation supplies the missing arguments:

- (6,10) and (8,12): the symplectic reflection gives a standard native pair with new starting-coordinate sum <=8 or <=12, impossible by the same necessary sieve.
- (6,12): its multiplicity shift reaches (10/3,4) in L_3, excluded by U2; that proof retains the later triple root already at zero.
- (4,12), gamma=2: its shift reaches (3/2,2) in L_4, excluded by U1.

Only (4,12), gamma=3 survives, giving the triple-root common factor. The bounded enumeration is exact and its exhaustive loop bounds are written in the V2 note; no all-degree statement is extrapolated from this finite check.

## Remaining imports outside the replaced R2 implications

GGV 4.7/5.21 (existence of the B-attaining prepared representative) remain front-end inputs. Stronger optional envelope filters and the general successor-power theorem 7.6 are not proved here. The broader reviewed (alpha,beta)=(3,5) exclusions at d=4,5 still retain their specific transformed-chart hypotheses; the V1 reflection does not purport to reprove every assertion of GGV 6.9. The H6 chart and the general H9/H10 interface need no claim that every corner is one of those small table instances.
