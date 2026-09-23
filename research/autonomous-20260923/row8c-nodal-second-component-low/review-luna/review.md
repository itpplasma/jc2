# Independent review: nodal residual curve and localized-fold control

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.** The missing-place Euler identity and the displayed affine-surface control are correct. The control satisfies the listed global curve properties, including an everywhere étale map on its source, while its normalization map to the nodal cubic is unramified over the affine target and nonproper. It therefore retires an Euler/properness implication that uses only those properties (even with the stated degree-two function). It is not a polynomial map from the original plane with constant nonzero Jacobian, and it does not meet the NQ/TD source carrier. No h19 exclusion, row-8c exclusion, Keller counterexample, or JC2 conclusion follows.

## Frozen-input check

I reviewed the candidate at base `8405747c9dff3006d04e67b096a7469248a11717` with patch SHA-256 `59416a0b9308f58c6a6e4996b07b54570c5b3eb1e6b5232fed1cbc8618f20c73`. Both values match the supplied freeze. All six dependency hashes in `freeze.json` match the checkout. I read the live frontier and PLAN, the exact h19 and E2 adapter proofs and scoped reviews, Proposition N and its previous fold control, and the 3D normalization control. I made no authority-file changes.

## Exact missing-place formula

Let \(\bar t:\bar T\to\mathbf P^1\) be the finite extension of the nonconstant map \(t:T\to\mathbf A^1\), of degree \(n\). The complement of \(T\) consists of the \(r\) points over infinity and the finite-value missing points \(B\). The ramification contribution over infinity is \(n-r\); over finite values it is \(\sum_{b\in B}(e_b-1)\), because \(t\) is unramified on \(T\). Riemann–Hurwitz gives

\[
2-2g=2n-(n-r)-\sum_{b\in B}(e_b-1).
\]

Subtracting the number \(r+|B|\) of deleted points yields

\[
\chi(T)=2-2g-r-|B|=n-\sum_{b\in B}e_b.
\]

Thus the omitted finite-target places cannot be dropped from the Euler count. In the actual NQ setting, Proposition N(iv)'s sequence criterion does put their finite images in the nonproperness set; the packet correctly identifies the missing input as a bound or description of those places from the marked source boundary.

## Reconstructed control

On \(X=\operatorname{Spec}\mathbf C[c,c^{-1},u]\), put \(f=c+2/3\),
\[
P=u^2+f=u^2+c+2/3,\qquad Q=u^3+(3/2)c u.
\]
The determinant in coordinates \((c,u)\) is
\(P_cQ_u-P_uQ_c=(3u^2+3c/2)-3u^2=3c/2\), a unit on \(X\). Since source and target are smooth of the same dimension, this proves that \(F\) is étale there. The line \(L=V(f)\) is a complete affine line and restricts to \((u^2,u^3-u)\).

For \(g(x,y)=y^2-x(x-1)^2\), direct expansion gives the stated factorization \(g(P,Q)=fH\), with
\[
H=-\bigl(36c^2+27cu^2-24c-18u^2+4\bigr)/36.
\]
At \(c=-2/3\), this is \(H=u^2-1\). Hence \(D=V(H)\) meets \(L\) at \(u=\pm1\), simply and transversely. The factorization is reduced: \(f\nmid H\), and over \(\mathbf C(c)\) the equation of \(D\) requires
\[
u^2=-\frac{4(3c-1)^2}{9(3c-2)},
\]
which is not a square because of the odd valuation at \(c=2/3\). Its numerator and denominator are coprime in \(\mathbf C[c,c^{-1}]\), so the equation is primitive and irreducible in the localized coordinate ring. This also verifies reducedness.

The displayed parameterization obeys \(z^2=2-3c\), \(3uz=2z^2-2\), and the inverse identities in the packet. In particular, \(z\) is integral over the coordinate ring of \(D\); \(z^{-1}=z-3u/2\) and \((z^2-2)^{-1}=-(3c)^{-1}\) are in the finite extension it generates. The map is birational, and the displayed localized polynomial ring is normal, so it is the normalization. The rational function \(t=-(z+2/z)/3\) satisfies \(P=t^2\) and \(Q=t^3-t\), as required to lift the restriction of \(F\) to the normalization of \(g=0\).

The affine parameter domain omits \(z=0,\infty,\pm\sqrt2\): the first two map to infinity under \(t\), while \(\pm\sqrt2\) correspond to the forbidden values \(c=0\). Its differential is
\[
dt/dz=(2-z^2)/(3z^2),
\]
which is nowhere zero on that domain. The complete map has degree two; the two finite-value missing points \(z=\pm\sqrt2\) each have ramification index two. Thus the formula gives \(\chi(T)=2-2-2=-2\), also directly obtained from \(\mathbf P^1\) with four points removed. There is no Euler contradiction.

The two zeros of \(f=(4-z^2)/3\) are the simple points \(z=\pm2\); its only pole on the completed normalization is the order-two pole at infinity. These map to \(t=\mp1\), whereas the two points of \(L\) have line parameters \(u=\pm1\). This verifies the claimed exchange of the two nodal branches. The node of \(D\) at \((c,u)=(1/3,0)\) has normalization preimages \(z=\pm1\), with \(t=\mp1\), and maps to the target node as stated.

## Scope and first-bad-bridge audit

There is no bad bridge in the candidate's stated negative result. Its surface source has a nonconstant unit \(c\), and its Jacobian is \(3c/2\), not a constant in these polynomial coordinates. The source is \(\mathbf C^*\times\mathbf A^1\), not the original affine plane. It is therefore a valid globally étale control for the curve-theoretic implication and not a Keller pair. The conclusion correctly leaves open whether the full original-plane NQ/TD boundary rules out the missing finite-target places, and preserves all the h19, NQ-production, and JC2 questions as open.
