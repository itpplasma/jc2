# Codimension-one exact-J derivation defect

**Disposition:** the proposed local theorem holds with an explicit genericity condition. It is a tame ramification calculation and gives no source-global contradiction. The common denominator must vanish to the ramification order at every ramified missing prime.

## Frozen carrier and exact claim

Fix the actual carrier \(R=\mathbb C[P,Q]\subset S=\mathbb C[x,y]\), \(J(P,Q)=\kappa\in\mathbb C^*\), \(K_0=\operatorname{Frac}(R)\), \(L=\operatorname{Frac}(S)\), and the finite ordinary normalization \(A\) of \(R\) in \(L\). Use the all-chart identity to identify \(A\subset S\), \(X=\operatorname{Spec}(S)\subset Y=\operatorname{Spec}(A)\), and the complete nonempty boundary \(D=Y\setminus X=\bigcup_{i=1}^r M_i\), with distinct primes \(\mathfrak p_i\subset A\). Set \(\mathfrak b=\bigcap_i\mathfrak p_i\).

The two source derivations
\[
\delta_P=\kappa^{-1}J(-,Q),\qquad \delta_Q=\kappa^{-1}J(P,-)
\]
preserve \(S\), restrict to \(\partial_P,\partial_Q\) on \(K_0\), and extend uniquely to \(L\). No stability of \(A\) is assumed. Let \(\mathfrak p_i\) lie over the target prime \((h_i)\subset R\), where \(h_i\) is irreducible, and write \(e_i=v_i(h_i)>1\) when it is ramified.

**Theorem.** Choose a finite \(R\)-module generating list \(g_1,\ldots,g_m\) of \(\mathfrak b\) (it exists since \(A\) is finite over the Noetherian ring \(R\)). There is a nonempty Zariski-open set of \(c\in\mathbb C^m\) such that \(\theta=\sum_j c_jg_j\) is primitive over \(K_0\) and \(v_i(\theta)=1\) at every actual boundary prime. For this one \(\theta\), and for every ramified actual \(M_i\):

1. The negative principal parts of \(\delta_P\theta,\delta_Q\theta\) span a rank-one subspace. In a target equation \(h_i=0\), their common leading direction is \((\overline{\partial_P h_i},\overline{\partial_Q h_i})\) in the residue field at \(M_i\).
2. At least one of \(v_i(\delta_P\theta),v_i(\delta_Q\theta)\) equals exactly \(1-e_i\). If one gradient component vanishes in the target residue field, the corresponding derivative is regular at \(M_i\).
3. The exact monic-relation denominator for this list,
   \[
   D_{\mathfrak b}=\prod_{j=1}^m F_j'(g_j)\in A\setminus\{0\},
   \]
   satisfies \(v_i(D_{\mathfrak b})\ge e_i-1\) at every ramified actual \(M_i\).

The coefficient vector can be chosen simultaneously for all the finitely many actual primes and to make \(\theta\) primitive. The residue extension at \(M_i\) may have any finite degree \(f_i\); it need not be trivial or totally ramified.

## Proof

Because \(\mathfrak b\ne0\) is an ideal in the domain \(A\), localization at \(R\setminus\{0\}\) gives \(\mathfrak b\otimes_R K_0=L\). Thus the \(g_j\) span \(L\) over \(K_0\). Each pair of distinct \(K_0\)-embeddings of \(L\) excludes a proper \(\mathbb C\)-linear subspace of coefficient vectors; avoiding their finite union makes \(\theta\) primitive.

At \(\mathfrak p_i\), \(\mathfrak b A_{\mathfrak p_i}=\mathfrak p_iA_{\mathfrak p_i}\): all other height-one boundary primes become units there. Hence some \(g_j\) has valuation one. In the completed DVR choose a uniformizer \(\tau_i\); the coefficient of \(\tau_i\) in \(\sum c_jg_j\) is a nonzero \(\mathbb C\)-linear map to the residue field \(E_i\). Its kernel is proper. Avoid these finitely many kernels as well. Since \(\theta\in\mathfrak b\), this gives \(v_i(\theta)=1\) at every boundary prime. The simultaneous choice is possible over the infinite field \(\mathbb C\).

Here is the local calculation, retaining the residue extension. Put \(O=R_{(h_i)}\), \(F_i=\operatorname{Frac}(R/(h_i))\), and let \(E_i/F_i\) be the finite separable residue extension of \(A_{\mathfrak p_i}/O\). Choose \(v=P\) or \(Q\) so that \(dh_i,dv\) are independent at the generic point of \(h_i=0\); this is possible because the irreducible plane curve is generically smooth. Then \(F_i/\mathbb C(\bar v)\) is finite separable. In compatible coefficient fields,
\[
\widehat O=F_i[[h_i]],\qquad \widehat{A_{\mathfrak p_i}}=E_i[[\tau_i]],\qquad h_i=u_i\tau_i^{e_i},\quad \bar u_i\ne0.
\]
No \(e_i\)-th root of \(u_i\) is required. The derivations \(\partial_{h_i}\) and \(\partial_v\), defined by their values on \((h_i,v)\), extend uniquely to the finite separable completed field extension. Choose the coefficient field \(E_i\) algebraic over \(\mathbb C(\bar v)\); then \(\partial_{h_i}\) kills it, while \(\partial_v\) acts on it by the residue derivation. From \(h_i=u_i\tau_i^{e_i}\),
\[
\partial_{h_i}\tau_i=(e_i\bar u_i)^{-1}\tau_i^{1-e_i}+O(\tau_i^{2-e_i}),\qquad \partial_v\tau_i\in\tau_iE_i[[\tau_i]].
\]
Thus tangent differentiation is regular and every normal derivative of an integral element has pole order at most \(e_i-1\).

