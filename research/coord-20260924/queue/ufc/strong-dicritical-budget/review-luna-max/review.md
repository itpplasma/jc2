# Independent audit: UFC strong-dicritical relative-canonical budget

**VERDICT: PASS WITH SCOPE.** No invalid mathematical bridge occurs in the
displayed divisor identity, generic-fiber reduction, or rational control. The
identity supplies no actual-source bound on the horizontal coefficients or
vertical corrections, and the control is not a polynomial Keller source.

## Reviewed scope and freeze

Reviewed the frozen result at base
2ea28830635fb6ad9b5c69d73004a268e487e998; its SHA256 matches
2f07863c728d3a4bd0cb81750441caf45ad348435fa7d96456d4fce69766e4b0.
The candidate patch hash also matches its freeze manifest. All 19 listed
input hashes, including docs/proof-graph.yaml, match files at the pinned base.
No shared files were changed.

## 1. Total relative-canonical divisor

On \(U=\mathbb A^2\), the Keller identity makes \(dP,dQ\) a basis, so \(P\)
is smooth there and \(d_{X/P}Q\) is a nowhere-vanishing generator of the
relative dualizing line. Thus its divisor has no component in \(U\). Every
boundary curve is horizontal or vertical for \(P\).

At a generic horizontal point, use \(D=(s=0)\) and a tangent parameter \(t\)
with \(P_t\) a unit. The relative differential coefficient is
\[
Q_s-Q_tP_s/P_t=-(P_sQ_t-P_tQ_s)/P_t.
\]
For finite \(Q\), the numerator is the coefficient of
\(dP\wedge dQ=dx\wedge dy\), so its order is \(k_D\). For a pole
\(Q=s^{-q_E}u\), with \(u\) a unit, this coefficient has leading term
\(-q_Eu\,s^{-q_E-1}\); the other terms have order at least \(-q_E\).
Hence the horizontal polar coefficient is \(-q_E-1\). These prove both
horizontal terms with the stated signs.

At a vertical boundary curve, the coefficient is exactly \(c_V\) by its
definition as the order of the same rational section in a local generator of
\(\omega_{X/\mathbb P^1}\). It is generally unknown and is not determined by
the generic fiber. Including every such term gives the claimed total-surface
identity. The formula does not itself constrain the \(c_V\)'s.

## 2. Generic components, Picard identity, and degree

The geometric generic fiber is smooth in characteristic zero. Each component
meets \(U\) densely; there \(dQ_i\ne0\) by the Keller identity. Restricting
the relative dualizing line to \(C_i\) gives \(\omega_{C_i}\). Vertical
divisors miss the generic fiber, and a horizontal divisor cuts it in reduced
points generically because the map of curves is separable. Therefore the
componentwise divisor and canonical-class identity hold, retaining each
point and component.

The sum of the degrees of those reduced cuts is the degree of the
corresponding map \(T\to\mathbb P^1_P\). Taking degrees of the componentwise
identity and summing gives
\[
\sum_D d_P(D)k_D-\sum_E(q_E+1)d_P(E)=2\sum_i(g_i-1),
\]
which is exactly the reviewed RH-P budget after its complete pole count is
substituted. The Picard statement is a valid pointwise refinement; by itself
it gives no bound without further information on the actual divisor classes.

## 3. Rational full-J control

For \(k=n-1\), direct differentiation of the displayed chart gives
\(dx\wedge dy=s^kdt\wedge ds=dP\wedge dQ\). The target shear preserves
this identity on its domain. On \(D_0\), the restrictions are \(t+t^{-3}\)
and \(t^3\), of degrees 4 and 3. At \(t^4=3\),
\((P^*)_t=1-3t^{-4}=0\) and \((P^*)_s=-s^k/Q^2=0\), so the marked common
divisor has the claimed strong critical-point profile. On \(E_\infty\),
\(Q\sim s^n/n\), \(P^*|_{E_\infty}=t\), and
\(-v(x)=k,-v(y)=1\). In the original coordinates, the leading orders of
\(P_x^*\) and \(P_y^*\) are \(k\) and 1 respectively (the latter leading
coefficient is generically \(-kt\)); hence
\(v((P_x^*,P_y^*))=1=q-M\).

For generic \(\lambda\), put
\[
f_\lambda(t)=\frac1{\lambda-t}-t^3
=\frac{t^4-\lambda t^3+1}{\lambda-t}.
\]
The numerator has four simple roots generically, none at \(t=\lambda\).
The other divisor orders are a simple pole at \(t=\lambda\) and a pole of
order 3 at \(t=\infty\). The valuation \(-1\) at \(t=\lambda\) gives the
Kummer class order \(n\), so the cover \(s^n=n f_\lambda(t)\) is geometrically
connected of degree \(n\). Its \(t\)-map has index \(n\) at each of the four
zeros and at \(t=\lambda\), and has \(\delta=\gcd(n,3)\) points over
infinity, each of index \(n/\delta\). The ramification total is
\(5(n-1)+(n-\delta)\), giving
\[
2g-2=-2n+5(n-1)+(n-\delta)=4n-5-\delta,
\qquad g=(4n-3-\delta)/2.
\]

Since \(Q^*=1/(\lambda-t)\) is a Möbius function of \(t\), this is also the
complete branch accounting for its map on the Kummer curve. Its finite-valued
ramification consists of the four \(D_0\) points, each index \(n\), and the
\(\delta\) points over \(t=\infty\), each index \(n/\delta\) and value 0;
the latter contribute zero when \(n/\delta=1\). The four \(D_0\) values are
distinct and nonzero: if two roots had equal cubes, their ratio would be a
nontrivial cube root of unity, which is incompatible with
\(t^4-\lambda t^3+1=0\). At the single point over \(t=\lambda\), \(Q^*\)
has pole and index \(n\). There are no further branch points. The finite
excess is \(4(n-1)+(n-\delta)=5n-4-\delta\), equal to
\(\mu+r_\infty+2(g-1)\) for \((\mu,r_\infty)=(n,1)\). The listed generic
differential divisor has degree \(2g-2\) as claimed.

The chart and shear are rational: \(P=(xy-1)/y^n\), \(Q\) has a pole on
\(y=0\), and \(P^*\) also has a pole where \(Q=0\). This is a full-J control
on an open set, not a polynomial Keller map on all of \(\mathbb A^2\); it
does not transfer to the actual-source class.

## Proof-audit disposition

- **FIRST BAD BRIDGE:** none in the reviewed scope.
- **REPLACEMENT ARGUMENT:** none needed.
- **CONDITIONAL SUFFIX THAT SURVIVES:** (LC), (GC), their RH-P degree
  reduction, and the rational family calculations above.
- **UNNECESSARY DEPENDENCIES:** none for these direct calculations; the RH-P
  review is corroborating context for the degree identity.
- **NON-CLAIMS:** no bound on actual-source \(k_D\) or \(c_V\), no
  polynomial realization of the rational control, and no G09/JC2 conclusion.
- **REOPENING CONDITION:** a source-global argument must constrain the
  actual relative Picard data and vertical extension coefficients while
  retaining all boundary components.
