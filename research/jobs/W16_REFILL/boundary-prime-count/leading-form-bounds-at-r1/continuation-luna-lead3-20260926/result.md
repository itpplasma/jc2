# q=3, e=1: beta-bearing endpoint audit on the same source arrays

Consumer: `W16_SCOPE_ASSEMBLY`. This is a scoped continuation for one actual
missing prime. Keep one unchanged (P,Q\in S=\mathbb C[x,y]),
\(J_{x,y}(P,Q)=\kappa\ne0\), and
\[
 x=w^3=u^{-3},\qquad y=w^{-4}(c-\beta(w)),\qquad
 \beta(w)=a w^2+b w^3+t w^5,
\]
with \((a,b)\ne(0,0)\). The fields remain
\(\mathbb C(x,y)=\mathbb C(w^3,y)\subsetneq\mathbb C(w,y)=\mathbb C(u,c)\);
no equation below identifies them. Use the same source coefficient arrays
\(F(x,y)=\sum_{j=0}^D f_j(x)y^j\) for every chart row and both outputs.

## Same-array endpoint calculation

For each output (F\), chart membership is the complete system
\[
H_{\ell,F}(w)=\sum_{j=\ell}^D {j\choose\ell}
 f_j(w^3)(-\beta(w))^{j-\ell}w^{4(D-j)},
\qquad \deg_w H_{\ell,F}\le4D\quad(0\le\ell\le D).
\]
The first two rows below the leading row are exactly
\[
H_{D-1,F}=w^4f_{D-1}(w^3)-D\beta(w)f_D(w^3),
\]
\[
H_{D-2,F}=w^8f_{D-2}(w^3)-(D-1)w^4\beta(w)f_{D-1}(w^3)
 +{D\choose2}\beta(w)^2f_D(w^3).
\]
They must be read with the other (H_{\ell,F}) rows and the complete
coefficient expansion of (J(P,Q)-\kappa=0); testing either endpoint by
itself cannot justify a source exclusion.

One concrete beta-bearing condition follows by reducing the top nonzero
coefficient of (H_{D-1,F}) modulo 3. If (t\ne0), and
(A=\deg_x f_D\), its term of degree (3A+5\) from
\(-Dt w^5f_D(w^3)) has residue 2 modulo 3, while every term from
(w^4f_{D-1}(w^3)) has residue 1. Terms from (aw^2,bw^3) have strictly
smaller degree. Thus it cannot cancel, and exact membership forces
\[
                         3A+5\le4D.                 \tag{E1}
\]
For (t=0,b\ne0), the analogous uncancellable term is the (b w^3)
contribution, giving \(3A+3\le4D\). For (t=b=0,a\ne0\), it gives
\(3A+2\le4D\). These are valid necessary consequences of the literal
(H_{D-1,F}) row, with no cover-to-source transfer. They do not improve
the existing reviewed scalar top bound \(9R\le B_\beta d\) for the
terminal forms: that bound comes from all rows and is stronger after
(D=dh, A=hR\) (and similarly for (Q)). They therefore do not supply the
requested new terminal discriminator.

The next row does carry mixed beta terms, but its high coefficients do not
alone force a contradiction. For example at (t=0,b\ne0), put
\(H=xy^3+b^3-3ab y\), \(B=xH\). The complete same-source endpoint
restriction at (y=0), for (P=F(y,H,B),Q=G(y,H,B)\), is
\[
 b^3\big((F_BG_y-F_yG_B)-3ab(F_BG_H-F_HG_B)\big)_{(0,b^3,b^3x)}=\kappa.
\]
This is beta-bearing and retains the actual source endpoint, but it is
compatible there: when (a=0), (P=B,Q=y) gives \(\kappa=b^3\) in
this restriction. Its full Jacobian is (2H-p), (p=b^3-3ab y), so it
is not a counterexample to the full constant-J system. It falsifies the
proposed endpoint-only elimination. Both literal chart endpoints and the
other membership and determinant rows remain necessary.

## Disposition and exact next falsifier

The reviewed contraction excludes (b=0,t\ne0), since in that slice every
nonconstant member of the exact intersection is divisible by a source
coordinate and the Jacobian vanishes on its zero line. It does not exclude
(b\ne0,t\ne0). At (t=0,b\ne0), the exact intersection is
\(\mathbb C[y,H,B]\) with (y^3B=H(H-p)); at (t=b=0,a\ne0), it is the
reviewed eight-generator quadratic-interior ring. In neither residual ring
does (E1), the \(D-2\) row, or the displayed endpoint restriction eliminate
the full arrays. The pure (w^3) contraction is also not a proof for the
mixed (b\ne0,t\ne0) ring.

Thus I derive no new beta-bearing condition beyond the established scalar
bound that contracts all three residuals. Exact next falsifier: on each of
(i) (b\ne0,t\ne0), (ii) (t=0,b\ne0), and (iii) (t=b=0,a\ne0), either derive an identity/minor divisibility using at least one non-endpoint coefficient of (J(P,Q)-\kappa), every (H_{\ell,P},H_{\ell,Q}), the shared finite source arrays, and both endpoints that contradicts \(\kappa\ne0\), or exhibit a complete terminating pair of arrays satisfying those equations. The endpoint example above is only a falsifier of endpoint-only elimination; it is not a full-system compatible pair.

For `W16_SCOPE_ASSEMBLY`, an eventual exclusion of this admitted actual chart could fill one actual-record arm of the source-complete OR in architecture-fallbacks §A; this result fills none of those arms and proves no (r=1) or (r\ge2) theorem. It provides no literal-\(R\) reciprocal for `W16_INTEGRALITY`: regularity of (u) and the chart Jacobian do not prove a monic equation over \(R=\mathbb C[P,Q]\). No graph, queue, shared state, or files outside this output subtree were changed.
