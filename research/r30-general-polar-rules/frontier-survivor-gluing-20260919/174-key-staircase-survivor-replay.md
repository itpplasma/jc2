# Key-staircase survivor replay

20 September 2026. **EXACT-COMPUTATION-SCOPED PASS WITH SCOPE.** This is an
exact replay supporting note 173; it is not an all-jet theorem.

For \(\phi=cz^{-n}+dz^r\), \(\gcd(m,n)=1\), \(m\mid(n+r)\), put
\[
L=(n+r)/m,\quad j_0=\lfloor n/L\rfloor,\quad
s=m((j_0+1)L-n),\quad a=(m+e)-(m-1)n.
\]
For the displayed monic key in note 173, the first constant residual has
order \(s\), while the first transverse \(w\)-term has order \(a\).
Therefore the leading residual is nonconstant exactly when \(a\le s\).

For \((m,n,r,c,d,e)=(2,3,1,1,1,4)\),
\[
H=y^2-x^3-2x
=z^2+2z^3w+2z^7w+z^{12}w^2
\]
has constant leading residue. Every monic quadratic
\(H'=y^2+a(x)y+b(x)\) with \(v(H')>0\) has \(a=b=0\), so no other monic
quadratic key repairs this case. The nonmonic key
\[
K=xH-1=2zw+2z^5w+z^{10}w^2
\]
has \(v(K)=1\), but
\[
L=xK^2,\qquad U=yK^3
\]
have value zero and satisfy \(L\equiv x,\ U\equiv-y\pmod{(H)}\).
Thus \(A_v\to B/(H)\) is surjective and the conclusion
\(A_v\subset\mathbf C+HB\) fails.

The exact first unsupported implication remains:
\[
\boxed{\text{Every surviving actual endpoint supplies a global monic
degree-}m\text{ key with nonconstant residual.}}
\]
Higher-degree keys, nonmonic keys, multiple Puiseux pairs, endpoint
algebraization, conductor and infinity remain outside this replay.
