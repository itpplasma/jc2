# Finite monic key-staircase endpoint exclusion

20 September 2026. **INDEPENDENT-PASS WITH SCOPE.** This note excludes a
source-polynomial endpoint class; it does not prove that every endpoint has
that class and does not prove JC2.

Let \(v=\operatorname{ord}_z\) be an actual endpoint valuation with
\(v(x)=-m\), \(v(y)=-n\), \(\gcd(m,n)=1\). Assume a global polynomial
\(H\in\mathbf C[x,y]\), monic of \(y\)-degree \(m\), satisfies

\[
H(z^{-m},\phi(z)+z^{m+e}w)
=z^a\bigl(\theta(w)+O(z)\bigr),\qquad a>0,
\]

with nonconstant \(\theta\). The monomials
\[
x^i y^jH^\ell,\qquad i,\ell\ge0,\quad0\le j<m,
\]
form a \(\mathbf C\)-basis of \(B\). Their values and leading coefficients
are
\[
-mi-nj+a\ell,\qquad c^j\theta(w)^\ell.
\]
Coprimality makes \((i,j)\) unique at fixed value and fixed \(\ell\);
different powers of nonconstant \(\theta\) cannot cancel. Hence every
nonconstant term with \(\ell=0\) has negative value, and

\[
\boxed{\{f\in B:v(f)\ge0\}\subseteq\mathbf C+HB.} \tag{K1}
\]

Therefore \(P,Q\) regular at the endpoint have
\[
P=p_0+HU,\qquad Q=q_0+HV,\qquad p_0,q_0\in\mathbf C,
\]
and
\[
J(P,Q)
=H\bigl(UJ(H,V)+VJ(U,H)+HJ(U,V)\bigr). \tag{K2}
\]
No nonzero constant Jacobian, and in fact no quasi-finite pair, is possible:
\(H=0\) is contracted to \((p_0,q_0)\).

## Explicit two-term family

For \(\phi=c z^{-n}+d z^r\), \(c,d\ne0\), \(m\mid(n+r)\), put
\[
L=(n+r)/m,\qquad j_0=\lfloor n/L\rfloor,
\]
\[
H=y^m-\sum_{j=0}^{j_0}\binom mj c^{m-j}d^j x^{n-jL}.
\]
Then \(H\) is polynomial and its residual constant term has order
\[
s=m((j_0+1)L-n).
\]
The first transverse term has order
\[
a=(m+e)-(m-1)n
\]
and nonconstant coefficient \(mc^{m-1}w\). Thus \(a\le s\) supplies (K1)
and excludes every quasi-finite polynomial pair regular at the valuation.

For \(m=2,n=3,r=1,c=d=1\),
\[
H=y^2-x^3-2x,\qquad s=2,\qquad a=e-1.
\]
The cases \(e=1,2,3\) are excluded. At \(e=4\),
\[
H=z^2+2z^3w+2z^7w+z^{12}w^2
\]
has constant leading residue, while
\[
K=xH-1=2zw+2z^5w+z^{10}w^2,\qquad
J(H,K)=-2yH.
\]
This is an explicit non-Keller survivor outside (K1); Luna replay also
confirms \(xK^2\in\{f:v(f)\ge0\}\) but \(xK^2\notin\mathbf C+HB\).

## Scope and first failure

The endpoint must supply a genuine global monic key, the displayed
coprimality, and a nonconstant residual. Local/formal charts, nonmonic keys,
constant residues, multiple Puiseux pairs, \(m=1\), bounded companion
coordinates, special finite points, nodes/cusps, unibranch branches and
infinity do not automatically satisfy these hypotheses. Localized
Jacobian-one maps lack the polynomial-basis premise; \(F_m,G_N,P_c\) and the
coherent shadows are non-Keller or outside the quasi-finite scope.

The exact first unsupported implication is
\[
\boxed{\text{Every surviving actual Keller endpoint admits such a global
monic }H\text{ with nonconstant residual }\theta.}
\]
The conditional key-staircase exclusion is therefore a **NEW STRUCTURAL
LEMMA WITH CLEAR NEXT BRIDGE**, not a universal endpoint theorem.
