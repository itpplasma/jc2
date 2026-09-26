# All-weight two-cubic exclusion: exact parameter eliminants

26 September 2026. AUTHOR PROOF CANDIDATE; independent review required.
Initial read base: 3d641c57abd426759caa1b9f87088205f6c3f9c3.
Consumer: W16_INTEGRALITY. No graph promotion and no unrestricted JC2 claim.
This continues two-cubic-weight-system.md, rather than replacing its source hypotheses.

## Claim and dependencies

Under the exact selected q_chart=1,n=3,beta=s, delta=1, two-cubic source hypotheses of two-cubic-weight-system.md, there is no unchanged polynomial Keller pair for ANY coprime integers h,k>=2. The argument uses the full same-pair source/chart derivation; it is not a degree cutoff in P,Q. It extends the inspected (2,5) review to all integer weights, conditional on independent review of this extension and its source adapter.

The stronger field statement proved below assumes tau>0, sigma>0 and rho=sigma/tau^2 rational. The other coefficients may be COMPLEX. It excludes the necessary field family with nonzero values at both exceptional fibres and determinant sigma at every equilibrium. Positivity of arbitrary complex coefficients is never assumed.

Source adapter: use the complete power identity to obtain V(P)=hP,V(Q)=kQ, div V=tau=h+k, with U=A(s)t+b(s) and Z=-A'(s)t^2/2+(tau-b'(s))t+c(s). Actual chart membership gives b4=A6 and c(s)=-A6*s+A5/2-b3. For the two-cubic profile write s=m+ell*x, ell=(a-b)/2!=0, t=T/ell^2. Then A6*ell^3 is the new nonzero alpha, the roots are +/-1, the transformed b4 equals alpha, and the transformed c is -alpha*x-B3. This is an affine change of the polynomial FIELD after imposing the original chart conditions, not permission to replace the original chart by a newly standardized chart.

If b(1) or b(-1) vanishes, that source line is invariant. The restricted affine derivation and the nonzero source Jacobian force one output to restrict to zero and the other to an affine polynomial with nonzero slope: at its equilibrium at least one t-derivative is nonzero; the other possible exponent is k/h or h/k, which is not an integer. If the restricted derivation is constant (including zero), its positive-weight polynomial eigenfunctions vanish, already contradicting the Jacobian. Thus in the nonconstant case the same original source map is injective on an actual affine line. Gwozdziewicz's characteristic-zero one-line theorem makes it an automorphism, contradicting s in C[P,Q] subset C[u,chi] since s=1/u has a pole. Therefore b(1)b(-1)!=0. See the exact argument and frozen references in two-cubic-weight-system.md, sections 1-2. The external theorem is GWOZDZIEWICZ93, Theorem 1.1 (arXiv alg-geom/9305008v1); its primary abstract was checked during this pass, not a new reconstruction of its proof.

## 1. Necessary field and a convenient coefficient basis

Put K=x^2-1 and write

    A=alpha*K^3,
    b=alpha*K^2+B*x*K+p*K+q0*x+r0,
    c=-alpha*x-B,
    V=(A*t+b) partial_x+(-A'/2*t^2+(tau-b')t+c) partial_t.

Here q0,r0 are field coefficients, NOT q_chart or ramification indices. alpha!=0. The endpoint condition is (r0+q0)(r0-q0)!=0. Define

    F=alpha*K^4*c+K*(b*b'-tau*b)-3*x*b^2.

The exact identities are

    A^2*c+A*b*b'-tau*A*b-(A'/2)*b^2=alpha*K^2*F,
    F(1)=-3*(r0+q0)^2, F(-1)=3*(r0-q0)^2.

At every zero r of F, K(r)!=0, and the equilibrium t=-b/A has

    det DV=-F'(r)/K(r)=sigma.

The last equality follows by differentiating V(P)=hP,V(Q)=kQ and conjugating by the invertible Jacobian of the same P,Q. Consequently F has simple roots and

    F divides F'+sigma*K.                                   (1)

F cannot be identically zero, as that would give an equilibrium curve with zero determinant. Degree comparison gives deg F<=3 (if the right side vanished identically, F would itself have degree three). All possible degrees, including constant F with no equilibria, are treated below.

Write fi=[x^i]F. The equations f6=f5=f4=0 are equivalent to

    H6=B*p+alpha*(q0+tau)=0,
    H5=B^2+B*(2*q0+tau)+2*alpha*r0+p^2=0,
    H4=2*alpha*tau-3*B*r0-p*(3*q0+tau)=0.                  (2)

