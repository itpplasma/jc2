# Delta cancellation in the cubic resultant

Scope: the frozen actual m=7 source packet, treated separately for every actual
prime (B\to\Gamma_3). This calculation finds no cancellation of
\(\delta_B\) that bounds the complete off-line residual. It does not rule out
a stronger theorem using additional source data.

## Exact elimination

Write
\[
U=Y-\theta X-\zeta,\qquad
F_i(X)=(X-\beta_i)(X+\alpha+\beta_i/2)^2.
\]
Then \(g_i=U^2-\lambda^2F_i\). The reviewed identity
\(g_1-g_0=c(X-x_*)\), with \(c=\lambda^2(\beta_1-\beta_0)A\ne0\), gives
\[
\operatorname{Res}_Y(g_0,g_1)
 =\bigl(\lambda^2(F_1-F_0)\bigr)^2
 =c^2(X-x_*)^2.
\]
This is an exact polynomial identity; the resultant has line multiplicity two.
After substitution \((X,Y)=(P_B,Q_B)\),
\[
\operatorname{div}_0\!\left(\operatorname{Res}_Y(g_0,g_1)(P_B)\right)
 =2D_{*,B},\qquad
\deg(2D_{*,B})=4n\delta_B,
\]
since \(\deg P_B=2n\delta_B\). Thus the resultant divisor still scales
linearly with \(\delta_B\); it is not the divisor of either \(h_i\).

For each point \(b\in\widetilde B\), put
\(m_b=\operatorname{ord}_b(\Delta_B)\),
\(r_b=\operatorname{ord}_b(R(Q_B))\), and
\(s_{i,b}=\operatorname{ord}_b(h_i)\). Division by \(X-x_*\) gives
\[
\min(s_{i,b},m_b)=\min(r_b,m_b),\qquad
\min(s_{0,b},s_{1,b})=\min(r_b,m_b).
\]
These are the full multiplicity statements supplied by the common-line
calculation. In particular, resultant order \(2m_b\) does not equal the
common-zero multiplicity \(\min(r_b,m_b)\). If \(r_b=0\), the resultant
still has order \(2m_b\), while neither cubic restriction vanishes at \(b\).

Away from \(D_{*,B}\), \(h_1-h_0=c\Delta_B\) is a unit locally, so the two
restrictions cannot vanish together. This only separates their individual
zero divisors: it does not restrict the locations or total multiplicities of
zeros of either one separately. Those zeros are precisely part of the
off-line terms that a resultant of the pair does not count.

## Residual ledger and sign handling

For every actual \(B\), retain the complete reviewed ledger unchanged:
\[
\delta_Bd_i=3I_{iB}+T_{iB},\qquad
T_{iB}=\text{all non-}M_i\text{ terms}.
\]
Before isolating the strict transform of \(M_i\), the pullback degree is
\[
\delta_Bd_i=\sum_{b\in\widetilde B}\sum_{D\ni b}
 m_{i,D}\,I_b(\widetilde B,D),
\]
where \(\operatorname{div}_0(g_i\circ\pi)=\sum_Dm_{i,D}D\). Thus \(T_{iB}\)
keeps retained-source components, every other missing prime, and every
exceptional component/contact created in resolution, including exceptional
terms from resolving an intersection with \(M_i\), all with full contact
multiplicities.
The degree estimate only gives
\[
0\le T_{iB}\le \delta_B(6n-1)-3I_{iB}.
\]
Both sides retain the factor \(\delta_B\). Dividing by \(\delta_B\) bounds
the normalized residual, not \(T_{iB}\) itself. The resultant adds only
\(2D_{*,B}\), whose degree is also proportional to \(\delta_B\), and fixes
no term of \(T_{iB}\) away from the line-root scheme.

No prime or sign class is removed in this conclusion: it holds separately
for every \(B\), with its original signed \(a_B=v_B(xy)\), and leaves every
\(T_{iB}\) summand in place. The existing CAP consequence remains only
\[
\sum_{B\to\Gamma_3,\ a_B>0}a_BT_{iB}
 \le \frac{6n-1}{2n}(C(P)-4).
\]
It gives no estimate for \(a_B\le0\), and the frozen packet supplies no
upper bound on \(C(P)\). The resultant supplies no additional signed
aggregate and therefore cannot cancel \(\delta_B\) in the required
all-sign residual budget.

## Source-valid scope

The polynomial and divisor identities above do hold after restriction to
each actual \(\widetilde B\), so they are source-valid identities on that
carrier. They use only the target cubics and the actual restriction; they
provide no adapter from target resultant data to the source Jacobian,
normalizer, or the missing/exceptional summands of \(T_{iB}\). The hostile
target-curve control in the frozen packet is consistent with the calculation
but is not an actual Keller source. Accordingly the supported conclusion is
that known source data do not yield an exact \(\delta_B\)-cancellation here;
an actual-source theorem may still bound \(T_{iB}\) using additional
incidence information.
