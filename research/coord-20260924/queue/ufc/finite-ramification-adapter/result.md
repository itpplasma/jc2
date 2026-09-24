# UFC finite-valued dicritical ramification adapter

24 September 2026. **NARROWED / AUTHOR-PROOF WITH SCOPE.**

## Exact source and local claim

Let \(F=(P,Q):\mathbb A^2_{x,y}\to\mathbb A^2\) be one actual polynomial
Keller pair, \(dP\wedge dQ=dx\wedge dy\). Resolve the rational \(P\)-pencil
on a smooth projective source model that is an isomorphism over the original
\(\mathbb A^2\). Let \(\mathcal F_P\) be the complete set of boundary
divisors \(D\) on which \(P|_D\) is nonconstant and \(Q\) is finite at the
generic point. For each \(D\), retain
\[
 d_P(D)=\deg(P|_D)>0,\qquad d_Q(D)=\deg(Q|_D)\ge0,
 \qquad k_D=\operatorname{ord}_D(dx\wedge dy).
\]
Here \(d_Q(D)=0\) when \(Q|_D\) is constant. Do not identify distinct
divisors with the same image curve. No degree-only bound on \(k_D\) for
actual polynomial sources is proved here; the rational control below shows
that the displayed local and RH identities alone do not supply one.

The normalization of \(D\) maps to \(\mathbb P^1_P\) with degree
\(d_P(D)\). Over the geometric generic value, \(D\) meets the disjoint
union of generic-fiber components in \(d_P(D)\) distinct points total.
Each point \(b\) lies on a unique component \(C_i\); write \(e_{i,b}\)
for the ramification index of \(Q|_{C_i}\) there.
Then
\[
 \boxed{e_{i,b}-1=k_D\quad\text{for every such }(i,b),\qquad k_D\ge0.}
 \tag{1}
\]
Thus \(D\) contributes \(d_P(D)k_D\) to the finite-valued ramification in
(RH-P), regardless of whether the \(d_P(D)\) values \(Q(b)\) coincide.
The pair of restriction degrees \((d_P(D),d_Q(D))\) is retained; no
source-level bound on \(k_D\) from those degrees is claimed here.

## Proof of the local adapter

