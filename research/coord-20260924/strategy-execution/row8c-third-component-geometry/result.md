# Row-8c third-component joint contact equation

24 September 2026. **AUTHOR-PROOF; independent review required.**
This is a source-preserving necessary condition, not an exclusion of row 8c.

## Claim and exact carrier

Take one actual polynomial Keller pair in the reviewed split first-free
carrier, with the complete active projection hypothesis from the split
application. Suppose its two actual index-three primes have distinct image
curves \(\Gamma_0,\Gamma_1\). The reviewed application says these are
literal shared-end cubics and cannot exhaust active support. Let \(\Gamma_3\)
be any one actual third active image component of that same pair. All other
components and all actual prime markings remain in the source; this argument
does not replace the complete nonproper set by a three-curve model.

In the fixed common target coordinates \((X,Y)=(P,Q)\), the two split
normalizations have the reviewed forms

\[
X=v^2+\beta_i,\qquad
Y=L_i v^3+c_i v^2+d_i v+\epsilon_i,
\qquad L_0=-\lambda,\quad L_1=\lambda,\quad \lambda\ne0.
\]

Put \(\delta_i=d_i/L_i\). Their actual affine equations are

\[
g_i(X,Y)=
\bigl(Y-c_i(X-\beta_i)-\epsilon_i\bigr)^2
-\lambda^2(X-\beta_i)(X-\beta_i+\delta_i)^2=0.
\tag{1}
\]

By Chau 2004, Theorem 1, applied in this one target frame to actual
components of the same Keller nonproper set, the birational polynomial
normalization of \(\Gamma_3\) has the form

\[
\nu_3(\xi)=(p(\xi),q(\xi)),\qquad
\deg p=2n,\quad\deg q=3n,\quad
\frac{b^2}{a^3}=\lambda^2,
\tag{2}
\]

where \(n\ge1\), \(a=\operatorname{lc}(p)\), and
\(b=\operatorname{lc}(q)\). The split cubics fix Chau's primitive ratio
\((2,3)\) and common invariant \(\lambda^2\). Since \(\Gamma_3\) is a
different actual component, the polynomials

\[
h_i(\xi)=g_i(p(\xi),q(\xi))
\]
are nonzero. Define the common weighted-leading defect

\[
R(\xi)=q(\xi)^2-\lambda^2p(\xi)^3,
\qquad \deg 0:=-\infty.
\tag{3}
\]

The top term cancels by (2), so \(\deg R<6n\) unless \(R=0\).

## Exact intersection identity when \(c_0\ne c_1\)

Let \(\overline\Gamma_i\) be the projective closures. In the chart
\((u,w)=(X/Y,Z/Y)\) at their common infinity point, (1) becomes

\[
F_i(u,w)=w\bigl(1-c_i(u-\beta_iw)-\epsilon_iw\bigr)^2
-\lambda^2(u-\beta_iw)\bigl(u-(\beta_i-\delta_i)w\bigr)^2.
\]

Here \(\partial_wF_i(0,0)=1\), so the infinity branch is smooth and is a
graph \(w=\psi_i(u)\). Substitution through order four gives

\[
\psi_i(u)=\lambda^2u^3+2c_i\lambda^2u^4+O(u^5).
\tag{4}
\]

Thus, if \(c_0\ne c_1\), the mutual local intersection multiplicity of the
two split cubics at infinity is exactly four.

Set \(\tau=1/\xi\), \(u_3=p/q\), and \(w_3=1/q\). Equations (2) give

\[
u_3=(a/b)\tau^n+O(\tau^{n+1}),\qquad
w_3=\lambda^2u_3^3+O(\tau^{3n+1}),
\]
and the defect has the exact form

\[
w_3-\lambda^2u_3^3=R/q^3,
\qquad
\operatorname{ord}_\tau(R/q^3)=9n-\deg R,
\tag{5}
\]
with order \(+\infty\) when \(R=0\). From (4), the distinct fourth-order
coefficients imply

\[
\min_{i=0,1} I_\infty(\overline\Gamma_3,\overline\Gamma_i)
=\min\{9n-\deg R,\,4n\}.
\tag{6}
\]
Indeed, below order \(4n\) both contacts equal the order of the common
defect; at order \(4n\), at least one coefficient fails to cancel because
\(c_0\ne c_1\); above order \(4n\), at least one of \(c_0,c_1\) is
nonzero and gives contact exactly \(4n\).

