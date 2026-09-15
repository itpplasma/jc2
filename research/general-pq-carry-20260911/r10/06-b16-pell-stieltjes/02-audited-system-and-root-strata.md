# Audited fixed-source cover and exhaustive first root strata

Status: AUTHOR PROOF, independent review pending. These are algebraic/stratum lemmas, not B16 emptiness. Source frozen at R9-07 5244ddcb9c0a52162e24a7101feace2d8a17930b; reviewed main dictionary h2ii-family-resj-astra-20260914.md at 2eee20e8262c66033c8242ba76061f175d71436d.

The standalone oracle `check_cover_strata.py` passes 23 exact symbolic checks, independently starting from the original source residual rather than from the proposed cover equations. SHA256: 657a15f6a57b31af6dd1e95c2343e5d756252551188a11529538a6280eca214c. One first execution exposed a checker normalization bug: substitution of z^2 before rational cancellation missed the factored denominator (z-1)(z+1). Canceling first repairs the checker; the unreduced remainder was a multiple of z^2-1-4y, not a false mathematical identity. No repository-wide gate or independent review is claimed.

## 1. Source and leading marks: no broader fibre is substituted

Fix d>=5, p=2d-1. Let theta be either root of theta^2=d/3 and set

    xi=(d+theta)/(2p), lambda=1/[4(2theta+1)], b=xi^2.

For these integer degrees xi and all displayed denominators are nonzero. Replacing theta by -theta gives precisely the other retained branch, including the split rational cases. The reviewed source equations and low jets give

    m0=q(0)=0, q_y(0)=0, q monic of degree d,
    A(0)=0, A_y(0)=b, [y^2]A=c=-3b,
    deg A=2d, lc(A)=lambda.

Indeed mu2=b=xi^2 and mu0=bc/3=-xi^4 force c=-3b without dividing by m0. The source-to-ODE implication retains the reviewed chart, family, and r-collapse scopes; it is not a converse to a plane Keller pair.

Define

    u=A/(by), cpoly=q/(xi*y^2), W=y^3*cpoly^2,
    ell=W/2-2u+1, v=(u-1+y*u_y)/y.

The exact marks, in addition to u(0)=1, u_y(0)=-3 and ell(0)=-1, are

    deg u=deg ell=p, deg cpoly=d-2,
    lc(cpoly)=1/xi, lc(u)=lambda/b,
    lc(ell)=(1/2-2lambda)/b.

These leading marks must be stated when calling the cover system equivalent to the FIXED monic source. Degree/parity and endpoints alone, as displayed in R9-07 note 25, do not encode q being monic or its paired source root. This is a scope completion of that reformulation, not a refutation of P1/P2/P3.

## 2. Direct reconstruction of P1/P2/P3

With R=q^2, the full source residual is

    E=6(A-R/4-by/6)^2-4y*A*A_y-b^2*y^2/6+byR-6b^2*y^3.

Direct expansion in independent symbols A,A_y,R,b,y gives

    (8/3)E=R^2+(-8A+4by)R+16A^2-(16/3)byA
             -(32/3)y*A*A_y-16b^2*y^3.

After the substitutions above, the stronger off-shell identity is

    E=(b^2*y^2/2)*P,
    P=3(ell^2-1-4y)-8u(u-1+y*u_y).

Thus E=0 iff P=0 as polynomial identities; no pointwise division at y=0 occurs.

Put y=(z^2-1)/4 and use capital U,L,V,Cbar for the lifts of u,ell,v,cpoly. In particular U_z=(z/2)u_y and Cbar_z=(z/2)cpoly_y. Define

    M(z)=(L+z)/(z-1).

The numerator vanishes at z=1 because ell(0)=-1, so M is polynomial. Reflection gives M(-z)=-(L-z)/(z+1). Multiplication and subtraction now give

    2UV+3M(z)M(-z)=0,                                 (P1)
    (z-1)M(z)+(z+1)M(-z)=2z,                          (P2)
    2U-(1+z)+(z-1)M(z)
      =((z^2-1)^3/128)*Cbar(z)^2.                     (P3)

P1 follows by canceling a common polynomial factor 4y in P, not by deleting y=0 solutions. Conversely P1, P2, P3 with the stated descent, leading and marked data reconstruct E=0, the monic q, and the paired A. Their exact degrees are deg_z U=deg_z L=2p, deg_z V=2p-2, deg_z M=2p-1, deg_z Cbar=2d-4.

