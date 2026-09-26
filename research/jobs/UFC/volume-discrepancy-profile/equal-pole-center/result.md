# Equal-pole center: leading chart coefficient

**Disposition: exact local criterion; actual-source question remains open.**
For the equal-pole closed center, the coefficient
\(M U_0\partial_tV_0-\rho V_0\partial_tU_0\) is the leading coefficient
of \(du\wedge d\xi\). It is not the leading coefficient of
\(dP\wedge dQ\). The Keller identity and nonconstant \(P|_E\) force the
source two-form to have exact order \(-q-1\), but allow the chart coefficient
to vanish precisely when \(q<2M-\rho\). This strict range is permitted by
the current necessary inequalities. A formal differential-germ model below
realizes the cancellation and the Keller two-form identity; it does not give
polynomials \(P,Q\in\mathbb C[x,y]\), so it is not a source-valid
counterexample. Whether actual polynomial-source extension rules it out is
the precise remaining block.

## Coefficient and order test

Take \(u=1/x\), \(v=y/x\), \(\xi=v-c\), with \(c\ne0\),
\(v_E(u)=M\), and \(v_E(\xi)=\rho\ge1\). At a smooth generic point of
\(E\), choose a transverse parameter \(s\) and residue parameter \(t\), and
write
\[
u=s^M U(s,t),\qquad \xi=s^\rho V(s,t),\qquad U_0V_0\ne0,
\]
where subscripts 0 mean restriction to \(s=0\). Keeping the derivatives of
the units gives
\[
du\wedge d\xi=s^{M+\rho-1}
\big((MU+sU_s)V_t-U_t(\rho V+sV_s)\big)\,ds\wedge dt.
\]
Thus the coefficient at the indicated order is exactly
\[
C_0(t)=M U_0(V_0)_t-\rho V_0(U_0)_t.
\]
The source chart identity, including its unit, is
\[
dx\wedge dy=-u^{-3}du\wedge d\xi.
\]
Consequently \(C_0\ne0\) gives
\(\operatorname{ord}_E(dx\wedge dy)=\rho-2M-1\), hence
\(q=2M-\rho\). If \(C_0\equiv0\), the order is strictly higher and
\(q<2M-\rho\). Equivalently, using \(q=3M-A_E\), the cancellation case
has \(A_E>M+\rho\).

This does not contradict the exact Keller order. Indeed, write locally
\(P=p_0(t)+O(s)\), \(Q=s^{-q}W(s,t)\), with \(W_0\ne0\). Then
\[
dP\wedge dQ=
\big(qp_0'(t)W_0(t)s^{-q-1}+O(s^{-q})\big)\,ds\wedge dt.
\]
Since \(q>0\) and \(P|_E=p_0\) is nonconstant, this leading coefficient
is nonzero at the generic point. It is the leading coefficient of
\(dP\wedge dQ=dx\wedge dy\), not of \(du\wedge d\xi\). The factor
\(-u^{-3}\) shifts the order by \(-3M\) and its unit derivatives are
already included in the displayed chart identity. Therefore Keller's identity
does not prohibit \(C_0=0\); it then prescribes the lower pole order
\(q<2M-\rho\).

For the G10b survivor notation \(q=M+\delta\), the known inequality is
\(\delta+\rho\le M\). Equality \(\delta+\rho=M\) forces \(C_0\ne0\);
strict inequality forces \(C_0=0\). Thus the coefficient's vanishing is
not just allowed by the arithmetic: it is required on every remaining
strict-triangle profile. This is a local order consequence only.

## Formal differential-germ model and source-polynomiality gap

For any integers \(M,\rho,k\) with \(1\le\rho<M\), \(k\ge1\), and
\(q=2M-\rho-k>0\), set
\[
u=s^M,\quad \xi=s^\rho(1+s^kt),\quad v=c+\xi,\quad
x=u^{-1},\quad y=v/u,
\]
\[
P=t,\qquad Q=-\frac{M}{q}s^{-q}.
\]
Then \(v_E(x)=v_E(y)=-M\), \(v_E(v-c)=\rho\), and \(P|_E=t\) is
finite nonconstant. Direct calculation gives
\[
du\wedge d\xi=M s^{M+\rho+k-1}ds\wedge dt,
\quad dx\wedge dy=-M s^{-q-1}ds\wedge dt,
\quad dP\wedge dQ=-M s^{-q-1}ds\wedge dt.
\]
Thus the order-\((M+\rho-1)\) coefficient vanishes while the exact Keller
two-form identity holds. For example \((M,\rho,k,q)=(3,1,1,4)\) gives
\(q=M+\delta\) with \(\delta=1\) and \(\delta+\rho<M\), a strict
G10b-compatible numerical profile.

This is a formal model on parameters \((s,t)\), not a polynomial Keller
source on the original affine \((x,y)\)-plane. In particular, the displayed
\(P,Q\) have not been expressed as elements of \(\mathbb C[x,y]\), nor has
whole-affine-plane polynomial extension been established. It therefore
cannot serve as the task's source-valid falsifier. The order calculation
alone cannot decide whether polynomiality plus the global Keller constraints
exclude these strict profiles.

Inputs: the volume identity and G10b bounds in
`research/jobs/UFC/volume-discrepancy-profile/g10b-survivor-coupling/result.md`;
the equal-pole chart setup in `y-chart-symmetry/result.md`. Consumer:
`UFC_SIGN`. No shared state or graph status is changed.

## Whole-plane extension test: source-side status

The strict equal-pole triangle has
\[
 e:=A_E-(M+\rho)=M-\delta-\rho\ge1,
 \qquad q=M+\delta.
\]
The polynomial-coordinate form of the closed chart is
\(z=y-cx=x(v-c)\), so \(v_E(z)=-(M-\rho)<0\), while
\(v_E(x)=-M\). Thus every nonconstant monomial in \(x,z\) has negative value. A
polynomial \(P(x,y)=P(x,z+cx)\) can nevertheless have finite nonconstant
restriction through cancellation between its leading terms: the residue
relation \(v-c=0\) cancels the top homogeneous part, and higher valuation
coefficients can cancel further terms. Polynomiality alone therefore does
not give the monomial-valuation conclusion used at the unequal-pole endpoint.
That conclusion required discrepancy equality, which here would mean
\(e=0\), outside the strict triangle. The formal germ above confirms local
compatibility only; it supplies no polynomial Keller pair.

No source-specific implication was found that turns whole-plane polynomial
extension, (J(P,Q)\in\mathbb C^*\), and nonconstant finite \(P|_E\) into
\(e=0\), or otherwise rules out (e\ge1\). Conversely, no actual polynomial
Keller source realizes any strict-triangle profile. The first missing bridge
is a source theorem controlling the successive cancellations of \(P(x,z+cx)\)
and \(Q(x,z+cx)\) along this nonmonomial valuation, beyond their local
leading coefficients and exact wedge order.

Next falsifier: an actual source-valid example with the smallest residual
profile \((M,\rho,\delta)=(3,1,1)\) (so \(q=4,A_E=5,e=1\)) would falsify
any proposed exclusion of the strict triangle; a proof that source polynomial
extension and the Keller identity force an impossible cancellation pattern
would exclude it. This remains **T1 only** (the source-side sign question).
**T2**, whether a sign conclusion forces generic degree one, is separate and
untouched. No UFC_SIGN exclusion or realization is claimed.
