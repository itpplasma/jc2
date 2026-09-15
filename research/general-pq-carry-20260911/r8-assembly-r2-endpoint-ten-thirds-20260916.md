# R8-7 continuation: exclusion of the endpoint (10/3,4)

Hypotheses: an actual finite Laurent Keller pair in L_3=K[x^(1/3),x^(-1/3),y], characteristic zero, nonzero constant Jacobian, coprime m,n>1, and a selected corner with nonmonomial leading faces of positive weights mW,nW and upper endpoints mA,nA, where A=(10/3,4). Primitive normal (rho,-q) satisfies 0<=q<rho. Scalars may be extended to an algebraic closure. Status: **AUTHOR PROOF**, independent review pending. Inputs are E1/E2 and T1--T6 from the preceding R8 notes, and the proved native spacing fact (S) in r8-assembly-r2-small-ramified-endpoints-20260916.md. No GGV Section 7 theorem is assumed.

## Theorem U2

There is no such corner.

Proof. Here l=3,a=10,b=4 and

    l-a/b=1/2<=1,       gcd(a,b)=2.

A noncommuting corner is impossible by T2. If the binary common factor has one root, T5 terminates in the same L_3 with the same A at a multi-root or noncommuting corner; again the latter is impossible. We therefore have a multi-root factor R and an eigenform E satisfying [E,R]=R.

The endpoint and no-centralizer statements give

    en(E)=v*(5/3,2),       v a positive odd integer.

Its weight is rho-q, so

    q/rho=(5*v-3)/(6*v-3),
    gcd(5*v-3,6*v-3)=gcd(v,3).

If 3 divides v, the primitive normal has rho=2*v-1, which is coprime to 3. Its native y-spacing is 2*v-1>=5, contradicting deg_y(R)=4. If 3 does not divide v, the primitive normal has rho=3*(2*v-1), and its native y-spacing is 2*v-1. The bound 2*v-1<=4, with v positive odd, forces v=1. Thus in all cases

    v=1,       (rho,q)=(3,2),       W=2.

Put z=x^(2/3)*y. Native homogeneity and the two upper endpoints give

    R=x^(2/3)*p(z), deg p=4,
    E=x^(1/3)*f(z), deg f=2.

Their complete eigenform equation, derived in E2, is

    f*p'-2*f'*p=3*p.                                  (1)

Every p-root is an f-root; both f-roots are simple. Since p has at least two distinct roots, both f-roots occur in p. Their multiplicities sum to four. The root identity

    (e-2)*f'(lambda)=3

excludes e=2. The multiplicities are therefore exactly 1 and 3, in either order.

Choose the root of multiplicity three. If it is nonzero, translate it to zero by y -> y+lambda*x^(-2/3), which stays in L_3. If it is ALREADY zero, make no change. In both cases the lowest-y endpoint of the same nonmonomial face is

    A'=(8/3,3),

because (W+q*3)/rho=8/3. The face still has its other distinct root, so is nonmonomial. This low endpoint is above the diagonal and wins just to the right of the current normal. T4 supplies the next corner with upper endpoint A' in L_3. At that corner T6 requires

    3-8/3>1 OR gcd(8,3)>1,

and both alternatives are false. Contradiction. QED.

The zero-root case in the last paragraph is load-bearing: a large multiplicity need not occur at a nonzero root of this later II.a-type face. The proof retains it by using the already exposed low endpoint instead of assuming a nontrivial translation. The two assignments of multiplicities 1 and 3 to the two roots are both included.
