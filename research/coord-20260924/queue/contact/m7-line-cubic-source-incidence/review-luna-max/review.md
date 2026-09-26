# Independent review: m=7 line-cubic source incidence

**VERDICT: PASS WITH SCOPE.** The frozen result's fibre identities, complete boundary ledgers, divisor decomposition, and fibre-only no-go are valid at their stated scope. It neither supplies nor refutes an additional theorem using the full original Keller source.

## Freeze and inputs

- Result SHA-256: `ac239d75d62931a13a5415f6f39247cb1420dfe18d57e1dfb1acdd9a71b4625a`
- Base commit: `3450a34d4f6a132eb9520a61b72d3ab3b33fd60b`
- Candidate patch SHA-256: `c1cb8f367da4410ad921e692fd5d7b54ca378a9797826a9af6ec395de41df519`

The result, patch, and listed inputs match `freeze.json`. I checked the exact m=7 source-normalizer result/review and CAP proof/review against their recorded hashes. The archived split application, Theorem RM proof, and review at `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7` also match the frozen hashes. The base commit exists. No shared state outside this review file was changed.

## Audit

For the actual Keller pair, $dP,dQ$ are independent at every affine source point. Hence $C=P^{-1}(x_*)$ is a smooth affine curve. On each component, a nonzero tangent is in $\ker dP$ and cannot also be in $\ker dQ$; thus $Q|_{C_j}$ is étale and nonconstant. The argument does not require the fibre to be connected.

The common restriction is $R(Q)$, where $R(Y)=(Y-\eta)^2-\rho$. This remains a degree-two polynomial when $\rho=0$: its one root then has multiplicity two. For the extension $\bar q_j:\bar C_j\to\mathbb P^1$ of degree $D_j$, the zero divisor has degree $2D_j$; its affine part is unramified over each root, and a boundary point over $y_\ell$ contributes $m_\ell e_b$. Riemann–Hurwitz gives the displayed sum over all boundary points because there is no ramification in $C_j$; the sum includes poles of $Q$.

On each actual $B\to\Gamma_3$, the pullback divisor of $p-x_*$ has degree $2n\delta_B$. It is the divisor of $g_1-g_0$, not the zero divisor of either cubic. Restricting the full total transform of $P-x_*$ to the strict transform of $B$ accounts for all intersections with closures of affine-fibre components, missing primes over the vertical line $P=x_*$, and resolution-exceptional components. Since a vertical image has $n_P=0$, CAP assigns such a prime zero weight even if $a_Z>0$; CAP therefore does not allocate this line divisor to the affine fibre. The prior CAP identity and its positive-$xy$ scope are preserved.

The exact target control checks directly: with the listed parameters, $x_*=-1/3$; $p=z^2=x_*$ at $z=\pm i/\sqrt3$, but $q=z^3+z=\pm2i/(3\sqrt3)$, and both cubic restrictions equal $-1/9$. The auxiliary curve $f(u)v=1$, with $f=(u-a_+)(u-a_-)$ and $a_\pm=\pm2i/(3\sqrt3)$, has smooth fibre $\mathbb A^1\setminus\{a_+,a_-\}$, $Q=u$ étale, and those two finite boundary values away from the common cubic roots $\pm i/(3\sqrt3)$. Its ambient Jacobian is $-f(u)$, so this is explicitly a fibre control, not a Keller source. Together with the target-curve calculation, it falsifies the proposed equation/fibre-only assignment without making an actual-source counterexample.

## Scope and remaining gap

**FIRST BAD BRIDGE:** none within the result's stated claims. The first missing source input is exactly the stated pointwise incidence for every actual $B$, retaining all components over both cubic divisors and separately controlling cubic zeros on $B$ with $P\ne x_*$. The fibre ledger gives no estimate for the full residual $T_{i,B}$.

**CONDITIONAL SUFFIX THAT SURVIVES:** smoothness/étaleness of the actual affine fibre, its complete common-zero divisor and Riemann–Hurwitz ledgers, the full line-divisor decomposition, CAP's zero vertical weight, and the scoped no-go for fibre-only incidence.

**NON-CLAIMS:** no actual Keller source is constructed or refuted; no stronger full-source Keller theorem is ruled out; no bound on $T_{i,B}$ or $d_i$, row-8c exclusion, or JC2 conclusion follows.

**REOPENING CONDITION:** provide a source-level incidence theorem or complete actual-source resolution ledger linking each $D_{B,*}$ point to all relevant fibre, missing, and exceptional components, together with control of the remaining cubic zeros on $B$.
