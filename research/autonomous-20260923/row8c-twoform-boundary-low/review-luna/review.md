# Independent Luna review: exact formal Keller data on the non-stub boundary

23 September 2026. Fresh independent proof audit.

## Frozen inputs

- Base: `8405747c9dff3006d04e67b096a7469248a11717`.
- Frozen packet patch SHA-256: `82e3eb124ad4305e78e569517eebdb5de471cf4339a79cfd379a3cef144c0d37` (matches `frozen.patch`).
- Candidate proof SHA-256: `8d7d24aae5aa07c0b066bb03c8af2e4f725ab58386b48f987752b4869bb8f3b6`.
- Reused non-stub proof/review SHA-256: `c95c95e05b2590a45f86ed789867decc7fe9b041785d66225f657342551f7a6e` / `e947a15e1cc8989c4fc7b2e9fefe25212565798661a47c0fb82d1ce3a3c562e6`.
- Reused short-stub theorem/review SHA-256: `2ebc63f5c03263bb6d67061e6530a548a206321e791f99658433023cd840273f` / `0bfc821f6212f4bbe1e2f71f8733c550d2fd16d8cf1a0ec0de95946f0c91e286`.

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE** for the stated local/finite-jet route kill. The formal pair is well-defined on the completion along the entire retained leaf, has exact nonzero formal Jacobian equal to the original volume form, and has the claimed nodal restriction and transverse order three. Its polynomial truncations give the claimed arbitrarily high finite Jacobian jets while remaining original-plane polynomials with the same boundary restriction. Combined with the already reviewed intrinsic coordinate-pole obstruction, this refutes the implication from those listed local/formal data to marked short-stub production.

No bad bridge found in the reviewed scope. The example is not an actual polynomial Keller pair: no truncation is asserted to have globally constant Jacobian. It supplies neither a global finite normalization nor the row-8c cable and marked-cover data.

## Reconstruction of the formal pair

On the source chart `x=a^-3 b^-1`, `y=a^5 b^2`, with `b=1+ac`, direct multiplication gives

`G=x^2y(x^5y^3-1)=c`, and `H=x^3y^2=a(1+ac)=a+ca^2`.

These are original-plane polynomials. The change from `a` to `H` is invertible in the `a`-adic completion over `C[c]`: recursively solving `H=a+ca^2` gives `a` as a series in `H` with polynomial-in-`c` coefficients. Thus `C[c][[a]]=C[G][[H]]` as the displayed topological rings. This assertion is formal along the whole `M°`; it makes no claim that `C[G,H]=C[x,y]` or that the coordinate change is a polynomial automorphism.

Let `t` be determined by `t-t^2/(4 eta^2)=a^3`, with `eta != 0`. Since the derivative of the left side with respect to `t` is a unit at `t=0`, there is a unique solution in `a^3 C[[a]]`; explicitly it is `2 eta^2(1-sqrt(1-a^3/eta^2))` with the specified square root. With

`P=c^2-t/(3 eta)`, `Q=c^3+eta c-tc/(2 eta)`,

the determinant in coordinates `(t,c)` is `-1/3+t/(6 eta^2)`. Differentiating the defining equation yields `(1-t/(2 eta^2))dt=3a^2 da`; cancellation of the unit factor proves `dP wedge dQ=-a^2 da wedge dc=dx wedge dy` exactly. The determinant is nonzero, so the formal functions are algebraically independent in characteristic zero.

At `a=0`, the restriction is `(c^2,c^3+eta c)`. Its derivative is `(2c,3c^2+eta)`, which never vanishes. Distinct parameters have the same image only for `c,-c` with `c^2=-eta`; these are distinct nonzero parameters, and their tangent vectors are independent (their determinant is nonzero). Thus the only singularity is an ordinary node. At every `c0`, the map `(t,c)->(P,Q)` has determinant `-1/3` at `t=0`, so it is a formal local isomorphism there. Since `t=a^3` times an `a`-adic unit, a formal cube-root change in the transverse parameter identifies the source-to-image-branch normal map with degree three. The node's two preimage branches are checked separately; no global sheet assertion is used.

## Original-polynomial truncation and error order

