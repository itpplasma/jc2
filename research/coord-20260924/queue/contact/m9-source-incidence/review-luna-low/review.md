# Independent review: paired M0/M1 incidence on one B

24 September 2026. **VERDICT: PASS WITH SCOPE** (`INDEPENDENT-PASS-WITH-SCOPE`).

## Frozen object and verification

Reviewed `result.md` at SHA-256 `a62f3278edfb682f7c6159f02293ab9f88ede70d7f88ee62b01cac5f4983d074`, its `candidate.patch` at `96a8dfcb2269f13cc2b880e3344f3f2b0ffe97b5289fb63894a52055a4fe1252`, and the listed inputs at base `81d564b813eeea483bf0dd88f844d3b4380bdefe`. The current checkout is that exact base. Every listed digest was checked. The historical source-interface path is absent from HEAD; reading the named file at its frozen snapshot commit `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7` gives the declared digest `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be`.

## Independent incidence reconstruction

The source completion begins with the line at infinity and uses point blowups supported on the boundary, retaining the full reduced total transform. Its dual graph is a tree. A smooth-point blowup adds one leaf; a crossing blowup removes the old adjacency and inserts a vertex between its endpoints. Both operations preserve a tree and cannot reduce the distance between already disjoint curves by creating an alternate path.

In the common chart, (M_0) and (M_1) arise from distinct smooth points of (E). They are disjoint and each is adjacent to the strict transform of (E) at its own point. Later blowups preserve their disjointness. Any boundary curve meeting both would be a common neighbor of their vertices. The only possible such neighbor in the entire blowup sequence is the strict transform of (E), and even that adjacency may disappear if an incident edge is subdivided. No exceptional curve introduced later can meet both: an exceptional curve is attached at one boundary point or inserted along one old edge.

The generic orders on (E) are ((-2,-3)) for ((P,Q)), since the leading coefficients (h^2,h^3) are nonzero at its generic point. These valuations are unchanged on the strict transform. A prime of the finite normalizer over the affine target has nonnegative orders of both target coordinates. Therefore the strict transform of (E) cannot be the strict transform (C_B) of such a prime (B). The frozen source-boundary correspondence identifies each actual (B) with its own boundary strict transform. Thus no such (C_B) can meet both (M_0) and (M_1).

## Curve-row transfer

For each selected simple root, the complete divisor restriction identity is (S_{i,B,b}=e_bm_i(alpha)). Here (m_i=1), (e_b=3), so the local full contact is 3. The reviewed profile assigns coefficient 3 to the corresponding (M_i), intersection multiplicity 1, and residual contact (T_b=0). This is an actual required intersection (C_B\cap M_i\ne\varnothing), not merely a numerical total that could be supplied by another component. The two root sets are disjoint, so the selected points on (C_B) are distinct. Since both rows refer to the same (q_B) and the same (B), they demand that one boundary curve meet both (M_0,M_1), contradicting the graph result.

The local identities and RH counts themselves remain consistent: the source-incidence bridge, rather than a curve-level equation, is where this particular profile fails to transfer to an actual source.

## First bad bridge, surviving suffix, limits

**FIRST BAD BRIDGE:** For the asserted equation-compatible profile to be realized by one actual (B), its two selected rows are transferred into simultaneous incidences with (M_0) and (M_1) on (C_B). That transfer is valid under the complete contact identity, but the resulting incidence configuration is impossible in the actual boundary tree once (E) is excluded. There is no defect in the preceding graph or divisor-restriction steps under the frozen completion and source-prime hypotheses.

**CONDITIONAL SUFFIX THAT SURVIVES:** The graph excludes only a common (B) carrying both selected incidences. Each incidence may occur on a different prime over Γ₃. The candidate correctly leaves open all alternative complete ρ,T,β,k ledgers, other root allocations, and the existence of an (m=9) carrier. The curve map remains a curve-level control and is not a full-premise counterexample.

**SCOPE:** One actual source completion satisfying the frozen split-chart, actual-prime, and Γ₃ correspondence hypotheses; one finite-normalizer prime (B) over Γ₃; and the exact degree-three profile with the two selected simple-root rows. This does not exclude (m=9) generally, nor the possibility that (M_0) and (M_1) meet different (B)'s.

**REOPEN if:** the completion uses blowups away from the boundary, the centers defining (M_0,M_1) are not distinct smooth points on the same (E), the full boundary is not the stated total transform, or the divisor/profile correspondence changes.