Modulo these three equations the lower coefficients are

    f3=-4*(B*q0+p*r0)-2*q0^2-q0*tau,
    f1= 4*(B*q0+p*r0)-q0^2+q0*tau-3*r0^2,
    f0= 4*(B*r0+p*q0)+r0*(tau-q0),
    f2=-6*q0*r0-f0.                                       (3)

In particular f1+f3=-3*(q0^2+r0^2). These are full coefficient identities, not separate choices of local data.

## 2. Constant and cubic F

Both strata satisfy f2=0 and f1=-3*f3. In the constant case f1=f3=0; in the cubic case (1) gives f3=-sigma/3,f1=sigma. Since q0^2-r0^2!=0, the two linear equations from (3) give

    B=-(7*q0+2*tau)/8, p=-3*r0/8,
    alpha=-3*r0*(10*q0+3*tau)/(16*tau).                 (4)

The last equation is H4. alpha!=0 implies r0!=0. Set z=q0/tau and R=r0^2/tau^2. H6,H5 become

    8*z^2+9*z+2=0,
    21*z^2+80*z*R+20*z+21*R+4=0.                        (5)

Let rho_star=-9*(z^2+R)/2. It is zero in the constant stratum, and sigma/tau^2>0 in the cubic stratum. Substituting R=-2*rho_star/9-z^2 in the second equation and multiplying by nine gives

    -160*rho_star*z-42*rho_star-720*z^3+180*z+36=0.

Its resultant with the first equation is exactly

    32*(9664*rho_star^2+33111*rho_star+6966).

Every coefficient of the polynomial in parentheses is positive. It cannot vanish for rho_star>=0. Thus BOTH the constant and cubic strata are excluded. No square root of a complex coefficient was taken.

## 3. Linear F: rational weights, not an unjustified real-sign argument

Here f3=f2=0 and f1!=0. Equation (1) gives

    f1^3-sigma*f1^2+sigma*f0^2=0,
    sigma=-3*(q0^2+r0^2)^3/(q0^2-r0^2)^2.                (6)

If r0=0, the equations f3=f2=0 and H4 force p=alpha=0. If q0=0, they force p=0,B=-tau/4,alpha=-3*r0/8, and then H6=alpha*tau!=0. Hence q0*r0!=0. Put

    z=q0/tau, w=r0^2/q0^2, rho=sigma/tau^2.

Then w!=0,1 and f1!=0 also gives w!=-1. Solving the two low linear equations for B,p and using H4 gives

    B=-(2*q0^3+q0^2*tau-5*q0*r0^2-r0^2*tau)/(4*(q0^2-r0^2)),
    p=-3*q0^2*r0/(4*(q0^2-r0^2)),
    alpha=-3*r0*(5*q0^3+2*q0^2*tau-5*q0*r0^2-r0^2*tau)
                 /(8*tau*(q0^2-r0^2)).

Substitution into H6,H5, removing only the explicitly nonzero factors, gives

    L1=10*(w-1)^2*z^2+(12*w^2-21*w+12)*z+2*w^2-5*w+3=0,
    L2=20*w*(w-1)^2*z^3+(4*w^3-7*w^2-7*w+4)*z^2
                         +(6*w^2-10*w+4)*z+(w-1)^2=0.

The exact resultant and the penultimate subresultant in z are

    Res_z(L1,L2)=-10*(w-1)^4*PL,
    SubRes_1=10*(w-1)^2*(DL*z+NL),

where

    PL=256*w^6+120*w^5-844*w^4+909*w^3-429*w^2+100*w-4,
    DL=200*w^5-600*w^4+827*w^3-599*w^2+216*w-8,
    NL=40*w^5-160*w^4+257*w^3-208*w^2+73*w-2.

Thus PL=0 and DL*z+NL=0. We need NOT divide by DL: multiply (6) by DL^2 and use (DL*z)^2=NL^2. This gives

    rho*(w-1)^2*DL^2+3*NL^2*(1+w)^3=0.

The primitive part in rho of its resultant with PL is

    RL(rho)=56623104*rho^6+758909952*rho^5+4514934816*rho^4
            +11699520880*rho^3+18828174900*rho^2
            +23311039500*rho-1341680625.                 (7)

The omitted multiplier is a nonzero rational integer. Therefore every solution would give RL(rho)=0. This polynomial has a positive REAL root, so positivity alone would NOT finish the argument. However rho=hk/(h+k)^2 is rational. The leading coefficient of RL is 6 modulo 7. Its values modulo 7 at residues 0,1,...,6 are

    2,5,2,3,4,3,3.

