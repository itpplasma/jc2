# Independent check: exact-J marked-factor test

**Scoped no-go.** The exact-J calculation on the actual factor block gives local
orders at the forced marks, but no source-global divisor bound follows from the
two complete marked arrays and these identities alone. The paired infinity rows
remain separate inequalities with nonnegative remainders; neither row eliminates
its signed chart valuation.

In the common chart, the Jacobian determinant is
\(\det\partial(x,y)/\partial(t,w_i)=-t^2/D_i\). Since
\(J_{x,y}(H,P)=-2Q\), the chain rule gives
\(J_{t,w_i}(H,P)=2Qt^2/D_i\). For the actual factorization \(H=fK\), restriction
of the product-rule identity to \(f=0\) gives
\(KJ_{t,w_i}(f,P)=2Qt^2/D_i\).

At a forced mark, write locally \(f=t^{v_i}u\) and \(K=t^{-v_i}k\), with the
normalized complementary coefficient \(k\) a unit there. On \(u=0\), the
term containing \(u\) vanishes and the factors \(t^{v_i}\) cancel, leaving
\(kJ_{t,w_i}(u,P)=2Qt^2/D_i\). Thus
\(\operatorname{ord}J(u,P)=2\operatorname{ord}(t)+\operatorname{ord}(Q)\):
order 2 at simple marked roots where \(Q\ne0\), and order
\(4+\operatorname{ord}(Q)\) at the double marked root. The signed valuation
\(v_i(f)\) does not appear.

The supplied complete-row constraints are
\[
E_i=2N+v_i-12W_i-11W_{1-i}\ge0,\qquad
E_{1-i}=2N+v_{1-i}-11W_i-12W_{1-i}\ge0.
\]
Keeping both rows preserves all source-infinity terms, but supplies only lower
bounds for the two signed valuations separately. The local exact-J identity
adds no equation for either remainder. In particular, dropping an infinity
remainder or combining the rows cannot establish a contradiction.

The missing bridge is a divisor calculation for the normalized derivative on
the normalization of this same source factor that accounts for its remaining
finite divisor and every infinity branch, with a bound in terms of \(N,W_0,W_1\).
The marked orders do not provide that bound. A claim using only polynomiality
and the seven germs also has to survive the stated degree-46 scalar control;
this calculation does not improve that control.

Scope: this rules out the proposed marked-factor exact-J route to a signed-
valuation contradiction. It does not rule out a source-global derivative/divisor
argument with new information, nor provide the separate \(m=7\) adapter.