At a generic point of \(D\), choose regular parameters \((s,t)\) with
\(D=(s=0)\). Write
\[
 dx\wedge dy=s^{k_D}u(s,t)\,ds\wedge dt,\qquad u(0,t)\ne0.
\]
Both \(P\) and \(Q\) are regular there. Put \(p(t)=P(0,t)\) and
\(q(t)=Q(0,t)\). For a generic value \(\lambda\), every solution
\(p(t_j)=\lambda\) is simple, so \(P_t(0,t_j)\ne0\). The fiber \(P=\lambda\)
is locally parameterized by \(s\), with \(t=t(s)\) and
\(t'(s)=-P_s/P_t\). Therefore
\[
 \frac{d}{ds}Q(s,t(s))
 =Q_s-Q_t\frac{P_s}{P_t}
 =-\frac{P_sQ_t-P_tQ_s}{P_t}.
\]
The numerator is the coefficient of \(dP\wedge dQ=dx\wedge dy\), hence has
order exactly \(k_D\); the denominator is a unit. Since \(Q\) is finite,
\(Q(s,t(s))-Q(0,t_j)\) has order \(k_D+1\), which is the ramification index.
Regularity of \(dP\wedge dQ\) at \(D\) also gives \(k_D\ge0\).

The \(d_P(D)\) points are counted on their individual generic-fiber
components \(C_i\). Even if \(q(t_j)\) agrees for distinct \(t_j\), those
are distinct points and each contributes \(k_D\). The degree \(d_Q(D)\)
describes the finite restriction map on \(D\); it does not change this
pointwise calculation. The argument uses generic values of \(P|_D\); it
does not assert this formula at its special ramification values.

## Comparison with the complete RH-P budget

Summing (1) over all finite-valued \(P\)-dicriticals and substituting the
reviewed RH-P identity gives the exact same-source relation
\[
 \boxed{\displaystyle
 \sum_{D\in\mathcal F_P}d_P(D)k_D
 =\sum_{E\in H_P}(q_E+1)d_P(E)
   +2\sum_i(g_i-1).}
 \tag{2}
\]
No \(C_i\) or divisor is merged in the derivation. For a positive G10b gap
on \(E\in H_P\), \(q_E>M_E\ge1\), so \(q_E\ge2\); that component contributes
at least \(3d_P(E)\) to the right side of (2). In the special case of one
rational generic-fiber component and one such \(E\), the finite-valued
branches must contribute at least \(3d_P(E)-2>0\). More components or genera
alter the Euler term exactly as displayed.

Formula (2) therefore forces the finite-valued boundary branches to carry
the polar budget. It does not bound an individual \(k_D\) from
\((d_P(D),d_Q(D))\), nor rule out the separate Le–Weber common dicritical.

## Exact local-order control with fixed restriction degrees

For each integer \(k\ge1\), take one rational chart with independent coordinates
\((s,t)\), source coordinates, and outputs
\[
 x=s^{-1}+s^k t,\qquad y=s,\qquad
 P=t,\qquad Q=t^3+\frac{s^{k+1}}{k+1}.
 \tag{3}
\]
The inverse is \(s=y\) and \(t=(xy-1)/y^{k+1}\), so this is a birational
chart of the rational source plane. Direct differentiation gives
\[
 dx\wedge dy=s^k\,dt\wedge ds,\qquad
 dP\wedge dQ=s^k\,dt\wedge ds.
\]
Thus (3) is one exact rational full-J pair. On the open affine set \(y\ne0\)
it has no further holes; in the projective completion of the original
\((x,y)\)-plane, the finite-valued boundary \(D_0\) is centered over
\([1:0:0]\), since
\([x:y:1]=[1+s^{k+1}t:s^2:s]\to[1:0:0]\) as \(s\to0\).

On \(D_0=(s=0)\), the restriction degrees are fixed:
\[
 (d_P(D_0),d_Q(D_0))=(1,3),\qquad k_{D_0}=k.
\]
For generic \(P=\lambda\), the geometric generic fiber has one component
\(C\simeq\mathbb P^1_s\), and \(Q|_C=\lambda^3+s^{k+1}/(k+1)\) has degree
\(k+1\). At the \(D_0\) point, \(Q-Q(b)=s^{k+1}/(k+1)\), so \(e_b=k+1\).

The other generic-fiber boundary is \(E_\infty=(s=\infty)\). It has
\(d_P(E_\infty)=1\), \(q_{E_\infty}=k+1\), and is the full \(Q\)-pole set. Its
restriction \(P|_{E_\infty}=t\) has degree one; the surface map \(P=t\) is
a submersion along the whole divisor. Along
\(E_\infty\), \(-v(x)=k\) and \(-v(y)=1\), so \(M=k\) and
\(q_{E_\infty}-M=1>0\). Direct differentiation in \((x,y)\) gives
\[
 P_x=s^{-k},\qquad P_y=s^{-k-2}-kts^{-1},
\]
and therefore \(v_{E_\infty}((P_x,P_y))=\min(k,1)=1\). The finite local index is
unbounded as \(k\) varies, even though \( (d_P(D_0),d_Q(D_0))=(1,3)\), the positive
gradient gap is one, and the polar restriction is noncritical.

The componentwise RH-P check is exact: \(\mu=k+1\), \(r_\infty=1\), \(g(C)=0\), and the
sole finite branch contributes \(k\). Hence
\[
 k=\mu+r_\infty+2(g(C)-1)=(k+1)+1-2.
\]
The budget accommodates the growing finite index because the polar order
\(q_{E_\infty}\) and coordinate pole order \(M\) grow together while
\(q_{E_\infty}-M\) stays one.

This is only a rational local-order control: \(P\) and \(Q\) have poles on
\(y=0\), so it is not a polynomial Keller source on all of \(\mathbb A^2\).
It also does not supply the separate strongly non-equisingular common
dicritical required by the actual G10b survivor. It does not refute a theorem
using those global source conditions. Its exact scope is that the local
full-J order, fixed finite restriction degrees, RH-P, positive gap one,
and noncriticality of this single polar restriction do not bound the finite
branch index.

## Package fields

- **Consumer:** UFC_SIGN, as the local adapter converting each finite
  boundary branch index to the source volume-form order and summing all
  such terms in (2).
- **Closest controls:** the prior reviewed rational full-J control tests
  boundary-carrier transfer; (3) separately tests degree-only index bounds
  with a noncritical polar restriction. The scalar/norm no-go remains
  separate and is not combined with (3). Exact prior hashes are in
  freeze.json.
- **First gap:** prove that polynomiality on all of \(\mathbb A^2\), together with
  the separate strongly non-equisingular common dicritical, forces a bound on the
  finite-valued \(k_D\) terms in (2); the displayed local and RH identities
  do not supply that bridge.
- **Cheap falsifier:** hold \((d_P(D),d_Q(D))=(1,3)\), the gap \(q_E-M=1\), and
  submersivity of the surface map \(P\) along \(E\) fixed in (3) while varying
  \(k\); any claimed bound from only those data fails exactly.
- **Next test:** derive a same-source relation using the distinct strong
  common divisor, polynomiality, and every other finite-valued boundary
  branch, with all component and polar restriction degrees retained.
- **Disposition:** NARROWED; the local index formula is proved with scope,
  but no actual positive-gradient Keller source is excluded or realized.
  No G09 or JC2 conclusion follows.

## Sharpness and wall

- **Sharpness:** L3 before and L3 after. The separate finite-branch indices
  are now determined pointwise by the source volume-form orders and their
  complete weighted sum is fixed by RH-P. The actual orders and full boundary
  data remain unbounded, so this is not a finite or rigid residual.
- **Information removed:** finite branch indices cannot be treated as
  independent entries once the original source is fixed; they equal
  \(k_D+1\), and their sum satisfies (2). This does not show an actual
  source realizes any positive-gradient profile.
- **Wall:** unknown.
- **Next test:** prove or refute the source-level bridge from polynomiality
  and the distinct strongly non-equisingular common dicritical to a bound
  on the \(k_D\) terms in (2), retaining every generic-fiber component and
  polar restriction degree.

## Prior packet provenance

The immediately prior packet is
research/coord-20260924/queue/ufc/fiber-rh-budget/result.md, independently
reviewed PASS WITH SCOPE. Its exact result, review, freeze, and base hashes
are preserved in freeze.json; that packet was not edited for this work.
