# Rational controls for the source-volume identities

**Disposition: control suite computed.** Both named controls have full Jacobian
one and satisfy the exact volume equation wherever the dicritical valuation
has finite nonconstant (P)-residue. Each violates a specific whole-source
polynomial-extension hypothesis; neither is an actual polynomial Keller
source. The Kummer control also realizes equality in the smooth-center bound
on its unequal-pole profile, locating the polynomiality input in the strict
endpoint improvement.

## Identities being checked

For a divisorial valuation (E) with (P|_E) finite nonconstant and
(v_E(Q)=-q<0), the identities under test are

\[
\operatorname{ord}_E(dP\wedge dQ)=-q-1,
\quad \operatorname{ord}_E(dx\wedge dy)=-q-1,
\quad q=3M-A_E,
\]

where (M=\max(-v_E(x),-v_E(y))) and (A_E) is the log discrepancy over
the source plane. In an (x)-chart (u=1/x, v=y/x), the further claim

\[
A_E\ge M+\rho,\qquad q\le2M-\rho,
\quad \rho=v_E(v-c)>0
\]

requires the center to be a **closed** point ((u,v)=(0,c)); it does not
apply at the generic point of the line at infinity. The strict endpoint
improvement for (0<\beta<M) additionally uses polynomiality of (P(x,y))
on the whole affine plane.

## Control 1: (P=y/x,\ Q=-x^2/2)

The Jacobian is exactly
\[
P_x=-y/x^2,\quad P_y=1/x,\quad Q_x=-x,\quad Q_y=0,
\quad J(P,Q)=1.
\]
Take (E=L_\infty) on the original projective plane, with generic residue
coordinate (v=y/x). Then
\[
v_E(x)=v_E(y)=-1,\quad M=1,\quad q=2,\quad A_E=1,
\quad P|_E=v\text{ is nonconstant}.
\]
Thus \(\operatorname{ord}_E(dP\wedge dQ)=-3\), and
\(\operatorname{ord}_E(dx\wedge dy)=-3\). Also
\(3M-A_E=3-1=2=q\): the exact volume identity holds.

Here the center in the (x)-chart is the generic point of (u=0), not a
closed point. For every constant (c\in\mathbb C), (v_E(v-c)=0), so there
is no positive contact (\rho) of the stipulated kind. The smooth closed
center estimate and its consequence (q\le2M-1) are inapplicable. The
failure of polynomial extension is explicit: (P=y/x) has a pole along the
affine line (x=0). This control falsifies applying the equal-pole strict
bound to arbitrary rational full-J maps, but does not challenge the source
bound.

## Control 2: the rational full-J Kummer family

For (n\ge2), put (k=n-1) and
\[
x=s^{-1}+s^k t,\quad y=s,\quad P=t,\quad Q=t^3+s^n/n,
\quad P^*=P+Q^{-1},\quad Q^*=Q.
\]
The inverse coordinate is (t=(xy-1)/y^n), and direct differentiation
gives (dx\wedge dy=s^kdt\wedge ds=dP\wedge dQ) on (yQ\ne0).
The shear has determinant one, hence
\(dP^*\wedge dQ^*=dx\wedge dy\) on the same dense open set.

For the relevant polar divisor (E_\infty=(s=\infty)), let (r=1/s).
Along its generic point (P^*|_E=t), while (Q^*\sim s^n/n), so
\[
q=n,\qquad -v_E(x)=k=n-1,\qquad -v_E(y)=1,\qquad M=n-1.
\]
The leading Jacobian is a unit in ((s,t)), so the relative differential
has order (-n-1); equivalently
\(\operatorname{ord}_E(dx\wedge dy)=-n-1\). Therefore
\[
A_E=(-n-1)+3(n-1)+1=2n-3,
\qquad 3M-A_E=3n-3-(2n-3)=n=q.
\]
The gap is exactly (q-M=1) for every (n\ge2), agreeing with the
gradient-ideal order on this divisor.

