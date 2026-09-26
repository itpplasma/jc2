# Vertical-only contacts in the actual m=7 carrier

**Status: AUTHOR-PROOF; exact local restriction, source-incidence gap remains.**
This result derives a two-cubic valuation trichotomy at every actual B-line
point unsupported by a completed affine-fibre branch. It also computes the
common cubic zero divisor on each nonexceptional vertical missing prime. It
does not enumerate the actual B/V/exceptional incidences or bound the full
cubic residual.

## Source and notation

Fix the reviewed m=7 actual Keller pair (F=(P,Q)), its finite normalizer
\(\pi:Y\to\mathbb A^2_{P,Q}\), the retained source \(X=\mathbb A^2_{x,y}\),
and the common frame
\[
g_1-g_0=c(P-x_*),\qquad c\in\mathbb C^* ,\qquad
R(Y)=g_0(x_*,Y)=g_1(x_*,Y),\quad \deg R=2.
\]
Write \(R(Y)=\prod_\omega(Y-\omega)^{\mu_\omega}\), allowing a double
root, so \(\sum_\omega\mu_\omega=2\). Let \(\rho:\mathcal X\to Y\) be
the common smooth resolution used for the reviewed branch correspondence.
Keep each actual prime \(B\) over \(\Gamma_3\), its normalization
\(\widetilde B\), each marked cubic prime \(M_i\), all other divisor
components, and their actual labels. The coefficient of \(M_i\) in the
pullback of \(g_i=0\) is three.

A **vertical missing prime** \(V\) below means a nonexceptional prime divisor
of \(Y\) over the target line \(L_*=(P=x_*)\), with coefficient
\(\nu_V=\operatorname{ord}_V(P-x_*)\). Exceptional curves \(E\) on
\(\mathcal X\) are kept separately with coefficient
\(\epsilon_E=\operatorname{ord}_E((P-x_*)\circ\rho)\). Do not identify
\(\nu_V\), the degree of \(V\to L_*\), the residue degree of \(B\), a
ramification index, or a branch contact order.

## Pointwise restriction at a vertical-only B-line point

Let \(b\in\widetilde B\) satisfy \(\Delta_B(b)=0\), where
\(\Delta_B=P_B-x_*\), and suppose no completed affine-fibre branch passes
through the same point of the common resolution:
\(\mathcal C_B(b)=\varnothing\). The reviewed branch formula then gives
\[
s_b:=\operatorname{ord}_b(\Delta_B)
=\kappa_{B,b}
=\sum_V\nu_V I_b(\widehat B,\widehat V)
 +\sum_E\epsilon_E I_b(\widehat B,E)>0.
\tag{1}
\]
Every vertical and exceptional term through that point is included.

Set
\[
r_b=\operatorname{ord}_b R(Q_B),\qquad
\alpha_{i,b}=\operatorname{ord}_b h_i,\qquad
h_i=g_i(P_B,Q_B).
\]
Let \(m_{i,b}=I_b(\widehat B,\widehat M_i)\), and let
\(\tau_{i,b}\ge0\) be the complete local contribution from every other
retained-source, missing, and exceptional component in the reviewed cubic
ledger. Thus \(\alpha_{i,b}=3m_{i,b}+\tau_{i,b}\). The actual-prime scheme
identity and the same-source cubic-difference equation give, respectively,
\[
\min(\alpha_{i,b},s_b)=\min(r_b,s_b)\quad(i=0,1),
\qquad h_1-h_0=c\Delta_B.
\tag{2}
\]
Consequently the exact trichotomy is
\[
\boxed{\begin{array}{ll}
r_b<s_b: & \alpha_{0,b}=\alpha_{1,b}=r_b,\\[2pt]
r_b\ge s_b: & \alpha_{0,b},\alpha_{1,b}\ge s_b
                 \text{ and }\min(\alpha_{0,b},\alpha_{1,b})=s_b.
\end{array}}
\tag{3}
\]
In the first case,
\[
3m_{i,b}\le r_b,\qquad \tau_{i,b}=r_b-3m_{i,b}\quad(i=0,1),
\]
and the two order-\(r_b\) leading coefficients of \(h_0,h_1\) agree;
their difference first appears at order \(s_b\). Thus the line-order excess
\(s_b-r_b\) is carried by cancellation between the cubic restrictions, not
by either individual order. This
includes \(r_b=0\): if \(Q_B(b)\) is not a root of \(R\), both cubics are
units at \(b\), even though (1) can be positive.

For the coefficient statements, fix any uniformizer \(z\) at \(b\) and let
\(\operatorname{in}_{s_b}(f)\) denote the coefficient of \(z^{s_b}\) in
\(f\), set to zero when \(\operatorname{ord}_b(f)>s_b\).

In the second case each cubic order is at least the full vertical/exceptional
line order, and at least one is exactly that order. If both equal \(s_b\),
the order-\(s_b\) coefficient of \(h_1\) minus that of \(h_0\) equals
\(c\) times the order-\(s_b\) coefficient of \(\Delta_B\). If
\(\alpha_{0,b}=s_b<\alpha_{1,b}\), then
\(\operatorname{in}_{s_b}(h_0)=-c\operatorname{in}_{s_b}(\Delta_B)\); if
\(\alpha_{1,b}=s_b<\alpha_{0,b}\), the corresponding identity is
\(\operatorname{in}_{s_b}(h_1)=c\operatorname{in}_{s_b}(\Delta_B)\). The
marked and residual terms remain
separate: for each \(i\), \(\alpha_{i,b}=3m_{i,b}+\tau_{i,b}\). No sign or
component in \(\tau_{i,b}\) is discarded.

