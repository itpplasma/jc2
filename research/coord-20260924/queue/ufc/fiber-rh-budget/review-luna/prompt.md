Independent Luna review prompt for the author proof. Check the generic-fiber construction, function-field degree, complete classification and order of Q-poles, Riemann–Hurwitz rearrangement, and hostile rational-control computation. Return exact scope, first bad bridge if any, valid suffix, and verdict. Do not infer an actual Keller source from the rational control. The collaboration reviewer reviewed the result file directly; this prompt was not used because the OpenCode model route was unavailable.

Current result follows verbatim:
# UFC generic-fiber ramification budget

24 September 2026. **NARROWED / AUTHOR-PROOF WITH SCOPE; independently reviewed PASS WITH SCOPE.**

## Exact carrier and claim

Let \(F=(P,Q):\mathbb A^2_{x,y}\to\mathbb A^2\) be one actual polynomial
Keller pair over \(\mathbb C\), with \(P_xQ_y-P_yQ_x=1\). Resolve the rational
pencil \(P:\mathbb P^2\dashrightarrow\mathbb P^1\) by a smooth projective
surface \(X\to\mathbb P^2\) that is an isomorphism over the original
\(\mathbb A^2\), and let \(\bar C\) be the geometric generic fiber of
\(P:X\to\mathbb P^1\) over \(\overline{\mathbb C(P)}\). Write its smooth
connected components as \(C_1,\ldots,C_c\), with genera \(g_i\), and let
\(q_i:C_i\to\mathbb P^1_Q\) be the extension of \(Q\). Put
\(\mu=[\mathbb C(x,y):\mathbb C(P,Q)]\).

Let \(H_P\) be the complete set of boundary divisors \(E\) with \(P|_E\)
nonconstant and \(Q\) having pole order \(q_E=-v_E(Q)>0\); put
\(d_E=\deg(P|_E)\). Let \(B_{\rm fin}\) be the set of geometric-generic-fiber
boundary points at which \(Q\) is finite, and let \(e_b\) be the ramification
index of the corresponding \(q_i\) at \(b\). Then

\[
  \mu=\sum_{E\in H_P}q_Ed_E,
  \qquad r_\infty:=\#q^{-1}(\infty)=\sum_{E\in H_P}d_E,
\]
and the same-source cross-branch identity is
\[
  \boxed{\displaystyle
  \sum_{b\in B_{\rm fin}}(e_b-1)
    =\mu+r_\infty+2\sum_{i=1}^c(g_i-1).}
  \tag{RH-P}
\]
Every point in \(B_{\rm fin}\) lies over a boundary divisor where \(P\) is
nonconstant and \(Q\) is finite. In particular, none of this ramification
occurs on the affine \(P\)-fiber.

## Proof

The geometric generic fiber is smooth after resolving the pencil and
discarding finitely many special \(P\)-values. Each \(q_i\) is a morphism
because a rational function on a smooth projective curve extends to
\(\mathbb P^1\). On the affine fiber, \(dP,dQ\) are independent: their
exterior product is the nowhere-zero form \(dx\wedge dy\). Thus the
restriction of \(dQ\) to the tangent line \(\ker(dP)\) is nonzero. Hence
each \(q_i\) is unramified away from the compactification boundary.

For generic \(P\)-value, every \(E\in H_P\) meets the fiber transversely in
\(d_E\) distinct points. At each point \(Q\) has pole order \(q_E\). These
are all the points over \(Q=\infty\): a boundary component on which \(P\)
is constant is avoided by the generic fiber, and any other boundary point
with \(Q\) a pole belongs to \(H_P\). The degree of the aggregate map
\(q=\bigsqcup_i q_i\) is the function-field degree \(\mu\), so its total
pole degree is \(\sum_E q_Ed_E=\mu\), while its number of distinct poles is
\(r_\infty=\sum_Ed_E\). The ramification over infinity is therefore
\(\sum_E(q_E-1)d_E=\mu-r_\infty\).

