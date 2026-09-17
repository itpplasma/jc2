# Latest-main high-channel task: exact gauge test before replay

17 September 2026. Main f3942564268e5ae9ccc11baa086b6633432819c6 was freshly read and merged on RF, with both histories preserved. Its new first task is whether the Jacobian condition forces E_(s-1)=0 in the monic approximate-root frame. This short prediction addresses that literal task, not a separate broad attack. Terminal verdict OPEN.

Let P be monic of y-degree rv, D its monic r-th approximate root, and Q have y-degree sv with leading constant beta. Write Q=sum E_i D^i by Euclidean division, deg_y E_i<v. Suppose r divides s-1 and k=(s-1)/r. Prediction:

    E_(s-1)(Q+c P^k)=E_(s-1)(Q)+c, c in C,
    J(P,Q+c P^k)=J(P,Q).

The first equality should follow from deg_y(P-D^r)<(r-1)v, which puts P^k-D^(rk) strictly below (rk-1)v. The operation is an actual invertible target shear and does not change the leading degree sv. For a native RNS pair it also preserves the full rectangular caps because k*r=s-1<s. It cannot create a constant Jacobian where none exists.

Consequently this resonant constant part must be fixed by an explicit normalization or quotiented out before asking for vanishing as a meaningful next obstruction. A theorem asserting raw E_(s-1)=0 for every full Keller input in this stratum would already imply that the entire stratum is empty, because the same hypotheses allow every c. This is not a known polynomial counterexample to a conditional universal vanishing theorem.

An additional quantitative prediction: for any Q in the monic frame,

    deg_y(Q-beta D^s)<= (s-1)v
      iff E_(s-1) is independent of y.

Thus the desired degree gap is weaker than E_(s-1)=0. If C0's scalar Faber expansion is available, the surviving constant channel is a complex scalar. Higher nonconstant coefficients or the nonresonant scalar channels remain genuine production obligations.

Falsifiers: the coefficient shifts by anything other than exactly c; the target operation changes P, its root, its native rectangle, or J; or the claimed equivalence ignores the exact lower block degree. Calibrate with actual monic polynomial inputs and arbitrary coprime r,s>1 satisfying the resonance, preserving the fact that none is asserted Keller. Keep zero coefficients and c=0. No actual solution or inverse is inferred from this gauge test.

OPEN
