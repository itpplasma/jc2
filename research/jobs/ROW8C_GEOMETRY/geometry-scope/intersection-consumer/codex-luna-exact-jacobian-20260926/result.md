# Exact-Jacobian test on one marked factor block

**Scoped no-go.** For an actual squarefree factorization (H=G(P,Q)=fK) on the unchanged Keller source, the exact Jacobian gives a precise local derivative order at every forced marked branch. After removing the chart-generic signed valuation of (f), that order is independent of (v_i(f)). The two paired intersection rows therefore retain their nonnegative infinity remainders and yield no negative remainder or signed-valuation contradiction by this mechanism. The missing input is a source-global divisor bound for the normalized derivative or its contributions away from the marked branches.

## Frozen source data and notation

Use the actual (m=9) quartic target (G(P,Q)=Q^2-P(P+1)^2), (J_{x,y}(P,Q)=1), and the two actual charts
\[
t=xy,\quad D_i=1+it+t^2w_i,\quad x=D_i/t^2,\quad y=t^3/D_i,
\quad i=0,1.
\]
The complete marked arrays are
\[
(P,Q)|_{M_0}=(w^2,w^3-3w/4),\qquad
(P,Q)|_{M_1}=(w^2+1,w^3+3w/4).
\]
Thus (H|_{M_0}=-7w^2(8w^2+1)/16) has weights (2,1,1), and (H|_{M_1}=-(56w^4+119w^2+64)/16) has four simple roots. The reviewed unique-branch statement makes the complementary cofactor's normalized chart coefficient a unit at each forced mark. Write (H=fK) for one actual irreducible factor and its full complementary cofactor, (N=deg f), (v_i=v_i(f)) (signed), (W_i=W_i(f)), and (E_i=E_i(f)) from the paired source-infinity theorem (1) of the preceding capsule.

## Exact Jacobian identity in the common frame

The chart determinant is
\[
\det\frac{\partial(x,y)}{\partial(t,w_i)}=-\frac{t^2}{D_i}.
\]
Since $J_{x,y}(H,P)=-2Q$, it follows in this same chart that
\[
J_{t,w_i}(H,P)=\frac{2Qt^2}{D_i}.
\]
On $f=0$, the product rule for $H=fK$ gives the exact identity
\[
K\,J_{t,w_i}(f,P)=\frac{2Qt^2}{D_i}. \tag{A}
\]
Locally write $f=t^{v_i}u$ and $K=t^{-v_i}k$, where $u=0$ is the normalized local equation of the factor and $k$ is a unit at a forced mark. Restricting to $u=0$ cancels the $t^{v_i}$ terms in (A):
\[
k\,J_{t,w_i}(u,P)=\frac{2Qt^2}{D_i}. \tag{B}
\]
Consequently, on a normalized branch $b$,
\[
\operatorname{ord}_b J_{t,w_i}(u,P)=2\operatorname{ord}_b(t)+\operatorname{ord}_b(Q).
\]
At each simple marked root $Q|_{M_i}$ is nonzero, so this order is exactly $2$. At the double $M_0$ root it is $4+\operatorname{ord}_b(Q)$, with the last order positive because $Q|_{M_0}(0)=0$ and $Q$ cannot vanish identically on this factor branch: then $H=0$ forces $P$ constant too, contrary to $J(P,Q)=1$. The exact-J constraint is therefore a local ramification condition on the normalized factor equation and $P$; the signed chart valuation $v_i(f)$ has canceled.

## Test of both paired rows

For the factor, the two exact rows are
\[
E_i=2N+v_i-12W_i-11W_{1-i}\ge0,\qquad
E_{1-i}=2N+v_{1-i}-11W_i-12W_{1-i}\ge0. \tag{C}
\]
These retain all branches at source infinity. In particular, testing only their sum would discard the independent signed valuations; keeping both rows still leaves (v_i,v_{1-i}) unconstrained by (B).

The cofactor relation from the preceding capsule is consistent with each row: at a forced mark in chart (i),
\[
\operatorname{ord}_b(K)=-\operatorname{ord}_b(t^{v_i})=-m_bv_i
=m_b(2N-12W_i-11W_{1-i}-E_i).
\]
This uses (E_i\ge0), not a sign reversal of the infinity term. Applying the other row gives the independent (v_{1-i}) remainder in (C); it supplies no equation for the first row's infinity branches. Inserting the full P,Q arrays into (A) yields (B) at both charts but does not remove either (E_i) or (E_{1-i}). No negative infinity remainder follows.

## First missing bridge and scope

To turn (B) into a constraint on the signed pair, one would need a global divisor calculation for (J(u,P)) on the normalization of this same (f=0) curve, including its remaining finite points and every source-infinity branch, and a bound that ties that full divisor to (N,W_0,W_1). The local marked orders alone do not supply it. The degree-46 scalar control remains admissible to every conclusion above that uses only polynomiality and the seven marked germs; the present local exact-J identity does not produce a stronger scalar floor.

This is only a scoped no-go for the proposed factor-block use of the exact Jacobian at the marked branches. It does not refute a source-global exact-J obstruction, resolve factor grouping, control other infinity branches, cover the (m=7) adapter, or advance beyond `ROW8C_GEOM_CONSUMPTION`.
