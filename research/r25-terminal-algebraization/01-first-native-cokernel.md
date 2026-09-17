# R25 first native cokernel: complete delta=4 prefix stratification

17 September 2026. **AUTHOR-PROOF / EXACT-NATIVE-CONTROL.** Terminal verdict **OPEN**.

This note performs the first calculation requested by `PLAN.md`: the native restricted Bezout map at the first algebraization boundary.  It is deliberately restricted to the smallest quadratic-cubic sector

\[
(u,v;r,s)=(2,3;2,3),\qquad \delta=2v-u=4,
\]

under the R24 hypotheses (maximal-span squarefree face, simple nonzero root, even \(u\)).  The result is two-sided:

* a **constant common prefix is excluded** by a one-dimensional native cokernel on the exact inhomogeneous Keller row;
* every **nonconstant allowed common prefix saturates that same first boundary**, so a universal first-defect contradiction is false.

Thus the first native boundary is now completely classified in this sector.  The next useful calculation is the following native row on the nonconstant-prefix stratum, not another unrestricted formal Bezout row.

## Working packet

**TERMINAL CLAIM.** Exclude every literal RNS survivor, hence the degree-minimal hypothetical nonautomorphism, or algebraize one to an exact polynomial Keller counterexample.

**ESTABLISHED.** R24 gives an actual polynomial approximate root through root row \(j=\delta+1\), and the first support-allowed nonnative root monomial at \(j=\delta+2\) is \(t^2z=1/y\).  R25 proves that unrestricted one-variable Bezout maps are saturated, so only the native coefficient spaces can produce an obstruction.

**FIRST GAP.** Compute those exact native spaces at \(j=\delta+2=6\), insert the full inhomogeneous terminal recurrence, and decide whether its class survives the restricted image.

**FALSIFIER.** A prefix-dependent native space may acquire enough directions to make the restricted map surjective.  The calculation below exhibits exactly that phenomenon.

**CHECK.** `check_first_native_cokernel.py` derives the finite native spaces directly from the two rectangles, computes the restricted ranks symbolically, checks the inhomogeneous constant-prefix obstruction, and independently verifies explicit original-polynomial witnesses by direct toric substitution.  It reports **40/40 exact checks PASS**.

## 1. Legal normalization and coefficient extraction

In this sector the R24 chart is

\[
x=tz,\qquad y=t^{-2}z^{-1},\qquad z=x^2y.
\]

A determinant-one diagonal source scaling
\[
(X,Y)=(\lambda x,\lambda^{-1}y)
\]
sends \(z\mapsto \lambda z\), preserves the native rectangles and the Keller constant, and therefore normalizes the chosen nonzero face root to \(\alpha=1\).

R24 has \(d_1=0\).  Since the common prefix has degree at most \(\delta-1=3\), write it exactly as

\[
h(t)=1+A t^2+B t^3,\qquad z=h(t)+t^4W.                 \tag{1}
\]

For an original monomial \(x^iy^k\),

\[
x^iy^k=t^{\,i-2k}z^{\,i-k}.                           \tag{2}
\]

Fix all terminal coefficients below order \(t^6\).  Define \(V_6^P\) and \(V_6^Q\) to be the possible fresh \(t^6\) coefficients arising from polynomials in the literal rectangles

\[
0\le i\le4,\ 0\le k\le6
\quad\hbox{and}\quad
0\le i\le6,\ 0\le k\le9,
\]
respectively, whose expansion under (1) vanishes at every lower \(t\)-order.

Equation (2) makes this a finite exact linear problem: the coefficient of each \(t^mW^\ell\) is an integer-binomial polynomial in \(A,B\).

## 2. Constant prefix: an exact one-dimensional cokernel

First take \(A=B=0\).  Exact elimination of every lower coefficient gives

\[
V_6^P=\langle W,W^2\rangle,\qquad
V_6^Q=\langle 1,W,W^2,W^3\rangle.                    \tag{3}
\]

These spaces are realized by literal native polynomials.  Four convenient witnesses are

\[
\begin{aligned}
x^2(x^2y-1)&\longmapsto t^6W+O(t^7),\\
y(x^2y-1)^2&\longmapsto t^6W^2+O(t^7),\\
x^6&\longmapsto t^6+O(t^7),\\
y^3(x^2y-1)^3&\longmapsto t^6W^3+O(t^7),
\end{aligned}                                         \tag{4}
\]
and each left-hand side lies in the appropriate closed rectangle and has no lower terminal term.

After the R24 quadratic-cubic normalization, write

\[
A_0(W)=W^2,\qquad B_0(W)=\beta W^3+bW,\qquad \beta b\ne0.   \tag{5}
\]

The restricted row operator is

\[
T_6(u,v)=u(3\beta W^2+b)-2Wv.                         \tag{6}
\]

Using (3),

\[
\operatorname{im}T_6
=\langle W,W^2,W^3,W^4\rangle
\subset \mathbf C[W]_{\le4}.                          \tag{7}
\]

Hence the cokernel is one dimensional, detected by the constant coefficient.

Now insert the **full inhomogeneous** recurrence, rather than only its homogeneous support.  R24 gives, below order six,

