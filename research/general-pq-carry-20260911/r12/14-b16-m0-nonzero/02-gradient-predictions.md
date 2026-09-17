# R12-14: predictions for the source-specific gradient calculation

16 September 2026. Status: predictions, not a terminal exclusion.
Base: main 4e547206fa4cb54efb3dbe521851959da1bd8575.
Previous worker checkpoint: 0932f9522b1205b5ded25b7bdd421b9e3dc7edd5.

Use the reviewed GGV reconstruction of the literal actual-source equation, denoting its two-variable polynomials by Pcal,Qcal. Their Jacobian is

    J=X^4*y+m*X^3+b*X^2+m*b*X-b^2.

Let T(z)=z^4+u*z^3-z^2+u*z, C=T/z, u=m/xi, b=xi^2. The entire critical curve in D(X) is Gamma(z)=(-xi/z,T(z)). Use the existing literal monic factors

    R=q(T)-2xi*C=H*K, deg H=deg K=2d.

## Predicted identities

1. Qcal_X(Gamma)=R. Monic division and the existing source norm duality should give polynomials U,V with

       Pcal_X=H*U/z, Qcal_X=H*K,
       Pcal_y=U*V/z^3, Qcal_y=K*V/z^2

   on Gamma. These assertions must be proved over the complete coefficient algebra, without inverting a discriminant or H/K resultant.

2. The restrictions f=Pcal(Gamma), g=Qcal(Gamma) are polynomials in z. With

       W=(xi*H+T'*V)/z^3,

   the numerator is divisible by z^3 and

       f'=U*W, g'=z*K*W.

3. Write Delta=U'*(zK)-U*(zK)' and

       S2=z*(U*Qcal_yy(Gamma)-z*K*Pcal_yy(Gamma)).

   Expanding the Jacobian after y=T(z)+w should give the literal identity

       Delta*V^2+z^5*W*S2=xi^5.

   Its two explicit rearrangements should prove (U,zK)=(1) and (H,V)=(1), including all collision and nonreduced strata. This is not a claim that W is constant or squarefree.

4. Predicted degrees: deg U=6d-3, deg V=deg W=6d-6, deg f=12d-8, deg g=8d-4. Over a geometric source fibre, the field index [C(z):C(f,g)] must divide both 4 and the odd number 6d-3, hence equal one. This would exclude multiple parametrization, not the existence of the source fibre.

## Boundary and negative controls

The additional chart s=1/X, y=-m*s-b*s^2+w*s^3 gives pulled-back Jacobian -w-m*b+b^2*s. This is a boundary of the reconstructed two-variable map, NOT the unresolved weighted coefficient-space boundary b=c=0. Those two boundaries must never be identified.

A preliminary period calculation predicts that the basic Cech-residue obstruction for a general Jacobian X^4*y+m*X^3+b*X^2+mu1*X+mu0 is -b*mu1-m*mu0. It vanishes identically on the ACTUAL values mu1=m*b,mu0=-b^2. This is a falsifier of that proposed exclusion, not a reason to omit the boundary.

No cusp-only or Euler-budget argument is promoted to the critical path. The main target remains the complete actual-source tail ideal; the assertions above, if verified, are subsidiary algebraic constraints.

## Checks

Check the displayed identities by direct differentiation and coefficient comparison independently of the factor definitions. Verify the leading formulas symbolically on both paired roots. Check the corrected two-square identity directly against the original E. Test local source jets as a control only; such jets are not global polynomial solutions or an emptiness certificate. No full repository gate or independent review pass is claimed.
