# Independent review: m=7 cubic resultant checkpoint

**Status: INDEPENDENT-PASS-WITH-SCOPE**

## Frozen input

- Review base: `933d1759d1fc142884f8ed7fc5fd6c65f6ebec71`.
- Claim reviewed: `research/lane-depth/ROW8C_GEOMETRY/m7-offline-residual/resultant-support/result.md`.
- Claim SHA-256: `c3e5da076c446836b34e49f80a45c0fb8bff0b4a134e262b80e8a91aba27ee63`.
- Source packet: adjacent `../source-packet.md`, which identifies the exact m=7 carrier and cited source checkpoint under `research/coord-20260924/queue/contact/m7-full-source-incidence/`.
- Repository dependencies checked: `ROW8C_M7_SOURCE_NORMALIZER_BUDGET` and `ROW8C_M7_ACTUAL_PRIME_LINE_IDEAL` entries in `docs/proof-graph.yaml`; review/evidence protocol and mathematical contract.

## Reconstruction and checks

Write \(U=Y-\theta X-\zeta\) and
\[
a_i(X)=\lambda^2(X-\beta_i)(X+\alpha+\beta_i/2)^2,\qquad g_i=U^2-a_i(X).
\]
For monic quadratics in \(U\), the resultant is the product of one polynomial evaluated at the two roots of the other. Thus
\[
\operatorname{Res}_U(U^2-a_0,U^2-a_1)=(a_0-a_1)^2.
\]
Expanding the difference gives
\[
a_1-a_0=\lambda^2(\beta_0-\beta_1)A(X-x_*),\quad
A=\alpha+\tfrac34(\beta_0+\beta_1),\quad
x_*=\tfrac14(\beta_0+\beta_1)-\tfrac13\alpha.
\]
The checkpoint instead writes \(a_0-a_1=c(X-x_*)\) with \(c=\lambda^2(\beta_1-\beta_0)A\), which is the same identity and sign. Under the stated nonzero \(\lambda\), \(\beta_1-\beta_0\), and \(A\), \(c\ne0\). Since \(U\) is a translation of \(Y\) over the coefficient ring, the resultant in \(Y\) is unchanged. Therefore it is exactly \(c^2(X-x_*)^2\).

On any actual normalized source prime \(\widetilde B\), polynomial substitution is valid and yields \(c^2\Delta_B^2\). At a point with \(\Delta_B\ne0\), this value is a unit in the local ring. The defining property of the resultant (the Sylvester adjugate identity, which expresses the resultant as a polynomial combination of the two inputs) then makes the ideal \((h_0,h_1)\) the unit ideal locally. Hence there is no common zero there and \(\min(\operatorname{ord}h_0,\operatorname{ord}h_1)=0\). This applies to each actual \(B\) because the target polynomial identity is evaluated along its actual maps \((P_B,Q_B)\); it does not assert a new source construction or adapter.

At \(\Delta_B=0\), the resultant order is exactly \(2\operatorname{ord}(\Delta_B)\). This is a resultant/Sylvester multiplicity; it need not equal the common-divisor multiplicity of \(h_0,h_1\). The latter is \(\min(\operatorname{ord}h_0,\operatorname{ord}h_1)\), and, using the already reviewed difference/ideal identity, equals \(\min(\operatorname{ord}R(Q_B),\operatorname{ord}\Delta_B)\). The result correctly keeps these quantities distinct and does not infer either individual order from the resultant order.

## Scope and first-gap audit

The result proves a source-valid, pointwise exclusion of *common* zeros of the two restrictions off \(P=x_*\). It proves no exclusion of a zero of either one separately: if \(h_0(b)=0\) off the line, it only forces \(h_1(b)\ne0\), and conversely. The resultant identity contains no degree or divisor estimate for those individual zeros. It therefore gives no bound on the full off-line contributions \(T_{iB}\), no assignment to a marked component, and no improvement to the complete ledger. The stated boundary concerning retained-source, other missing, exceptional terms, signed \(a_B\), and the still-open full \(T_{iB}\) is correct.

No invalid bridge was found within the theorem claimed. Exact scope: conditional on the actual m=7 split-chart carrier, common-frame cubic equations and constants with \(c\ne0\), Chau normalization and an actual finite \(B\to\Gamma_3\) as recorded in the frozen source packet/dependencies. The resultant forbids simultaneous off-line zeros on that actual \(B\), with the stated local common-zero multiplicity on the line. It does not bound individual off-line zeros or \(T_{iB}\); it makes no m=9, arbitrary row-8c, or JC2 conclusion.
