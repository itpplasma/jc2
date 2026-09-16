# C0 independent review of P1's late restricted classes

Source: P1 `47883e8100dfb765a3f5799d71ea57018c9d0a67`, note `02-fixed-P-native-obstructions.md`. Reviewed by the independent C0 worker. Verdict: **REVIEWED-CANDIDATE** for P1-RES/P1-DUAL and P1-HOM at their displayed native guards; not Gate F or universal preparation/coverage. No novelty claim. The worker's 208/406/16-column execution counts were NOT replayed by C0 and remain author evidence.

## 1. Whole-operator residue theorem

Fix EVERY complex coefficient of F(X,Z), with f(Z)=F(0,Z) nonconstant, and put P=F(x,xy). For the actual generic value p=P, the equation F(X,Z)=p has, after extending C(p) algebraically, a place X=0,Z=zeta for each root of f(zeta)=p. Since p is transcendental, zeta is nonzero and f'(zeta) is nonzero, even when f has multiple roots at special complex values. The implicit expansion Z(X) exists; it is a place of the ORIGINAL generic fibre, not of a substitute contact curve. The inverse chart y=Z/X has a pole at this place.

The chart Jacobian is J_xy(X,Z)=X. Along F=p, implicit differentiation yields

    J_xy(P,Q)=-X*F_Z*dQ/dX.

Thus a rational mate with nonzero constant Jacobian kappa requires the rational differential dQ=-kappa*dX/(X*F_Z). Its residue is -kappa/f'(zeta), nonzero. Derivatives of Laurent series have residue zero. This contradiction proves P1-RES for arbitrary rational Q with no degree bound. It does not depend on choosing generic F coefficients or on geometric irreducibility of every specialized P fibre.

For the dual, form E=C(p)[zeta]/(f(zeta)-p), which is finite etale. Taking the weighted trace of each individual residue annihilates ALL native Jacobian columns. Lagrange interpolation gives lc(f)*Trace(zeta^(d-1)/f'(zeta))=1. This checks the normalization and every unbounded-column implication of P1-DUAL. All native terms in F are retained. The finite executable covector export itself has not been independently run by C0.

The guard cannot be dropped: P=x*p(xy) has F(0,Z)=0 and rational mate xy/P. Negative-weight terms cannot be discarded either: P=x+(x+y)^(2d), Q=x+y is an automorphism. Those controls block extending this result to the actual mixed-weight H6 source by keeping only its diagonal face.

## 2. Homogeneous-plus-linear classification

Let H_d!=0 be homogeneous, d>=2, P=x+H_d. Write H_d=x^d*h(y/x). If h is constant, P_x has a complex zero and P_y=0, so no Keller mate exists. If h has at least two distinct roots, b=h'/gcd(h,h') is nonconstant and coprime to h. At a root zeta of b choose t!=0 with d*h(zeta)*t^(d-1)=-1. Direct differentiation at (t,t*zeta) gives P_x=P_y=0. This correctly handles repeated roots of h; no squarefreeness or generic coefficient condition was used.

With exactly one root, write H_d=c*x^k*(y-a*x)^e, k+e=d. The determinant-one shear X=x,Y=y-a*x is legal and invertible. For k=1, the point X=0,1+c*Y^e=0 is critical. For k>=2, set r=k-1 and g=gcd(e,r). The exact grading wt(X)=e,wt(Y)=-r makes the entire P homogeneous of weight e; J(P,-) raises weight by r. Only Q's weight -r part can supply the constant, and ALL its monomials are

    Q_(-r)=Y*v(z), z=X^(r/g)*Y^(e/g), v in C[z].

Complete differentiation gives

    J(P,Y*v)=(1+c*k*z^g)*v+(e/g)*z*(1+c*z^g)*v'.

For nonzero v of degree l, the coefficient in degree l+g is c*(k+(e/g)*l)*lc(v), nonzero in characteristic zero. Other weights cannot cancel it into a constant. If v=0 there is no constant source at all. Hence k>=2 is excluded without suppressing common-power modes or bounding Q.

Only k=0 survives, so H_d=c*(y-a*x)^d. Set Y=y-a*x. The map (P,Y) is a polynomial automorphism, and every mate is Q=kappa*Y+v(P). Its inverse is explicitly

    Y0=(s-v(r))/kappa,
    g1=r-c*Y0^d, g2=Y0+a*g1.

Substituting first (r,s)=(P,Q) gives Y0=Y, g1=x, g2=y; substituting (x,y)=(g1,g2) gives Y=Y0, P=r, Q=s. Thus all FOUR identities are proved at this scope. The case H_d=0, excluded from the theorem's hypothesis, separately has P=x and Q=kappa*y+v(x).

## 3. Integration decision

The two proofs discharge real restricted-source arrows and can feed X1 at exactly their guards. They do not identify arbitrary prepared sources with C[x,xy] or x+H_d. They supply no universal finite-different bound and no missing preparation/whole-chart U1 constructor. Combine P1's residue information with P2's ORIGINAL-source residue consumer, rather than counting two versions of the same absent mixed-weight/global-boundary theorem as separate terminal progress.

P1's request for general counterexample-to-complete-record coverage remains unapproved: C0 contract A1 and A3 separately identify the actual construction debts. Imported research status is not a coverage proof. Source refs and any subsequent unreviewed formal-main advance remain distinct in source-pins.json.
