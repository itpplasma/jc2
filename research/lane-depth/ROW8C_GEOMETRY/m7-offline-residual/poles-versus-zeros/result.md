# Poles versus zeros on an actual m=7 boundary prime

## Claim and elimination

Use the frozen source packet setup on each actual finite normalization
\(q_B:\widetilde B\to\widetilde\Gamma_3\), of degree \(\delta_B\). Keep
\[
P_B=p\circ q_B,\quad Q_B=q\circ q_B,\quad
\Delta_B=P_B-x_*,\quad h_i=g_i(P_B,Q_B),
\]
with \(g_1-g_0=c(X-x_*)\), \(c=\lambda^2(\beta_1-\beta_0)A\ne0\).
Set \(U=Y-\theta X-\zeta\) and
\(f_i(X)=(X-\beta_i)(X+\alpha+\beta_i/2)^2\). Then
\[
g_i=U^2-\lambda^2 f_i(X),\qquad
g_1-g_0=c(X-x_*).
\]
Eliminating \(U\) gives the exact target resultant
\[
\operatorname{Res}_U(g_0,g_1)=c^2(X-x_*)^2.
\]
Equivalently, if both restrictions vanish at a point of \(\widetilde B\),
then \(\Delta_B=0\). This is a source-valid restriction after pullback:
\[
(h_0,h_1)=(R(Q_B),\Delta_B),\qquad
R(Y)=g_0(x_*,Y)=g_1(x_*,Y).
\]
Thus the common zero subscheme is exactly
\(\operatorname{div}_0(\Delta_B)\wedge\operatorname{div}_0(R(Q_B))\),
with local multiplicities \(\min(\operatorname{ord}_b\Delta_B,
\operatorname{ord}_bR(Q_B))\), including a possible double root of \(R\).

Away from \(P_B=x_*\), \(h_1-h_0=c\Delta_B\) is a unit at each point.
Consequently the zero divisors of \(h_0\) and \(h_1\) have disjoint support
there: if \(h_i(b)=0\), then \(h_{1-i}(b)=(-1)^i c\Delta_B(b)\ne0\).
This is the full restriction furnished by elimination. The resultant is a
common-root test; its double line factor does not bound the number, location,
or multiplicity of zeros of either individual restriction off the line.

## Divisors retained by the original source

For each \(i\), \(h_i\ne0\) because \(\Gamma_3\ne\Gamma_i\). Its complete
affine zero divisor on \(\widetilde B\) has degree
\[
\deg D_{i,B}=\delta_B d_i,\qquad d_i=\deg g_i(p,q),\qquad 0\le d_i\le6n-1,
\]
where the last bound uses cancellation of the matched degree-\(6n\) leading
terms. On the actual common resolution, retain every component in
\[
\operatorname{div}_0(g_i\circ\pi)=\sum_D m_{i,D}D.
\]
Restriction to \(\widetilde B\) gives the full intersection ledger
\[
\delta_Bd_i=\sum_{b\in\widetilde B}\sum_{D\ni b}
 m_{i,D}I_b(\widetilde B,D)=3I_{iB}+T_{iB},\qquad T_{iB}\ge0.
\]
Here \(3I_{iB}\) is the named marked-prime term. \(T_{iB}\) still includes
retained-source terms other than that marked prime, every other missing prime,
and all resolution-exceptional contacts, with their full multiplicities. In
particular, it includes off-line zeros; none can be deleted just because the
resultant vanishes only on the line.

On projective completion of \(\widetilde B\), the same rational functions
also have pole divisors at infinity; their degrees equal their zero-divisor
degrees. This degree balance supplies no separate off-line zero bound. The
source CAP identity is only
\[
C(P)=\sum_{Z\,\mathrm{missing},\ a_Z>0}
 a_Z f_Z n_P(W_Z),\qquad a_Z=v_Z(xy),
\]
with every positive-sign prime retained. In this carrier it implies
\[
C(P)\ge4+2n\sum_{B\to\Gamma_3,\ a_B>0}a_B\delta_B,
\]
where the 4 is from \(M_0,M_1\), each with \(a_{M_i}=1\); all other
positive-sign terms remain in the CAP sum. It gives no bound for any
\(a_B\le0\), and no reviewed upper bound for \(C(P)\). Thus it cannot turn
the resultant into an all-prime or signed residual estimate. Preserve each
actual signed \(a_B\) when aggregating; replacing it by \(|a_B|\), dropping
nonpositive primes, or silently discarding exceptional contacts is invalid.

## First gap and disposition

**Proved restriction.** For every actual \(B\), simultaneous zeros occur only
on \(P_B=x_*\), with the exact common scheme above; off that line the two
individual zero supports are disjoint. The complete source degree/intersection
ledger and the stated positive-\(a_B\) CAP inequality also hold.

**First gap.** No source theorem bounds or classifies the individual off-line
zero divisors \(D_{i,B}|_{\{P_B\ne x_*\}}\) beyond their inclusion in
\(3I_{iB}+T_{iB}\). In particular, elimination provides no bound on \(T_{iB}\),
no \(\delta_B\)-independent estimate, and no estimate for primes with
\(a_B\le0\). A stronger result requires an actual-source incidence or
intersection bound for every term of \(T_{iB}\), retaining all primes,
exceptional components, multiplicities, and signed \(a_B\).

**Disposition: narrowed/no-go for elimination alone.** The resultant proves
common-support exclusion off the line, not a source-derived restriction on
each individual off-line zero. This does not refute a stronger theorem using
additional original Keller-source structure and does not transfer a target
curve control into an actual-source counterexample.
