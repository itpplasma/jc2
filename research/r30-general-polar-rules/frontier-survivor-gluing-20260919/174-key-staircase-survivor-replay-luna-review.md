# Luna review 174 — key-staircase survivor replay

Frozen base: 28ce8ffd. **PASS WITH SCOPE.**

The residual orders are
\[
s=m((j_0+1)L-n),\qquad a=(m+e)-(m-1)n,
\]
and the leading residual is nonconstant exactly when \(a\le s\). For
\((m,n,r)=(2,3,1)\), \(s=2\), so \(e=4\) has constant leading residue.

The substitution
\[
H=y^2-x^3-2x=z^2+2z^3w+2z^7w+z^{12}w^2
\]
is exact. All monic quadratics \(y^2+a(x)y+b(x)\) with positive endpoint
valuation reduce to \(H\); \(K=xH-1\) is a nonmonic positive-valued key.
The identities \(L=xK^2\equiv x\) and \(U=yK^3\equiv-y\pmod H\) show
\(A_v\to B/(H)\) is surjective.

The computation does not address higher-degree monic keys, arbitrary
nonmonic keys, multiple Puiseux pairs or endpoint/global source adapters.
The universal-key implication is therefore still open.
