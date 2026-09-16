# R9-07 predictions before the `b=c=0, m!=0` projective-boundary calculation

Status: PREDICTIONS ONLY. This checkpoint precedes the exact symbolic axis calculation.

## Why this boundary matters

On the fixed homogeneous source fibre

    c^p=psi0*b^(p-1),    psi0!=0,

any projective limit with `b=0` also has `c=0`. In the `m!=0` chart this is the `chi=m^p/b^d=infinity` boundary. If the full residual system were empty there, it would be evidence toward torsion of the fixed-source module over `K[chi]`; if the boundary contains residual solutions, that shortcut is falsified.

## Exact axis forced by weights

Assume

    m=q(0)!=0,
    b=A'(0)=0,
    c=[y^2]A=0,

and all positive-drop coordinates vanish. Then weighted homogeneity forces

    q=y^d+m,

    A=lambda*y^(2d)+a*m*y^d-m^2/4,                         (1)

where `lambda` is one of the two legal leading roots and `a` is the only possible middle coefficient. This is the complete axis ansatz, not a finite truncation.

The corrected scalar equation on this boundary is

    6(A-q^2/4+m*q/4)^2-4yAA'-6(m*q/4)^2=0.                (2)

Set `t=y^d`; then (2) becomes a degree-four polynomial identity in `t`, so the axis is decidable by finitely many symbolic coefficient equations for arbitrary `d`.

## Predictions

1. The `t^4` equation is exactly the usual legal leading equation for `lambda` and introduces no new obstruction.
2. The `t^3*m` equation uniquely determines `a` as a rational function of `d,lambda`.
3. I predict that one of the remaining `t^2*m^2` or `t*m^3` equations is nonzero at both legal leading roots for all `d>=5`, so the `b=c=0,m!=0` axis is empty.
4. FALSIFIER: if all coefficients vanish for a legal `lambda,a`, then the chi=infinity boundary is genuinely nonempty and cannot be used to prove torsion/finite support of the actual-source quotient. Such a solution is only a residual boundary solution, not a B16 counterexample because `b=0` lies outside the actual source open.

## Computation contract

Only exact symbolic expansion of (2) after `t=y^d`; no Groebner basis, no finite-d extrapolation. Any surviving family or failed prediction is committed immediately before further use.

## PERSISTENCE DECISION

FOLLOW THROUGH. Next executable step: solve the five coefficient equations in `t` algebraically modulo the legal leading quadratic and record whether the projective boundary is empty or provides a genuine degeneration.
