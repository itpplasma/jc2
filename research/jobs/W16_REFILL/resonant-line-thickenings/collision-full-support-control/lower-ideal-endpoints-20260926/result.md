# Lower-row/order-six ideal with moving collision endpoints

**Disposition: precise block.** The fixed collision fiber and its endpoint-motion equations are determined exactly. The requested all-parameter order-six compatibility ideal over lower-row solutions is not classified here; neither the bounded-family samples nor the fixed-fiber rank defect imply emptiness. No source-wide degree bounds for the coefficient jets are available in the capsule inputs.

## Exact endpoint equations and strata

For the fixed line pair in the parent capsule, the collision is at `(s,t1,t2)=(0,1,-1)`. The divided-difference endpoint matrix is

```text
M = [[3,1],[83/16,37/16]],  det(M)=D=7/4.
```
Thus the formal implicit-function equations `F(s,t1,t2)=G(s,t1,t2)=0` have a unique formal solution `(t1(s),t2(s))` through `(1,-1)` for any prescribed coefficient arrays with the given constant row. At first order this reads

```text
M (tau1,tau2)^T = -(F_s,G_s)^T at (0,1,-1).
```

This handles all moving endpoint equations on this fixed fiber. It adds no constraint to the lower coefficient arrays because the endpoint velocities solve uniquely for any first jet. For a general collision endpoint fiber the equations that must be retained are

```text
F=G=0,
F_s + F_1*t1' + F_2*t2' = 0,
G_s + G_1*t1' + G_2*t2' = 0,
D=F_1*G_2-F_2*G_1.
```
On `D!=0`, solve by Cramer's rule. On `D=0`, retain both undivided linear equations and the determinant equation; do not divide by `D` or infer that a branch has no motion. This capsule's numerical endpoint result establishes only its fixed fiber's `D!=0` stratum, not the singular/ramified `D=0` locus for other endpoints or other lower rows.

## Lower-row solution and compatibility ideal still required

The current verifier sequentially chooses one rational solution at each order and sets its free coordinates to zero. Its bounded family audit then samples twelve coordinate directions and two mixed assignments among the resulting parameters `(v5,v6,v7,b5,b6,b7,h5,h6,h7,f5,f6,f7)`. Those are fibers, not a solution of the joint lower-row ideal or a stratification of the order-six compatibility locus.

The missing calculation is to retain these lower-row free coordinates symbolically while imposing, on one coefficient array, every equation

```text
[s^i t^j](Q^2-P^3)=0     (i=0..5, j=9..degree_t([s^i](Q^2-P^3)))
[s^i t^j](P_s Q_t-P_t Q_s-1)=0 (i=0..4, all j),
```
together with literal source-ring membership and the moving-endpoint equations. For every solution of that lower ideal, form the unrestricted degree-compatible order-six system consisting of the complete Jacobian row `[s^5](J-1)=0` and every forbidden power row `[s^6 t^j](Q^2-P^3)=0`. The repair fiber is consistent exactly when the augmented matrix has the coefficient-matrix rank; equivalently all left-kernel compatibility polynomials vanish. The joint ideal is the lower-row ideal plus those compatibility polynomials, saturated by the applicable leading-profile and endpoint off-diagonal conditions, with the `D=0` component retained separately using the undivided endpoint equations.

No complete coefficient-degree bounds from source admission have been established for these arrays. The old order-six calculation's caps follow only for its displayed fixed jets and terminal profile. Therefore even an elimination result under those caps would remain conditional until a source-derived bound proves that every admitted array is included. I attempted direct symbolic substitution into the existing full-expansion verifier; it stalled while expanding symbolic lower-jet rows and was interrupted. No all-parameter rank or ideal claim is made.

## Reproducibility and provenance

The exact fixed-fiber endpoint equations are in `../order-six-moving-endpoints-20260926/verify_moving_endpoints.py`; the baseline lower-row and repair construction is `../verify_repair.py`; sampled bounded-family assignments are in `../verify_lower_jet_variants.py`. Their reported scopes and hashes are frozen in the corresponding `freeze.json` files. This note records the unresolved ideal and stratum boundary; it does not modify or promote those results.
