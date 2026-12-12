# Inverse Bézout matrix residue identity and denominator wall

This note executes Packet 4 of
[idea-inbox.md](idea-inbox.md#4-escaping-inverse-branches). We verify the
exact residue formula for \(B(Y)^{-1}\) at \(Y=\infty\), execute the cheapest
falsifier \((x,x^2 y+y+x)\) after a determinant-\(1\) rotation to separate the
Jacobian denominator from the escaping-branch denominator, and isolate the
wall blocking cancellation of the leading determinant factor.

## 1. Exact residue identity at infinity

Let \(P,Q\in\mathbb{C}[X,Y]\) in generic linear source coordinates, with
\(d=\max(\deg P,\deg Q)\), \(f=P-p\), \(g=Q-q\), and
\(v(X)=(1,X,\dots,X^{d-1})^T\). Define the \(d\times d\) symmetric Bézout
matrix \(B(Y)\in M_d(\mathbb{C}[p,q,Y])\) by
\[
 v(X)^T B(Y) v(Z) = \frac{f(X,Y)g(Z,Y)-f(Z,Y)g(X,Y)}{X-Z}. \tag{1}
\]

**Proposition 1 (Trace formula for \([Y^{-1}]B(Y)^{-1}\)).** For generic
\((p,q)\) whose \(\mu\) finite solutions \((X_1,Y_1),\dots,(X_\mu,Y_\mu)\) of
\(f=g=0\) are simple with distinct ordinates \(Y_i\), and such that \(f,g\)
have no common root at \(X=\infty\) for any finite \(Y\in\mathbb{C}\):
1. At each \((X_i,Y_i)\), \(B(Y_i)v(X_i)=0\) and
   \[
    v(X_i)^T B_Y(Y_i) v(X_i) = J(P,Q)(X_i,Y_i). \tag{2}
   \]
2. By the residue theorem on \(\mathbb{P}^1_Y\), the coefficient of \(Y^{-1}\)
   in the Laurent expansion of \(B(Y)^{-1}\) at \(Y=\infty\) is
   \[
    \bigl[Y^{-1}\bigr](B(Y)^{-1})_{a,b}
    = \sum_{i=1}^{\mu}\frac{X_i^{a+b}}{J(P,Q)(X_i,Y_i)}
    \qquad (0\le a,b\le d-1). \tag{3}
   \]
3. When \(J(P,Q)=1\), \(\bigl[Y^{-1}\bigr](B(Y)^{-1})_{a,b}=\operatorname{Tr}_{L/K}(X^{a+b})\),
   and in particular the \((0,0)\)-entry is the constant \(\mu\).

**Proof.** Evaluating (1) at \(X=X_i,Y=Y_i\) gives \(v(X_i)^T B(Y_i)v(Z)=0\)
for all \(Z\), hence \(B(Y_i)v(X_i)=0\). Differentiating (1) in \(Y\) at
\(X=X_i,Y=Y_i\) (where \(f(X_i,Y_i)=g(X_i,Y_i)=0\)) gives
\[
 v(X_i)^T B_Y(Y_i) v(Z)
 = \frac{f_Y(X_i,Y_i)g(Z,Y_i)-g_Y(X_i,Y_i)f(Z,Y_i)}{X_i-Z}.
\]
Taking \(Z\to X_i\) by L'Hôpital's rule yields
\(v(X_i)^T B_Y(Y_i)v(X_i)=f_X g_Y-f_Y g_X=J(P,Q)(X_i,Y_i)\), proving (2).
Since \(B(Y_i)\) has corank \(1\) with kernel spanned by \(v(X_i)\), the
simple pole of \(B(Y)^{-1}\) at \(Y=Y_i\) has residue
\(v(X_i)v(X_i)^T/(v(X_i)^T B_Y(Y_i)v(X_i))=v(X_i)v(X_i)^T/J(P,Q)(X_i,Y_i)\).
Because the finite poles of \(B(Y)^{-1}\) are precisely \(Y_1,\dots,Y_\mu\),
summing residues gives (3), and \(J=1\) specializes (3) to the field trace.
\(\square\)

## 2. Cheapest falsifier and separation of denominators

Apply the determinant-\(1\) source rotation \((x,y)=(X+Y,X+2Y)\) to
\((x,x^2 y+y+x)\):
\[
 P_0 = X+Y,\qquad
 Q_0 = (X+Y)^2(X+2Y)+(X+2Y)+(X+Y),\qquad
 J(P_0,Q_0)=(X+Y)^2+1.
\]
Direct symbolic computation of the \(3\times3\) Bézout matrix \(B_0(Y)\) gives
\[
 \det B_0(Y) = -(p^2+1)Y - (p^3+2p-q),
\]
and for all \(0\le a,b\le2\),
\[
 \bigl[Y^{-1}\bigr](B_0(Y)^{-1})_{a,b}
 = \frac{X_1^{a+b}}{p^2+1}
 = \frac{(2p^3+3p-q)^{a+b}}{(p^2+1)^{a+b+1}},
 \qquad X_1 = \frac{2p^3+3p-q}{p^2+1}.
\]
Thus the denominator \(p^2+1\) enters from **two separate sources**:
- one factor \((p^2+1)^{-1}\) comes from the nonconstant Jacobian
  \(J(P_0,Q_0)=p^2+1\) on the fibre (visible already in the \((0,0)\)-entry
  \((p^2+1)^{-1}\));
- the remaining factors \((p^2+1)^{-(a+b)}\) come from the pole of the
  escaping coordinate \(X_1\) itself over the missing curve \(p^2+1=0\).

By comparison, for the rotated Keller automorphism \((x+y^2,y)\) under the
same rotation, \(J=1\), \(\det B_1(Y)=Y+p-q^2-q\) (constant leading
\(Y\)-coefficient), and \([Y^{-1}](B_1^{-1})_{a,b}=(2p-2q^2-q)^{a+b}\in\mathbb{C}[p,q]\).

## 3. Exact wall

For a Keller pair (\(J=1\)), the leading \(Y\)-coefficient \(c_\mu(p,q)\) of
\(\det B(Y)\) vanishes precisely on the affine nonproperness locus
\(\bigcup_E\Gamma_E\). By Proposition 1(3), \(c_\mu(p,q)\) cancels
automatically from the \((0,0)\)-entry (which equals \(\mu\)), while
cancellation of \(c_\mu(p,q)\) from \([Y^{-1}](B(Y)^{-1})_{a,b}\) for all
\(a,b\) (across triangular target enlargements) is **equivalent** to
\(\operatorname{Tr}_{L/K}(X^k)\in\mathbb{C}[p,q]\) for all \(k\ge1\), i.e.
integrality of \(X\) over \(\mathbb{C}[p,q]\) and nonexistence of escaping
branches. Symmetric elimination of \(B(Y)\) over \(\mathbb{C}[p,q]\) does not
by itself separate a Keller pair with nonconstant \(c_\mu(p,q)\) from the
polynomially-cancelling case without a new mechanism bounding poles of
\(\operatorname{Tr}_{L/K}(X^k)\) on \(\Gamma_E\).
