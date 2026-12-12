# Obstruction to excluding \(e \le M\) by finite-order tangent-tree inequalities

This note executes the cheapest falsifier for Packet 1 of
[idea-inbox.md](idea-inbox.md#1-the-tree-of-tangent-directions-on-a-degenerating-source-line):
at \((M,a,e)=(2,3,2)\) with all three cube-root conjugate centres under
\(s\mapsto\zeta_3 s\), we construct explicit **globally polynomial** pairs
\(F=(P,Q)\in\mathbb{C}[X,Y]^2\) whose Jacobian determinant equals a nonzero
constant through **arbitrary finite order** \(O(s^N)\) on all three conjugate
branches simultaneously, while realizing \(\operatorname{ord}_s F_X = a-e = a-M = 1\)
and a reduced tangent map of positive degree.

Consequently, no telescoping inequality on the tangent-direction tree that uses
only global polynomiality of \((F_X,F_Y)\), curl-freeness
\(\partial_Y F_X=\partial_X F_Y\), gluing across all conjugate branches, and
\(\det(F_X,F_Y)=\kappa+O(s^N)\) for any fixed finite \(N\ge0\) can prove
\(\operatorname{ord}_s F_X < a-M\) or exclude \(e\le M\).

## 1. Explicit \((M,a,e)=(2,3,2)\) polynomial family

Set \(Y=s^3\) and \(X=s^{-2}+s^{-1}u\), so \((M,a,e)=(2,3,2)\), \(a>M\),
\(e=a-M+1=2\le M\), and the radius exponent is \(e-a=-1\). The area-form
change of variables is
\[
 \frac{\partial(X,Y)}{\partial(s,u)}
 =\det\begin{pmatrix}-2s^{-3}-s^{-2}u & s^{-1}\\ 3s^2 & 0\end{pmatrix}
 =-3s,
 \qquad
 \det\frac{\partial(P,Q)}{\partial(X,Y)}
 =-\frac{1}{3s}(P_s Q_u - P_u Q_s). \tag{1}
\]
Define two polynomials in \(\mathbb{C}[X,Y]\):
\[
 W=X^3 Y^2-1,\qquad
 U_0=\frac{1}{3}W X^2 Y,\qquad
 S_1=X Y. \tag{2}
\]
Substituting \(X=s^{-2}+s^{-1}u\) and \(Y=s^3\) gives
\[
 S_1 = s + s^2 u, \qquad
 U_0 = u + 3s u^2 + \frac{10}{3}s^2 u^3 + \frac{5}{3}s^3 u^4 + \frac{1}{3}s^4 u^5. \tag{3}
\]
Because \((s,u)\mapsto(S_1,U_0)\) has identity linear part modulo \(s^2\)
(Jacobian \(1\) at \(s=0\)), formal inversion in \(\mathbb{C}[u][[s]]\)
produces, for every integer \(N\ge1\), explicit polynomials
\(s_N,u_N\in\mathbb{C}[S_1,U_0]\subseteq\mathbb{C}[X,Y]\) satisfying
\[
 s_N(s^{-2}+s^{-1}u,s^3)=s+O(s^{N+1}),\qquad
 u_N(s^{-2}+s^{-1}u,s^3)=u+O(s^{N+1}). \tag{4}
\]
At \(N=2\), explicit truncation yields
\[
 u_2 = U_0 - 3S_1 U_0^2 + \frac{53}{3}S_1^2 U_0^3,\qquad
 s_2 = S_1 - S_1^2 U_0. \tag{5}
\]

**Proposition 1 (Arbitrary-order surviving polynomial model).** For any
integer \(N\ge1\), define \(F=(P,Q)\in\mathbb{C}[X,Y]^2\) by
\[
 P = u_N^2 + s_N,\qquad Q = u_N^3 + \frac{3}{2}s_N u_N. \tag{6}
\]
Then:
1. \(F\in\mathbb{C}[X,Y]^2\) is globally polynomial on \(\mathbb{C}^2\), so
   \((F_X,F_Y)\) satisfies \(\partial_Y F_X=\partial_X F_Y\) identically and
   glues across the parent and all three conjugate branches
   \(X=\zeta_3^k s^{-2}+\zeta_3^{2k}s^{-1}u\), \(Y=s^3\) (\(k=0,1,2\)).
2. On all three conjugate branches,
   \[
    P = u^2 + s + O(s^{N+1}),\qquad
    Q = u^3 + \frac{3}{2}su + O(s^{N+1}),
   \]
   so the limiting output curve is the nonlinear cusp \(F_0(u)=(u^2,u^3)\) with
   reduced tangent map \([P_0'(u):Q_0'(u)]=[2:3u]\) of positive degree \(1\).
3. On all three conjugate branches,
   \[
    P_X = 2su + O(s^{N+1}),\qquad
    Q_X = 3su^2 + \frac{3}{2}s^2 + O(s^{N+1}),
   \]
   so \(\operatorname{ord}_s F_X = 1 = a-e = a-M\).
4. On all three conjugate branches,
   \[
    \det(F_X,F_Y) = -\frac{1}{2} + O(s^N). \tag{7}
   \]
   At \(N=2\) (using (5)), direct symbolic expansion gives
   \(\det(F_X,F_Y) = -\frac{1}{2} + 10s^2 u^2 + O(s^3)\).

**Proof.** Global polynomiality in (1) is immediate from \(u_N,s_N\in\mathbb{C}[X,Y]\).
Since \(Y=s^3\) is invariant under \(s\mapsto\zeta_3 s\), replacing \(s\) by
\(\zeta_3^k s\) sends \(X=s^{-2}+s^{-1}u\) to
\(\zeta_3^k s^{-2}+\zeta_3^{2k}s^{-1}u\) and preserves (2)–(7). Statements
(2) and (3) follow from (4), (6), and \(P_X=s P_u\), \(Q_X=s Q_u\). For (4),
substituting (2) into (1) gives
\[
 P_s Q_u - P_u Q_s
 = (1+O(s^N))(3u^2 + \tfrac{3}{2}s + O(s^{N+1}))
   - (2u + O(s^{N+1}))(\tfrac{3}{2}u + O(s^N))
 = \frac{3}{2}s + O(s^{N+1}),
\]
so \(\det(F_X,F_Y)=-\frac{1}{3s}(\frac{3}{2}s+O(s^{N+1}))=-\frac{1}{2}+O(s^N)\).
\(\square\)

## 2. Consequence

Packet 1's cheapest falsifier succeeds not only at order zero (\(N=1\)) but at
every finite truncation order \(N\ge1\), with a globally polynomial, curl-free
frame realizing all three conjugates simultaneously. Any exclusion of \(e\le M\)
must use the **global** constancy \(\det(F_X,F_Y)=\kappa\) on all of
\(\mathbb{C}^2\) (not a finite-order truncation along the degenerating branch
and its conjugates).
