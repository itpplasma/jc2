# Zero-row Jacobian obstruction for an embedded source algebra

**Evidence class:** `INDEPENDENT-PASS-WITH-SCOPE` (Astra invention, fresh
Luna correction/review, 20 September 2026). The earlier claim about a finite
global coinvariant quotient is retired; only the zero-weight calculation below
is promoted.

## Theorem

Let (t=xy), let (A(t),B(t)\in\mathbf C[t]\setminus\{0\}), and put

\[
S_{A,B}=\mathbf C[t,xA(t),yB(t)]\subset\mathbf C[x,y],
\qquad f(t)=tA(t)B(t).
\]

Equivalently,

\[
S_{A,B}\simeq R=\mathbf C[t,u,v]/(uv-f(t)),
\quad u=xA(t),\quad v=yB(t).
\]

If (AB) is nonconstant, then no (P,Q\in S_{A,B}) have

\[
J_{x,y}(P,Q)\in\mathbf C^*.
\tag{1}
\]

## Proof from the zero row

The canonical weight decomposition is

\[
R=\mathbf C[t]\oplus\bigoplus_{i\ge1}u^i\mathbf C[t]
 \oplus\bigoplus_{i\ge1}v^i\mathbf C[t].
\tag{2}
\]

The Poisson brackets are

\[
\{u,t\}=u,\qquad \{t,v\}=v,\qquad \{u,v\}=f'(t).
\]

For (p,q\in\mathbf C[t]), direct Leibniz expansion gives

\[
\{u^ip,v^jq\}
=i u^iv^j p q'+j u^iv^j p'q
 +ij f'(t)u^{i-1}v^{j-1}pq.
\]

When (i=j), using (u^iv^i=f^i), this becomes

\[
\{u^ip,v^iq\}=\bigl(i f(t)^i p(t)q(t)\bigr)'.
\tag{3}
\]

Only equal positive and negative rows contribute to the weight-zero component
of a bracket. Therefore for arbitrary (P,Q\in R),

\[
\{P,Q\}_0=\Theta'(t),
\qquad \Theta\in f(t)\mathbf C[t].
\tag{4}
\]

If (1) held, its weight-zero component would be the same nonzero constant
(\kappa), so (\Theta'=\kappa) and (\Theta=\kappa t+C). But
(f=tAB) divides (\Theta), whereas (AB) is nonconstant; a polynomial of
degree at least two cannot divide a nonconstant linear polynomial. This is a
contradiction.

The argument uses only the zero row. It does **not** claim that the full
quotient (R/\operatorname{span}\{J(F,G)\}) is finite-dimensional; the
rowwise quotients form infinitely many copies of \(\mathbf C[t]/(f)).

## Controls and adapter gap

For (A=1+t+t^2, B=1+t), the presentation has

\[
f=t(t+1)(t^2+t+1),
\qquad R=\mathbf C[t,u,v]/(uv-f(t)).
\]

The polynomial pair (P=u^2+v, Q=u^3) is an explicit non-Keller cusp
control:

\[
J_{u,v}(P,Q)=-3u^2,
\qquad J_{x,y}(P,Q)=-3u^2 f'(t).
\]

It is not a JC2 counterexample. Localized, cyclic, cusp, automorphism and
arbitrary-depth controls do not supply the embedded row algebra (2). No claim
is made that every actual finite-normalizer record has this form.

**First unsupported implication:**

\[
\boxed{
\text{an arbitrary actual C1 polynomial Keller record admits}\
\text{coordinates }t=xy, A,B\text{ with }AB\text{ nonconstant and }P,Q\in S_{A,B}.
}
\]

Two-section generation and the logarithmic two-form identity do not establish
this adapter. The theorem is nevertheless a genuine source-global obstruction
for the entire embedded row class.

Finite Luna checks: replay (2)--(4), verify the bracket signs, and test the
explicit cusp control. Do not revive the retired finite-dimensional quotient
claim.
