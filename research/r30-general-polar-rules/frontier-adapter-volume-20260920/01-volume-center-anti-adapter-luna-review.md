# Independent Luna review — volume-center anti-adapter

20 September 2026. Review of the author packet on the same current source
record. No JC2 or Keller counterexample claim is certified.

## Verdict

**FAIL WITH SCOPE.** The local identities and the conditional volume
obstruction are correct. The universal anti-adapter conclusion is not proved.

## Passed identities

For (T=\mathbf C[\tau,U,V]/(UV-f(\tau))), with
(U=\xi A(\tau)), (V=\eta B(\tau)), (	au=\xieta), and nonzero
(f=\tau AB), (T) is normal: it is a hypersurface satisfying (S_2), and
its singular locus has codimension two. On the two standard charts,
\[
d\xi\wedge d\eta=-U^{-1}d\tau\wedge dU
=V^{-1}d\tau\wedge dV,
\]
so the form has order zero at every height-one prime of (T), including
repeated roots of (f).

If (S) is genuinely the integral closure of (R) in the common fraction
field and (R\subset T), normality does imply (S\subset T).

For the displayed (S_n) charts, smoothness, the missing line and
\(\operatorname{div}(dx\wedge dy)=(n-1)E\) are consistent. The pair
\(P=h+q^2, Q=q^3-q) has
\[
J_{h,q}(P,Q)=3q^2-1,
\]
and after the (S_n) change of coordinates
\(J(P,Q)=(3q^2-1)(nb-x)), hence is non-Keller.

## First unsupported implication

The step
\[
S\subset T
\Longrightarrow
\text{there is a height-one divisor }D\subset\operatorname{Spec}T
\text{ lying over }E
\]
is not valid without a separate non-contraction/height-one-center
hypothesis. For the (S_n) record,
\[
v_E(x)=1,quad v_E(y)=-1,quad v_E(t-1)=n,
\]
and for (a=\operatorname{ord}_{1}A), (b=\operatorname{ord}_{1}B),
\[
v_E(U)=1+na,qquad v_E(V)=-1+nb.
\]
If (b=0), (V) has a pole and (E) has no center on (T); if (b\ge1),
the center is codimension two. Thus the volume contradiction is valid only
after imposing the missing center hypothesis.

## Scope

The control is polynomial and characteristic zero but non-Keller. It rules out
using finite normalization, retained ideals, two sections, volume orders and
local endpoint data alone to force a nontrivial (S_{A,B}) adapter. It does
not rule out an adapter derived from the full (J(P,Q)=1) equation and does
not change the universal A0/B0/C0 red status.
