VERDICT: PASS

REVIEWED SCOPE:
Fresh audit of the odd-remainders source-constraint note only, for the one actual polynomial source in the frozen r2s3 endpoint. No JC2 closure, inverse, or degree-decreasing conclusion is reviewed or implied.

FREEZE:
- Candidate: `research/jobs/B0/rns-polynomial-extension/coefficient-coupling/source-constraints-20261002/odd-remainders.md`
- Candidate SHA256: `9be4e5e311dad99410361688efb39fcb6be457367f25be8988ea68337e7779cf`
- Base commit: `065cb2dc10d97ac64b7f9104847d14a547de97df`
- Staged proof patch SHA256: `2a8097254d8db82e16ade3576cf4f47810a9d3edbea2c9672d87a76763fa9bfd`
- Freeze record: `/tmp/jc2-source-constraints-review-freeze.json`
- The candidate and all four frozen proof-file hashes match the freeze record; HEAD and the staged patch digest also match.
- Actual source hypotheses were checked against `coupled-gap-primitive-root-20261002/r2s3-endpoint-20261002.md`: in particular, P=W^2+A, Q=beta W^3+(3 beta/2)WA+B; deg W=D, deg A=t with D/2<t<D, deg B=2t-D; EW=kappa W+C, EA=2kappa A-2WC, EB=3kappa B-(3beta/2)AC; deg C=t-2; epsilon_top=F/(2M); and the common-source delta and gap bounds stated in the candidate.

FIRST BAD BRIDGE: none in the reviewed scope.

EVIDENCE:

1. Expansions and third remainder.
With rho=W+epsilon, A=2W epsilon+epsilon^2 and B=B0+r, where B0=(3beta/2)W epsilon^2+beta epsilon^3 and r=a/rho-delta, direct multiplication gives

    Z3=WB-(3beta/8)A^2-a
       =-(beta/2)W epsilon^3-(3beta/8)epsilon^4
         +a(W/rho-1)-W delta.

The respective degrees of the leading term, epsilon^4 term, W/rho-1 term, and W delta term are 3t-2D, 4t-4D, t-2D, and 2-D. Since t<D and D>=5, all but the first are strictly negative and strictly below the first. The source Euler equations give EZ3=4kappa Z3+4kappa a+CB: the WAC terms cancel exactly. If Z3 were constant, CB would be constant. But C is nonzero and B is nonconstant, so their product has positive degree in C[x,y]. Thus Z3 is nonconstant; its expansion forces deg Z3=3t-2D>=1 and (Z3)_top=-(beta/16)F^3/M^2. Polynomiality gives M^2|F^3, hence t>=ceil(2p/3)+ceil(2q/3)>2D/3. The strict inequality follows because coprime p,q cannot both be divisible by 3.

The independent Z3=0 check is also valid: differentiating WB-(3beta/8)A^2=a gives J(P,Q)=B J(W,A)/W in the fraction field. Here J(W,A) has nonzero top J(M,F), since 0<deg F=t<D makes F not a polynomial in M. Its degree is D+t-2. The identity kappa W=B J(W,A) would imply D=3t-2, incompatible with t>D/2 and D>=5.

2. Fifth remainder expansion and zero case.
Multiplying B^2+(9beta/4)A Z3 and collecting the pure epsilon terms gives

    Z5=(3beta^2/16)W epsilon^5+(5beta^2/32)epsilon^6
        +2B0 r+r^2 +(9beta/4)A a(W/rho-1)
        -(9beta/4)A W delta.

This retains the common-source Jacobian forcing delta. Terms involving a have negative degree. Delta terms have degree at most 2-h: the largest direct term has degree deg(AW delta)=t+D+2-2D=2-h, and the B0 delta cross terms are lower. No mixed-pole substitution is used.

If Z5=0, its polynomial identity is B^2+(9beta/4)A Z3=0. Every irreducible factor f of A then divides B, while Z3=-a modulo f is a unit; f-adic orders imply ord_f(A)=2 ord_f(B). Since A is nonconstant, UFD factorization gives A=alpha V^2, B=VZ, for nonconstant V and alpha!=0. Modulo V the equation gives Z^2=(9beta/4)alpha a!=0, so gcd(V,Z)=1. Also gcd(V,W)=1: a common factor would make P=W^2+alpha V^2 divisible by its square, forcing that factor to divide J(P,Q)=kappa.

Substitution into EA=2kappa A-2WC yields V|C; write C=VC1. Substitution into EB gives

    V(EZ-2kappa Z)=(W/alpha)C1 Z-(3beta/2)alpha V^3 C1.

Because gcd(V,WZ)=1, reduction modulo V forces V|C1. Thus A|C, contradicting deg A=t and deg C=t-2. Hence Z5 cannot vanish.

3. Nonzero constant case, using actual source factors.
For G(w,u,v)=v^2+(9beta/4)u(wv-(3beta/8)u^2-a), let n=(NG)(W,A,B), with N=partial_w-2w partial_u-(3beta/2)u partial_v used only as a polynomial chain-rule vector. Direct substitution of the actual Euler equations gives

    n=-(3beta/4)AB-(9beta/2)WZ3,
    Cn=-kappa(6k+9beta aA)  if Z5=k.

Since deg C=t-2 and deg A=t, the second equation gives deg n=2. The actual chain rule and J(P,Q)=kappa give kappa(2B+(9beta/4)AW)=J(W,A)n; this is an identity in S and does not assert that N descends to a derivation on the source quotient.

For any irreducible factor f of n, the two displayed identities imply A=-2k/(3beta a) modulo f and B=-(9beta/8)AW modulo f. Substituting in G=k makes W^2 a scalar in the domain S/(f), hence W itself is scalar there (over C, including the zero scalar case). Then A,B,P,Q are scalar modulo f. Their differentials have zero wedge modulo f, so f divides J(P,Q), contradicting its nonzero constant value. Therefore Z5 is not any constant.

4. Degree consequence and boundary.
For h>=2, the retained delta terms have degree <=0 and the a terms have negative degree. Since Z5 is nonconstant, its first binomial term must have positive degree. Its degree is 5t-4D, strictly above the epsilon^6 term, and its top is (3beta^2/512)F^5/M^4. Thus M^4|F^5 and t>=ceil(4p/5)+ceil(4q/5)>4D/5. If h=1 and D>=7, the binomial degree is D-5>=2 while the delta bound is 1, so the same conclusion follows. There is no admissible coprime p>q>=2 pair with D=6. At D=5 the only pair is (p,q)=(3,2); the candidate correctly makes no fifth-remainder divisibility claim there. The third-remainder conclusion remains unconditional.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES:
All stated source constraints through M^4|F^5 for D>=7 are established under the frozen actual-source hypotheses. The D=5 endpoint retains only the unconditional Z3 constraint from this note. The next-remainder question remains open with delta forcing retained; no terminal theorem follows.

UNNECESSARY DEPENDENCIES:
None of the Hamiltonian/general-class or invariant-line claims is needed to establish this local odd-remainder result beyond the endpoint's frozen source hypotheses. The proof uses actual polynomials W,A,B,C and does not use field descent, a generic-center assertion, or a derivation N on a quotient.

NON-CLAIMS:
No D=5 Z5 divisibility, no infinite remainder iteration, no coordinate status for W, no source normalization, and no JC2 conclusion.

REOPENING CONDITION:
A further claim at D=5 needs a separate argument controlling the linear polynomial contribution from delta. Any terminal conclusion needs an additional lawful implication from these source constraints to a contradiction or degree-decreasing transformation.
