# Luna exact audit: target-pullback Darboux cofactors

20 September 2026. Exact calculation at `main@ff54bf68`. This note records
the scope of a new target-pullback mechanism; it does not prove JC2.

## Exact identity

Let \(f=h(P,Q)\), where \(h\in\mathbf C[U,V]\) is irreducible, and assume
\(J(P,Q)=1\). With the dual derivations
\[
D_U=J(-,Q),\qquad D_V=J(P,-),
\]
the target Hamiltonian lift is
\[
\delta_h=h_V(P,Q)D_U-h_U(P,Q)D_V=J(-,f).
\]
If \(f=c\prod_i\rho_i\) is squarefree in \(B=\mathbf C[x,y]\), UFD
factor separation gives
\[
\delta_h(\rho_i)=\lambda_i\rho_i,\qquad \lambda_i\in B,
\qquad \sum_i\lambda_i=0.
\]
The gradient identity is equally exact:
\[
\nabla f=
\begin{pmatrix}P_x&Q_x\\P_y&Q_y\end{pmatrix}
\nabla h(P,Q),
\qquad (f_x,f_y)=(h_U(P,Q),h_V(P,Q)).
\]

## Boundary replay

At a generic smooth order-four boundary chart write
\[
\rho_i=s^{a_i}r_i(t)+\cdots,
\qquad f=s^4u_0(t)+\cdots,
\qquad dx\wedge dy=s^3a_0(t)\,ds\wedge dt+\cdots.
\]
For the formal Hamiltonian derivation of any signed product, the leading
cofactor is
\[
\lambda_{i,0}=
\frac{a_i r_i (u_0/r_i)'-(4-a_i)r_i'(u_0/r_i)}{a_0}.
\]
For the exact source controls
\[
f_n=\rho_{-n}\prod_{j=1}^{n+4}(K+c_jH),
\]
the positive factors have \(r_{j,0}=t\). For \(n\ge2\), the negative factor
has \(r_{-n,0}=\varepsilon\in\{1,-1\}\), and
\[
\lambda_{j,0}=\frac{n\varepsilon t^{n+3}}{a_0},
\qquad
\lambda_{-n,0}=-\frac{n(n+4)\varepsilon t^{n+3}}{a_0}.
\]
The sum is identically zero. The \(n=1\) replay gives five contributions
\(2t^5/a_0\) and one contribution \(-10t^5/a_0\), again summing to zero.

## Verdict and failure boundary

The target-pullback Darboux mechanism yields a valid necessary identity but no
new boundary restriction: the signed controls satisfy it exactly. The gradient
ideal equality supplies no positivity or factorwise regularity. The first
unsupported implication is
\[
\text{cofactor zero-sum + gradient ideal + conductor/infinity data}
\Longrightarrow
\text{factorwise regularity or exclusion of an actual }h(P,Q).
\]
The \(f_n\) are source-polynomial controls, not target pullbacks and not
Keller counterexamples; their survival therefore identifies the missing
target-realization input rather than falsifying JC2.

Exceptional target singularities, branch collisions, cusps and infinity are
not removed by this identity; they merely alter the local cofactor expansions.
