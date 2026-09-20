# Target-slice missing-intersection defect

20 September 2026. **INDEPENDENT-PASS WITH SCOPE.** This note records a
codimension-two identity for one actual source. It does not prove that the
defect vanishes and does not prove JC2.

## Frozen source and hypotheses

Let \(A=\mathbf C[P,Q]\), \(B=\mathbf C[x,y]\), \(J(P,Q)=1\),
\(K=\operatorname{Frac}A\), \(L=\operatorname{Frac}B\), and
\(N=[L:K]\). Assume the dominant map is quasi-finite and let

\[
X=\operatorname{Spec}B\hookrightarrow\bar X=\operatorname{Spec}\bar B
\xrightarrow{g}\operatorname{Spec}A
\]

be the finite normalizer/open-embedding factorization. The normal finite
\(A\)-algebra \(\bar B\) is finite flat of rank \(N\). Take coprime
\(h,d\in A\), so \(V(h,d)\) is zero-dimensional.

## Exact slice identity

Finite flatness gives

\[
\ell_{\mathbf C}\bigl(\bar B/(h,d)\bar B\bigr)
=N\,\ell_{\mathbf C}\bigl(A/(h,d)\bigr). \tag{S1}
\]

The quasi-finite etale source has finite quotient
\(B/(h(P,Q),d(P,Q))\). Define

\[
\beta_h(d):=N\,\ell_{\mathbf C}\bigl(A/(h,d)\bigr)
-\ell_{\mathbf C}\bigl(B/(h(P,Q),d(P,Q))\bigr).
\tag{S2}
\]

Removing boundary points from the finite normalizer cannot increase length,
so \(\beta_h(d)\ge0\). More explicitly, writing \(p\) for the finitely many
points of \(V(h,d)\), etaleness gives the scoped formula

\[
\beta_h(d)=\sum_p\bigl(N-\#F^{-1}(p)\bigr)
\ell_{\mathbf C}\bigl(A_p/(h,d)\bigr). \tag{S3}
\]

Equivalently, if \(Z=V_A(h,d)\) and \(E=\bar X\setminus X\), the intrinsic
scheme-theoretic formula is

\[
\boxed{\;
\beta_h(d)=
\sum_{q\in E\cap g^{-1}(Z)}
\length_{\bar B_q}\bigl(\bar B_q/(h,d)\bigr).
\;} \tag{S3'}
\]

This remains valid for nontransverse \(d\). Replacing (S3') by an
intersection on a normalized boundary curve introduces conductor/different
corrections; at infinity, projective intersection terms must also be kept.

If \(h(P,Q)=c\prod_j\rho_j^{a_j}\) is the factorization in \(B\),
quasi-finiteness gives coprimality of the source factors with \(d(P,Q)\),
and intersection-length additivity yields

\[
\sum_j a_j\,\ell_{\mathbf C}\bigl(B/(\rho_j,d(P,Q))\bigr)
+\beta_h(d)
=N\,\ell_{\mathbf C}\bigl(A/(h,d)\bigr). \tag{S4}
\]

Thus the same target slice is computed by finite-flat normalization and by
retained source components plus a nonnegative missing-fiber defect.

## Scope and controls

The identities require the full finite normalizer, coprime \(h,d\), and a
zero-dimensional target slice. They do not identify \(\beta_h(d)\) with an
affine degree or a leading Hilbert coefficient: projective infinity,
conductor intersections, singular/nontransverse slices, and nonreduced
fibers require their own correction terms. The HK quotient is not itself a
finite slice; adding a transverse parameter is necessary. A non-Keller map
can give an infinite source quotient, so quasi-finiteness is essential.
Localized Jacobian-one controls realize positive defects through deleted
boundary, while automorphisms have \(\beta=0\). Nodes, cusps, unibranch
branches, and all infinity components must be included in a source-faithful
normalization record.

## FIRST UNSUPPORTED IMPLICATION

\[
\boxed{
X=\mathbf A^2,\ B^\times=\mathbf C^\times,\ J(P,Q)=1
\Longrightarrow \beta_h(d)=0\ \text{for every generic slice }d.
}
\]

No argument removes the missing boundary contribution. Proving this would
be a new same-source contradiction, not a consequence of (S1)--(S4).

The exact surviving lemma is therefore a **NEW STRUCTURAL LEMMA WITH CLEAR
NEXT BRIDGE**, not a JC2 proof or counterexample.
