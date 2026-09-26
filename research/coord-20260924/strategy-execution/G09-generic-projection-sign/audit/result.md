# Independent audit of G09 generic-projection signs

24 September 2026. **Scoped audit: reduction and controls check out; the actual-Keller sign question remains open.** This audit does not promote status.

## Claim and reduction

On a fixed common smooth model there are finitely many target-polar divisors. For each such (E), put \(\alpha=-v_E(x)\), \(\beta=-v_E(y)\), and \(M_E=\max(\alpha,\beta)\). Since a target-polar polynomial output has a pole, polynomiality implies \(M_E>0\). The valuation inequality
\[
v_E(ax+by)\ge \min(v_E(x),v_E(y))
\]
shows every linear direction has \(m_E=-v_E(ax+by)\le M_E\). Away from at most one projective direction for each (E), the leading terms do not cancel and \(m_E=M_E\). Avoiding the finite union of exceptional directions therefore gives one direction with positive \(m_E\) on all target-polar divisors. With G08's identities \(u_E=m_E-q_E\) on \(H_P\) and \(u_E=m_E-p_E\) on \(H_Q\), the requested signs are equivalent to the fixed inequalities \(M_E\ge q_E\) and \(M_E\ge p_E\). If one fails, no linear direction can repair it. I find no gap in this finite-polar criterion.

## Polynomial automorphisms

The inverse-coordinate argument is valid. If \(x=A(P,Q), y=B(P,Q)\) are polynomial and both were independent of (Q), then \(x,y\in\mathbb C(P)\), contradicting their algebraic independence. Choose one of (A,B) with positive (Q)-degree (j). On \(E\in H_P\), (P) has nonconstant residue and (Q) has pole order \(q_E\). Every nonzero coefficient \(c_i(P)\) has valuation zero: a nonzero polynomial cannot vanish on the nonconstant residue of (P). The unique lowest-valuation term of \(\sum_i c_i(P)Q^i\) is therefore the top (Q)-term, with valuation \(-j q_E\). Thus one of (x,y) has pole order at least \(q_E\), so \(M_E\ge q_E\). Exchange (P,Q) for \(H_Q\).

For a polynomial automorphism, the map on function fields is birational. Each generic target boundary curve has one corresponding divisorial valuation on a common resolution; any added exceptional divisor maps to a target point and is excluded from \(H_P\cup H_Q\) because its target-coordinate restrictions are constant. Thus the argument covers the full target-polar set on that model. The stated identity and shear examples agree with this proof; the frozen symbolic checker passes.

## Rational full-J control

The displayed control checks exactly. With \(x=s^{-2}r^{-1}\), \(y=(1+s)s^{-2}r^{-1}\), direct differentiation gives
\[
dx\wedge dy=s^{-4}r^{-3}ds\wedge dr.
\]
For \(P=-\tfrac12r^{-2}\), \(Q=\tfrac13s^{-3}\), one gets \(dP\wedge dQ=s^{-4}r^{-3}ds\wedge dr\). Equivalently, in affine variables the rational expressions \(P=-(y-x)^4/(2x^2)\), \(Q=x^3/(3(y-x)^3)\) have Jacobian exactly (1). On \(E=(s=0)\), \(P|_E=-1/(2r^2)\) is nonconstant, \(q_E=3\), and \(-v_E(x)=-v_E(y)=2\), so every nonzero source-linear form has \(m_E\le2\); generically \(m_E=2\), giving \(u_E=-1\). A cancellation direction has \(m_E=1\). The exact checker passes these identities.

This is only a local/rational no-go. Both outputs have denominators on the original affine plane, so it is not a polynomial Keller pair and supplies no counterexample to the actual-source claim. For a linear complementary coordinate (z), the full form identity only yields the two-coordinate floor \(m_E+n_E\ge q_E\) (orders of \(dt\wedge dz\) are at least \(-m_E-n_E-1\)); the control has generic \(m_E=n_E=2,q_E=3\), consistent with that floor. It shows that full (J=1) plus this product floor cannot imply either individual sign.

The reviewed \(t=xy\) polar floor uses its specific monomial differential identity and proves \(-v_E(xy)\ge q_E\) for its stated original-plane carrier. It does not establish the same inequality for an arbitrary generic linear coordinate. No extension from that result is justified here.

## Disposition

I find the G09 finite-polar reduction, polynomial-automorphism producer, and rational local control correct at their stated scopes. The control is not an actual Keller example; the universal inequalities for actual polynomial Keller pairs remain unproved, and no polynomial counterexample is supplied. The next decisive result is still a source-global proof of the inequalities or a fully checked actual polynomial Keller source violating one.
