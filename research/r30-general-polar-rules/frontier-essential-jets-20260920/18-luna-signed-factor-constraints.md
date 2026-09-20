# Luna exact scope: signed factor constraints at the fixed E valuation

20 September 2026. Exact finite bridge calculation at
`main@aa052906`. No universal source non-realizability is inferred.

## 1. Valuation semigroup and irreducible examples

For the fixed chart
\[
 x=z^{-2},\qquad y=z^{-3}+z+z^6w,
\]
the exact normal basis of (B=\mathbf C[x,y]) is
\[
 x^i y^j H^\ell K^a,
 \qquad j\in\{0,1\},\quad i\ell=0,
\]
and its valuation is
\[
 \nu_E(x^iy^jH^\ell K^a)=-2i-3j+2\ell+a.
\]
Distinct normal terms cannot cancel at their minimal valuation. Hence the
value semigroup of all nonzero elements of (B) is exactly \(\mathbf Z\),
and
\[
 \rho\in S\Longleftrightarrow \nu_E(\rho)\ge0.
\]
For an irreducible factor, regularity/nonregularity on (Y=\operatorname{Spec}S)
is therefore exactly the sign of \(\nu_E(\rho)\); a negative factor is a
rational function on (Y), not a section.

The following irreducible values are exact:

* For every (c\in\mathbf C),
  \(\rho_c=K+cH=(x+c)H-1\) is irreducible and \(\nu_E(\rho_c)=1\).
  As a primitive quadratic in (y), its discriminant is
  \[
  4(x+c)\big((x+c)(x^3+2x)+1\big),
  \]
  whose two factors are coprime (the second is 1 at \(x=-c\)); it is not
  a square in \(\mathbf C(x)\).
* \(H\) is irreducible with value 2.
* Values (-1) and (-2) are given by
  \(xK+H\) and \(x^2H-1\), respectively. Their quadratic discriminants are
  \(4x(x^2+1)(x^4+3x^2+3)\) and
  \(4x^2(x^5+2x^3+1)\), hence nonsquares.
* For odd \(n\ge3\), \(x^{(n-3)/2}y-1\) is irreducible of value \(-n\).
  For even \(n\ge4\), \(y-x^{n/2}\) is irreducible of value \(-n\).

Thus all negative integers occur as values of irreducibles, and value 1
occurs in infinitely many pairwise nonassociate irreducibles. No claim that
every positive integer is an irreducible value is needed below.

## 2. Exact conductor/intersection constraints

The complete six-generator presentation gives
\[
 S/(H,K)=\mathbf C[V,W]/(W^2,VW),\qquad L=V^2,\quad U=V^3.
\]
The reduced E residue is \(\mathbf C[V]\); its nilpotent W-layer is supported
at (V=0). Consequently, if (f\in S) has \(\nu_E(f)=4), then its class in
this quotient is zero: a nonzero reduced class has valuation 0, while a
nonzero W class has valuation 1. In particular
\[
 f\in(H,K)S,
\]
and the E/intersection condition is stronger than reduced vanishing only at
the collision point.

On the residual (C)-component (K=0),
\[
 L=U=V=0,\qquad W^2=H(1+H^2)^2,
\]
with normalization
\[
 H=z^2,\qquad W=z(1+z^4),\qquad
 R_C=\mathbf C[z^2,z(1+z^4)].
\]
The conductor is \((1+z^4)\mathbf C[z]\). Thus every regular product
restriction (f|_C) obeys the two node equalities at (a,-a), (a^4=-1),
and is regular at (z=0). Since (f\in(H,K)S), its C-intersection order at
the E point satisfies \(\operatorname{ord}_{z=0}(f|_C)\ge2\), but no fixed
equality follows.

The residual (C_H)-component is
\[
 H=V=W=0,\qquad K=-1,\qquad U^2=L^3+2L.
\]
It is disjoint from E and imposes no E-valuation equation. Its restriction
of any (f\in S) is simply regular in
\(\mathbf C[L,U]/(U^2-L^3-2L)\).

## 3. Surviving signed partitions

The valuation equation for a squarefree factorization is only
\[
 \sum_i\nu_E(\rho_i)=4.
\]
There is no finite partition list under the displayed E/C/C_H equations.
For every (n\ge1), choose (n+4) distinct constants (c_j\), and use the
irreducible factors
\[
 \rho_{-n}\quad\text{from Section 1},\qquad
 \rho_{c_1},\ldots,\rho_{c_{n+4}}.
\]
Their signed partition is
\[
 \boxed{(-n,\underbrace{1,\ldots,1}_{n+4})},
\]
which sums to 4. The product (f_n\) has valuation 4 and therefore belongs
to (S=A_{\nu_E}); its E quotient is zero and its C restriction is regular.
This is an exact infinite family of source factor records satisfying the
finite conductor equations. It is not asserted to equal (h(P,Q)) for a
Keller pair.

## 4. Completion bookkeeping and controls

For a chosen smooth completion \(\overline Y\), write the signed principal
divisor of each rational factor as
\[
 \operatorname{div}_{\overline Y}(\rho_i)=
 \nu_E(\rho_i)\,\overline E+Z_i+Z_i^\infty-P_i^\infty,
\]
where (Z_i) excludes \(\overline E\), and (Z_i^\infty,P_i^\infty) are
effective zero/pole divisors on \(\overline Y\setminus Y). Summing gives
\[
 \operatorname{div}_{\overline Y}(f)=
 4\overline E+\sum_i Z_i+Z_f^\infty-P_f^\infty,
\]
and hence the valid class equation
\[
 4[\overline E]+\sum_i[Z_i]+[Z_f^\infty]-[P_f^\infty]=0.
\]
Any use of an “infinity divisor” must retain both zeros and poles and the
signed E coefficients; effective closures alone do not encode negative
\(\nu_E(\rho_i)\).

The formal localized Keller model (P=t,
Q=\int_0^s r^3u(t,r)\,dr) has Jacobian one and boundary equation (Q=0)
of order 4, but its factors are not polynomial source factors. The
positive-essential control (P_c=H+V,
Q_c=H^2/4+WH^2(28+27H^2)) has (\nu_E(Q_c)=4) through the repeated factor
H (a non-Keller `(2,2)` control). The control (P_*=L,Q_*=H) has boundary
equation H of order 2 and critical Jacobian, so it does not test the order-4
Keller bridge.

**FIRST UNSUPPORTED IMPLICATION:** excluding all signed factor records that
satisfy the valuation sum, the exact E/C/C_H conductor equations, and a
completed signed infinity divisor from arising as one actual Keller source
factorization. The finite constraints above do not establish that exclusion.
