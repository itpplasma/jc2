# B0: center-preserving Hamiltonian descent is impossible

20 September 2026. **REFUTED WITH SCOPE; independently reviewed.**
This note records a falsifier for one proposed RNS descent, not a theorem
excluding the RNS residual.

## Exact coupled identity

Let
\[
H=x^uy^v,\quad P=H^r+U,\quad Q=\beta H^s+V,
\quad W=rV-\beta sH^{s-r}U,
\]
with \(r<s\). Direct expansion gives
\[
J(P,Q)=J(U,V)+H^{r-1}J(H,W).
\tag{B0.1}
\]
Writing \(\delta=J(H,-)\), the Hamiltonian flow
\(\tau_t=\exp(t\delta)\) preserves brackets and (H), hence preserves the
complete coupled equation (B0.1) formally:
\[
U_t=\tau_tU,\quad V_t=\tau_tV,\quad W_t=\tau_tW.
\]
This is not a legal polynomial descent in general.

## Polynomial rigidity and orbit obstruction

If \(F,G\in\mathbf C[x,y]\), \(J(F,G)\in\mathbf C^*\), and
\(F^uG^v=\lambda x^uy^v\), unique factorization forces \(F,G\) to be
diagonal monomials (or an axis interchange when \(u=v\)). Thus a nontrivial
polynomial Keller source change preserving the monomial center cannot lower
the support.

For every monomial,
\[
\delta^n(x^iy^j)=
\prod_{k=0}^{n-1}(uj-vi+k(v-u))
 x^{i+n(u-1)}y^{j+n(v-1)}.
\tag{B0.2}
\]
When \(u+v>2\), a source-linear monomial in a pair with nonzero Jacobian at
the origin has a nonterminating orbit, so a fixed polynomial rectangle cannot
be preserved by the flow. The exact flow for \(H=x^2y\) is
\[
\left(x/(1+tx),\ y(1+tx)^2\right),
\]
which has Jacobian one and preserves \(H\), but is rational for \(t\ne0\).

The first unsupported implication in the proposed descent was therefore
\[
\text{formal Hamiltonian preservation of (B0.1)}
\Longrightarrow
\text{a nontrivial polynomial center-preserving descent}.
\]
It is false. Target shears remain a different operation and were not excluded.

## Saturation control

The related division step is also invalid: \(H^mK_0\in\mathbf C[H,S]\) does
not imply \(K_0\in\mathbf C[H,S]\). For example, with
\(H=x(1+xy)\), \(S=Hy\), and \(K_0=\frac38Hy^2\), one has
\[
\frac34S^2-2HK_0=0,
\]
but \(K_0=\frac38S^2/H\notin\mathbf C[H,S]\). The associated polynomial
pair is explicitly non-Keller. This control kills saturation-based peeling,
not the exact RNS equation.

## Scope and next bridge

Automorphisms, localized Keller flows, zero/signed weights, proper powers,
the \(e=4\) conductor survivor, and finite-depth shadows remain separate
controls. No source-label, trace, endpoint, or counterexample conclusion is
claimed. The next B0 attack must use the reviewed Hamiltonian image sieve and
the coupled \(W\)-recurrence, or a genuinely different legal target operation;
it may not reuse center-preserving flow or division by \(H\).

Finite Luna checks: replay (B0.1), (B0.2), the rational flow and its Jacobian,
and the saturation example; test target shears separately.
