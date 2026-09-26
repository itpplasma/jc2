# Independent review: row-8c third-component geometry

24 September 2026. **VERDICT: PASS WITH SCOPE.** The frozen geometric argument is valid under its stated actual-source hypotheses. Chau's common-frame theorem is correctly applied to the third actual image component of the same Keller pair. The result is a necessary contact/intersection restriction; it does not exclude the third component or row 8c.

## Freeze verification

The base commit `061ec7d2c27abf19288bc585be142a29ab13d451` exists as a commit object. The candidate `result.md` SHA-256 is `73759b9fce18d08fe8323535364bd4360ba3afc312473b03803626825785e364`, and the prescribed `candidate.patch` SHA-256 is `16bfbeef2b81771dfa73e3bf0c849ac18c5728ab0047796966dede55dd83c54e`. Both match `freeze.json`. Every listed input hash also matches, including the canonical Chau PDF and all cited applications, reviews, and controls. The base is distinct from current HEAD, as recorded by the freeze; the exact candidate patch is the reproducibility artifact. No freeze discrepancy found.

## Projective expansion and contact identity (6)

In the chart (Y=1), the displayed equation (F_i(u,w)=0) has (F_{i,w}(0,0)=1), so its infinity branch is smooth and uniquely a graph. Expanding
\[
F_i=w(1-c_i u+O(uw,w))^2-\lambda^2(u-\beta_iw)(u-(\beta_i-\delta_i)w)^2
\]
with (w=O(u^3)), the second term is (-\lambda^2u^3+O(u^5)), while the first is (w-2c_iuw+O(u^5)). Thus
\(\psi_i(u)=\lambda^2u^3+2c_i\lambda^2u^4+O(u^5)\), as claimed.

For the third normalization, (u_3=p/q) has order (n) in τ and nonzero leading coefficient. The identity
\(w_3-\lambda^2u_3^3=R/q^3\) gives defect order (9n-\deg R), with infinite order for (R=0); since cancellation in (R)'s leading term gives \(\deg R<6n\), this order exceeds (3n). If (c_0\ne c_1), the two branch series first differ at order four. Below order (4n), both contacts with the third branch are exactly the common defect order. At order (4n), at least one fourth-order coefficient fails to cancel; above it, at least one (c_i\ne0) gives contact exactly (4n). This proves (6), including (R=0) and coefficient-cancellation cases. These orders are local intersection multiplicities because the split branches are smooth and the third parameter is its normalization parameter.

## Pullback relation (7) and coefficient split (8)

The degree of the projective image Γ₃ is (3n): the birational normalization has coordinate degrees (2n,3n), so a generic line pulls back to a degree-(3n) divisor. Pulling back a cubic therefore gives a section of degree (9n) on its normalization ℙ¹. Its affine zeros, counted with multiplicity, are exactly the finite intersections with Γᵢ; the zero at the unique parameter above infinity has order (9n-\deg h_i). The local intersection at infinity is this order, which proves (7). This remains valid when either curve is singular at a finite intersection, since pullback to normalization counts all branches with their intersection orders.

Using (1), the exact expansion is (h_i=R-2c_i pq+S_i), with \(\deg S_i\le4n\) and leading term of (pq) equal to (ab\xi^{5n}\). If \(\deg R<5n\), the (5n) coefficient is (-2c_iab), nonzero for at least one (i). If \(\deg R=5n\), the coefficients ([\xi^{5n}]R-2c_iab) cannot both vanish because (c_0\ne c_1). If \(\deg R>5n\), (R) leads both (h_i). Hence \(\max_i\deg h_i=\max(5n,\deg R)\), exactly (8). This agrees with (6) and (7); no unproved inference from a single intersection to both is used.

## Distinct-image residual case and source applicability

When (c_0=c_1), distinctness of the split images makes (m=\operatorname{ord}(\psi_0-\psi_1)) finite. The order comparison along (u_3) gives order (nm) for their branch-series difference. The valuation inequality \(\min_i I_i\le nm\) follows, and (7) then gives \(\max_i\deg h_i\ge n(9-m)\). If the two contacts differ, the smaller order equals the difference order, giving equality. The bounds (5\le m\le9) use (4) and the degree-nine Bezout bound at the common infinity point. This is a separate, weaker statement; at (m=9) it supplies only a zero lower bound. The packet correctly does not treat it as an exclusion or claim that the common-(c) case is impossible.

The frozen Chau source theorem says that, in one fixed ordered target frame, all actual nonproper components of one Keller map have normalization degrees on one primitive ray and one common weighted leading invariant. The canonical PDF's Theorem 1, equation (2), directly gives this: its polynomial parametrizations have leading coefficients (A,B) and exponents (m_i d,m_i e); factoring each through its birational normalization gives degrees ((2n,3n)) and invariant (b^2/a^3=B^2/A^3=\lambda^2). The application therefore uses the theorem's equation-(2) direction and not the paper's inconsistent printed corollary coefficient direction. The split curves have these exact forms in the same ((X,Y)=(P,Q)) frame. The cited split application supplies two actual index-three primes, and the cited actual-adapter result ensures that in the distinct-image case there is an additional active image component. Selecting that component keeps the same source and frame; all other active components and primes remain present. The geometric argument needs no completeness assumption about a three-curve model.

## Scope and first gap

No invalid bridge found in the claimed derivations or Chau application. The only strategic gap is the one stated by the author: the full source has not supplied an incompatible bound/value for the affine intersection divisors (or the relevant subleading normalization coefficients). The (c_0=c_1) distinct-image subcase remains particularly weak when (m=9). These restrictions do not contradict the full polynomial Jacobian identity and do not establish a row-8c or JC2 conclusion.

**Disposition: INDEPENDENT-PASS-WITH-SCOPE** for the frozen necessary-condition theorem only.
