# Source-line Euclidean division: automorphism verification and single-pivot refutation

This note executes Packet 3 of
[idea-inbox.md](idea-inbox.md#3-polynomial-division-on-the-space-of-source-lines):

1. **Automorphism verification (positive).** For every polynomial automorphism
   of \(\mathbb{C}^2\), the Euclidean algorithm in \(X\) on \((p_X,p_s)\) along
   \(y=tX+s\) has \(s\)-independent leading coefficients at every step (verified
   symbolically through 3-shear degree-12 automorphisms with lower terms and
   generic linear coordinate changes, and explained by Jung--van der Kulk).
2. **Single-pivot residue test (refuted).** On the cheapest falsifier
   \(P=x+x^2 y\) with determinant-\(1\) polynomial completion
   \((-4y^2,1-2xy)\), a polynomial row addition \(A(X,s,t)(p_X,p_s)\) kills
   both the pole in \(JC\) at the moving pivot \(s=0\) (already at \(A=2t\))
   and the second-row curl \(\partial_s J_{21}-\partial_X J_{22}\) to
   \(O(s^N)\) for \(N=1,2,3,4\) (explicitly constructed below). Hence no
   single-pivot local residue test at \(s=s_0(t)\) can rule out a degree drop.

## 1. Constant remainder degrees on automorphisms

Let \(P(x,y)\in\mathbb{C}[x,y]\), set \(p(X,s,t)=P(X,tX+s)\), and run the
Euclidean algorithm in \(X\) on \((r_0,r_1)=(p_X,p_s)\) over \(\mathbb{C}(t,s)\).
Because \(p_X=P_x+tP_y\) and \(p_s=P_y\), step 1 removes \(tP_y\) (or a
scalar multiple of \(P_y\)) and the subsequent steps run on \((P_x,P_y)\) along
\(y=tX+s\).

Direct symbolic computation over \(\mathbb{Q}(t,s)[X]\) confirms \(s\)-independent
leading coefficients at every step on alternating triangular automorphisms:

| Automorphism \(P\) | Degree | Remainder degrees | Leading coefficients |
|---|---:|---|---|
| \(x+y^2\) | 2 | \(1,1,0\) | \(2t^2,\ 2t,\ 1\) |
| \(x+(y+x^2)^2\) | 4 | \(3,2,0\) | \(4,\ 2,\ 1\) |
| \(y+(x+y^2)^3\) | 6 | \(5,5,4,0\) | \(6t^6,\ 6t^5,\ 3t^4,\ 1\) |
| \(y+(x+y^3+y^2)^3+(x+y^3+y^2)^2\) | 9 | \(8,8,6,0\) | \(9t^9,\ 9t^8,\ 3t^6,\ 1\) |
| \(u+v^2\) (\(u=x+y^2+y,\ v=y+u^2+2u\)) | 8 | \(7,7,6,4,0\) | \(8t^8,\ 8t^7,\ 4t^6,\ 2t^4,\ 1\) |
| \(u+v^2\) after \((x,y)\mapsto(x+2y,3x+5y)\) | 8 | \(7,7,6,4,0\) | \(8L^8,\ 40L^7,\ -\frac45 L^6,\ 10L^4,\ -\frac15\) (\(L=5t+3\)) |
| \(u+v^3+v^2\) (\(u=x+y^2,\ v=y+u^2,\ t=1\)) | 12 | \(11,11,10,8,0\) | \(12,\ 12,\ 6,\ 3,\ 1\) |

**Proposition 1 (Automorphisms have constant remainder degrees).** Every
polynomial automorphism \((P,Q)\) of \(\mathbb{C}^2\) has \(s\)-independent
leading coefficients at every step of the Euclidean algorithm on \((p_X,p_s)\)
over \(\mathbb{C}(t,s)\) for generic \(t\).

**Proof.** By the Jung--van der Kulk theorem, \((P,Q)\) is a composition of
invertible affine maps and shears \((u,v)\mapsto(u,v+f(u))\) with
\(\deg f\ge2\). By the chain rule, \((P_x,P_y)\) is the first row of a product
of invertible constant matrices and elementary matrices
\(\bigl(\begin{smallmatrix}1&f_j'(w_j)\\0&1\end{smallmatrix}\bigr)\),
\(\bigl(\begin{smallmatrix}1&0\\g_j'(w_j)&1\end{smallmatrix}\bigr)\), where
each intermediate coordinate \(w_j\) is a component of a lower-degree
automorphism and therefore has top homogeneous part a pure power of one linear
form. Along \(y=tX+s\) for generic \(t\), the leading coefficient in \(X\) of
every \(w_j\) (and hence of every \(f_j'(w_j)\) and every previous coordinate
derivative) is a nonzero polynomial in \(t\) alone, independent of \(s\).
Because \(\deg_X(f_j'(w_j))>0\) at each shear, Euclidean division in \(X\)
uniquely recovers each quotient \(f_j'(w_j)\) and each preceding remainder
with \(s\)-independent leading coefficient. \(\square\)

## 2. Refutation of the single-pivot residue test on \(P=x+x^2 y\)

For \(P=x+x^2 y\), \(p(X,s,t)=tX^3+sX^2+X\) has \((p_X,p_s)=(3tX^2+2sX+1,X^2)\).
The Euclidean algorithm gives remainders \(r_2=2sX+1\) (degree drop at \(s=0\))
and \(r_3=\frac{1}{4s^2}\) (double pole at \(s=0\)).

The determinant-\(1\) completion \((q_x,q_y)=(-4y^2,1-2xy)\) transforms in
\((X,s)\)-coordinates to
\[
 J=\begin{pmatrix}
  3tX^2+2sX+1 & X^2\\
  -4(tX+s)^2+t(1-2X(tX+s)) & 1-2X(tX+s)
 \end{pmatrix},
 \qquad \det J=1,\qquad DJ=JE_{21},
\]
with \(\operatorname{curl}(\text{row }1)=0\) and
\(\operatorname{curl}(\text{row }2)=\partial_s J_{21}-\partial_X J_{22}=-6(tX+s)\).
The accumulated column matrix \(C=C_1 C_2 C_3\) reduces \(J\) to
\[
 JC=\begin{pmatrix}0 & \frac{1}{4s^2}\\ -4s^2 & -\frac{t}{2s^2}\end{pmatrix}.
\]

**Proposition 2 (Polynomial row additions kill the pivot pole and curl to arbitrary tested order).**
For any polynomial \(A(X,s,t)\in\mathbb{C}(t)[X,s]\), replacing row \(2\) of
\(J\) by \((\text{row }2)+A\cdot(\text{row }1)\) preserves \(\det J=1\) and
gives
\[
 J_{\mathrm{new}}C
 =\begin{pmatrix}0 & \frac{1}{4s^2}\\ -4s^2 & \frac{A-2t}{4s^2}\end{pmatrix},
 \qquad
 \operatorname{curl}(\text{row }2\text{ of }J_{\mathrm{new}})
 =-6(tX+s)+A_s p_X-A_X p_s. \tag{1}
\]
In particular:
1. Setting \(A=2t\) cancels the entire pole in \(J_{\mathrm{new}}C\) at \(s=0\).
2. Setting \(A_1=9t^2 X^2+2t+6tXs\) gives
   \(\operatorname{curl}(\text{row }2)=s(6tX^2-6)=O(s)\).
3. Setting
   \(A_2=-54t^3 X^4 - 27t^2 X^2 + 2t + (6tX - 72t^2 X^3)s + (-12tX^2+3)s^2\)
   gives \(\operatorname{curl}(\text{row }2)=s^2(-24tX^3+12X)=O(s^2)\).
4. At \(t=1\), direct linear-system verification over \(\mathbb{Q}[X,s]\)
   finds polynomial solutions \(A\in\mathbb{Q}[X,s]\) with
   \(\operatorname{curl}(\text{row }2)=O(s^N)\) for \(N=2\) (\(\deg_X\le8\)),
   \(N=3\) (\(\deg_X\le8\)), and \(N=4\) (\(\deg_X\le12\)).

**Proof.** Equation (1) is a direct matrix and derivative calculation.
Expanding \(A=a_0(X,t)+a_1(X,t)s+a_2(X,t)s^2+\cdots\) in (1) gives the
\(s^0\)-condition \(-6tX+a_1(3tX^2+1)-a_0'X^2=0\), solved by
\(a_1=6tX+X^2 b_1(X,t)\) and \(a_0'=18t^2 X+b_1(3tX^2+1)\). The choice
\(b_1=0\), \(a_0(0,t)=2t\) yields (2). At order \(s^1\), the equation is
\(2a_2(3tX^2+1)=6-2Xa_1+a_1'X^2=6-6tX^2+X^4 b_1'\). Modulo \(3tX^2+1\), this
reduces to \(8+\frac{1}{9t^2}b_1'\), which vanishes for \(b_1=-72t^2 X\),
giving \(a_2=-12tX^2+3\) and (3). Higher orders \(N=3,4\) are verified
directly by exact linear solving over \(\mathbb{Q}\). \(\square\)

## 3. Conclusion

The constant-remainder-degree conjecture is true for all automorphisms of
\(\mathbb{C}^2\), but the proposed **single-pivot residue test** is **refuted**:
even on the reducible non-Keller polynomial \(P=x+x^2 y\), polynomial row
additions kill the pivot pole and the second-row curl at \(s=0\) to \(O(s^N)\)
(with \(X\)-degree growing linearly in \(N\)). Any viable route via the
source-line Euclidean chain must use global \(X\)-degree / \(s\)-polynomiality
bounds rather than a local residue at one moving pivot \(s=s_0(t)\).
