# R8-7: self-contained small-corner theorem at the polynomial standard-pair scope

Hypotheses: P,Q are an actual standard POLYNOMIAL Keller pair over a characteristic-zero field, with nonzero constant Jacobian, positive x-degree ratio m/n, and coprime m,n>1. Standardness means the lowest-y endpoint of the rightmost face lies above the diagonal. Let (u,v),(r,s),(rho,-q),W,E and gamma be the actual starting-corner data of S2 and A1--A2, with gamma the maximal nonzero binary root multiplicity of the common face factor. Scalars may be extended to an algebraic closure. Status: **AUTHOR PROOF**, independent review pending. All universal premises below have proofs in the preceding R8 notes. In particular GGV 6.5, 6.7, 6.9, 7.6, 7.8, 7.9 and 7.11 are NOT imported in this proof.

This is the scope of the 7.11 implication consumed by the repository's polynomial counterexample front end. It does not assert the same conclusion for arbitrary fractional-lattice pairs or for polynomial data satisfying only selected Jacobian rows.

## Lemma V1: the (2,-1) chart reflection and a small-height contradiction

Suppose the actual polynomial starting corner has normal (2,-1). Define the substitution

    Phi(x)=x^2*y,       Phi(y)=x^-1.

Its Jacobian is one. Because the original pair is polynomial, its image belongs to L_1=K[x,x^-1,y]; original nonnegative x-exponents become nonnegative y-exponents. The exponent map is

    (i,j) -> (2i-j,i).

Consequently the two rightmost degrees after substitution are mW,nW, W=2u-v>0, and their highest-y endpoints are m(W,u),n(W,u). Their ratio is still m/n, and W<u because u<v. E3 therefore standardizes this actual native pair by a y-translation without changing those highest-y endpoints or positive x-degrees.

Apply S2 and A1--A2 to the resulting standard L_1 pair. Its new starting endpoint (u',v') satisfies

    u'+v' <= W+u = 3u-v.                              (V1)

This follows from S2's coordinate-sum bound along the right Newton boundary. No assertion that Phi preserves polynomiality in x is made; L_1 is exactly the scope of S2. QED.

## Exact bounded arithmetic certificate

The necessary conditions proved in A1--A2, without any later GGV filters, have the following complete solution set when u+v<=20:

| u | v | rho | q | r | s | f1 | f2 | L | gamma |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 12 | 4 | 1 | 1 | 0 | 3 | 9 | 3 | 2 |
| 4 | 12 | 4 | 1 | 1 | 0 | 3 | 9 | 3 | 3 |
| 6 | 10 | 2 | 1 | 1 | 0 | 3 | 5 | 5 | 4 |
| 6 | 12 | 3 | 1 | 2 | 0 | 2 | 4 | 4 | 4 |
| 8 | 12 | 2 | 1 | 2 | 0 | 2 | 3 | 6 | 6 |

Here f1,f2 are the endpoint of E; L=(v-s)/rho; gamma is the face multiplicity, not U1's kernel gcd. This is a finite INTEGER certificate, not a rational Groebner computation or a conjectured pattern. Its exhaustive bounds and tests are:

    2 <= u <= 9; u+1 <= v <= 20-u;
    2 <= f1 < u; f2=v*f1/u must be an integer;
    delta=gcd(f1-1,f2-1);
    rho=(f2-1)/delta, q=(f1-1)/delta;
    1 <= q < rho <= u; W=rho*u-q*v>0;
    1 <= L <= floor(v/rho);
    r=u-L*q, s=v-L*rho; 0 <= s < r < u;
    1 <= gamma <= L; (rho-q)*gamma > W;
    delta=1 implies gamma=L;
    rho-(W+q*gamma)/gamma>1 OR gcd(W+q*gamma,gamma)>1.

Every bound and test is a proved necessary condition in A1--A2. Every loop is explicitly finite. The checker enumerates these exact rational/integer tests twice: once from (u,v,f1), once from (u,v,rho,q), and compares both complete output sets with the displayed five tuples. No full coefficient equation or realizability claim is used to remove a tuple at this stage. In particular there is NO necessary tuple with u+v<=12.

## Theorem V2: the small-corner dichotomy

Every pair in the first paragraph satisfies either u+v>20, or

    (u,v)=(4,12), (rho,q)=(4,1), (r,s)=(1,0),
    en(E)=(3,9),       gamma=3.

In the latter case, up to a nonzero scalar,

    R=x*(x*y^4-lambda)^3,       lambda!=0,
    ell(P)=a_m R^m, ell(Q)=a_n R^n,

with the nonzero component scalars retained.

Proof. Assume u+v<=20. The bounded arithmetic certificate is exhaustive at this bound, so one of its five rows holds.

For (u,v)=(6,10) and (8,12), the normal is (2,-1). Lemma V1 gives a new actual standard native pair whose starting endpoint has coordinate sum at most 8 and 12, respectively. Both are impossible by the same exhaustive necessary arithmetic certificate. This removes these two rows without importing GGV 6.9.

For (u,v)=(6,12), the sole remaining row has rho=3,q=1,W=6,gamma=4. Translate a maximal-multiplicity root as in T7. It gives the low endpoint

    ((W+q*gamma)/rho,gamma)=(10/3,4)

in L_3, and T4 supplies a next corner with that upper endpoint. Theorem U2 in r8-assembly-r2-endpoint-ten-thirds-20260916.md excludes it, with both the zero and nonzero root strata at subsequent corners retained.

For (u,v)=(4,12) with gamma=2, we have rho=4,q=1,W=4. The same T7/T4 operation gives a corner with upper endpoint (3/2,2) in L_4. Theorem U1 in r8-assembly-r2-small-ramified-endpoints-20260916.md excludes it.

Only the second row remains: (4,12), normal (4,-1), en(E)=(3,9), gamma=3. Since L=3, a nonzero root with multiplicity three consumes the whole degree of p. Thus p(w)=c*(w-lambda)^3, c*lambda!=0; the stated factorization follows from the native common-power theorem. QED.

This proves the 7.11 implication actually used for the repository's standard polynomial witness, for ALL coprime m,n>1. The computation is confined to the proved bound u+v<=20; the other branch u+v>20 is left unrestricted, exactly as the theorem states.

## Superseded boundary and remaining scope

The earlier arithmetic and assembly checkpoints correctly recorded that the five-row sieve ALONE does not prove 7.11. The new endpoint exclusions and Lemma V1 are the additional arguments. They now discharge that previously recorded 7.11 gap, without claiming that the sieve itself was stronger than it was.

The original prepared-witness existence input GGV 4.7/5.21 still belongs to R1/H6 and is not reproved here. The optional stronger numerical/successor filters of H6 may still be cited at their reviewed scopes; they were not needed in this small-corner proof. No general GGV 7.6 successor-power theorem, general Section 8 family theorem, residual emptiness, H9 or H10 is claimed.
