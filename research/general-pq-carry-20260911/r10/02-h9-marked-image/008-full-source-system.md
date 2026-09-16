# Complete finite source system after exact marked-image elimination

Evidence: finite exact computation, NOT arbitrary-corner exclusion. Independent review pending.
Decision: FOLLOW THROUGH on the full source equations, not a selected residual window.

The 197-coordinate affine fibre of 007 has now been substituted into every normal-basis bracket coefficient using the exact structure constants of 004. Coefficients are computed in

    E=Q[beta]/(54 beta^2-36 beta+5),
    kappa=-beta*(4 beta/9-4/81).

Both algebraic beta roots are retained: no numerical root was chosen. The coefficient relation is the actual contact relation, not a generic localization.

The complete resulting source residual has:

- 1012 nonzero coefficient equations;
- 132 equations of degree one in the free coefficients;
- 880 equations of degree two;
- 171318 nonzero terms across all equations.

Every omitted coefficient row is identically zero by exact arithmetic, not dropped as unnecessary. The underlying construction spans the entire ordinary source Jacobian rectangle; basis conversion is invertible.

## Independent control evaluation

The original R9-02 source polynomials were expanded into X=x-1 and v=X*y^4-1, their free coordinates were read from the identity rows of the affine parametrization, and ALL 1012 equations were evaluated. Exactly two normal-basis rows are nonzero:

    residual_(0,0,1)=kappa,
    residual_(0,4,0)=kappa.

This is exactly

    J(P,Q)-kappa=kappa*(v+y^4)=kappa*(x*y^4-1).

Thus both offending source rows survived the full coefficient construction. This is a control against accidentally certifying the known non-Keller pair; it does not prove that every other point of the fibre has the same residual.

## Permitted next eliminations

A constant coefficient a+b*beta has conjugate a+(2/3)b-b*beta and norm

    a^2+(2/3)ab+(5/54)b^2.

For a nonzero rational pair (a,b), this norm is nonzero: otherwise beta would be rational, contradicting the irreducible discriminant-squareclass 6 of its defining quadratic. Its inverse is therefore

    (a+(2/3)b-b*beta)/(a^2+(2/3)ab+(5/54)b^2).

Any future pivot must be of this constant type, and its product with the proposed inverse is checked exactly. No free-variable coefficient, generic determinant, beta embedding, or unproved root scalar may be inverted. Every quadratic equation must be substituted and retained after the linear rows are solved.

No unit-ideal certificate or complete finite-family exclusion is claimed at this checkpoint, and none of these finite counts proves UniversalCollapse.
