# Collision-preserving refinement of the hostile native control

17 September 2026. Prediction before native expansion/replay of this refinement. Terminal verdict: **OPEN**.

## MECHANISM AND WHY THE FIRST CONTROLS ARE NOT ENOUGH

F1/F2 in note 02 have injective restrictions to the coordinate axes. Therefore, under a hypothetical FULL Keller identity, the one-line theorem would already exclude their nondivisible degrees. They remain valid falsifiers of congruence-to-equality, but are not models of every additional necessary condition in the current survivor.

To avoid that particular weakness, prescribe two genuinely noninjective, immersive axis curves, retaining J=1 along each entire axis and an actual finite same-x collision. The new control tests whether simultaneous leading rows, axis equations and repeated-face information alone can eliminate a collision before the full interior Jacobian is checked.

This is a negative-control construction, not an attempted promotion of a polynomial with nonconstant Jacobian to a Keller counterexample. It addresses historical failed shapes 3,5,7,12,15. It does not claim to satisfy the entire opposite-edge tower or to be globally critical-point-free.

## FIRST CONSTRUCTION TO REPLAY

Put

    p(t)=t^2-t,
    q(t)=2t^3-3t^2+t,
    A(x,y)=52*x-26+(176/3)*y,
    B(x,y)=32-156*x+156*x^2-249*y+264*y^2,

    U=p(x)-2*p(y)+x*y*A(x,y),
    V=q(x)-3*q(y)+x*y*B(x,y).

The boundary jets were chosen to satisfy the polynomial Bezout conditions for the two nodal axis parametrizations. The exact prediction is

    J(U,V)(x,0)=1,
    J(U,V)(0,y)=1,
    J(U,V) != 1.

Both axes map noninjectively: (0,0),(1,0),(0,1) all have the same target (0,0), while the Jacobian at each is predicted to be one. The x=0 axis gives an actual same-x collision, not merely a collision in an auxiliary normalization.

To avoid tying the test to a small fixed degree sector, set for EVERY m>=2

    u=m+1, v=m+3,
    H_m=x^(m-1)*y^(m+1)*((x*y)^2+1),
    P=H_m^r+U,
    Q=H_m^s+V,
    1<r<s.

Prediction: these remain finite original polynomials in the literal (u,v;r,s) rectangles, have primitive x/y supports and monomial boundary roots, and retain the three displayed collisions and both full native axis equations. Their first signed face is

    G_P(X)=[X^(m-1)*(X^2+1)]^r,
    G_Q(X)=[X^(m-1)*(X^2+1)]^s.

All assertions are to be checked in the actual native polynomials, not through an assumed root-coordinate change.

## FALSIFIER AND EXPECTED FAILED ROW

The expected leading nonconstant native Jacobian coefficients are

    [x^(u*s+1)](J(P,Q)-1)
       =s*y^(v*s-1)*(2*v+52*(2*v-u)*y),

    [y^(v*s+1)](J(P,Q)-1)
       =s*x^(u*s-1)*(4*u+(176/3)*(v-2*u)*x).

Both are nonzero for m>=2. Thus the first nonzero high-edge row should occur at index ur-2 in the x-edge ordering and vr-2 in the y-edge ordering, counting from index zero at degree u(r+s)-1 or v(r+s)-1 respectively.

A mismatch in any axis, collision, support, coefficient or row-index identity defeats this predicted control as written. If these identities hold, the construction refutes a FIXED-depth leading-row/axis-only exclusion, not an all-row theorem or a bound depending on u,v,r,s. It deliberately does not satisfy the full Keller identity.

The same m-family also generalizes F1/F2; their first failing row indices are predicted to be ur-1 and vr-1. The zero-face normal jet depth and the native high-edge row depth are distinct and will be reported separately.

## TERMINAL COMPOSITION

Had an exact expansion produced J(P,Q)=1, the displayed collision would immediately supply the required original-plane noninvertibility certificate, followed by independent replay. The prediction instead specifies the exact nonconstant row expected to prevent that outcome.

No claim that all possible new invariants fail follows from this control. It isolates the need for the unbounded interior coupling, while retaining more actual native constraints than a purely local symplectic-gluing model.

OPEN
