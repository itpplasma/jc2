# Paired-row exact-J continuation

**Disposition: scoped no-go for the marked-factor exact-J bridge.** For one
actual irreducible factor (f\mid H=Q^2-P(P+1)^2), keeping the unchanged
Keller pair, full cofactor (K=H/f), both complete marked arrays, and all
source-infinity branches, the exact-J identity gives the marked derivative
orders but no sign or relation between the two paired infinity remainders.
The conclusion is confined to this factor-block route; it is not a source-wide
obstruction.

## Actual source calculation

In the common chart (t=xy, x=D_i/t^2, y=t^3/D_i),

\[
\det\frac{\partial(x,y)}{\partial(t,w_i)}=-\frac{t^2}{D_i},
\qquad J_{x,y}(H,P)=-2Q,
\qquad J_{t,w_i}(H,P)=\frac{2Qt^2}{D_i}.
\]

Restricting the product rule for (H=fK) to the actual factor gives
\(KJ_{t,w_i}(f,P)=2Qt^2/D_i\). At a forced germ, write
\(f=t^{v_i}u_i\), \(K=t^{-v_i}k_i\), with the normalized complementary
coefficient (k_i) a unit. On (u_i=0), the two powers cancel, so
\[
k_iJ_{t,w_i}(u_i,P)=2Qt^2/D_i,
\qquad \operatorname{ord}_b J_{t,w_i}(u_i,P)
=2\operatorname{ord}_b(t)+\operatorname{ord}_b(Q).
\]
This uses both complete restrictions
\((P,Q)|_{M_0}=(w^2,w^3-3w/4)\) and
\((P,Q)|_{M_1}=(w^2+1,w^3+3w/4)\): there are three weighted roots
\((2,1,1)\) in the first row and four simple roots in the second. The
valuation (v_i(f)) cancels locally.

For (N=\deg f), the full paired source-infinity identities remain separate:
\[
E_0=2N+v_0-12W_0-11W_1\ge0,\qquad
E_1=2N+v_1-11W_0-12W_1\ge0.
\]
At a forced mark in chart (i), the full cofactor order is equivalently
\[
\operatorname{ord}_b(K)=m_b(2N-12W_i-11W_{1-i}-E_i),
\quad m_b=\operatorname{ord}_b(t).
\]
The other row independently retains (E_{1-i}\). Substitution into the
exact-J identity recovers the local derivative order above, not an equation
for either (E_i). Since the normalized complete divisor also contains all
unmarked finite points and every infinity place, taking its degree or using
the principal-divisor relation
\(\operatorname{div}(K)+\operatorname{div}(J(f,P))=\operatorname{div}(Q)\)
does not close that gap: each complete principal divisor has degree zero.
Thus neither row produces a negative remainder, and aggregation cannot be
used to discard one of the signed valuations.

## Bridge and falsifier

The exact graph edge is `ROW8C_GEOM_CONSUMPTION`, whose paired-fibre branch
requires `paired-fibre-source-obstruction-for-both-remaining-cases`; this
calculation advances only the m=9 factor-block test. The tested transfer is
from marked exact-J orders, through the two complete inequalities, to a
source-specific signed-valuation contradiction. Its first missing implication
is a source-valid bound on the complete divisor of the normalized derivative
at all unmarked finite places and infinity branches in terms of
\((N,W_0,W_1)\). The m=7 adapter and the separate
`NORMALIZER_DIVISOR_BRIDGE` transfer remain open.

The hostile degree-46 polynomial control in the frozen oracle has the exact
two quartic restrictions and the seven weighted germs, with both paired
remainders equal to 112, but its constructed source pair has Jacobian zero at
the origin. It falsifies a stronger conclusion from polynomiality and germs
alone; it is explicitly not a counterexample under the exact-Keller
hypothesis. A genuine falsifier of this scoped no-go would be an estimate for
the complete derivative divisor from the same Keller source that, after
retaining both rows and all remaining terms, forces (E_0<0), (E_1<0), or
incompatible (v_0,v_1\).

## Independent behavioral check

Ran the frozen symbolic oracle
`astra-xhigh-20260926T013522Z/oracle.py` in a temporary `uv` environment
with SymPy. It independently checks the local curvette lengths \((12,11)\),
the multiplicity-two contacts \((24,22)\), exact polynomial restrictions
and paired remainders for its controls, rejection of a mutated kernel, and
the degree-46 control. It passes. These finite computations calibrate the
identities and hostile weakened-hypothesis example; they do not verify the
universal divisor argument or supply an exact-Keller counterexample.

No graph status or parent consumer is promoted.
