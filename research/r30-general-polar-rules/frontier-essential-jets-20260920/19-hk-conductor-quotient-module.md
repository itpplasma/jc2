# Residual HK conductor quotient as a finite module

20 September 2026. **EXACT-COMPUTATION-SCOPED; independent Luna review
pending.** This packet refines the reviewed residual-conductor calculation
without identifying it with the global retained ideal of a Keller source.

## Residual curve and normalization

On the residual component (K=0) of the six-generator algebra, write

\[
 A_C=\mathbf C[H,W]/(W^2-H(1+H^2)^2),
 \qquad d=1+H^2.
\]

Its normalization is (N=\mathbf C[z]), with

\[
 H=z^2,\qquad W=zd.
\]

As a (mathbf C[H])-module,

\[
 N=\mathbf C[H]\oplus z\mathbf C[H],
 \qquad
 A_C=\mathbf C[H]\oplus zd\mathbf C[H].
\]

Consequently the conductor is (dN), its contraction is
\((d,W)\subset A_C), and the normalization defect is

\[
 N/A_C\simeq z\mathbf C[H]/zd\mathbf C[H]
 \simeq \mathbf C[H]/(d).
\]

Thus the defect has dimension two over (mathbf C), with basis

\[
 e_0=[z],\qquad e_1=[zH].
\]

## Exact module action

Multiplication by (H) is

\[
 H e_0=e_1,\qquad H e_1=-e_0,
\]

because (H^2=-1) in (mathbf C[H]/(d)). In the ordered basis
((e_0,e_1)), its matrix is

\[
 [H]_{N/A_C}=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]

The conductor element (W=zd) acts by zero. On (K=0), the remaining
source generators satisfy (V=L=U=0), so they also act by zero. In
particular, the quotient is a torsion module for the boundary parameter
(V):

\[
 V(N/A_C)=0.
\]

The conductor support therefore maps to the single point (V=0) on the
boundary line (E\simeq\mathbf A^1_V). This is a precise limitation on
any functional constructed solely from this normalization defect: it is
supported over one boundary value and cannot, by itself, impose a
generic-(V) boundary-constancy condition on a pair (P,Q\in S).

## Scope

The checker proves the displayed module presentation and generator actions.
It does not construct the actual retained ideal of a hypothetical Keller
pair, identify the residual conductor with that ideal, or exclude a pair
with (J(P,Q)=1). The first unsupported bridge remains

\[
\text{residual conductor quotient}
\longrightarrow
\text{a source-global functional or boundary obstruction for }J=1.
\]

Replay:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \\
  research/r30-general-polar-rules/frontier-essential-jets-20260920/check_hk_conductor_quotient.py
```

Expected output: `PASS_EXACT_HK_CONDUCTOR_QUOTIENT_MODULE`.
