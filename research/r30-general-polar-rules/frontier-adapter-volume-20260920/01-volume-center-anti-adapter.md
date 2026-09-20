# Volume-center anti-adapter: a scoped obstruction and its failure boundary

20 September 2026. **AUTHOR-DERIVATION; independent Luna review recorded.**

This note audits an Astra proposal that tried to force a row algebra from a
retained/missing finite-normalization record. It does not prove JC2 and does
not assert a Keller counterexample.

## Scoped volume lemma

Let

\[
R\subset S\subset B=\mathbf C[x,y],
\qquad X=\operatorname{Spec}B\subset Y=\operatorname{Spec}S,
\]

where (S) is the integral closure of (R) in
(K=\operatorname{Frac}B), (Y) is smooth, and
\(ω=dx\wedge dy\) extends regularly to (Y) and vanishes along a boundary
divisor (E\subset Y\setminus X).

For polynomial source coordinates \((\xi,\eta)\), put
\(\tau=\xi\eta\), (U=\xi A(\tau)), (V=\eta B(\tau)), and
\[
T=\mathbf C[\tau,U,V]≅
\mathbf C[\tau,U,V]/(UV-f(\tau)),
\qquad f=\tau A B.
\]
If (AB) is nonconstant and (R\subset T), then (S\subset T): every
element of (S) is integral over (R), hence over (T), and (T) is normal.

On (D(U)) and (D(V)),
\[
dx\wedge dy=-U^{-1}d\tau\wedge dU
=V^{-1}d\tau\wedge dV.
\]
Thus the source volume has order zero at every height-one prime of (T).

Consequently, **if** (E) has a codimension-one center (D\subset
\operatorname{Spec}T) under the birational map to (Y), then the pullback of
\(\omega\) has positive order at (D), contradicting the order-zero formula
on (T). This is the valid scoped obstruction.

## Explicit center failure

For (n\ge2), let
\[
t=xy,\quad h=t-1,\quad z_j=y^j h\ (1\le j\le n),\quad
S_n=\mathbf C[t,x,z_1,\ldots,z_n].
\]
The charts
\[
(S_n)_h=\mathbf C[x,y]_h,
\qquad
(S_n)_t=\mathbf C[t,t^{-1},x,b]/(x^n b-t^n(t-1)),
\quad b=z_n,
\]
show that (S_n) is smooth and normal and that
\(X=\operatorname{Spec}\mathbf C[x,y]=D(x)\cup D(h)\subset\operatorname{Spec}S_n).
The missing line is (E=(x,t-1)), with coordinate (b), and
\[
\operatorname{div}_{S_n}(dx\wedge dy)=(n-1)E.
\]

For (A,B\in\mathbf C[t]), write (a=\operatorname{ord}_{t=1}A) and
\(b_0=\operatorname{ord}_{t=1}B). Along (E),
\[
v_E(x)=1,\quad v_E(y)=-1,\quad v_E(t-1)=n,
\]
so
\[
v_E(U)=1+na,\qquad v_E(V)=-1+nb_0.
\]
If (b_0=0), (V) has a pole and (E) has no center on (T). If
(b_0\ge1), the center is contained in
\((t-1,U,V)), which is codimension two. Therefore the required divisor (D)
is not forced by the row inclusion.

An explicit finite-normalizer control with a nodal boundary is obtained from
\[
q=x+z_n,\qquad P=h+q^2,\qquad Q=q^3-q.
\]
Its boundary image satisfies
\[
Q^2-P(P-1)^2=-hG,
\]
with
\[
G=h^2+(3q^2-2)h+3q^4-4q^2+1,
\]
and the endpoint values (b=\pm1) map to the node ((P,Q)=(1,0)).
The exact Jacobian is
\[
J(P,Q)=(3q^2-1)(nb-x),
\]
so this is explicitly **non-Keller**. Products
\(a=(Q^2-P(P-1)^2)x) and
\(c=(Q^2-P(P-1)^2)y) lie in (S_n) and recover (x,y) after division by
the target factor; they do not supply a Keller contradiction.

## Review boundary

Fresh Luna review passes the normality, chart, volume-order, finite-extension
and Jacobian identities at their stated scope. It rejects the universal
anti-adapter conclusion at the first implication
\[
S\subset T
\Longrightarrow
\text{a height-one divisor of }T\text{ lies over }E.
\]
That implication is false without a non-contraction/height-one-center
hypothesis. The construction is a non-Keller control, not a characteristic-zero
Keller counterexample.

**Strategic verdict:** CENTRAL IDEA FALSIFIED, WITH USEFUL SURVIVOR CLASS.

The remaining bridge must use the complete (J(P,Q)=1) identity (or a new
source-global invariant); retained ideals, two sections, volume orders and
local endpoint data alone do not force the row adapter.
