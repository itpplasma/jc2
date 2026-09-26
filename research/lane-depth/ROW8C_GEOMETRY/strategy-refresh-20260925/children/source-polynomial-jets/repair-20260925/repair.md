# Repair: triangular source-polynomial jet lifting

25 September 2026. **AUTHOR-PROOF ADDENDUM; fresh independent review requested.**

## Exact defect and repair

The frozen result at ../result.md used
\[
F=\sum_{k<N}t^k\mathcal L(h_{0,k},h_{1,k})
\]
for the coefficient polynomials of the target jet. This is not valid as
written: \(\mathcal L(p,q)\) has the prescribed restrictions modulo \(t\),
but its higher chart coefficients are generally nonzero. In chart 1, for
example, \(e_1=D_1(1+tw_1)=1+t(w_1+(1+tw_1)^2)\).

The corrected proof is in corrected-result.md; candidate.patch applies
those corrections to the frozen original without editing it. Set
\(\mathscr C_m=\prod_i\mathbb C[t,w_i]/(t^m)\). Starting with a target
\(R^{(0)}=H\in\mathscr C_N\), at stage \(j\) take the constant coefficients
\(r_{i,j}\) of its two components and lift only that pair:
\(G_j=\mathcal L(r_{0,j},r_{1,j})\in B=A\cap\mathbb C[x,y]\).
The order-zero property gives \(R^{(j)}-G_j\in t\mathscr C_{N-j}\).
Divide by \(t\) to obtain \(R^{(j+1)}\in\mathscr C_{N-j-1}\) when
\(j<N-1\). At the last stage the subtraction kills the residual in
\(\mathscr C_1\). Induction yields
\[
H-\sum_{k<j}t^kG_k=t^jR^{(j)}\pmod{t^N},
\qquad
F=\sum_{j=0}^{N-1}t^jG_j\in B,\quad F\mapsto H.
\]
Thus the finite-jet map from \(B\) is onto for every finite \(N\). This uses
only \(t=xy\in B\), closure of \(B\) under sums and products, and the
reviewed order-zero source lift \(\mathcal L\).

## Degree recurrence

Let \(D(m)=\max(17m,8)\), the total-degree bound for
\(\mathcal L(p,q)\) when both input degrees are at most \(m\). For any
source polynomial of total degree \(D_*\), its coefficient of \(t^r\) on
either chart has \(w_i\)-degree at most \(D_*+\lfloor r/2\rfloor\), by
\(x^ay^b=t^{-2a+3b}D_i^{a-b}\) and the fact that each \(w_i\) costs two
\(t\)-orders.

If every target coefficient has degree at most \(d\), define
\[
m_0=d,\quad D_0=D(m_0),\qquad
m_j=\max\!\left(d,\max_{k<j}\left(D(m_k)+
\left\lfloor\frac{j-k}{2}\right\rfloor\right)\right),\quad
D_j=D(m_j)\quad(1\le j<N).
\]
The order-\(j\) residual coefficient is the original order-\(j\)
coefficient minus chart coefficients from the earlier \(G_k\), so
\(\deg r_{i,j}\le m_j\) inductively. Hence the recursively lifted source
polynomial has the valid bound
\[
\deg_{x,y}F\le\max_{0\le j<N}(2j+D_j).
\]
This depends on \(N\); no uniform degree ceiling follows.

## Jacobian scope and consumer

The \(N=4\) initialization of the Jacobian argument needs the repaired
finite-jet surjectivity to realize boundary values, zero \(t,t^2\)
coefficients, and prescribed \(t^3\) coefficients by source polynomials.
After initialization, the recursive Jacobian cancellation uses only
order-zero restrictions: at step \(n\), the error coefficients \(R_{i,n}\)
are multiplied by the fixed Bezout polynomials and lifted by
\(\mathcal L\); the corrections \(t^{n+1}(\alpha,\beta)\) lie in \(B\) and
preserve all seven boundary marks and their order-three adapters.

**Consumer:** extend ROW8C_M9_SOURCE_INTERSECTION_BOUNDARY_SURJECTIVITY
to every finite jet order in the embedded source ring, and state in
ROW8C_M9_COMMON_RING_FORMAL_JACOBIAN_CONTROL that each finite correction
stage can be chosen in \(B\). The missing step remains one fixed pair with
the exact global Jacobian identity plus the complete normalizer ledger.

The original result and its existing reviews are preserved. This addendum
is not an independent review and does not promote either graph node.
