# Luna review 173 — finite monic key staircase

Frozen base: 5464c4be. **PASS WITH SCOPE.** No edits by the reviewer.

Under an actual valuation with \(v(x)=-m\), \(v(y)=-n\),
\(\gcd(m,n)=1\), and a global monic \(y\)-degree-\(m\) polynomial \(H\)
with \(v(H)=a>0\) and nonconstant leading residual \(\theta(w)\), the basis
\(x^iy^jH^\ell\), \(0\le j<m\), has value \(-mi-nj+a\ell\) and leading
coefficient \(c^j\theta^\ell\). Coprimality and independence of powers of
nonconstant \(\theta\) give
\[
\{f\in\mathbf C[x,y]:v(f)\ge0\}\subseteq\mathbf C+H\mathbf C[x,y].
\]
Writing \(P=p_0+HU,\ Q=q_0+HV\) then makes \(J(P,Q)\) divisible by \(H\),
so a nonzero constant Jacobian and quasi-finiteness are impossible.

For the two-term jet \(\phi=cz^{-n}+dz^r\), with
\(L=(n+r)/m\in\mathbf Z\) and \(j_0=\lfloor n/L\rfloor\), the stated
polynomial key has residual order \(s=m((j_0+1)L-n)\); the first transverse
term has order \(a=(m+e)-(m-1)n\) and coefficient \(mc^{m-1}w\). Thus
\(a\le s\) gives a nonconstant residual and the exclusion.

The exact replay for \(m=2,n=3,r=1,c=d=1,e=4\) is
\[
H=y^2-x^3-2x=z^2+2z^3w+2z^7w+z^{12}w^2,\quad
K=xH-1=2zw+2z^5w+z^{10}w^2,
\]
\[
J(H,K)=-2yH.
\]
Here \(H\) has constant leading residue, so the lemma does not apply; indeed
\(xK^2\) is regular but not in \(\mathbf C+HB\).

**FIRST UNSUPPORTED IMPLICATION**
\[
\text{Every surviving actual endpoint has a global monic key with
nonconstant residual.}
\]

The generic endpoint hypotheses, nonmonic/constant-residue cases, multiple
Puiseux pairs, special intersections and infinity remain outside the lemma.
