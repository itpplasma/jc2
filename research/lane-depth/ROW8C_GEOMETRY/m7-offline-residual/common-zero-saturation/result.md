# m=7 common-zero saturation off the line

## Claim

Fix the frozen m=7 source packet and an actual missing prime (B\to\Gamma_3). On its normalization write (P_B=p\circ q_B), (Q_B=q\circ q_B), and \(\Delta_B=P_B-x_*\). Let (h_i=g_i(P_B,Q_B)), (c=\lambda^2(\beta_1-\beta_0)A\ne0), and (R(Y)=g_0(x_*,Y)=g_1(x_*,Y)\). The two restrictions have **no common zero away from \(\Delta_B=0\)**. This is an exact source-valid exclusion for the restrictions on each actual (B), obtained by restricting the reviewed common-frame target identity. It does not constrain zeros of either restriction individually away from the line.

## Elimination and saturation

As polynomials in (Y), both (g_i) are monic quadratics and
\[
g_1-g_0=c(X-x_*).
\]
Therefore
\[
\operatorname{Res}_Y(g_0,g_1)
=\operatorname{Res}_Y(g_0,g_0+c(X-x_*))
=c^2(X-x_*)^2.
\]
Equivalently the target common-zero ideal is exactly
\[
(g_0,g_1)=(g_0,X-x_*)=(X-x_*,R(Y)).
\]
The square in the resultant is the degree-two elimination multiplicity over the line; the common scheme itself is the degree-two divisor (R(Y)=0) on that line, retaining a possible double root. It does not mean that the common scheme is the whole line.

Restriction to the actual normalized (B) gives
\[
h_1-h_0=c\Delta_B,\qquad
h_i-R(Q_B)=\Delta_B k_i(P_B,Q_B),\qquad
(h_0,h_1)=(\Delta_B,R(Q_B)).
\]
Consequently
\[
\big((h_0,h_1):\Delta_B^\infty\big)=A_B,
\]
so the common-zero scheme on (B\setminus V(\Delta_B)) is empty, scheme-theoretically. At any point (b\in\widetilde B), put
\[
m_b=\operatorname{ord}_b(\Delta_B),\quad
r_b=\operatorname{ord}_b(R(Q_B)),\quad
s_{i,b}=\operatorname{ord}_b(h_i).
\]
Since the local ring is a DVR, its common-zero multiplicity is exactly
\[
\min(s_{0,b},s_{1,b})=\min(m_b,r_b).
\]
In particular it is zero whenever (m_b=0); if (m_b>0) but (r_b=0), it is also zero. This tracks all multiplicities, including ramified pullback of a simple root and a double root of (R).

The complete divisors (D_{i,B}=\operatorname{div}_0(h_i)) are not identified by this calculation. Away from (V(\Delta_B)), their supports are disjoint, but either may have arbitrary individual zeros and multiplicities there. The reviewed complete ledger remains
\[
\delta_Bd_i=3I_{iB}+T_{iB},\qquad T_{iB}\ge0,
\]
with (T_{iB}) retaining retained-source, every other missing-prime, and every exceptional contact with full multiplicity. The elimination gives no bound on those off-line terms or on (T_{iB}); it neither drops nor estimates any ledger term. The known degree cap remains (T_{iB}\le\delta_B(6n-1)-3I_{iB}), which scales with \(\delta_B\). The source CAP bound still applies only to its weighted (a_B>0) sector and supplies no bound for (a_B\le0\).

## Source-adapter limit and check

The resultant is an identity of the two reviewed **target equations**. Its consequence above is valid on every actual (B) because the source packet supplies the adapter ( (X,Y)=(P_B,Q_B)=(p\circ q_B,q\circ q_B)\) and the actual-source hypotheses give (c\ne0\). Without that adapter it is only target-equation information. Even with it, the conclusion excludes simultaneous off-line zeros only; no source-valid restriction on the location or multiplicity of an individual off-line zero follows from elimination.

Independent exact checks: direct hand elimination uses (g_1=g_0+c(X-x_*)), and the resultant of a monic degree-two polynomial (f) with (f+D), for (Y)-independent (D), is (D^2). SymPy independently returned zero for both `g1-g0-c*(X-x_*)` and `resultant_Y(g0,g1)-c**2*(X-x_*)**2` after substitution of the packet definitions of (A,x_*,c). No target curve is promoted to an actual-source example.

**Disposition:** the question of common zeros away from the line is settled: excluded with scheme multiplicity. Off-line individual zero divisors and their complete source incidence remain open. No claim about row 8c admission, m=9, or JC2 follows.
