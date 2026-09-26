# Lead audit: monomial Kummer-return band

**Verdict: valid for (d\ge3); (d=2,r=1) remains open.** I checked the Jacobian expansion from (P=U^2+H), (V=U^3+\frac32UH+\frac38C), (C=[H^2/U]_+), and (W=V+bU). The identity reduces to

\[
J(P,W)=\frac32H J(H,U)+\frac38J(P,C)+bJ(H,U).
\]

For (U=At^d, H=Bt^r, C=(B^2/A)t^{2r-d}), the degree (d+2r-1) coefficient cancels exactly using (2r-d=l) and (D=B^2/A). The two remaining exponents are (d+r-1) and (3r-d-1), separated by (2(d-r)>0). For (d\ge3) and (\lceil d/2\rceil\le r\le d-1), both are positive, so this coefficient shape cannot yield (J(P,W)=\kappa\ne0).

The worker's proposed (d=2,r=1) membership exclusion used an incorrect chart power. Under (t=u^3c-u^2), the coefficient of (c^4) in (A(1/u)^2t^4) is (u^{12}A(1/u)^2), so that row alone gives (\deg A\le6), not (\le2). The constant-(c) row may also have cancellations. I asked the worker to retract this extension unless it can be repaired from all exact membership rows. Until then (d=2,r=1) and all lower-(t)-coefficient arrays remain unresolved.

This is a same-pair obstruction only for the monomial leading shape and (d\ge3); it does not establish the general fixed-P consistency criterion or W16. No parent promotion is made.

Review base: `cad573c12911ab688aa21afc9cea734e9539237a`.
