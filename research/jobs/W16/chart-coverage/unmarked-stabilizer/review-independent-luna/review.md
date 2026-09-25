# Independent review: W16 unmarked-stabilizer control

**Disposition: the narrowed control is valid, with a harmless asymptotic-order typo in the displayed U expansion.** This result does not establish a stabilizer statement for an actual Keller pair.

## Provenance

I independently checked the frozen result and every input listed in `freeze.json`. All SHA-256 digests match; the recorded base commit `638e6689db33b17fec5a14e9947e5e32feec6b5d` exists. The reviewed inputs support the stated selected q=1, e=2, n=3, beta(w)=w chart and explicitly leave the unmarked literal target-ring stabilizer unresolved. This review does not alter the result, freeze, graph, queue, or plan.

## Algebra audit

For m>=1, set X=-x-2y^m, Y=y. In coordinates z=x+y^m, the map is (z,y)->(-z,y); it is a polynomial involution. It does not preserve C[x] over C: X is not in C[x], since its y^m coefficient is nonzero, so phi(C[x]) != C[x].

In the selected chart x=u^(-1), y=u^3*c-u^2=u^2*(u*c-1),

    X=-u^(-1)*(1+2*u*y^m),    u*y^m=u^(2m+1)*(u*c-1)^m.

Thus X has a simple pole and U=X^(-1)=-u*(1+O(u^(2m+1)))=-u+O(u^(2m+2)). For the second chart coordinate, direct expansion gives

    C=X^3*Y+X=-c-6*x^2*y^(m+1)-12*x*y^(2m+1)-8*y^(3m+1)-2*y^m.

The four correction terms have u-orders 2m, 4m+1, 6m+2, 2m, respectively. Hence C=-c+O(u^(2m)). These expansions give a formal local coordinate change along the generic boundary: U(0,c)=0, dU/du at u=0 is -1, and the residue coordinate is C(0,c)=-c, with derivative -1. It preserves the boundary valuation. Equivalently, the induced automorphism of the function field preserves this divisorial valuation; for every nonzero polynomial f in S, v(phi_m(f))=v(f).

The packet writes U=-u(1+O(u^(2m+1))), which is correct as a factored expression, and then U=-u+O(u^2), which is true but imprecise. The sharper additive bound is O(u^(2m+2)). This does not affect invertibility or the valuation argument.

## Scope check

The construction proves a control only for phi in Aut(S) preserving the selected v while moving C[x]. It does not show phi(R)=R for R=C[P,Q] from an actual admitted pair. The result labels that literal target-ring condition unresolved throughout, and does not claim an actual-pair counterexample or an actual-pair stabilizer theorem. Its stated conclusion is appropriately limited: S plus the marked valuation alone cannot force fibration preservation; the beta-orbit argument therefore cannot derive its marked-fibration premise from those two data alone.
