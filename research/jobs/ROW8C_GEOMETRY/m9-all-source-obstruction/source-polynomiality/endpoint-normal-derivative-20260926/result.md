# Endpoint normal derivative fixes the first eliminant layer

26 September 2026. **GENUINE NARROWING; no degree exclusion.** Keep the
unchanged exact m=9 Keller source and the primitive eliminant
\(E(U,V,z)=\sum_{j=0}^{\mu}E_j(U,V)z^j\). Write
\(p(x)=P(x,0)\), \(q(x)=Q(x,0)\), and let \(\ell=0\) be the irreducible
image of this endpoint. The finite-prime formula gives
\[
 E_0=c\,\ell g_0^3g_1^3R,\qquad c\in\mathbb C^*,\quad R\in\mathbb C[U,V],
\]
with all other positive-order finite primes retained in \(R\), including
coincident factors.

## Exact endpoint identity

The exact Jacobian implies that \(p'\) and \(q'\) have no common root:
\(p'Q_y(x,0)-P_y(x,0)q'=1\). Hence \(\gcd(p',q')=1\). Differentiating
\(\ell(p,q)=0\), the syzygy module of \((p',q')\) gives a polynomial
\(\lambda(x)\in\mathbb C[x]\) such that
\[
 (\ell_U(p,q),\ell_V(p,q))=\lambda(x)(q',-p').                 \tag{1}
\]
This allows \(\lambda=0\) at endpoint singular preimages and does not assume
the endpoint image is smooth.

The already proved primitive-eliminant gradient equations, restricted to
\(y=z=0\), say
\[
 ((E_0)_U(p,q),(E_0)_V(p,q))=E_1(p,q)(q',-p').                \tag{2}
\]
On the other hand, differentiating \(E_0=\ell H\) and restricting to
\(\ell(p,q)=0\) gives \(\nabla E_0(p,q)=H(p,q)\nabla\ell(p,q)\), where
\(H=E_0/\ell\), even when \(H\) still contains \(\ell\). Comparing (1) and
(2) in the integral domain \(\mathbb C[x]\) yields the exact first-layer
condition
\[
 \boxed{E_1(p,q)=\lambda(x)H(p,q)
 =c\lambda(x)g_0(p,q)^3g_1(p,q)^3R(p,q).}                  \tag{3}
\]
No division by a value at a node is used: the vector identity is polynomial,
and \((p',q')\ne(0,0)\) as a polynomial vector.

Thus the endpoint equations constrain the *restriction* of the first
positive-z coefficient, not just the derivative of \(E_0(p,q)=0\) along
the endpoint. In particular, a candidate residual \(R\) must pass the
membership test
\[
 \lambda\,g_0(p,q)^3g_1(p,q)^3R(p,q)\in \mathbb C[p,q],        \tag{4}
\]
since it must equal the restriction of the target polynomial \(c^{-1}E_1\).
Moreover \(\deg_{U,V}E_1\le d\), so its restriction has \(x\)-degree at
most \(d d_0\). This gives the necessary inequality
\[
 \deg_x\!\left(\lambda g_0(p,q)^3g_1(p,q)^3R(p,q)\right)\le d d_0,
\]
with the zero polynomial handled separately. It is an endpoint-side cap for a
specified source and residual, not a uniform upper bound for \(R\): the
unknown residual and possible endpoint degree drops remain uncontrolled.

## Scope and missing bridge

This does not improve the universal floor \(d\ge d_0+18\), prove
\(d<d_0+18\), or contradict existence. It keeps the actual finite primes in
\(R\), the complete normalizer in their definition, target infinity outside
the finite-prime formula, and the m=9 constants in their fixed frame. It makes
no m=7 transfer.

The next precise bridge is a source-derived determination of \(\lambda\), the
endpoint subring \(\mathbb C[p,q]\subset\mathbb C[x]\), and the actual
residual restriction \(R(p,q)\), sufficient to show that (3) has no target
polynomial representative of degree at most \(d\), or to bound its degree
below the cap. A falsifier for any proposed exclusion is an actual same-source
primitive \(E_1\in\mathbb C[U,V]\), degree at most \(d\), satisfying (3)
with the full residual; the endpoint identity itself is necessary, not a
construction of such an eliminant. No low-degree ansatz or selected subset of
primes is used as a universal bound.
