# Independent Luna Low review

25 September 2026. **PASS WITH SCOPE.**

## Verdict

The finite-jet source-ring claim and its recursive finite-order Jacobian construction are valid for the specified two charts, with the degree qualification stated in the result. The construction yields, for each finite order, a pair in the original source polynomial ring. It does not yield one fixed exact Keller pair, a polynomial formal limit, a full-normalizer result, or a JC2 conclusion.

## Algebra audit

The displayed expressions (3) expand correctly as polynomials in (x,y). Substitution into both charts gives the stated polynomial restrictions and chart expressions, so (e_1,a,b,e_0,u_0,u_1) lie in (B=A\cap\mathbb C[x,y]) and have restrictions ((0,1),(1,0),(w_0,0),(0,w_1)) as claimed. Formula (4) then gives an element of (B) restricting to any prescribed pair ((p(w_0),q(w_1))).

For a target jet, applying (4) to each coefficient polynomial and summing (t^kF_k) is valid because (t=xy\in B). The coefficient at order (k) is the desired boundary polynomial; all other terms in (F_k) have at least one additional (t)-factor. Terms with (k\ge N) vanish in the quotient. This proves the asserted simultaneous surjectivity in (B), not merely in the common chart ring (A).

For initialization, the Bezout relation gives
\[
a_iq_i'-b_ip_i'=-1/3,
\]
so the leading chart Jacobian coefficient is (-t^2), matching (dx\wedge dy=-t^2D_i^{-1}dt\wedge dw_i) to the claimed leading order. At a marked root the target cubic's differential is a nonzero normal covector to the boundary curve, while the correction vector ((a_i,b_i)) is transverse since its determinant with the boundary tangent is nonzero. Thus its (t^3) normal coefficient is nonzero, preserving the stated local adapters at initialization; the double contact is retained by preserving the full boundary map.

At induction order (n\ge3), the lifted corrections have no boundary value. In (dP\wedge dQ), their only order-(n) contributions are
\[
(n+1)t^n(\alpha_iq_i'-\beta_ip_i')=-t^nR_{i,n}.
\]
Terms involving tangential derivatives of a correction, positive-(t) terms of the current pair, or products of corrections occur at higher order. Since (D_i\equiv1\pmod t), chart coefficients of the error are polynomial in (w_i) at each finite order and can be lifted by (4). Induction therefore cancels both chart errors simultaneously through any finite requested order. Corrections start at (t^4), preserving boundary maps and the initialized (t^3) adapters.

The degree discussion is appropriately qualified. Expanding (D_i^{a-b}) (including negative powers as formal (t)-series) shows that a coefficient at order (r) has (w_i)-degree at most (d+\lfloor r/2\rfloor) for a source polynomial of degree (d); the convolution in the Jacobian gives the stated coarse bound (6). Applying the explicit lift to those corrections gives an (N)-dependent recurrence, not a uniform degree ceiling. This does not support a fixed-degree or exact global conclusion.

## Scope and first missing bridge

There is no invalid bridge within the finite-jet argument. Its first missing implication is from separate finite-order source-polynomial pairs to one fixed source-polynomial pair satisfying (dP\wedge dQ=dx\wedge dy) globally (or to a polynomial compatible limit). The stage-dependent construction supplies no compactness or bounded-degree argument. The specified two charts also are not proved to exhaust the full normalizer, and no global retained, missing, or exceptional-prime constraints are imposed. No valid suffix beyond the finite-order claims is asserted.

## Freeze note

The four theorem/review inputs listed in the author freeze match their hashes at base `2bbc15bc041e8fed4a4b961c449d4336924e81e5`. The proof-graph context pin is non-premise context and matches workspace HEAD `99e6908c17286b38e0cc497e09fe5fe709efb00a`. Review freeze records these exact inputs and the untracked candidate/result hashes.