There is no root in F_7. By the rational-root theorem, a rational root a/b in lowest terms has b dividing the leading coefficient, hence 7 does not divide b; it would reduce to a root in F_7, contradiction. This is an exact arithmetic obstruction for the rational WEIGHT parameter. It is not reduction of the Keller source or JC2 to characteristic seven.

## 4. Quadratic F, including the exceptional eliminant factor

Let f2!=0. Equation (1) is exactly

    2*f2^2=sigma*f1, f2*(f1-sigma)=sigma*f0.              (8)

Using (3), these imply q0*r0!=0: otherwise f2^3=-3*sigma^2*q0*r0=0. Put v=r0/q0, w=v^2, z=q0/tau. Equations (3),(8) give

    sigma=-3*q0^2*(1+w)^3/(8*w),
    f2=-3*q0^2*(1+w)^2/(4*v),
    B=(3*q0*w-11*q0-4*tau)/16,
    p=-3*q0*(w-1)/(16*v),
    alpha=3*q0*(3*q0*w^2-14*q0*w+3*q0-5*tau*w+tau)/(32*tau*v).

Here w!=0,1,-1: zero and one are excluded by q0*r0 and the endpoints; minus one would force f1=f2=0. The two high equations become

    Q1=(24*w^2-112*w+24)*z^2+(21*w^2-138*w+21)*z+4-36*w=0,
    Q2=(48*w^3-224*w^2+48*w)*z^3
       +(3*w^3-67*w^2-67*w+3)*z^2+(8*w^2-72*w)*z-16*w=0.

Their exact resultant is

    Res_z(Q1,Q2)=-128*(w-1)^2*T*PQ,
    T=3*w^2-14*w+3,
    PQ=7020*w^6-4599*w^5-28005*w^4+15370*w^3-2350*w^2+285*w-9.

**Exceptional branch T=0.** Its two roots are (7+/-2*sqrt(10))/3, both positive real. Reducing Q1 modulo T gives -40*w*z+4-36*w=0. Thus z=(1-9*w)/(10*w) is real and nonzero. The displayed formula for sigma then makes rho=-3*z^2*(1+w)^3/(8*w)<0, contradiction. This branch cannot be discarded in a generic division.

**Branch T!=0.** The penultimate subresultant is 8*T*(DQ*z+NQ), where

    DQ=819*w^5-7851*w^4+21070*w^3-8614*w^2+783*w-63,
    NQ=-1404*w^4+7296*w^3-2968*w^2+160*w-12.

Hence PQ=0 and DQ*z+NQ=0. Again do not divide by DQ. The sigma formula gives

    8*rho*w*DQ^2+3*NQ^2*(1+w)^3=0.

The primitive part in rho of the resultant with PQ is

    RQ(rho)=8074100736*rho^6+71388573696*rho^5
            +186565478400*rho^4+217678146000*rho^3
            +215862043000*rho^2+76824028125*rho+894453750.

All coefficients are positive, so RQ(rho)>0 for rho>0. This excludes the last quadratic branch.

## 5. Conclusion, review contract, and fallback

The field degree bound was proved before eliminating coefficients. Constant, linear, quadratic and cubic strata are exhausted; alpha, tau, q0^2-r0^2 and every additional divided factor have explicit nonvanishing justifications. The argument treats arbitrary complex field parameters and all coprime integer source weights, rather than the previous (2,5) specialization. The original same-pair source adapter and endpoint argument then exclude the selected delta-one [3,3] family.

Independent review must check BOTH the source/chart transformation and the field elimination. Run check_two_cubic_all_weights.py for exact coefficient identities, resultants, the mod-7 table, and deliberate mutations. Its arithmetic is rational/symbolic; no floating-point or original-pair degree search is used. The checker does not certify the external one-line theorem or independently review this proof.

Fallbacks are local, not a restart: a failure of the source adapter leaves the abstract field no-go conditional; a failed eliminant reopens only its degree stratum; failure to justify rational weights leaves the linear branch open, because (7) really has positive real roots. Preserve the already reviewed (2,5) theorem. No failed division may be repaired by deleting its exceptional locus.

This result is only for the selected q_chart=1,n=3,beta=s, delta=1 source. It gives no q>1 transfer, no delta>=2 exclusion, and no universal chart selector. Together with the independently reviewed ODE shape classification, the other exact profile exclusions, and the pending simple-root/cubic adapters, it supplies the missing all-weight input for a CONDITIONAL complete selected-delta-one assembly. That assembly still needs its own complete scope table and review. JC2 and W16 remain open.
