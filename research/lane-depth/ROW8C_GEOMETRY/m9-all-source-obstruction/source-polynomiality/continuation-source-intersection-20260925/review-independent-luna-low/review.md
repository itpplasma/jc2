# Independent Luna Low review: embedded source intersection

25 September 2026. **PASS-WITH-SCOPE.** The valuation characterization, coefficient formulas, chart substitutions, and boundary-surjectivity construction check out for the specified two-chart carrier. This realizes arbitrary pairs of polynomial boundary maps by elements of the embedded source ring on that carrier. It neither imposes the exact Jacobian nor proves the two charts exhaust the normalizer.

## Freeze and provenance

The author freeze names base commit `5c9c0c366e59439176a9131c6fcb939174ffd7f8`; the shared checkout is now at `8a44db0c56751685010244fb8eb0c421b243ad39`. I verified each of its ten source pins twice: the live file hash and `git show <base>:<path>` both equal the recorded digest. The candidate `result.md` hash is `ae42573acc610f467e7117c3a65eb21babbd74c779fd8b96ae7d18073c43bc42`; `candidate.patch` hash is `ac55098c09621f24cde850a00ee3c7ba1a907d7c250b661690c23a113c0f9e7d`. All match the author freeze. The review freeze records the full digest ledger.

## Valuation characterization and coefficient formulas

For each chart, the source substitution sends a polynomial (F(x,y)) to an element of
\(\mathbb C[t,t^{-1},w_i,D_i^{-1}]\), and (D_i\equiv1\pmod t\). In the (t)-adic DVR at the generic point of (t=0), (D_i) is a unit. Thus nonnegative (t)-order is equivalent to absence of negative powers after cancellation, which is exactly membership in \(A_i=\mathbb C[t,w_i,D_i^{-1}]\). Using the pinned equality (A=A_0\cap A_1\), the two order tests characterize (A\cap\mathbb C[x,y]\) exactly.

The exponent matrix for ((i,j)\mapsto(m,k)=(3j-2i,i-j)) has determinant (-1); its inverse gives ((i,j)=(m+3k,m+2k)). Hence it is a bijection of the integer lattices and the stated nonnegative-exponent condition is exact. Uniqueness of Laurent monomials gives a finite sum over (m), with Laurent-polynomial coefficients (P_m(D)); the support of the original polynomial is retained by the stated inequalities.

For chart zero, substituting (D=1+t^2w_0) produces (t^{m+2a}w_0^a). At any fixed power of (t), different (a)'s have different (w_0)-degrees; distinct coefficients therefore cannot cancel. This proves the stated minimum formula, including cancellation already absorbed into the Taylor coefficients (c_{m,a}).

For chart one, write (D_1=1+tu), (u=1+tw_1), and group by (n=m+a). For each fixed (n), only finitely many (a) occur because the Laurent expression has finite (m)-support; thus (H_n(u)) is a polynomial. Expansion at (u=1) gives monomials (t^{n+b}w_1^b), with distinct (b)'s at each fixed (t)-order, so the second minimum formula is correct. The divisibility condition for (n<0) and the formula for ρ_1 follow by requiring the Taylor coefficients of orders below (-n) to vanish. The boundary formulas are the coefficients of (t^0) on each chart.

## Explicit source polynomials and chart restrictions

Each displayed term (t^mD^k) of (e_1,a,b) has exponents ((m+3k,m+2k)\ge(0,0)), giving the listed source-polynomial expansions. Direct substitution, with (h=1+tw_1) and (D_1=1+th), gives:

| element | chart (U_0) | chart (U_1) | restrictions on ((M_0,M_1)) |
|---|---|---|---|
| (e_1) | (tD_0w_0) | (D_1h) | ((0,1)) |
| (a) | (D_0w_0-tD_0^2w_0^2) | (-D_1h(w_1+h^2)) | ((w_0,-1-w_1)) |
| (b) | (-tD_0^2w_0^2+t^2D_0^2w_0^3) | (D_1^2h^2w_1) | ((0,w_1)) |

These are regular on both charts. Then (e_0=1-e_1), (u_0=a+b+e_1), and (u_1=b) have restrictions ((1,0),(w_0,0),(0,w_1)), respectively (with (e_1=(0,1))). For arbitrary polynomials (p_0,p_1), the given combination has restrictions ((p_0(w_0),p_1(w_1))). Applying this separately to both output coordinates realizes any pair of polynomial maps on the two boundary charts, including the seven listed adapters after their stated affine changes.

## Claim scope, novelty, and consumer

**Theorem validity:** PASS for the embedded intersection and surjectivity statements under the pinned ring identity and chart substitutions.

**Source applicability:** the constructed elements really are in the original \(\mathbb C[x,y]\), as well as both chart rings. The result applies to the specified pair of charts and their stated boundary coordinates only. It does not show these charts exhaust the normalizer, and it does not construct a pair satisfying (dP\wedge dQ=dx\wedge dy).

**Novelty:** relative to the pinned common-ring result, which proves independent boundary restrictions for the larger chart ring (A), this proves the same boundary freedom persists after intersecting with the embedded source polynomial ring. Relative to the earlier two-curve finite-order control, it directly concerns the actual two-chart carrier and boundary maps rather than model curves and transverse finite jets. It closes only a boundary-value-only source-polynomial obstruction on this chart pair.

**Downstream consumer:** the seven-mark boundary-adapter/source-polynomiality part of `ROW8C_GEOM_CONSUMPTION` and the remaining global intersection/Jacobian question. No prime grouping, exact Keller pair, normalizer exhaustion, m=9 exclusion, or unrestricted JC2 conclusion follows.

**First remaining gap:** combine source-ring membership with the exact common-field Jacobian equation and the complete retained/missing/exceptional divisor ledger. The packet explicitly does not impose exact (J) or exhaust the normalizer. No concrete defect found within the stated claim.