Write \(\theta=a_i\tau_i+O(\tau_i^2)\), with \(a_i\in E_i^*\). Then
\[
\partial_{h_i}\theta=\frac{a_i}{e_i\bar u_i}\tau_i^{1-e_i}+O(\tau_i^{2-e_i}).
\]
The target coordinate fields decompose as
\[
\partial_P=h_{i,P}\partial_{h_i}+v_P\partial_v,\qquad
\partial_Q=h_{i,Q}\partial_{h_i}+v_Q\partial_v.
\]
Since \(h_{i,P}-\bar h_{i,P}\) and \(h_{i,Q}-\bar h_{i,Q}\) are divisible by \(h_i\), their products with \(\partial_{h_i}\theta\) are regular. Therefore, in \(E_i((\tau_i))/E_i[[\tau_i]]\),
\[
\operatorname{pp}(\delta_P\theta)=\bar h_{i,P}\operatorname{pp}(\partial_{h_i}\theta),\qquad
\operatorname{pp}(\delta_Q\theta)=\bar h_{i,Q}\operatorname{pp}(\partial_{h_i}\theta).
\]
This proves rank one and the stated direction. At least one of \(\bar h_{i,P},\bar h_{i,Q}\) is nonzero, so the joint pair has sharp pole \(1-e_i\). The same calculation for any \(a\in A_{\mathfrak p_i}\) gives pole order at most \(e_i-1\); when \(e_i=1\), both lifted target derivations are regular.

For the denominator claim, write the monic minimal polynomial as \(F_j(T)=T^{d_j}+\sum_{k<d_j}r_{jk}(P,Q)T^k\in R[T]\). Its coefficients lie in \(R\) by integrality and normality, and \(F_j'(g_j)\ne0\) in characteristic zero. Differentiation gives, for \(\epsilon=P,Q\),
\[
F_j'(g_j)\delta_\epsilon(g_j)=-\sum_{k<d_j}(\partial_\epsilon r_{jk})g_j^k\in A.
\]
Hence \(D_{\mathfrak b}\delta_\epsilon(g_j)\in A\). Since the list \(g_j\) generates \(\mathfrak b\) over \(R\), the derivation rule gives \(D_{\mathfrak b}\delta_\epsilon(\mathfrak b)\subset A\), so in particular \(D_{\mathfrak b}\delta_\epsilon(\theta)\in A\). The sharp pole forces \(v_i(D_{\mathfrak b})\ge e_i-1\). The optimal local common-denominator order for both derivations on \(A_{\mathfrak p_i}\) is exactly \(e_i-1\): the upper bound holds for every integral element, and \(\theta\) attains it. In characteristic zero this is the tame different exponent. The displayed product may have additional vanishing.

## Scope, controls, and consumer

The simultaneous local requirements create no extra cross-prime compatibility obstruction: the first-order and primitive conditions exclude only finitely many proper linear subspaces, so one \(\theta\) works at all actual ramified primes. The forced orders \(e_i-1\) are precisely ordinary codimension-one tame ramification data. The source-derived conclusion is that the same literal-normalization denominator \(D_{\mathfrak b}\) must cancel both coordinate lifts at all those primes; this does not make it a unit or give \(\delta(A)\subset A\).

**Hostile local control.** Let \(R=\mathbb C[h,v]\subset A=\mathbb C[\tau,v]\) with \(h=\tau^3\). Then \(e=3\), but \(\theta=\tau^2\) is primitive because \(\tau=\theta^2/h\), while \(\partial_h\theta=(2/3)\tau^{-1}\) has valuation \(-1\), not \(1-e=-2\). Its \(\tau\)-linear coefficient is zero. Thus primitivity alone does not give sharpness; the open first-order condition above is necessary. This is only a finite-cover control: the source Jacobian is \(3\tau^2\), not constant, and it is not an actual Keller source.

The calculation uses the all-chart theorem only to identify the actual \(A\) and boundary primes. It uses \(J=\kappa\) to identify the two derivations with \(\partial_P,\partial_Q\) and to know they preserve \(S\). It does not use the coefficients or degrees of the particular source polynomials, the Kummer chart equations, a relation across distinct primes, the retained source line, or source finiteness. It constructs no contradiction for W16. **Consumer:** W16_SCOPE_ASSEMBLY may use the simultaneous rank-one principal-part statement and the lower bound on \(v_i(D_{\mathfrak b})\); neither excludes an actual source.

## Frozen inputs and review status

Strategy base: c1feaf2b07555dfc8c2b5c1da993b1c67edcf508.

- source-open-ideal-20260925/result.md: SHA-256 9ad886583838061aadc7cbec9faf10a8571ac667d34c33301f0ebd6d62688391 (matches base).
- source-open-ideal-review-20260925/review.md: SHA-256 bef4da61dff98366bd610204598d80ff901032b0005eea1a2feda702367a3647 (matches base).
- Unreviewed integral-generator-20260925/result.md: SHA-256 da1f9669dfaaba7e65404641821fd75aa24a746100d747cd50d1fc530a9b3b82; worktree-only at base, with unified base-to-input patch SHA-256 6271b535596cf03b3a6f32502ec4462b5e7184a828f04a272ad5acf3fa95b1dc. Its primitive-element assertion was checked independently above.
- All-chart normalization input inverse-consumer/multichart-gluing-20260925/result.md: SHA-256 39a9c697493fd4766f6198eee52c757c57e8047f9ce70272d836c98e0b1312fb (matches base).

Worker proof only; no independent review or promotion claimed. No canonical state, commits, or pushes changed.
