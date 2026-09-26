# Gradient ideal on an original source divisor

26 September 2026. **SCOPED NO-GO / PRECISE BLOCK.** On the original source line
\(L=V(x)\), the gradient ideal is \((p_1,p_0')\subset\mathbb C[y]\), and
exact constant Jacobian fixes its Bezout combination to the constant. Thus a
finite critical point of \(P\) on \(L\) is impossible for an exact Keller
mate. The reviewed two immersed boundary maps and complete source-support
condition supply no relation forcing a common zero of these two coefficients.
The archived unbounded-tail example remains ansatz-specific; it does not prove
that every polynomial mate has a critical point or nonconstant Jacobian.

## Named divisor and coefficient equations

Keep the original coordinates \(S=\mathbb C[x,y]\), and name the irreducible
source divisor \(L=V(x)\). For arbitrary polynomial candidates write
\[
 P=\sum_{i\ge0}p_i(y)x^i,\qquad Q=\sum_{i\ge0}q_i(y)x^i.
\]
Restriction gives
\[
 (P_x,P_y)S/(x)=(p_1(y),p_0'(y))\subset\mathbb C[y].
\]
It has a finite zero on \(L\) exactly when \(p_1\) and \(p_0'\) have a
common root. Coefficient extraction in the unchanged polynomial Jacobian gives
for every \(n\ge0\)
\[
 [x^n]J(P,Q)=\sum_{i+j=n+1}(i p_iq_j'-j p_i'q_j).
\]
For \(J(P,Q)=\kappa\), these coefficients equal \(\kappa\) at \(n=0\)
and zero for all \(n>0\). In particular
\[
 p_1q_0'-p_0'q_1=\kappa. \tag{1}
\]
For \(\kappa\ne0\), (1) puts a unit in \((p_1,p_0')\); hence the
restricted gradient ideal has no finite zero. For variable \(J\), its
restriction to \(L\) is exactly the left side of (1), and a finite critical
point of \(P\) on \(L\) forces that restricted Jacobian to vanish there.
These are necessary coefficient facts, not an obstruction to nonzero constant
Jacobian.

## Boundary-data test

The m=9 chart conditions remain the full pair
\[
 (P,Q)|_{M_0}=(w_0^2,w_0^3-3w_0/4),\qquad
 (P,Q)|_{M_1}=(w_1^2+1,w_1^3+3w_1/4),
\]
with the complete seven root contacts. The reviewed embedded-source
restriction theorem realizes arbitrary polynomial restrictions independently
on \(M_0,M_1\) for each source-polynomial coordinate. Those divisors are not
\(L\), and the theorem neither identifies their boundary coefficients with
\(p_1,p_0',q_0',q_1\) nor imposes the Jacobian tower. Consequently it gives
no common-root theorem for \((p_1,p_0')\), and (1) shows why such a root
would be decisive against a nonzero constant mate.

This tests the proposed implication at its first needed bridge: no reviewed
identity transfers the two chart restrictions and complete support to a
common root of the restricted gradient coefficients, uniformly over
polynomial tails. The data therefore establish neither “every mate has a
finite critical zero” nor “every mate has nonconstant Jacobian.” This is not a
counterexample to that universal assertion; it is a scoped no-go for deriving
it from the current boundary-surjectivity and coefficient equations.

## Falsifier and scope

The archived \(unbounded\_support\) ansatz has \(p_1=0\) on \(L\) and a
nonconstant \(p_0'\) with a complex zero for every listed tail parameter, so
all mates in that family have a critical point on \(L\). Its verified scope
is that displayed ansatz, not every source polynomial with the same two chart
maps. It cannot serve as the requested universal proof. Conversely, no
polynomial pair with these complete boundary data and nonzero constant
Jacobian is supplied here, so this result does not falsify the universal
assertion by example.

**Disposition:** precise block at deriving any uniform relation between the
chart restrictions and \((p_1,p_0')\) (or the coefficients in (1)). A useful
continuation must produce that source-specific relation for arbitrary
polynomial tails, or give a genuine pair/control satisfying all stated
boundary and support conditions that defeats it. Scope is the literal m=9
two-chart carrier and the original divisor \(V(x)\); no exact-J source
exclusion, root-partition restriction, or JC2 conclusion follows.

## Frozen context

Exact task base: `da0d187541b33bd1bb76cbef7d55369e29ca22f3`.
Relevant reviewed input: `strategy-refresh-20260925/children/shortlist-07-global-critical-ideal/result.md`;
source restriction and independent review are in
`m9-all-source-obstruction/source-polynomiality/continuation-source-intersection-20260925/`.
The archived tail control's scope is recorded in the cited shortlist-07 result.