Each \(\overline\Gamma_3\) has degree \(3n\): its normalization is
birational and the pullback of a line has degree \(\max(2n,3n)=3n\).
Pulling back the cubic equation \(g_i\) therefore gives a section of degree
\(9n\). Its finite zero divisor is exactly the affine intersection divisor
of \(\Gamma_3\) with \(\Gamma_i\), of degree \(\deg h_i\), while its
remaining zero is the single point at infinity. Hence

\[
I_\infty(\overline\Gamma_3,\overline\Gamma_i)=9n-\deg h_i.
\tag{7}
\]

Combining (6) and (7) yields the exact joint coefficient/intersection
condition

\[
\boxed{\max\{\deg g_0(p,q),\deg g_1(p,q)\}
=\max\{5n,\deg(q^2-\lambda^2p^3)\}.}
\tag{8}
\]

The coefficient content is also visible directly from (1):
\[
g_i(p,q)=R-2c_i pq+S_i,
\qquad \deg S_i\le4n.
\]
Thus if \(\deg R<5n\), the coefficient of \(\xi^{5n}\) in \(h_i\) is
\(-2c_iab\); if \(\deg R=5n\), it is
\([\xi^{5n}]R-2c_iab\). Since \(c_0\ne c_1\), these two coefficients
cannot both vanish. If \(\deg R>5n\), the leading coefficient of each
\(h_i\) is the leading coefficient of \(R\). This independently gives
the right-hand side of (8).

In particular, when \(c_0\ne c_1\), at least one of the two actual
affine intersection divisors \(\Gamma_3\cap\Gamma_i\) has degree at least
\(5n\). If \(\deg R\le5n\), their maximum degree is exactly \(5n\); if
\(\deg R>5n\), their maximum degree is exactly \(\deg R\). This is a
falsifiable restriction on the third component's coefficients and its
simultaneous contacts with the two marked split images. It is not yet a
contradiction: the complete source may realize those affine intersections.

## Remaining distinct-image subcase

The actual split curves can be distinct while \(c_0=c_1\). For that case
let

\[
m=\operatorname{ord}_{u=0}(\psi_0(u)-\psi_1(u)).
\]

Distinctness makes \(m\) finite, and (4) gives \(m\ge5\). Their common
point at infinity and Bezout give \(m\le9\). Along the actual third branch,
\(\operatorname{ord}_\tau(\psi_0(u_3)-\psi_1(u_3))=nm\). Since this is the
difference of the two branch-contact series,

\[
\min_i I_\infty(\overline\Gamma_3,\overline\Gamma_i)\le nm,
\qquad
\max_i\deg h_i\ge n(9-m).
\tag{9}
\]

If the two contacts differ, equality holds in both bounds. This general
valuation consequence is weak when \(m=9\); the stronger exact equation
(8) applies only when the actual normal-form coefficients satisfy
\(c_0\ne c_1\). No hypothesis in the reviewed split application currently
excludes \(c_0=c_1\).

## Scope and first gap

Equation (8) uses the actual third component's normalization, not an
independently chosen curve parametrization. The two cubics are the actual
images of the actual marked primes from the split source. The third
component is selected from that same complete active support; no other
active component, inactive omission, or index-one prime is discarded. The
only imported degree/coefficient input is the reviewed common-frame
application of Chau 2004, Theorem 1. No scalar Euler count, topology-only
normal-closure claim, distinct-ratio family, or ruled-surface model enters.

The result does not show that (8) conflicts with the full polynomial
Jacobian identity. The actual-source restriction still needed for exclusion
is a source-side bound or incompatible value for the two affine
intersection divisors (equivalently the subleading coefficients of
\(p,q\)). The reviewed joint Newton/link control is a useful warning here:
it requires both zero-fibre links and the Newton polygon of the complete
nonproper set in one frame; the current row-8c packet does not supply them.
This result supplies neither missing input and makes no JC2 claim.

## Frozen inputs

Exact base and hashes for the reviewed source constraints, Chau application,
and closest controls are recorded in `freeze.json`. The canonical Chau PDF
in `literature/chau-2004.pdf` was already checked at Theorem 1, printed
pp. 203–204, by the frozen application and its independent review. No new
literature, bounded computation, or authoritative-doc edit was needed.