This is a pointwise actual-source restriction, not an assignment of the
vertical contact to a cubic component. It follows by combining the reviewed
common-ideal identity with the full two-output equation; the common-ideal
identity alone does not force the equality \(\min(\alpha_0,\alpha_1)=s_b\)
when \(r_b\ge s_b\).

## What each actual vertical prime contributes

For every nonexceptional vertical missing prime \(V\subset Y\), finiteness
of \(\pi\) makes the induced map from its normalization
\[
q_V:=Q|_{\widetilde V}:\widetilde V\longrightarrow L_*\simeq\mathbb A^1_Q
\]
finite of some degree \(d_V\ge1\). On \(V\), \(P=x_*\), hence both actual
target polynomials restrict to the same function:
\[
(g_i\circ\pi)|_{\widetilde V}=R(q_V),\qquad i=0,1.
\]
Therefore neither cubic divisor contains \(V\), and their restricted zero
divisors on \(\widetilde V\) coincide exactly:
\[
\operatorname{div}_0((g_i\circ\pi)|_{\widetilde V})
 =\sum_\omega\mu_\omega
   \sum_{\xi\in q_V^{-1}(\omega)}e_{V,\xi}[\xi],
\qquad
\sum_\omega\sum_{\xi\in q_V^{-1}(\omega)}
       \mu_\omega e_{V,\xi}=2d_V.
\tag{4}
\]
Here \(e_{V,\xi}=\operatorname{ord}_\xi(q_V-\omega)\) on the branch at
\(\xi\); all roots and branches are retained. The coefficient \(\nu_V\)
from (1) is not part of (4). At a point shared with an actual \(B\), the
root-value test is common, but the orders
\(e_{V,\xi}\), \(\operatorname{ord}_b(Q_B-\omega)\), and
\(I_b(\widehat B,\widehat V)\) are distinct data. Formula (4) supplies no
equality or bound between them. Exceptional \(E\) need not map finitely onto
\(L_*\); it is covered only by (1)--(3), not by the degree statement (4).

## Frontier, control, and decisive next test

**Information beyond the closest controls.** The equations are applied on the
same actual finite normalizer and each actual \(B\). The result couples the
vertical correction to both cubic orders and gives the full cubic intersection
divisor on each actual nonexceptional vertical prime. The reviewed degree-\(4k\)
target family remains only an equation-level control: it forbids inferring
actual branch assignment or a uniform bound from the target equations alone,
but does not contradict (1)--(4). The reviewed fibre-only control likewise
does not supply the actual \(B\)-to-\(V\) incidence.

The separately reviewed split-chart two-prime gluing theorem fixes actual
\(M_0,M_1\) and their common-frame coefficient/contact restrictions under
its exact chart, pole, root-to-prime, and active-projection hypotheses. It
still supplies no pointwise intersection data for a prime \(B\) over
\(\Gamma_3\) against a vertical \(V\) or exceptional \(E\) over \(P=x_*\).
The present result does not reconstruct that theorem's Laurent identities;
it gives an additional valuation consequence conditional on an actual
same-source \(B\)-point in the vertical/exceptional incidence table.

The companion `hostile-control/result-20260924.md` gives an exact abstract
DVR/divisor model satisfying the local difference, common-ideal, and marked
factor identities with fixed \(s=1,r=2\), while a marked contact or a
single-point residual grows arbitrarily. It is not a polynomial Keller source
or a finite normalizer. It therefore falsifies only a stronger inference
from these local identities alone to a uniform contact bound; it does not
falsify a source-global incidence or capacity theorem.

**First gap.** No cited source datum lists, at the same actual point, the
vertical prime \(V\) (or exceptional curve \(E\)), its coefficient, the
\(B\)-intersection multiplicity, the \(Q\)-ramification on both normalized
branches, and the individual marked/residual cubic contacts. Without that
incidence table, (3) cannot be summed into an improved bound on either full
\(T_{iB}\). The off-line zeros of \(h_i\) remain outside this result.

**Decisive next test.** For one actual admitted m=7 source, produce the complete
same-resolution table at every \(B\)-point of \(P=x_*\), retaining all
\(V,E,C_{j,\gamma},M_i\), coefficients, root values, local orders, and
residue maps. Check (3) point by point and sum its exact \(\tau_{i,b}\)
contributions without dropping any signed \(a_B\). A single actual point
violating (3) would falsify one of its source premises; a complete table that
evaluates a nontrivial sum of \(\tau\) would be the first capacity progress.
An equation-level model is not a substitute for that source table.

**Consumer and scope.** This is a scoped input for
`ROW8C_GEOM_CONSUMPTION` / `NORMALIZER_DIVISOR_BRIDGE` in the reviewed m=7
carrier. It supplies neither the incidence table nor a uniform residual bound,
does not close the m=7 carrier or row 8c, and has no m=9 or unrestricted JC2
conclusion. Independent review is pending.
