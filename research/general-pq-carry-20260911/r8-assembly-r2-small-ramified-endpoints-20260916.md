# R8-7 continuation: small ramified endpoints

Hypotheses: characteristic zero, with scalars extended to an algebraic closure when taking roots; an actual finite Laurent Keller pair in L_l=K[x^(1/l),x^(-1/l),y], with nonzero constant Jacobian and coprime exponents m,n>1. A selected corner has both nonmonomial leading faces, common upper endpoints mA,nA, positive weights mW,nW, and primitive normal (rho,-q), 0<=q<rho. This is exactly the scope of T1--T7 in r8-assembly-r2-ramified-obstruction-20260916.md. Status: **AUTHOR PROOF**, independent review pending. No GGV Section 7 theorem is assumed.

## Native spacing fact

For a homogeneous finite Laurent form in L_l, differences of y-exponents are multiples of rho/gcd(rho,l). Indeed its native exponents satisfy rho*(i1-i2)=l*q*(j1-j2); primitivity gcd(rho,q)=1 gives rho | l*(j1-j2). Hence a nonmonomial such form of y-degree b has

    rho/gcd(rho,l) <= b.                              (S)

When the corner is commuting with at least two distinct binary roots, write its native common factor R, en(R)=A=(a/l,b), and E with [E,R]=R. Let d=gcd(a,b). The endpoint and no-centralizer arguments in T1/T3 give

    en(E)=v*(a/(d*l),b/d),
    v a positive integer, d does not divide v.         (V)

In addition deg_y(E)>=2 by E2. These are necessary conditions on the actual corner, not a realizability test.

## Theorem U1: A=(3/2,2), l=4 is impossible

Suppose such a corner exists. Here a=6,b=2, and

    l-a/b=1,       gcd(a,b)=2.

T2 excludes a noncommuting corner. If the binary factor has one root, T5 reaches, in the SAME L_4 and with the SAME A, a corner that is either noncommuting or has at least two binary roots. The former remains impossible by T2. We may therefore apply (S)--(V) to a multi-root corner, without changing a,b,l.

Since d=2, (V) gives v odd. Its y-coordinate is v, and deg_y(E)>=2, so v>=3. The eigenform weight identity gives

    rho-q = v*(3*rho/4-q),
    q/rho = (3*v-4)/(4*v-4).

For odd v, gcd(3*v-4,4*v-4)=1. Thus rho=4*(v-1), q=3*v-4. The spacing bound (S) becomes v-1<=2, forcing

    v=3,       (rho,q)=(8,5),       W=2.

The common factor has y-degree two, and its native y-spacing is two. It is therefore

    R=x^(1/4)*(c0+c2*x^(5/4)*y^2),       c0*c2!=0.

Its binary polynomial has two distinct nonzero simple roots. Translate either root to zero, using y -> y+nu*x^(-5/8) in L_8. The low endpoint becomes

    A'=(7/8,1).

The translated face remains nonmonomial, since the other distinct root remains. This low endpoint is above the diagonal and has positive weight at the current direction. It wins on a right neighborhood, so T4 supplies a next corner with upper endpoint A' in L_8. But T6 at this corner requires

    8-7/1>1 OR gcd(7,1)>1,

and both alternatives are false. This is a contradiction. QED.

Every root choice was retained. In particular there is no generic-root assumption, no inference from a bounded residual prefix, and no use of the successor-power transport theorem GGV 7.6.
