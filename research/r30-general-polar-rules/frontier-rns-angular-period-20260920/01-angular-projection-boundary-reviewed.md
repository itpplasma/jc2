# Angular projection boundary in the RNS rectangle

**Evidence class:** `INDEPENDENT-PASS-WITH-SCOPE` (fresh Luna review,
20 September 2026). This records a valid projection identity and its exact
failure; it is not an RNS closure.

## Hypotheses and valid identity

Let

\[
H=x^uy^v,\quad P=H^r+U,\quad Q=\beta H^s+V,
\]

with (u,v>0), (1<r<s), ((r,s)=1), (eta\ne0), literal RNS
rectangles for (U,V), and the complete identity

\[
J(P,Q)=J(U,V)+H^{r-1}J(H,W)=1,
\qquad W=rV-\beta sH^{s-r}U.
\]

For a cyclic action

\[
\gamma_\zeta(x,y)=(\zeta^{-b}x,\zeta^ay),\qquad \zeta^d=1,
\]

the normalized character projection

\[
\Pi_kF=d^{-1}\sum_{j=0}^{d-1}\zeta^{-jk}F\circ\gamma_\zeta^j
\]

satisfies, whenever (P=\Pi_0P),

\[
J(P,\Pi_kQ)\circ\gamma_\zeta
 =\zeta^{k-(a-b)}J(P,\Pi_kQ).
\]

Hence the exact Keller equation gives

\[
J(P,\Pi_kQ)=0\ (k\not\equiv a-b\pmod d),\qquad
J(P,\Pi_{a-b}Q)=1. \tag{1}
\]

Under the separately reviewed plane-kernel input

\[
\ker_{\mathbf C[x,y]}J(P,-)=\mathbf C[P], \tag{2}
\]

a nonselected component is a polynomial in (P). If it contains the
\(\beta H^s\) corner, literal rectangles give (\deg_xP=ru) and
\(\deg_x\Pi_kQ=su), so the component would force (r\mid s), impossible.

## Exact failure of the proposed closure

The RNS hypotheses do not force a nontrivial angular period, nor do they
force the selected character to be zero. The attempted implication

\[
d\mid r\,\omega(H),\ (r,s)=1
\Longrightarrow d\mid\omega(H)\text{ or }d\mid(a-b)
\]

is false when (d) shares a factor with (r). The only forced congruence for
the (H^s) component is the resonant relation

\[
s\,\omega(H)\equiv a-b\pmod d.
\]

If (d\mid(a-b)) and the action is effective, then (P) has no linear term
and (J(P,Q)(0)=1) is impossible. The (d=0) case needs the full
\(\mathbf C^*\)-weight decomposition, not finite averaging; a positive
weight-zero component likewise has no linear term. These are only the
zero-character branches.

## Controls and nonclaims

The family (H=xy^v), (U=x+y^v),

\[
P=H^2+U,\qquad
Q=H^3+\tfrac32HU+y+x^2+y^{2v}
\]

has the discarded block

\[
J(P,Q^{[0]})=\bigl(4HU-\tfrac32U+2\bigr)v y^{v-1}(y^v-x)\ne0,
\]

so it is an exact non-Keller control. Localized Jacobian-one maps lack the
polynomial-plane kernel/origin hypotheses; automorphisms lack the common
proper-power rectangle. No trace regularity, support-lattice saturation,
aperiodicity closure, or JC2 conclusion follows.

**First unsupported implication:**

\[
\text{full coupled RNS rows}
\Longrightarrow
\text{a nontrivial angular period or a support-lattice violation}.
\]

The angularly aperiodic/resonant sector remains open. Finite Luna checks are
to replay (1), the determinant normalization, the degree contradiction under
(2), the shared-factor congruence failure, and the displayed control.