For (n\ge3), the source (x)-chart gives
\[
u=1/x=\frac{r^{n-1}}{t+r^n},\qquad
v=y/x=\frac{r^{n-2}}{t+r^n}.
\]
Thus (v_E(u)=M=n-1), and for n>=3 this is an exceptional valuation centered at the closed point ((u,v)=(0,0));
its contact is (\rho=v_E(v)=n-2>0). The smooth-center inequality is an equality:
\[
A_E=2n-3=M+\rho,
\qquad q=2M-\rho=n.
\]
Consequently the endpoint (q-M=\beta) (here \(\beta=1\)) is attained
in this rational control. The strict source endpoint exclusion fails exactly
at its polynomiality step: (P=t=(xy-1)/y^n) has a pole of order (n)
along the affine divisor (y=0). Also (Q=t^3+y^n/n) has a pole of order
(3n) there, and (P^*=P+1/Q) retains the order-(n) pole. The shear
introduces additional poles along (Q=0). Hence these functions do not
extend as a polynomial pair on all of \(\mathbb A^2_{x,y}\).

For (n=2), (k=1) and directly (v=y/x=1/(t+r^2)); its residue (1/t) is nonconstant. This is the strict line-at-infinity valuation, not an exceptional valuation over a closed point. Thus
\(E_\infty\) is the generic line-at-infinity center, with (M=1,q=2,A_E=1)
and no positive closed-point \(\rho\). The exact volume identity still holds;
the closed-center inequality is again outside scope. This is the low-order
exception to the closed-point chart computation above.

## Scope

The calculations confirm the volume identity on both rational controls and
show precisely why neither supplies a polynomial-source counterexample. The
first uses a generic boundary center and an affine pole of (P). The Kummer
family for (n\ge3) uses a closed center and saturates the discrepancy bound,
but its affine poles invalidate the polynomiality argument that rules out
that endpoint for actual sources. No bound or sign for an actual polynomial
Keller source is proved here.

## Source-valid exclusion of the Kummer endpoint pattern (T1)

The Kummer endpoint is excluded for an actual polynomial source with the same
original-coordinate valuation data, even though it is realized by this
rational control. For \(n\ge3\), those data are
\[
M=n-1,\quad \beta=-v_E(y)=1,\quad \rho=v_E(y/x)=n-2,
\quad q=n,\quad q-M=\beta,
\]
and \(A_E=M+\rho=2M-\beta\). In the original source chart
\((u,\xi)=(1/x,y/x)\), this is precisely equality in
\(A_E\ge v_E(u)+v_E(\xi)\). The equality case makes \(E\) monomial in
these parameters. Every nonconstant polynomial \(P(x,y)\) then has negative
valuation: its distinct monomials \(x^i y^j=u^{-(i+j)}\xi^j\) have distinct
initial forms at a fixed weight, so the least-weight terms cannot cancel.
This contradicts finite nonconstant \(P|_E\), which requires \(v_E(P)=0\).
Thus an actual polynomial Keller source cannot realize this endpoint
valuation pattern. This is the source-polynomiality obstruction; the rational
control evades it because \(P=t=(xy-1)/y^n\) has an affine pole along
\(y=0\).

The control's \(P^*=P+1/Q\) is also not a legal polynomial target shear.
For a polynomial-source Keller pair, a legal shear is \(P\mapsto P+H(Q)\)
with \(H\in\mathbb C[Q]\). When \(Q\) is polar and \(P|_E\) finite,
nonconstant \(H\) has negative valuation and cannot preserve finite
restriction; only a constant \(H\) does. The exclusion above uses the
original \(x,y\) coordinates and actual polynomial \(P\), not the
rationally sheared control.

This is T1 evidence only: it excludes the named unequal-pole endpoint
mechanism under the stated source assumptions. It proves no universal
divisorwise Gamma_A sign and does not exclude the remaining strict unequal
profiles or equal-pole profiles. Those residual profiles still require a
source-side restriction; no UFC_SIGN exclusion follows.