Substituting the recursive series `a(H,G)` gives both functions in `C[G][[H]]`. Their truncations `P_N,Q_N` through powers `<N` are polynomials in the original polynomials `G,H`, hence elements of `C[x,y]`. Their errors are in `H^N C[G][[H]]`; because `H=a(1+ac)` and `1+ac` is an `a`-adic unit, they lie in `a^N C[c][[a]]`. At `a=0`, every truncation has the same restriction `(c^2,c^3+eta c)`.

For an error `Delta` in `a^N C[c][[a]]`, `partial_a Delta` has order at least `N-1` and `partial_c Delta` at least `N`. The exact formal pair and its first derivatives have nonnegative `a`-order. Expanding the wedge product difference therefore gives

`dP_N wedge dQ_N - dP wedge dQ in a^(N-1) C[c][[a]] da wedge dc`.

Dividing by `dx wedge dy=-a^2 da wedge dc` gives `J_xy(P_N,Q_N)-1 in a^(N-3) C[c][[a]]`. For any `K>=1`, `N=K+3` consequently gives an original-plane polynomial pair with Jacobian error valuation at least `K` along `M`. Its Jacobian itself is nonzero because it equals `1` modulo the positive-valuation ideal. For `N>=4`, the `H^3` transverse term, which is the first nonzero transverse term because `t=H^3+O(H^4)`, is retained; its coefficient is transverse to the boundary-curve tangent, so the truncation still has local normal degree three at every point of `M°`.

This estimate is exact in the completed local ring and does not assert that `J_xy(P_N,Q_N)` is globally constant or that `J_xy(P_N,Q_N)-1` is a nonzero polynomial. The latter could vanish identically for some truncation without affecting the stated jet conclusion.

## Carrier, closest controls, and limits

The underlying completion and valuation are the reviewed non-stub control: its marked leaf has `ord_M(dx wedge dy)=2`, `M°=A1`, and no original-plane polynomial coordinate has pole order one at `M`. The reviewed short-stub theorem would produce such a coordinate if the same normalized valuation were retained in a short stub. The current formal pair improves the old dependent outputs `G^2,G^3` by adding exact formal volume preservation, algebraic independence, a nodal degree-(2,3) boundary map, and local normal degree three; it does not erase the valuation obstruction. Thus it specifically defeats an inference based on these whole-leaf formal data or any fixed finite Jacobian jet.

The hostile three-dimensional normalization control in `docs/control-normalization.md` shows why smooth finite normalization and related dimension-free normalization heuristics do not themselves imply degree one. The present argument uses a smooth surface completion of the original plane, its divisorial valuation, and the reviewed plane-coordinate theorem; it makes no such dimension-free implication and does not invert that control.

The exact reviewed-scope conclusion is only that local/formal or finite-jet substitutes for global joint polynomiality cannot force the marked stub from the listed premises. A global constant-Jacobian Keller pair, compatible finite normalization, actual cable covering, and marked peripheral data remain absent. No row-8c cell, actual Keller source, or unrestricted JC2 claim is excluded or realized.

VERDICT: INDEPENDENT-PASS-WITH-SCOPE
REVIEWED SCOPE: Exact formal pair on the whole retained `M°`; polynomial approximants and their `N-3` Jacobian-error bound; failure of the listed local/finite-jet premises to force this valuation's short stub.
FIRST BAD BRIDGE: none.
EVIDENCE: Direct formal-coordinate inversion, exact differential computation, nodal and normal-degree checks, and the `a`-adic derivative-order estimate above; the intrinsic valuation obstruction and conditional short-stub coordinate theorem are used at their independently reviewed frozen hypotheses.
REPLACEMENT ARGUMENT: none needed.
CONDITIONAL SUFFIX THAT SURVIVES: Any route using actual global constant Jacobian and the marked finite covering remains open; the short-stub coordinate and E1 estimate remain valid conditional on their actual short-stub hypotheses.
UNNECESSARY DEPENDENCIES: None of the three-dimensional normalization calculation is used in the proof; it is only a hostile scope check.
NON-CLAIMS: No actual Keller pair or global map is exhibited; no global row-8c source/cable hypothesis is admitted; no row-8c cell or JC2 is resolved.
REOPENING CONDITION: Supply a new implication using global polynomiality/constant Jacobian or actual marked finite-covering compatibility, beyond the local data and fixed-order jets tested here.
