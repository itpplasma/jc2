# Predictions: mixed cubic cyclic prefix — 16 September 2026

Author: GPT-6 Astra Pro. Status: PREDICTIONS, not a theorem. Terminal target remains the unrestricted all-d residual/B16 statement of the continuation packet.

## Candidate structural step

For d=3s, s>=3, retain the entire cyclic section

    q(y)=y^(3s)+u*y^(2s)+v*y^s+m,
    weights(u,v,m)=(s,2s,3s).

This retains two distinct positive-drop coordinates and the constant simultaneously. It is not an axis test, nor is it the full unrestricted coefficient ring. Both leading roots remain.

Set Z=y^s and w^2=9s, lambda=3/[4(3-2w)]. Weighted descent should force A=A0(Z), deg A0=6, A0(0)=-m^2/4. Since s>=3, b=eta=0 identically in this section. The equation is

    6*(A0-q0^2/4+m*q0/4)^2 -4*s*Z*A0*A0' -6*(m*q0/4)^2=0.

P1: killing the Z^11,...,Z^7 rows solves exactly five A0 coefficients with scalar pivots; the top row vanishes by the leading-root relation.
P2: the ACTUAL prefix has exactly three possibly nonzero rows here: [Z^6]E, [Z^5]E, [Z^4]E, of rescaled weights 6,7,8. No lower row may be used to prove prefix CI.
P3 (to test, not assume): these three literal prefix polynomials have only the origin as a common zero for every integer s>=3 and both w roots. A certificate must control mixed (u,v,m), including u=0, v=0 and m=0. Parameter denominators must be retained and checked.

## Test and falsifiers

Construct the rows from direct multiplication of the original square and independently from the descending coefficient equation. Seek an exact determinant/resultant over Q(w), then certify its nonvanishing at w=+/-3*sqrt(s), s>=3. A modular test only chooses a candidate minor; it never proves the all-s assertion. Any parameter zero left by elimination must be treated, not localized away.

A complete cyclic solution would refute this boundary claim. Failure of one chosen minor does not refute the claim; it triggers a different minor or an exact chart calculation. The earlier half-index two-parameter section is already covered by r8-ci-halfdegree-section-gpt-6-astra-pro-20260916.md and is not claimed as a new result.
