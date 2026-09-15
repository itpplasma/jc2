# R8-5: uniform separated-rational contact cut and all-p controls

**Hypotheses and status.** Characteristic zero, algebraically closed coefficient field. Let H,K be a source-contact pair in the two orientations of r7-h9-contact-divisor-cut-astra-20260915.md: highest monomials delta^(mE)*t^(mW), delta^(nE)*t^(nW), 1<m<n coprime, E,W>0, primitive normal (-a,b), 0<a<b, D=bW-aE>0, J(H,K)=C*t^p with C!=0, and (m+n)D=(p+1)b-a. These are hypotheses about the full homogeneous contact pair, not an arbitrary whole marked completion. New results below are AUTHOR PROOF, unreviewed. Universal H9 remains OPEN.

Companion: r8-h9-general-corner-gpt-6-astra-pro-20260916.md, Lemma 1, for exact descent in x=u*v^rho,y=v^(-h). Base main 5d318ba7f4a2e9122596464bc1573449ae78a9a3. No bridge review or B16 result is promoted.

## 1. Both contact orientations and a uniform pole budget

Retain both R7 orientations:

    H=delta^epsilon*t^i*f(X), K=delta^(1-epsilon)*t^j*g(X),
    X=delta^b*t^a, f(0)g(0)!=0, epsilon=0 or 1,
    i,j>=1, i+j=p+1.

**Lemma 5 (AUTHOR PROOF).** Every such contact satisfies

    Z=(p+1)E-W > W.                                      (1)

Proof. R7 gives p>=1. Put r=a/b in (0,1) and L=(m+n)E>=5. Eliminating D gives

    W/E = r*(1-1/L)+(p+1)/L < 1+p/5.

For p>=2, 1+p/5 < (p+1)/2, proving (1). If p=1, then i=j=1. Orientation epsilon=0 would give b=mD and a=(m-n)D<0. Thus epsilon=1, b=nD and a=(n-m)D. Primitivity and gcd(m,n)=1 imply D=1. Consequently W/E=(n-m)/n+1/(nE)<1, since mE>1. This proves (1) also for p=1. QED.

## 2. Decided restricted completion problem

**Theorem 6 (AUTHOR PROOF).** Let U,V be rational functions of u, V!=0, and suppose

    Fbar=H(U(u),V(u)*v), Gbar=K(U(u),V(u)*v),
    J_uv(Fbar,Gbar)=Cbar*v^p, Cbar!=0.                     (2)

If both Fbar,Gbar have polynomial coefficients in u, then U is affine with nonzero derivative and V is a nonzero constant. They cannot BOTH belong to k[u*v^rho,v^(-h)] for any positive coprime rho>h. This exclusion persists after any polynomial automorphism of the target pair (Fbar,Gbar).

Proof. Chain differentiation gives

    U'(u)*V(u)^(p+1)=Cbar/C in k^*.                       (3)

The member of angular order zero has least-v coefficient a nonzero constant times V^j (epsilon=1), or V^i (epsilon=0). Thus V has no finite pole and is polynomial. If U has a pole of order k>=1, (3) forces a zero of V of order ell satisfying (p+1)*ell=k+1. The highest-v coefficient of Fbar is a nonzero constant times U^(mE)*V^(mW). Regularity requires ell*W-k*E>=0, equivalently

    k*((p+1)E-W)<=W.

This contradicts (1). Hence U also has no finite poles. Equation (3), now an identity of polynomials, forces U' and V constant. The angular-order-zero member then has a nonzero CONSTANT coefficient on its positive least-v row. Exact source descent requires every positive row to vanish at u=0, so this is impossible. A polynomial automorphism cannot repair descent: its polynomial inverse acts inside the descent subalgebra and would recover a descended original pair. QED.

The theorem holds for every p and effective index, and both orientations, within (2). It decides the rational angular-change/radial-rescaling construction. It does NOT prove a general marked completion has form (2). T-dependent changes and genuinely new lower rows are not covered.

## 3. Sharp local contacts at every source order

The p=1 special case is already in r7-h9-contact-indices-gpt-6-astra-pro-20260915.md. The following extension supplies a genuine d=4 source-order control.

**Proposition 7 (AUTHOR PROOF; hostile control, not a marked pair).** For arbitrary integers p>=1, m>=2, E>=2 with gcd(m,p)=1, set

    b=mE-1, a=b-m, n=p*b, W=E-1, D=1,
    X=delta^b*t^a, H=delta*t*(1+X),
    K=t^p*sum_(k=0)^(pE) c_k X^k,
    c_0=1, c_k=m*(pE-k+1)/(m*k-p)*c_(k-1).               (4)

Then 1<m<n, gcd(m,n)=gcd(a,b)=1, 0<a<b, and the highest vertices are (mE,mW),(nE,nW). These are local source contacts with

    J(H,K)=p*t^p, gcd(W,E)=1.                             (5)

Proof. The arithmetic identities follow from b=mE-1: bW-aE=1 and (p+1)b-a=m+n. Denominators m*k-p never vanish since gcd(m,p)=1 and m>=2. Every displayed coefficient is nonzero. Differentiation from H,K gives, writing g=sum c_k X^k,

    J(H,K)/t^p=n*X*g-m*X*(1+X)*g'+p*(1+X)*g.

Its constant coefficient is p. For 1<=k<=pE its coefficient is

    (p-m*k)c_k+m*(pE-k+1)c_(k-1)=0.

The coefficient at pE+1 also vanishes because the second factor is zero. This proves the COMPLETE identity (5), not a finite prefix. QED.

For the literal d=4 source order p=2, take m=3,E=2. Then n=10,W=1,(a,b)=(2,5),

    H=delta*t*(1+X),
    K=t^2*(1+12X+27X^2+(162/7)X^3+(243/35)X^4),
    X=delta^5*t^2, J(H,K)=2*t^2.

Theorem 6 excludes separated rational descended completions of this control. The local identity does not. The p=1 specialization recovers R7, not a new H5 exclusion.

## 4. Exact-source constant-polar hostile controls

For any q>=1 and nonzero alpha,eta replace delta in (4) by

    u-alpha+eta*t^(-q).

The resulting pair is finite Laurent with polynomial u-coefficients and still satisfies J=p*t^p: the substitution has determinant 1. Its highest coefficients are (u-alpha)^(mE) and c_(pE)*(u-alpha)^(nE). Put B=qE-E+1>0. Its LOWEST t exponents and coefficients are

    -mB, eta^(mE);  -nB, c_(pE)*eta^(nE).                 (6)

Indeed increasing the X degree lowers the bottom t exponent by q*b-a>0, so only the highest X term supplies each bottom coefficient. Both polar coefficients are nonzero constants, and all intermediate rows remain. But the positive highest rows do not vanish at u=0 (alpha!=0), violating descent. Thus exact source and constant polar data cannot substitute for the full polynomial-image condition. This does not contradict a bridge theorem for ACTUAL polynomial pairs.

## 5. FIRST GAP and validation scope

The missing extension is a proof that every surviving actual marked completion admits construction (2), or an obstruction covering completions with new lower rows. No such statement is asserted. Source-window constancy in the companion note is not nonexistence.

Checker: check_r8_h9_general_corner_contact_gpt_6_astra_pro.py, run after the companion checker in the same directory. It differentiates all load-bearing contact identities from H,K, checks the literal d=4 control, both orientations, source-preserving rational poles, and constant polar endpoints. Bounded checks do not prove the all-parameter claims; proofs are above. A repository-wide gate and independent referee PASS are not claimed.
