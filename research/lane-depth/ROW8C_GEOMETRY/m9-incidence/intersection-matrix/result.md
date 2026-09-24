# Actual intersection matrix for a split m=9 incidence

**STATUS: proved conditional constraint; no source obstruction.** This records what the original-source blowup completion forces if the split profile is realized by two distinct actual primes. It neither realizes that profile nor excludes it.

## Frozen scope

Base commit: `570518ba1380042ca20d526f0702443abc0bb823`. The dispatch manifest is [source-pins.json](../source-pins.json); all fourteen working-tree SHA-256 values were checked and matched before final analysis. The scope is the reviewed same-source completion by point blowups of the original ℙ² along its line at infinity, with its full reduced SNC boundary.

The actual divisors (M_0,M_1) arise by blowing up the two distinct smooth points ((t,s)=(0,0),(0,1)) on (E=(t=0)). The fixed chart gives (operatorname{ord}_E(P,Q)=(-2,-3)), so (E) maps to target infinity and cannot be a prime over the affine target. The boundary dual graph starts as a tree; a smooth-boundary blowup adds a leaf and a crossing blowup subdivides an edge, so it remains a tree. The reviewed same-prime no-go therefore says one (C_B) cannot meet both (M_i). The split profile under examination has distinct actual (B_0,B_1), with (C_{B_0}) meeting (M_0) and (C_{B_1}) meeting (M_1).

Each (B_j) is an exceptional component: the strict transform of the original line at infinity has a pole for every nonconstant polynomial target coordinate, whereas an affine-target prime has nonnegative orders for both. No actual prime, degree, or intersection is inferred from the curve-level split ledger.

## Blowup intersection form

Let the completion be obtained by `N` actual point blowups. In the total-transform basis `H,e_1,…,e_N` of `Pic(S)`,
\[
H^2=1,\quad e_i^2=-1,\quad H.e_i=e_i.e_j=0\ (i\ne j).
\]
For an exceptional component `C` born at the `i`-th blowup, let `n_C` be the number of later centers lying on its evolving strict transform. Then
\[
[C]=e_i-\sum_{j>i:\ p_j\in C^{(j-1)}}e_j,\qquad C^2=-1-n_C.
\]
The original line has class `H-Σ_{j: p_j∈L^(j-1)}e_j`, hence square `1-n_L`. These are actual blowup formulas; the integers `n_C,n_L` require the center/proximity sequence, which the pinned dossier does not supply. Every off-diagonal entry is fixed by the final SNC graph: distinct components have intersection one when joined by an edge, and zero otherwise.

The classes of the strict line and all exceptional components form a unimodular basis of `Pic(S)`, by a triangular change from the total-transform basis. Thus the full boundary matrix is unimodular and has signature `(1,N)`. Any subspace of divisor classes has at most one positive direction by Hodge index. Unimodularity of the full matrix does not make a principal submatrix unimodular or force it to be nonsingular.

## Split-profile matrix

Write `n_j=n_{B_j}≥0` and `m_i=n_{M_i}≥1`. The latter lower bound is forced: since `B_i ≠ E` meets `M_i`, the crossing must be created by a later blowup on (M_i); the original center defining `M_i` was a smooth point of `E`, with no other component through it. The marked simple-root chart has `C_{B_i}.M_i=1`.

The unique path from `M_0` to `M_1` already runs through `E` (possibly with blown-up subdivisions). If `B_0` and `B_1` met, the edges `M_0-B_0-B_1-M_1` would give a second path and a cycle. Thus `B_0.B_1=0`. Same-prime non-pairing gives `B_0.M_1=B_1.M_0=0`, and the original distinct-center construction with later blowups gives `M_0.M_1=0`. In the order `(B_0,B_1,M_0,M_1)`, the actual principal submatrix must therefore be
\[
\begin{pmatrix}
-1-n_0&0&1&0\\
0&-1-n_1&0&1\\
1&0&-1-m_0&0\\
0&1&0&-1-m_1
\end{pmatrix},
\qquad n_0,n_1\ge0,\quad m_0,m_1\ge1.
\]
This is two disjoint (2\times2) blocks. Each block has determinant
`(1+n_i)(1+m_i)-1>0` and negative trace, hence is negative definite. This is fully compatible with the ambient signature ((1,N)). The matrix does not furnish an obstruction to the split incidence. The updated independently reviewed source adapter adds a separate valuation cost: if both marked slots are actual primes with \(\delta_{B_i}=3\), then each has generic index \(\epsilon_{B_i}\ge4\) and \(\mu=\sum_B\epsilon_B\delta_B\ge24\). This does not identify \(\epsilon_B\) with the residue ramification \(e_b(q_B)=3\), and it gives no contradiction without an independent \(\mu<24\) bound.

## Retained source terms and exact gap

At a marked simple-root point the reviewed profile retains
\((e,m,k,\rho,\beta,S,T,I)=(3,1,0,2,0,3,0,1)\). The intersection `C_{B_i}.M_i=1` contributes the actual coefficient-three `M_i` term to the complete pullback contact `S`; the pointwise full-J identity is `3=2+1`. The matrix above says nothing about the other points of either (B_i), nor does it assign the residual contacts there. It does not replace the full `ρ` sum over all boundary components with the two marked entries, drop exceptional components, or combine terms across primes. Any signed `a_B` term in a separate source ledger remains untouched. Keep each actual `B`'s `δ_B`, `ε_B`, full `ρ/T/β/k` data and exceptional contributions separately; the frozen results give no complete list of them.

The exact missing intersection data are the blowup/proximity sequence on each branch below `M_0,M_1`: the integers `n_{B_0},n_{B_1},n_{M_0},n_{M_1}`; every other boundary component meeting either `B_j` and its actual Jacobian-divisor coefficient; and the full resolved zero-divisor components and multiplicities at every root on both primes. The actual-prime residue degrees δ_B and generic ramification indices ε_B (and hence any global μ bound) are also not determined by this matrix. A source-valid obstruction must use those actual data together with the full Jacobian/contact and per-prime RH identities. No degree divisibility or abstract assignment of the integers `n_C` supplies them.

**First unsupported bridge:** the equation-level pair of degree-three maps cannot be promoted to two actual normalizer primes with this complete incidence and intersection data from the frozen controls. The tree and intersection form allow the displayed split pattern; they only exclude the already-reviewed pairing on one prime.

## Provenance and review boundary

The fourteen input hashes are recorded in [source-pins.json](../source-pins.json). In particular, the source-tree conclusion is pinned by `research/coord-20260924/queue/contact/m9-source-incidence/result.md` and `review-luna-low/review.md`; the actual chart and (M_i) order by `row8c-m9-endpoint/source-divisor/result.md` and its two reviews; the all-component divisor/RH identities by `source-boundary-rh/result.md` and `normalizer-residue-budget/all-root-incidence/result.md`; and the surviving split profile by `queue/contact/m9-split-prime/result.md` and its review. The updated manifest also pins the independently reviewed `queue/contact/m9-split-primes-source-adapter/result.md` and `review-luna-low/review.md`: if both distinct degree-three slots are actual marked primes, its separate generic-DVR argument forces each generic divisorial index \(\epsilon_B\ge4\), hence \(\mu\ge24\). This generic index is distinct from the residue ramification \(e_b(q_B)=3\) at a marked point. All paths and hashes are listed in the manifest. This derivation is a scoped conditional constraint only; independent scope-matched review is still required before using it as a reviewed source claim.
