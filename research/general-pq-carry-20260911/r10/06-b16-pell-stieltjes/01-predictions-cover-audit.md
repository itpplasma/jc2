# Predictions: independent cover audit and root strata

Status: predictions registered before the corresponding local symbolic runs.
Source: R9-07 notes 02,05,06,07,08,24,25 at 5244ddcb9c0a52162e24a7101feace2d8a17930b; main reviewed dictionary h2ii-family-resj-astra-20260914.md at base 2eee20e.

## Notation and fixed-source repair
Use u(y), cpoly(y), ell(y), v(y), and their lifts U(z), Cbar(z), L(z), V(z) under y=(z^2-1)/4. Scalar c=[y^2]A remains -3b; it is NOT cpoly. q=xi*y^2*cpoly and A=b*y*u, b=xi^2. The y derivative is u_y; U_z=(z/2)u_y. q is monic if and only if lc(cpoly)=1/xi. The paired leading marks are lc(u)=lambda/b and lc(ell)=(1/2-2lambda)/b, with p=2d-1, theta^2=d/3, xi=(d+theta)/(2p), lambda=1/(4(2theta+1)); taking both signs of theta retains both branches. These leading marks must be retained in addition to degrees and endpoints; an unconstrained-leading version of R9-07 note 25 would be a relaxation, not the fixed monic source.

## Exact predictions to test
P1. Put W=y^3*cpoly^2 and ell=W/2-2u+1. The original full m0=0 source residual E divided by b^2*y^2 is (1/2) times [3(ell^2-(1+4y))-8u(u-1+y*u_y)]. This equality should hold identically in independent jet symbols, before imposing E=0.

P2. M=(L+z)/(z-1) and Mminus=-(L-z)/(z+1) give P2 identically, the norm P1 after the exact factor cancellation, and P3 with W/2=(z^2-1)^3*Cbar^2/128. At the source origin u=1-3y+O(y^2), W=O(y^3), the marked values are U(+-1)=1, V(+-1)=-6, M(1)=4, M(-1)=1. No numerical square root is used.

P3. A nonbranch U root is not a Cbar root. At a repeated root of u at y=alpha, alpha not in {0,-1/4}, v(alpha)=-1/alpha!=0, hence the selected sheet factor has exactly the u-root multiplicity and the other is nonzero. With L(zeta)=s*zeta, s=+-1, the logarithmic condition is 2*(zeta^2-1)*Cbar_z(zeta)+(5*zeta-s)*Cbar(zeta)=0. This is not a contradiction on its own.

P4. If u(-1/4)=0, it is SIMPLE as a root in y (double as a root of U in z), cpoly(-1/4)^2=128, both M and Mminus vanish simply at z=0, and a=u_y(-1/4) satisfies a^2+4a-6=0. In particular the common u-v root slope a=-4 is impossible there. Test by formal jets at the ramification point, without dividing by U_z(0).

P5. At a simple nonbranch root of U, let r=U_z(zeta), k=Cbar_z(zeta)/Cbar(zeta), L(zeta)=s*zeta. The first differentiated Pell equation is
6*s*zeta*((s*zeta-1)*(6*zeta/(zeta^2-1)+2*k)-2*r)-6*zeta = -8*r+4*(zeta^2-1)*r^2/zeta.
This equation contains r and the unknown Cbar logarithmic derivative, not a closed Stieltjes system in U roots alone. Root-residue sums must be checked for tautology before claiming exclusion.

No root is assumed real, no squarefreeness assumption is made, and the possible common u-v roots away from the branch point are retained.