Since W=O(y^3), ell_y(0)=6. Therefore

    U(+-1)=1, V(+-1)=-6, M(1)=4, M(-1)=1.

For M(1), the canceled numerator has derivative ell_y(0)/2+1=4. At -1 direct evaluation gives 1. All three equations are verified without a reality or squarefreeness assumption.

## 3. No common u-cpoly root

If u(alpha)=cpoly(alpha)=0, then W(alpha)=0 and ell(alpha)=1. P(alpha)=0 would give -12alpha=0. Hence alpha=0, contradicting u(0)=1. Thus gcd(u,cpoly)=1 for every full source solution. Equivalently U and Cbar have no common root.

At a nonbranch U root zeta (zeta!=0,+-1), L(zeta)=s*zeta for exactly one s in {1,-1}. P3 then gives

    ((zeta^2-1)^3/128)*Cbar(zeta)^2=s*zeta-1.

Both sheet choices are retained. The reflected point has sign -s. Simultaneous M(zeta)=M(-zeta)=0 forces zeta=0 by P2.

## 4. Repeated roots away from the branch

Suppose u has multiplicity e>=2 at alpha not in {0,-1/4}. Then u_y(alpha)=0 and v(alpha)=-1/alpha!=0. Consequently, on the selected unramified sheet, the vanishing norm factor M (or M(-z)) has EXACT multiplicity e, while the opposite factor is nonzero. No assertion that U is squarefree is justified.

Let zeta be either cover point, L(zeta)=s*zeta. Differentiating P at U=U_z=0 gives L_z(zeta)=s. Write

    D=(z^2-1)^3*Cbar^2/128=L+2U-1.

Then D(zeta)=s*zeta-1 and D_z(zeta)=s. Since D and Cbar are nonzero there, logarithmic differentiation yields

    2*(zeta^2-1)*Cbar_z(zeta)+(5*zeta-s)*Cbar(zeta)=0.

This is a necessary Stieltjes-type contact equation, NOT a contradiction. In particular simply deleting the gcd(U,U_z)!=1 sector is impermissible. Possible simple common u-v roots are a DIFFERENT stratum: they satisfy alpha*u_y(alpha)=1, and have not been excluded here.

## 5. The ramification point is completely separated at first order

Suppose u(-1/4)=0. Then ell(-1/4)=0 by P. Let t=y+1/4. If u had multiplicity >=2, then the right side 8u(u-1+y*u_y) would have order >=2 in t, while 3(ell^2-4t) has order exactly 1, a contradiction. Thus u has a simple root there.

Write u=a*t+O(t^2), ell=l1*t+O(t^2). The coefficient of t in P=0 is

    2*(a^2+4a-6)=0.

Therefore a=-2+sqrt(10) or -2-sqrt(10), both nonzero and neither equal to -4. In z, U has exact order two, L=O(z^2), and

    M(z)=-z+O(z^2), M(-z)=z+O(z^2).

Both sheet factors vanish simply. P3 also gives cpoly(-1/4)^2=128. These conclusions are compatible first-order data, not an exclusion of the ramified stratum.

## 6. Simple-root equation and the first unclosed term

At a simple nonbranch U root write r=U_z(zeta), k=Cbar_z(zeta)/Cbar(zeta) and L(zeta)=s*zeta. Differentiating P and using P3 gives exactly

    6*s*zeta*((s*zeta-1)*(6*zeta/(zeta^2-1)+2*k)-2*r)-6*zeta
      =-8*r+4*(zeta^2-1)*r^2/zeta.

Unlike a closed classical Stieltjes system, this contains the independent-looking Cbar logarithmic derivative as well as r. No sign, reality, zero-pole count, or global cancellation of this term has been proved. Summing it without accounting for Cbar roots cannot be called a scalar contradiction.

## Persistence decision

FOLLOW THROUGH on the root sums with every leading and local stratum retained; test whether the sums are independent of the full Pell residual. If they are tautological, PIVOT to source-preserving gcd/divisor or exact coefficient arguments. Terminal m0=0 B16 emptiness remains OPEN; the m0!=0 sector is not addressed by this theorem.