Riemann–Hurwitz on the components gives total ramification
\(2\mu+2\sum_i(g_i-1)\). There is no affine ramification, so subtracting
the infinity contribution leaves exactly (RH-P) at the finite-valued
boundary points. This proof uses the complete \(H_P\) and the same original
pair throughout; it does not identify completion divisors with actual
height-one missing primes of the finite normalizer.

## Relation to UFC_SIGN

For a proposed G10b failure on \(E\in H_P\), the reviewed identity gives
\(q_E>M_E=\max(-v_E(x),-v_E(y))\), with \(M_E\ge1\), so \(q_E\ge2\). Its
contribution to the aggregate degree is \(q_Ed_E\), and it contributes
\(d_E\) distinct poles to \(r_\infty\). Formula (RH-P) therefore converts the
full list of polar restriction degrees into an exact ramification budget
that must be carried jointly by every finite-valued boundary branch of the
same generic fiber.

This is a theorem-sized cross-branch restriction, but it does **not** yet
exclude positive gradient order: \(c\), the genera \(g_i\), and the
ramification indices on finite-valued dicriticals are uncontrolled. In
particular, the identity alone does not give a bound on \(d_E\) or show that
the separate Le–Weber common dicriticals cannot carry the required budget.

## Hostile control and scope test

The closest control is the reviewed rational full-J pair
\[
 P=-\frac{(y-x)^4}{2x^2},\qquad
 Q=\frac{x^3}{3(y-x)^3},\qquad dP\wedge dQ=dx\wedge dy.
\]
It is defined only on \(x(y-x)\ne0\). For generic \(P=a\ne0\), put
\(w=(y-x)/x\); the fiber splits into two components
\(xw^2=\pm c_0\), where \(c_0^2=-2a\). Each is \(\mathbb G_m\), and on
each component \(Q=1/(3w^3)\) extends to a degree-three map
\(\mathbb P^1_w\to\mathbb P^1_Q\). It has index three at \(w=0\) and
\(w=\infty\). The two \(w=0\) poles are the polar boundary points
(\(\mu=6,r_\infty=2\)); the two finite-value ramification contributions
are at \(w=\infty\), where \((x,y)\to(0,0)\) on the removed affine divisor
\(x=0\). Thus the numerical Riemann–Hurwitz identity reads
\(4=6+2+2(0-2)\), but its finite ramification is not carried entirely
by source infinity. This falsifies any transfer of the boundary-carrier
conclusion from the full-J equation alone. The rational pair is not a
polynomial Keller source and is not used as one.

## Package fields

- **Consumer:** UFC_SIGN, by constraining the joint finite-branch budget once
  a source theorem bounds the finite-valued \(P\)-dicritical ramification.
- **Closest control:** the rational full-J control above; the reviewed
  scalar/norm formal tuple remains a separate nonrealization control.
- **First gap:** bound or identify the ramification indices over the
  finite-valued \(P\)-dicriticals (including the Le–Weber component \(D\))
  using the original Jacobian equation and the compactified polynomial
  source.
- **Cheap falsifier:** test any proposed branch-index bound on the exact
  generic-fiber parametrization \(xw^2=\pm c_0,\ Q=1/(3w^3)\); its finite
  ramification is supplied by the affine hole \(x=0\), not by infinity.
- **Next test:** derive the local ramification index at each finite-valued
  dicritical from the same-source orders of \(dx\wedge dy=dP\wedge dQ\),
  preserving each component and its \(P|_D,Q|_D\) degrees; then compare the
  resulting aggregate with (RH-P) and the positive-gap polar components.
- **Status:** NARROWED at author-proof scope. No actual Keller source with
  positive gradient order is constructed or excluded; no G09 or JC2 result
  follows. Preserve the conditional G10b suffix and the reviewed formal
  scalar/no-go controls.

## Provenance

Authored against exact base commit
1bf19dc05989d338dc28c557f72a7259b8966e86. The cited source profile is
research/coord-20260924/strategy-execution/G10b-boundary-gradient-adapter/result.md;
the hostile rational control is
research/coord-20260924/strategy-execution/G09-generic-projection-sign/audit/result.md.
This packet changes no authoritative file, plan, proof graph, commit, or
push. Independent review passed for the displayed RH identity. Reuse beyond
its stated scope or promotion remains outside this packet.
