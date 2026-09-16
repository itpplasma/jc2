# R11 Astra B: contact deformation exterior-derivative sign

2026-09-16. Decision: FOLLOW THROUGH with mandatory reading; no new universal theorem.
Evidence: AUTHOR PROOF of an elementary sign correction, independent review pending.

Main re-fetched: a193e0c5d630d84994d939c7e5daba4eb4915003.
Relevant sibling ref re-fetched: worker/r9-05-h10-universal-20260915 at 189826fa435e7256af6b784ff1f96c90374197cd, the integrated source pin.
Only this R11 Astra B branch is written.

## Exact source and correction

Source: research/general-pq-carry-20260911/r9/05-h10-universal/18-terminal-contact-deformation-complex-gpt-5-6-sol-20260916.md, blob ebe30d186e5754207257e448679063c1f94f6270, equation (7).

Its conventions are J(F,G)=F_v G_tau-F_tau G_v and orientation dv wedge d tau. Let s=mD, q=nD, T=s+q, F0=h(v)tau^s, G0=k(v)tau^q, deltaF=f(v)tau^(s-r), deltaG=g(v)tau^(q-r). The one-form in equation (6) is exactly

    alpha_r = deltaF*dG0-deltaG*dF0.

Consequently

    d alpha_r
      = d(deltaF) wedge dG0 - d(deltaG) wedge dF0
      = [J(deltaF,G0)+J(F0,deltaG)] dv wedge d tau
      = L_r(f,g)*tau^(T-r-1) dv wedge d tau.

The sign is POSITIVE, not the negative sign printed in source equation (7). In coordinates the coefficient is

    D*(n*f'*k+n*f*k'-m*g'*h-m*g*h')
      -(T-r)*(f*k'-g*h')
    = nD*k*f'-(mD-r)*k'*f+(nD-r)*h'*g-mD*h*g'.

The closedness criterion L_r=0, nonresonant primitive formula, and displayed kernel parametrizations are unchanged by this correction. This is not a falsification of those scoped kernel results and is not H9/H10 closure.

No computation has been executed here. The later independently implemented exact checker will compare exterior differentiation directly to the variation of the full Jacobian, so both signs are tested by separate formulas.

## Clarification for later use

The resonant primitive q(v) in the source's equations (19)--(20) is defined only modulo a constant; its derivative q' is an unrestricted polynomial. A parametrization that uses q itself must quotient by constants. Also v -> v+epsilon*tau^(-T) is a valid Laurent-chart volume-preserving transformation, not automatically an original polynomial source automorphism: with x=A(tau)+v*tau^R and R-T=H, it sends x to x+epsilon*tau^H=x+epsilon/y. The source already warns against importing formal normalizations as polynomial source maps; that warning is retained.

## Next executable step

Continue the mandatory sequence with R9-05 files 19,21,22,24, then all of G--J and the outstanding earlier display seams/checkers. Write the global synthesis only after that audit. No local kernel/cohomology result is being silently promoted to a descended polynomial normalization.
