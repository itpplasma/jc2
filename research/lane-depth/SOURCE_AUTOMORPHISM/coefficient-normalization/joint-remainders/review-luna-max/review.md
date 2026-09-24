VERDICT: **PASS-WITH-SCOPE** — the coefficient lemma is valid as stated; no invalid load-bearing bridge appears within its stated boundary.

**FIRST BAD BRIDGE:** none.

### Reconstruction

Using \(J(P,Q)=P_xQ_y-P_yQ_x\),

\[
P_xQ_y=\sum_{i,j} i\,a_i b_j' x^{i+j-1},\qquad
P_yQ_x=\sum_{i,j} j\,a_i' b_j x^{i+j-1},
\]

so

\[
C_k=[x^k]J(P,Q)
=\sum_{i+j=k+1}(i\,a_i b_j'-j\,a_i'b_j).
\]

Thus \(C_0=\kappa\) and \(C_k=0\) for \(k\ge1\).

For \(d,e>0\), the top coefficient gives

\[
d a_d b_e'-e a_d'b_e=0. \tag{1}
\]

If \(d+e\ge3\), the next coefficient has index \(d+e-2\ge1\), hence

\[
d a_d b_{e-1}'-(e-1)a_d'b_{e-1}
 +(d-1)a_{d-1}b_e'-e a_{d-1}'b_e=0. \tag{2}
\]

With

\[
u=\frac{a_{d-1}}{d a_d},\quad
v=\frac{b_{e-1}}{e b_e},\quad
\Delta=v-u,\quad A=\frac{a_d'}{a_d},
\]

(1) gives \(b_e'/b_e=(e/d)A\), and direct substitution into (2) gives

\[
e\bigl(d\Delta'+A\Delta\bigr)=0.
\]

Hence

\[
d\Delta'+A\Delta=0
\quad\Longleftrightarrow\quad
(a_d\Delta^d)'=0.
\]

This localization is legitimate in \(\mathbb C(y)\); no assumption that \(a_d,b_e\) are root-free is used.

### Polynomial-part argument

If \(a_d\) is nonconstant, (1) forces \(b_e\) nonconstant too. Write

\[
u=q_P+\frac{r_P}{d a_d},\qquad
v=q_Q+\frac{r_Q}{e b_e}.
\]

The two remainder ratios are strictly proper at infinity. Since \(a_d\Delta^d\) is constant:

- if the constant is \(0\), then \(\Delta=0\);
- if nonzero, then \(\Delta^d=C/a_d\to0\), so \(\Delta\) is strictly proper.

Therefore the polynomial part of \(\Delta\) is zero. Since that polynomial part is \(q_Q-q_P\),

\[
q_Q=q_P.
\]

If \(a_d\) is constant, (1) forces \(b_e\) constant. Both remainders vanish, \(A=0\), and (3) gives

\[
(q_Q-q_P)'=0,
\]

so \(q_Q-q_P\in\mathbb C\). Thus for \(d+e\ge3\),

\[
T_N(q_P)=T_N(q_Q)\qquad(N\ge1).
\]

### Exceptional \((d,e)=(1,1)\)

Here the next coefficient is \(C_0=\kappa\), not zero, so (2) must not be applied. Instead,

\[
a_1b_1'-a_1'b_1=0
\]

implies \(b_1=\lambda a_1\), \(\lambda\ne0\). Then

\[
\kappa=a_1(b_0'-\lambda a_0'),
\]

so \(a_1\mid\kappa\); hence \(a_1,b_1\) are constants. Consequently

\[
(q_Q-q_P)'=\frac{\kappa}{a_1b_1},
\qquad
q_Q-q_P=\frac{\kappa}{a_1b_1}y+c.
\]

Therefore the tails agree for every \(N\ge2\). They do not agree for \(N=1\). In fact this obstruction is universal for the \((1,1)\) class, not merely exhibited by \(P=x,\ Q=x+y\): the linear coefficient of \(q_Q-q_P\) is nonzero.

### Shear criterion

For \(\phi_h(x,y)=(x+h(y),y)\),

\[
a_{d-1}^{\,h}=a_{d-1}+d a_d h,\qquad
b_{e-1}^{\,h}=b_{e-1}+e b_e h,
\]

so exactly

\[
q_P^{\,h}=q_P+h,\quad r_P^{\,h}=r_P,\qquad
q_Q^{\,h}=q_Q+h,\quad r_Q^{\,h}=r_Q.
\]

Thus, within the subgroup \(h\in y^N\mathbb C[y]\), a common shear making both quotients have degree \(<N\) exists iff

\[
T_N(q_P)=T_N(q_Q),
\]

and then it is uniquely

\[
h=-T_N(q_P)=-T_N(q_Q).
\]

This does not require either leading coefficient to be a unit.

### Zero \(x\)-degree

If \(d=0\), then

\[
J(P,Q)=-a_0'Q_x=\kappa.
\]

Comparing \(x\)-coefficients forces \(Q_x=b_1(y)\), hence \(e=1\), and

\[
-a_0'b_1=\kappa
\]

forces \(a_0'\) and \(b_1\) to be nonzero constants. Only the quotient of \(Q\) exists and it can be normalized by its high tail. The \(e=0\) case is symmetric. \(d=e=0\) gives zero Jacobian.

### Chart cutoff

With

\[
t=xy,\quad B=x^{m+1}y^m,\quad
x=\frac B{t^m},\quad y=\frac{t^{m+1}}B,
\]

and \(B\) a unit near \(B=c\ne0\), \(h\in y^N\mathbb C[y]\) gives

\[
\epsilon=\frac{h(y)}x=O\!\left(t^{(m+1)N+m}\right).
\]

Let \(L=(m+1)N+m\). Then

\[
\frac{t'}t=1+O(t^L),\qquad B'-B=O(t^L).
\]

Using \(s=(B-c)/t\) and \(w=(s-\ell)/t\),

\[
s'-s=O(t^{L-1}),\qquad
w'-w=O(t^{L-2}).
\]

For \(m=2\), this is \(L=3N+2\), with \(s'-s=O(t^{3N+1})\) and \(w'-w=O(t^{3N})\). Hence any prescribed finite chart jet is preserved by taking \(N\) sufficiently large, subject to \(N\ge2\).

### Exact scope

| Pair class | Cutoff covered |
|---|---|
| \(d,e>0,\ d+e\ge3\) | Algebraically every \(N\ge1\); chart use \(N\ge2\) as stated |
| \((d,e)=(1,1)\) | Every \(N\ge2\); \(N=1\) impossible under \(h(0)=0\) |
| \((0,1)\) or \((1,0)\) | One quotient only; high-tail normalization for \(N\ge1\) |
| \((0,0)\) | Impossible when \(J=\kappa\ne0\) |

The shear itself is a genuine polynomial automorphism: inverse \(\phi_{-h}\), determinant \(1\). If \((P,Q)\) is a noninvertible Keller pair, precomposing by this shear does not make it invertible; it only gives an equivalent source-coordinate representative.

**CONDITIONAL SUFFIX THAT SURVIVES:** the coefficient normalization and finite chart-jet estimates.

**NON-CLAIMS / OPEN:** no control of additional global coordinate-bound marks, exact termination or selection rules outside this shear subgroup, source-global estimates from finite jets, or any unrestricted JC2 conclusion.