\[
P=W^2+a_*t^3+O(t^4),\qquad
Q=\beta W^3+bW+\frac32\beta a_*Wt^3+O(t^4),
\qquad a_*\ne0.                                       \tag{8}
\]

For the R25 recurrence

\[
6(a_6B_0'-A_0'b_6)+F_6=c_5,
\]
the only lower cross term is the \(3+3\) term, so

\[
F_6
=3a_*\left(\frac32\beta a_*W\right)'
=\frac92\beta a_*^2.                                  \tag{9}
\]

For the constant prefix \(z=1+t^4W\),

\[
\frac{\kappa t^2}{z}
=\kappa t^2-\kappa Wt^6+\cdots,
\]
and therefore \(c_5=0\).  Thus the required right-hand side at row six is

\[
c_5-F_6=-\frac92\beta a_*^2,                          \tag{10}
\]
a nonzero constant.  By (7), (10) is not in the native image.

**The constant-prefix \((2,3;2,3)\), \(\delta=4\) nodal survivor is therefore excluded.**

This is a genuine native-support exclusion: the unrestricted formal Bezout map is onto, but the literal original rectangles omit exactly the constant direction needed by the Keller endpoint.

## 3. A nonzero \(t^2\) prefix saturates the same row

Set \(B=0\), \(A\ne0\).  The exact fresh native spaces become

\[
\begin{aligned}
V_6^P
 &=\left\langle
 W-2A^2,\ (W-2A^2)(W+A^2)
 \right\rangle,\\
V_6^Q
 &=\left\langle
 W-2A^2,\ (W-2A^2)(W+A^2),\
 1,\ (W-A^2)^3
 \right\rangle.                                      \tag{11}
\end{aligned}
\]

For (6), a \(5\times5\) maximal minor of the corresponding coefficient matrix is

\[
-32A^2 b,                                             \tag{12}
\]
so \(T_6\) is surjective onto \(\mathbf C[W]_{\le4}\) for every \(A\ne0\).

This is not a formal artifact.  At \(A=1\), explicit original-polynomial directions are

\[
\begin{aligned}
x^2(x^2y-x^2-1)
   &\longmapsto t^6(W-2)+O(t^7),\\
(x^2y-x^2-1)(x^2y^2+x^2y+x^2-y-2)
   &\longmapsto t^6(W-2)(W+1)+O(t^7),\\
x^6&\longmapsto t^6+O(t^7),\\
(x^2y^2-y-1)^3
   &\longmapsto t^6(W-1)^3+O(t^7).
\end{aligned}                                         \tag{13}
\]

Thus the first native defect does **not** furnish a universal cokernel functional.

## 4. A nonzero \(t^3\) prefix also saturates

Set \(A=0\), \(B\ne0\).  The exact spaces have the simpler spans

\[
V_6^P=\langle 1,W^2\rangle,\qquad
V_6^Q=\langle 1,W,W^2,W^3\rangle.                    \tag{14}
\]

Since \(1\in V_6^P\), the image of \(B_0'=b+3\beta W^2\) supplies a nonzero constant, while \(-2WV_6^Q\) supplies every degree \(1,\dots,4\).  Hence again

\[
\operatorname{im}T_6=\mathbf C[W]_{\le4}.             \tag{15}
\]

## 5. Generic allowed prefix and complete first-boundary stratification

When \(B\ne0\) and \(A\) is arbitrary, exact elimination gives

\[
V_6^P
 =\left\langle
 1,\ W^2-4A^2W+4A^4+3AB^2
 \right\rangle,                                      \tag{16}
\]
while

\[
V_6^Q=\mathbf C[W]_{\le3}.                            \tag{17}
\]

The same argument as in (14)-(15) makes \(T_6\) surjective.  Combining (7), (12), and (15)-(17) yields the complete classification for every allowed prefix (1):

\[
\operatorname{codim}_{\mathbf C[W]_{\le4}}\operatorname{im}T_6
=
\begin{cases}
1,&A=B=0,\\
0,&(A,B)\ne(0,0).
\end{cases}                                           \tag{18}
\]

The unique cokernel stratum is exactly the constant-prefix stratum, and (10) excludes it.  Every surviving prefix has enough original native freedom to solve the first algebraization-boundary row.

## 6. Strategic consequence

The first native defect is productive but not terminal.  It gives a clean stratification rather than a universal contradiction:

1. **closed:** \(h(t)\equiv1\) through order three;
2. **survives row six:** every \(h(t)=1+At^2+Bt^3\) with \((A,B)\ne(0,0)\).

The next calculation should therefore **condition on \((A,B)\ne(0,0)\), solve row six natively, and advance exactly one boundary row** with the complete scalar-Faber/Laurent-cancellation equations retained.  Recomputing the unrestricted Bezout recurrence or the already-saturated row six would add no information.

If the next native rows remain surjective on the surviving prefix strata, the R25 stopping rule should be followed: pass to the off-diagonal terminal collision and the conductor/divided-difference object rather than continuing a formal row staircase.

No polynomial inverse and no genuine polynomial Keller counterexample is obtained here.
