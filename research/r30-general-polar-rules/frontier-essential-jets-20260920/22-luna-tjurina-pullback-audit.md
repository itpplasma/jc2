# Luna exact audit: Tjurina base change for a target pullback

20 September 2026. Independent exact check at `main@d5e1dbf2` of Astra's
Tjurina/gradient candidate. This is a scoped identity, not a JC2 closure.

Let \(A=\mathbf C[U,V]\), \(B=\mathbf C[x,y]\), \(U\mapsto P,V\mapsto Q\),
and \(f=h(P,Q)\), with \(J(P,Q)=1\). The chain rule gives
\[
\binom{f_x}{f_y}=
\begin{pmatrix}P_x&Q_x\\P_y&Q_y\end{pmatrix}
\binom{h_U(P,Q)}{h_V(P,Q)},
\]
and the matrix is invertible over \(B\). Consequently
\[
(f,f_x,f_y)=(h(P,Q),h_U(P,Q),h_V(P,Q)),
\]
and exactly
\[
 B/(f,f_x,f_y)\cong B\otimes_A A/(h,h_U,h_V).
\]

For irreducible characteristic-zero \(h\), \(\gcd(h_U,h_V)=1\), so the target
gradient locus is finite. If \(F\) is quasi-finite, no irreducible source
factor can divide both pulled-back derivatives: its curve would map into that
finite target locus, contradicting quasi-finiteness. The quotient is therefore
finite-dimensional and, because \(F\) is étale at every retained source
point,
\[
\dim_{\mathbf C}B/(f,f_x,f_y)
 =\sum_{p\in\operatorname{Sing}(h)}\#F^{-1}(p)\,\tau_p(h).
\]

This is a genuine target-pullback identity and can be used to check finite
singularity data. It is not a missing-branch obstruction: the normalization
branch \(E\) is outside \(X=\operatorname{Spec}B\), so the displayed length
counts only retained affine points. Comparing it with a full normalization or
compactified adjunction requires a new source-global theorem.

The signed HK controls \(f_n\) do not refute the identity because they are not
known to equal \(h(P,Q)\) for an irreducible target \(h\) and a Keller pair.
The localized formal Keller control has the identity only in its localized
coefficient ring and likewise supplies no polynomial-plane conclusion.

**FIRST UNSUPPORTED IMPLICATION:**
\[
\text{Tjurina base-change length/gradient coprimality}
\Longrightarrow
\text{a comparison between the missing }E\text{-branch and target singularity data}.
\]
No such comparison is proved here. Singular, nodal, cusp, branch-collision
and infinity corrections remain outside the exact affine length formula.
