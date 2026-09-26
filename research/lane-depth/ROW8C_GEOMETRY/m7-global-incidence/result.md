# m=7 global incidence: complete boundary accounting and residual gap

**Disposition: NARROWED.** The actual normalizer gives an exact total-transform
accounting of the line and both cubic divisors on every actual
\(B\to\Gamma_3\). It does not give the requested pointwise branch adapter
from every B-line point to a component of the completed affine fibre, or a
bound on individual off-line cubic zeros and the full residual \(T_{iB}\).
This is a scoped source-level boundary, not a no-go for a stronger theorem
using additional information about the original Keller source.

## Frozen carrier

Work at base `570518ba1380042ca20d526f0702443abc0bb823` in the reviewed
m=7 split-chart carrier of `ROW8C_M7_SOURCE_NORMALIZER_BUDGET`. Fix the same
original Keller pair, its actual finite normalizer \(\pi:Y\to\mathbb A^2_{P,Q}\),
the two actual marked primes \(M_0,M_1\), an actual third component
\(\Gamma_3\), and each actual missing prime \(B\to\Gamma_3\). Keep the
common-frame cubics
\[
g_i(X,Y)=(Y-\theta X-\zeta)^2-
 \lambda^2(X-\beta_i)(X+\alpha+\beta_i/2)^2,
\quad i=0,1,
\]
with \(c=\lambda^2(\beta_1-\beta_0)A\ne0\), \(x_*=-K/A\), and
\(g_1-g_0=c(X-x_*)\). Use the actual Chau normalization
\(\nu_3=(p,q)\), \((\deg p,\deg q)=(2n,3n)\), and for each B its finite
normalization \(q_B:\widetilde B\to\widetilde\Gamma_3\) of degree
\(\delta_B\). Set
\[
P_B=p\circ q_B,\quad Q_B=q\circ q_B,\quad
\Delta_B=P_B-x_*,\quad h_i=g_i(P_B,Q_B).
\]
No carrier or prime is selected from a target curve or resultant alone.

## Complete resolution ledger

Take the common smooth resolution used by the reviewed actual-source
pullback ledger, and denote the strict transform of \(B\) by \(\widehat B\).
Write the complete effective divisors, near their finite intersections with
\(\widehat B\), as
\[
\operatorname{div}_0((P-x_*)\circ\pi\circ\rho)
   =\sum_E m_{*,E}E,\qquad
\operatorname{div}_0(g_i\circ\pi\circ\rho)
   =\sum_E m_{i,E}E.
\]
The first sum keeps every strict transform of a component of the actual
affine fibre \(P=x_*\), every missing component whose image is vertical over
that target line, and every resolution-exceptional component. The second
keeps every retained-source component, every missing component, and every
exceptional component of each cubic pullback. After resolving to normal
crossings, restriction to \(\widehat B\) gives, point by point,
\[
\operatorname{ord}_b(\Delta_B)
 =\sum_{E\ni b}m_{*,E}\,I_b(\widehat B,E),\qquad
\operatorname{ord}_b(h_i)
 =\sum_{E\ni b}m_{i,E}\,I_b(\widehat B,E).
\tag{1}
\]
Every intersection multiplicity and every coefficient in (1) is retained.
Thus every B-line point is accounted for by at least one component in the
full inverse image of \(P=x_*\), but (1) does not assert that such a point
lies on the closure of the affine fibre: its contributors may be vertical
missing or exceptional components. Nor does it identify a unique component
or branch when several terms meet at the same point.

Summing (1) recovers the complete reviewed source divisor identity
\[
\deg D_{i,B}=\delta_Bd_i=3I_{iB}+T_{iB},\qquad
0\le T_{iB}\le(6n-1)\delta_B-3I_{iB}.
\tag{2}
\]
Here the coefficient 3 on the named \(M_i\) term is the actual chart
valuation; \(T_{iB}\) contains all other retained-source terms, all other
missing primes, and every exceptional contact, including exceptional terms
created while resolving contact with \(M_i\). The cap in (2) is not uniform
in \(\delta_B\). Preserve each signed \(a_B=v_B(xy)\): the existing CAP
identity supplies only its stated positive-\(a_B\) aggregate and gives no
upper estimate for \(a_B\le0\).

## Exact coupling of the two cubic restrictions on B

