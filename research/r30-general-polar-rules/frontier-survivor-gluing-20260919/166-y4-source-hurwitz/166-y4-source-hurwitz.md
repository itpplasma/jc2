# Y4 source-faithful branch cycles for the literal (Y_1) projection

20 September 2026. `EXACT-COMPUTATION-SCOPED`; this is a bounded
source-faithful projection control, not a Keller pair and not a global
retained-meridian certificate.

## Claim and source

For the literal (Y_1) source used in the reviewed source adapter, take the
regular functions

\[
 P=x,\qquad Q=xy^3+y^2-y,
\]

and restrict to the target line (Q-2P=0). The resulting source curve is

\[
 x= f(y):=\frac{y-y^2}{y^3-2}.
\]

The task is to compute the actual degree-three branch cycles of this rational
map in one fixed sheet basis, rather than insert an admissible (S_3) tuple.
The pair is deliberately non-Keller:

\[
 J(P,Q)=3xy^2+2y-1.
\]

Thus every conclusion below is a source-faithful control for the projection
and Hurwitz adapter only.

## Exact branch data

The derivative is

\[
 f'(y)=\frac{h(y)}{(y^3-2)^2},
 \qquad h(y)=y^4-2y^3+4y-2.
\]

Eliminating (y) between (x(y^3-2)+y^2-y=0) and (h(y)=0) gives

\[
 b(x)=108x^4-36x^2-12x-1.
\]

Its discriminant is (-80621568\neq0), so there are four simple finite
branch values. Their real/complex isolating boxes are

\[
\begin{array}{c|c}
\text{label}&\text{box}\ \hline
 b_+&(0.71,0.72)\\
 b_-&(-0.14,-0.13)\\
 b_U&(-0.29,-0.28)+i(0.11,0.12)\\
 b_L&\overline{b_U}.
\end{array}
\]

The basepoint is (x_0=0), which is not a branch value. Its projective
fiber has the three labelled points

\[
 s_0:y=0,\qquad s_1:y=1,\qquad s_2:y=\infty.
\]

Use the radial star paths (\gamma_j(t)=t b_j), with small positively
oriented terminal circles, ordered counterclockwise as

\[
 (b_+,b_U,b_-,b_L).
\]

The two real paths identify the colliding sheets directly from the real
branches: (b_+) joins (s_0) to (s_2), while (b_-) joins (s_0) to
(s_1). The upper and lower paths are complex conjugates, hence have the
same transposition in the real base sheet labelling. Since (f) is unramified
over (x=\infty), the ordered product of the four finite branch cycles is
the identity. These facts force

\[
 \tau_+=(s_0\ s_2),\qquad
 \tau_U=(s_1\ s_2),\qquad
 \tau_-=(s_0\ s_1),\qquad
 \tau_L=(s_1\ s_2),
\]

with

\[
 \tau_+\tau_U\tau_-\tau_L=1.
\]

The checker verifies the exact product and transitivity, while the displayed
real/conjugate argument is the source-level identification of the tuple; it
is not inferred from a freely chosen factorization.

## Root matrix, exact dependencies, and transport convention

With (e_i) the standard sheet basis, use roots (e_a-e_b). The actual
branch-root matrix is

\[
 Q_{\rm src}=
 \begin{pmatrix}
 1&0&1&0\\
 0&1&-1&1\\
 -1&-1&0&-1
 \end{pmatrix},
 \qquad \operatorname{rank}_{\mathbb Q}Q_{\rm src}=2.
\]

Its exact kernel has basis

\[
 k_1=(-1,1,1,0)^T,
 \qquad k_2=(0,-1,0,1)^T.
\]

Equivalently,

\[
 -\alpha_+ +\alpha_U+\alpha_-=0,
 \qquad -\alpha_U+\alpha_L=0.
\]

The radial-star transport matrices in this fixed basis are the identity: no
other branch point is crossed by a radial path. The four terminal branch
monodromies are recorded as the exact sheet permutation matrices for
(\tau_+,\tau_U,\tau_-,\tau_L). An adjacent-basis Hurwitz move is the usual
unimodular block

\[
 H_i(c)=\begin{pmatrix}0&1\\1&-c\end{pmatrix},
 \qquad c=\langle\alpha_i,\alpha_{i+1}\rangle,
\]

and the checker verifies this convention on the actual tuple as a separate
basis-change control. It does not silently identify branch-root relations
with retained-prime relations in (\pi_1(\mathbb A^2-D)).

## What this closes and what remains open

This is an actual source-fiber record with:

* exact branch polynomial and nonzero discriminant;
* a fixed basepoint and projective sheet labels;
* explicit radial paths and their branch-cycle tuple;
* exact product, transitivity and root-kernel rank/dependence;
* exact monodromy and Hurwitz matrix conventions.

It proves, at this literal non-Keller source, that four distinct critical
values do not imply independent branch-root data. The exact dependency is
(k_1,k_2) above; it is not a numerical-root artifact.

The first unsupported implication remains

\[
\text{source-fiber branch cycles}
\Longrightarrow
\text{based retained-prime words and a global }H_{\rm fill}
\]

for a hypothetical Keller normalization. The projection fiber record does
not provide the plane-divisor complement presentation, retained/missing
factorization, or a source-labelled filling quotient. It also does not prove
any source-uniform transport-independence theorem.

## Replay

```text
PYTHONDONTWRITEBYTECODE=1 python3 \\
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/166-y4-source-hurwitz/check_y4_source_hurwitz.py
```

Expected status:

```text
PASS_EXACT_SOURCE_HURWITZ_BRANCH_CYCLE_CONTROL
```

