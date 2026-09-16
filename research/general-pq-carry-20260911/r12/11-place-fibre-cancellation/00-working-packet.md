# R12-11 place/fibre cancellation working packet

Date: 2026-09-16. Worker: GPT-6 Astra Pro.
Branch: worker/r12-11-place-fibre-cancellation-20260916.
Base main: 4e547206fa4cb54efb3dbe521851959da1bd8575.
Only this worker branch is writable. No promotion on main is requested.

## Terminal claim

Derive a global, place-preserving consequence of the corrected Astra-B identity strong enough to be consumed by the stable-lattice/different route or the complete marked H9/H10 source system. Do not assume that the correction vanishes. The final unrestricted JC2 theorem remains the project target, with all four inverse identities.

## Established inputs and first reduction

For an actual finite Laurent source pair with J_(delta,t)(F,G)=c*t^p, c nonzero, take a normalized geometric component of the generic F fibre. At a place with v(t)=-b<0 and v(delta)=a>0, retain

    D=bW-aE,
    epsilon=v(F_delta)-a(mE-1)+bmW,
    C=(m-1/E)D-epsilon.

Algebraically C=(W/E)*v(t)-v(F_delta). Thus, for FIXED E,W on ONE function field, C is the coefficient of the rational principal divisor

    (1/E)*div(t^W/F_delta^E).

This is not a claim that each coefficient vanishes. The source gives dG=c*t^p/F_delta*dt. Both equations must be transported on the same normalized curve, not between unrelated angular roots.

## First gap

A principal-divisor sum is zero but has signed contributions. The next required construction is an effective finite-different divisor after removing ramification of the chart cover. Only that corrected divisor can be summed without cancellation. It is not yet proved to vanish for all actual terminal marked systems.

## Falsifiers and forbidden inferences

- Astra-B family F=delta^2*t^(2a+2)+t^2, G=delta^3*t^(3a+3)+(3/2)*delta*t^(a+3) has full source -3*t^(a+4), but C=1 at each t-pole over generic F. It must pass the corrected equations and fail C=0.
- A ramified chart covering of a genuine polynomial automorphism must not create a positive original-fibre different.
- A rational-mate source control may carry a positive different. It must not be called a polynomial Keller counterexample.
- No sign assumption on D, epsilon or C. No sum over only selected roots. No mixing valuations from different fields. No omission of t=0 places, finite t branch points, or chart ramification.
- Geometric normalization cannot prove literal coefficient-ring source nonmembership, especially on nonreduced bases. Any family-level lift must be written over its stated ring.

## Predictions before computation

1. Direct symbolic simplification gives E*C=v(t^W/F_delta^E).
2. For every tested rational generic-fibre parametrization, the entire correction divisor has degree zero, including finite places and infinity.
3. If pi:Y->X is the actual chart cover, G=Q composed with pi, and Q is finite at x=pi(s), then

       C_s+(p-W/E)*v_s(t)+ord_s(dt)-(e_s(pi)-1)
          =e_s(pi)*(e_x(Q)-1).

   The right side is nonnegative and divisible by e_s(pi). A test based on omitting e_s(pi)-1 must fail on a ramified automorphism chart.
4. Weighted pushforward divided by deg(pi) recovers the original finite different. Its geometric degree is 2g(X)-2+deg(Q)+number_of_Q_poles, not automatically zero.
5. The full Astra-B cancellation family obeys these global formulas and has a nonzero finite different on its normalized generic fibre. Its lack of original polynomial descent is essential.
6. Exact determinants/Fitting ideals can retain nilpotents whereas checking the valuation formula only on geometric fibres cannot.

Regression PASS will mean only that the written identities survive the listed controls. It is not a universal H9/H10 proof, independent review, repository-wide gate, or Lean verification.