Put \(R(Y)=g_0(x_*,Y)=g_1(x_*,Y)\). The reviewed actual-prime ideal
identities give in the coordinate ring of each \(\widetilde B\)
\[
(h_i,\Delta_B)=(R(Q_B),\Delta_B),\qquad
(h_0,h_1)=(R(Q_B),\Delta_B).
\tag{3}
\]
For every closed point b, with orders
\(m_b=\operatorname{ord}_b\Delta_B\),
\(r_b=\operatorname{ord}_bR(Q_B)\), and
\(s_{i,b}=\operatorname{ord}_bh_i\),
\[
\min(s_{i,b},m_b)=\min(r_b,m_b),\qquad
\min(s_{0,b},s_{1,b})=\min(r_b,m_b).
\tag{4}
\]
Consequently the common line-intersection scheme is exactly
\[
G_B=D_{*,B}\wedge D_{0,B}=D_{*,B}\wedge D_{1,B}
    =D_{0,B}\wedge D_{1,B}
    =\operatorname{div}_0(\Delta_B)\wedge\operatorname{div}_0(R(Q_B)),
\]
including a double root of R. The full line divisor need not be contained in
either cubic divisor. Away from \(\Delta_B=0\), the reviewed resultant
identity \(\operatorname{Res}_Y(g_0,g_1)=c^2(X-x_*)^2\) implies the two
individual cubic zero supports are disjoint. A zero of one restriction there
is therefore a single-cubic zero, but its multiplicity and source component
are not constrained by this common-zero identity.

The full fibre ledger adds that the actual affine fibre \(P=x_*\) is smooth
and \(Q\) is étale on each affine component; its projective completion has
the exact \(R(Q)\) zero and Riemann–Hurwitz ledgers, including all boundary
values. Restricting its total transform to B retains its fibre, vertical
missing, and exceptional terms. These facts still do not map every B-line
point to a branch of a completed affine-fibre component, and do not control
zeros with \(P_B\ne x_*\).

## Full-Jacobian two-output diagnostic

There is also an exact local identity at the generic point of each actual B.
Choose a uniformizer u transverse to B and a nonzero derivation D of its
residue function field. Write
\[
x=u^a(X_0+O(u)),\quad y=u^b(Y_0+O(u)),\quad a_B=a+b,
\]
and
\[
P=P_0+uP_1+O(u^2),\quad Q=Q_0+uQ_1+O(u^2),
\quad(P_0,Q_0)=(p,q)\circ q_B.
\]
The unchanged full Jacobian \(dP\wedge dQ=dx\wedge dy\) gives
\[
(\partial_uP)D(Q)-(D(P))\partial_uQ
 =(\partial_ux)D(y)-(D(x))\partial_uy.                 \tag{5}
\]
The boundary coefficient on the left is
\(P_1D(Q_0)-D(P_0)Q_1\). When nonzero, the leading source-coordinate
coefficient on the right is
\[
u^{a+b-1}\bigl(aX_0D(Y_0)-bY_0D(X_0)\bigr).
\]
If it cancels, higher terms must be kept; no nonvanishing assumption is
made. Equation (5) retains positive, zero, and negative \(a_B\), with any
negative-order terms cancelling as required by regularity of \(P,Q\).

At the line-root scheme \(P_0=x_*\), this identity still couples
\(D(Q_0)\) to the unrecorded transverse jets \(P_1,Q_1\) and the leading
source functions \(X_0,Y_0\). The split-chart coefficient tower constrains
the common chart and the marked \(M_0,M_1\), but no reviewed input maps an
arbitrary actual B into that chart or supplies its transverse jets.
Consequently the full Jacobian is a precise local constraint, but the
residue-only route is stopped at this transverse-jet adapter. It adds no
bound for either individual cubic divisor or \(T_{iB}\) with current data.

## First unresolved source bridge

The exact missing adapter is pointwise and same-source: for every actual B
and every point of \(D_{*,B}\), identify all preimages in the actual
normalizer, decide which belong to closures of affine components of
\(P=x_*\) and which are vertical-missing or exceptional, and map each to
its completed-fibre branch, Q-value, and boundary multiplicity. A set-level
equality of target intersections, fibre étaleness, or (3) does not supply
this map. Even after such a map, the complete individual divisors
\(D_{i,B}\) contain zeros away from \(P_B=x_*\); no reviewed same-source
identity bounds those zeros or the terms \(T_{iB}\) for every B and every
sign of \(a_B\).

The target-curve hostile control and the smooth-fibre control in the frozen
fibre packet rule out equation-only and fibre-only assignment, respectively.
They are not actual Keller sources and do not refute an additional
source-global theorem. The accepted resultant only rules out *common*
off-line zeros; it cannot be used as a bound on an individual cubic divisor.
The full-Jacobian check makes the missing local data more precise: it is the
transverse-jet information in (5), or a source identity that eliminates it,
combined with a branch-labelled map to the split chart.

**Return condition:** continue only with a proved pointwise adapter from the
actual normalizer to all completed \(P=x_*\) branches, plus a separate
source-derived estimate for the complete off-line and non-\(M_i\) divisor
terms in (2), preserving every prime, multiplicity, exception, and signed
\(a_B\). Without those, this package is narrowed with the exact full ledger
and the source-level gap left open. No m=9, arbitrary row-8c, or JC2
conclusion follows.
